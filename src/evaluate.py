"""Compare saved predictions with the supplied machine reviews."""

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment
from sklearn.metrics import accuracy_score, adjusted_rand_score, classification_report, cohen_kappa_score

ROOT = Path(__file__).resolve().parents[1]
LABELS = ["Concern", "Benefit", "Mixed", "Neutral"]


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        raise ValueError(f"{path.name}: no rows")
    ids = [row["doc_id"] for row in rows] if "doc_id" in rows[0] else None
    if ids is not None and len(ids) != len(set(ids)):
        raise ValueError(f"{path.name}: duplicate doc_id")
    return rows


def write_csv(path, rows):
    if not rows:
        return
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def topic_diagnostics(output):
    if not (output / "topic_words.json").exists():
        return
    details = json.loads((output / "topic_words.json").read_text(encoding="utf-8"))
    models = sorted({row["model"] for row in details})
    stability, concentration = [], []
    for name in models:
        paths = [output / f"{name}_seed{seed}_assignments.csv" for seed in (42, 43)]
        if not all(path.exists() for path in paths):
            continue
        first, second = [read_csv(path) for path in paths]
        if [row["doc_id"] for row in first] != [row["doc_id"] for row in second]:
            raise ValueError(f"{name}: assignment order differs between seeds")
        terms = [[topic for topic in next(
            row["topics"] for row in details if row["model"] == name and row["seed"] == seed
        ) if topic["topic_id"] != -1] for seed in (42, 43)]
        overlap = np.array([[
            len(set(left["words"]) & set(right["words"])) / len(set(left["words"]) | set(right["words"]))
            if set(left["words"]) | set(right["words"]) else 0.0
            for right in terms[1]
        ] for left in terms[0]])
        matched = None
        if overlap.size:
            row_indices, column_indices = linear_sum_assignment(-overlap)
            matched = float(overlap[row_indices, column_indices].mean())
        retained = [index for index, (left, right) in enumerate(zip(first, second)) if left["topic_id"] != "-1" and right["topic_id"] != "-1"]
        stability.append({
            "model": name,
            "seeds": "42,43",
            "assignment_ari_all": adjusted_rand_score([row["topic_id"] for row in first], [row["topic_id"] for row in second]),
            "n_non_outlier_both": len(retained),
            "assignment_ari_non_outlier_both": adjusted_rand_score(
                [first[index]["topic_id"] for index in retained],
                [second[index]["topic_id"] for index in retained],
            ) if retained else None,
            "matched_top10_word_jaccard": matched,
        })
        for topic in terms[0]:
            rows = [row for row in first if int(row["topic_id"]) == topic["topic_id"]]
            if not rows:
                continue
            group, count = Counter(row["thread_group"] for row in rows).most_common(1)[0]
            concentration.append({
                "model": name, "seed": 42, "topic_id": topic["topic_id"],
                "n_comments": len(rows), "dominant_group": group,
                "dominant_group_share": count / len(rows),
                "top10_words": ";".join(topic["words"]),
            })
    write_csv(output / "topic_stability.csv", stability)
    write_csv(output / "topic_thread_concentration.csv", concentration)


def evaluate(output):
    if not output.is_dir():
        raise ValueError("Results directory does not exist")
    write_json(output / "evaluation_provenance.json", {"status": "running"})
    provenance_path = output / "provenance.json"
    if not provenance_path.exists():
        raise ValueError("Results need an analysis provenance.json")
    provenance = json.loads(provenance_path.read_text(encoding="utf-8"))
    if provenance.get("status") != "success":
        raise ValueError("Analysis has not completed successfully")
    comments_path = ROOT / "data/comments.csv"
    input_checksum = sha256(comments_path)
    if provenance.get("input_sha256") != input_checksum:
        raise ValueError("Comments changed after analysis; recompute into a fresh directory")
    corpus = read_csv(comments_path)
    corpus_ids = {row["doc_id"] for row in corpus}
    protocol = json.loads((ROOT / "data/review_protocol.json").read_text(encoding="utf-8"))
    if protocol.get("comments_sha256") != input_checksum:
        raise ValueError("Machine reviews do not match the current comment data")
    reviews_path = ROOT / "data/machine_reviews.csv"
    reviews_checksum = sha256(reviews_path)
    if protocol.get("machine_reviews_sha256") != reviews_checksum:
        raise ValueError("Machine reviews do not match the review protocol")
    if provenance.get("machine_reviews_sha256") not in (None, reviews_checksum):
        raise ValueError("Machine reviews changed after analysis; recompute into a fresh directory")
    reviews = read_csv(reviews_path)
    if list(reviews[0]) != ["doc_id", "label_a", "label_b"]:
        raise ValueError("Machine reviews must contain only doc_id, label_a, label_b")
    ids = [row["doc_id"] for row in reviews]
    sampling = protocol.get("sampling", {})
    if ids != sampling.get("sample_doc_ids") or len(ids) != sampling.get("n_comments"):
        raise ValueError("Machine reviews do not match the sampled document IDs")
    lookup = {row["doc_id"]: row for row in reviews}
    if not set(ids) <= corpus_ids:
        raise ValueError("Machine reviews contain doc_id values absent from comments")
    if any(row[key] not in LABELS + ["Irrelevant"] for row in reviews for key in ("label_a", "label_b")):
        raise ValueError("Unexpected machine-review label")
    agreed = [doc_id for doc_id in ids if lookup[doc_id]["label_a"] == lookup[doc_id]["label_b"]]
    consensus = [doc_id for doc_id in agreed if lookup[doc_id]["label_a"] != "Irrelevant"]
    write_json(output / "ai_audit_summary.json", {
        "label_source": "Two separate Codex LLM review contexts; not human gold labels",
        "review_input": "Clean comment body from data/comments.csv",
        "n_audited": len(ids),
        "rater_a_counts": dict(Counter(lookup[doc_id]["label_a"] for doc_id in ids)),
        "rater_b_counts": dict(Counter(lookup[doc_id]["label_b"] for doc_id in ids)),
        "five_label_agreement": len(agreed) / len(ids),
        "five_label_ai_kappa": float(cohen_kappa_score(
            [lookup[doc_id]["label_a"] for doc_id in ids],
            [lookup[doc_id]["label_b"] for doc_id in ids],
        )),
        "agreed_relevant_n": len(consensus),
        "agreed_relevant_counts": dict(Counter(lookup[doc_id]["label_a"] for doc_id in consensus)),
        "disagreement_doc_ids": [doc_id for doc_id in ids if doc_id not in agreed],
        "formal_human_evaluation_completed": False,
        "machine_reviews_sha256": reviews_checksum,
    })
    predictions, prediction_checksums = {}, {}
    for model, filename, field in (
        ("VADER_sentiment_proxy", "vader_predictions.csv", "vader_proxy_label"),
        ("GoEmotions_heuristic_proxy", "goemotions_predictions.csv", "emotion_proxy_label"),
    ):
        path = output / filename
        if path.exists():
            predictions[model] = {row["doc_id"]: row[field] for row in read_csv(path)}
            expected_ids = corpus_ids if field == "vader_proxy_label" else set(ids)
            if set(predictions[model]) != expected_ids:
                raise ValueError(f"{filename}: prediction IDs do not match expected scope")
            if any(label not in LABELS for label in predictions[model].values()):
                raise ValueError(f"{filename}: unexpected prediction label")
            prediction_checksums[filename] = sha256(path)
    if not predictions:
        raise ValueError("No VADER or GoEmotions predictions found")
    metrics, reports = [], {}
    groups = [
        ("AI_rater_A", [doc_id for doc_id in ids if lookup[doc_id]["label_a"] != "Irrelevant"], "label_a"),
        ("AI_rater_B", [doc_id for doc_id in ids if lookup[doc_id]["label_b"] != "Irrelevant"], "label_b"),
        ("AI_consensus_only", consensus, "label_a"),
    ]
    for reference, subset, field in groups:
        if not subset:
            continue
        for model, prediction in predictions.items():
            labels = [lookup[doc_id][field] for doc_id in subset]
            guesses = [prediction[doc_id] for doc_id in subset]
            report = classification_report(labels, guesses, labels=LABELS, output_dict=True, zero_division=0)
            reports[f"{reference}/{model}"] = report
            metrics.append({
                "reference": reference, "model": model, "n": len(subset),
                "accuracy": float(accuracy_score(labels, guesses)),
                "macro_precision": report["macro avg"]["precision"],
                "macro_recall": report["macro avg"]["recall"],
                "macro_f1": report["macro avg"]["f1-score"],
            })
    write_csv(output / "proxy_diagnostics.csv", metrics)
    write_json(output / "proxy_class_reports.json", reports)
    write_csv(output / "audited_predictions.csv", [{
        "doc_id": doc_id,
        "label_a": lookup[doc_id]["label_a"],
        "label_b": lookup[doc_id]["label_b"],
        "both_agree": doc_id in agreed,
        **{model: prediction[doc_id] for model, prediction in predictions.items()},
    } for doc_id in ids])
    topic_diagnostics(output)
    write_json(output / "evaluation_provenance.json", {
        "input_sha256": input_checksum,
        "machine_reviews_sha256": reviews_checksum,
        "analysis_provenance_sha256": sha256(provenance_path),
        "prediction_sha256": prediction_checksums,
        "n_corpus": len(corpus),
        "n_machine_reviewed": len(ids),
        "n_agreed_relevant": len(consensus),
        "models": list(predictions),
        "reference_is_human_gold": False,
        "reviews_use_current_clean_text": True,
        "status": "success",
    })
    print(f"Evaluated {len(predictions)} proxy model(s) against machine reference; consensus n={len(consensus)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results-dir", type=Path, default=ROOT / "results")
    args = parser.parse_args()
    output = args.results_dir.resolve()
    try:
        evaluate(output)
    except Exception as error:
        if output.is_dir():
            write_json(output / "evaluation_provenance.json", {
                "status": "failed", "error_type": type(error).__name__,
            })
        raise


if __name__ == "__main__":
    main()
