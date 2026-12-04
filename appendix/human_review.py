"""
(Optional) Two-stage human review: sample and evaluate.

Run from the repository root:
    python appendix/human_review.py sample
    python appendix/human_review.py evaluate

This script does not modify the main datasets or results.
It creates four annotation sheets for Annotator A and Annotator B.
Both annotators must finish blind stance labeling before viewing topic sheets.

Accepted shorthand:
    Stance: c=Concern, b=Benefit, m=Mixed, n=Neutral, i=Irrelevant
    Topic fit: y=Yes, n=No, u=Unclear
Full labels are also accepted.
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import cohen_kappa_score

# Keep all supplementary outputs separate from the main project results.
ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
OUT = RESULTS / "appendix"
HUMAN = OUT / "human_checks"

# Sampling settings: 5 assigned topics, 5 comments each (25 total).
SEED = 42
N_TOPICS = 5
N_EACH = 5
ANNOTATORS = ("a", "b")

# Human-friendly shortcuts are converted to full labels before evaluation.
STANCE = {
    "c": "Concern",
    "b": "Benefit",
    "m": "Mixed",
    "n": "Neutral",
    "i": "Irrelevant",
}
FIT = {
    "y": "Yes",
    "n": "No",
    "u": "Unclear",
}


def read_csv(path):
    """Read a CSV while preserving comment IDs as strings."""
    if not path.is_file():
        raise FileNotFoundError(f"Missing: {path}")
    return pd.read_csv(path, dtype={"id": str, "doc_id": str}, keep_default_na=False)


def save_new(frame, path):
    """Write a new CSV without overwriting existing annotations/results."""
    if path.exists():
        raise FileExistsError(f"Refusing to overwrite {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, index=False)
    print(f"Created: {path.relative_to(ROOT)}")


def sample():
    """Select 25 comments and create separate stance and topic-fit sheets."""
    comments = read_csv(ROOT / "data/comments.csv")
    topics = read_csv(RESULTS / "topic_assignments.csv")

    # Check that both input files cover exactly the same unique comments.
    for frame, col in ((comments, "doc_id"), (topics, "id")):
        if col not in frame or not frame[col].is_unique or frame[col].eq("").any():
            raise ValueError(f"Missing/duplicate/blank IDs in {col}")
    if "text" not in comments or "bertopic_topic" not in topics:
        raise ValueError("Expected comments.text and topics.bertopic_topic")
    if set(comments.doc_id) != set(topics.id):
        raise ValueError("Comment IDs and topic assignment IDs differ")

    d = comments[["doc_id", "text"]].merge(
        topics[["id", "bertopic_topic"]],
        left_on="doc_id", right_on="id", validate="one_to_one", how="inner",
    )
    d["bertopic_topic"] = pd.to_numeric(d.bertopic_topic, errors="raise").astype(int)

    # Topic -1 is unassigned, so it has no meaningful topic name to assess.
    d = d[d.bertopic_topic != -1]
    sizes = d.groupby("bertopic_topic").size()
    eligible = np.array(sorted(sizes[sizes >= N_EACH].index), dtype=int)
    if len(eligible) < N_TOPICS:
        raise ValueError("Fewer than five assigned topics have five comments each")

    # Sample topics first, then comments within each selected topic.
    # Fixed seeds make the selection reproducible without using LLM labels.
    rng = np.random.default_rng(SEED)
    chosen = sorted(rng.choice(eligible, size=N_TOPICS, replace=False).tolist())
    selected = pd.concat(
        [d[d.bertopic_topic.eq(t)].sample(n=N_EACH, random_state=SEED + int(t))
         for t in chosen],
        ignore_index=True,
    ).sample(frac=1, random_state=SEED).reset_index(drop=True)

    # Stage 1: blind stance sheets contain no topic information or LLM labels.
    blind = selected[["id", "text"]].copy()
    blind["human_label"] = ""
    blind["notes"] = ""

    # Stage 2: topic names are shown only after both blind reviews are complete.
    names = read_csv(RESULTS / "topic_names.csv")
    if not {"topic", "name"}.issubset(names.columns):
        raise ValueError("results/topic_names.csv must have topic and name columns")
    names["topic"] = pd.to_numeric(names.topic, errors="raise").astype(int)
    if not names.topic.is_unique or names.name.astype(str).str.strip().eq("").any():
        raise ValueError("Duplicate topic IDs or blank names in topic_names.csv")

    review = selected[["id", "text", "bertopic_topic"]].rename(
        columns={"bertopic_topic": "topic"}
    )
    review = review.merge(
        names[["topic", "name"]], on="topic", how="left", validate="many_to_one"
    )
    if review["name"].isna().any():
        raise ValueError("Selected topic has no matching topic name")
    review = review.rename(columns={"name": "topic_name"})
    review["topic_fit"] = ""
    review["notes"] = ""
    topic_template = review[["id", "text", "topic", "topic_name", "topic_fit", "notes"]]

    # Keep the ID-to-topic key for evaluation; do not share it in Stage 1.
    key = review[["id", "topic"]]
    files = {HUMAN / f"annotator_{a}_stance.csv": blind for a in ANNOTATORS}
    files.update({
        HUMAN / f"annotator_{a}_topic.csv": topic_template for a in ANNOTATORS
    })
    files[OUT / "human_topic_key.csv"] = key

    # Check every destination before writing anything to avoid partial replacement.
    if any(path.exists() for path in files):
        raise FileExistsError("Review sample/templates already exist; refusing to overwrite")
    for path, frame in files.items():
        save_new(frame, path)

    print(f"Selected topics: {chosen}; sampled comments: {len(blind)}")
    print("Stage 1: Annotator A and Annotator B complete their stance sheets independently.")
    print("Stage 2: After both finish Stage 1, complete their topic review sheets.")
    print("Do not view topic assignments or LLM labels during Stage 1.")


def read_labels(path, expected_ids, col, mapping):
    """Validate a completed sheet and normalize shorthand to full labels."""
    d = read_csv(path)
    if "id" not in d or col not in d or not d.id.is_unique:
        raise ValueError(f"{path.name}: require unique id and {col}")
    if set(d.id) != expected_ids:
        raise ValueError(f"{path.name}: comment IDs do not match sampled IDs")

    accepted = {**mapping, **{full.lower(): full for full in mapping.values()}}
    raw = d[col].astype(str).str.strip().str.lower()
    d[col] = raw.map(accepted)
    if d[col].isna().any():
        raise ValueError(
            f"{path.name}: {int(d[col].isna().sum())} invalid/missing {col} values"
        )
    return d.set_index("id")[col]


def stance_sheets(ids):
    """Load the independent stance labels from both annotators."""
    return {
        a: read_labels(HUMAN / f"annotator_{a}_stance.csv", ids, "human_label", STANCE)
        for a in ANNOTATORS
    }


def agreement(a, b):
    """Return sample size, exact agreement, and Cohen's kappa."""
    a, b = pd.Series(a), pd.Series(b)
    if len(a) == 0:
        return (0, float("nan"), float("nan"))
    observed = round(float((a.to_numpy() == b.to_numpy()).mean()), 3)
    if len(set(a.tolist()) | set(b.tolist())) < 2:
        # Kappa is undefined if both sides use only the same single class.
        return (len(a), observed, float("nan"))
    return (len(a), observed, round(float(cohen_kappa_score(a, b)), 3))


def evaluate():
    """Compare human and LLM labels; summarize topic-fit judgments."""
    blind = read_csv(HUMAN / "annotator_a_stance.csv")
    ids = set(blind.id)
    if len(blind) != N_TOPICS * N_EACH or not blind.id.is_unique:
        raise ValueError("Unexpected sample size or duplicate IDs")

    # Require complete, valid labels from both people in both review stages.
    h = stance_sheets(ids)
    tf = {
        a: read_labels(HUMAN / f"annotator_{a}_topic.csv", ids, "topic_fit", FIT)
        for a in ANNOTATORS
    }

    # LLM labels are accessed only for evaluation, not for sampling or annotation.
    llm = read_csv(RESULTS / "labels_all.csv")
    if not {"id", "label_a", "label_b"}.issubset(llm.columns) or not llm.id.is_unique:
        raise ValueError("labels_all.csv requires unique id, label_a, label_b")
    llm = llm.set_index("id").reindex(blind.id)
    if llm[["label_a", "label_b"]].isna().any().any():
        raise ValueError("Some sampled comments have no LLM labels")
    for col in ("label_a", "label_b"):
        if not llm[col].isin(STANCE.values()).all():
            raise ValueError(f"Invalid LLM labels in {col}")

    ids_order = blind.id.tolist()
    output = []
    for a in ANNOTATORS:
        human = h[a].reindex(ids_order)
        for col, label in (("label_a", "LLM reviewer A"), ("label_b", "LLM reviewer B")):
            n, acc, k = agreement(human, llm[col])
            output.append({"dimension": "stance", "person": f"Human {a}", "versus": label,
                           "n": n, "agreement": acc, "kappa": k})

        # Consensus includes cases where both LLM reviewers chose Irrelevant.
        mask = llm.label_a.eq(llm.label_b).to_numpy()
        n, acc, k = agreement(human.to_numpy()[mask], llm.label_a.to_numpy()[mask])
        output.append({"dimension": "stance", "person": f"Human {a}",
                       "versus": "LLM consensus (incl. Irrelevant)",
                       "n": n, "agreement": acc, "kappa": k})

    # Compare the two human annotators independently for both tasks.
    n, acc, k = agreement(h["a"].reindex(ids_order), h["b"].reindex(ids_order))
    output.append({"dimension": "stance", "person": "Human a", "versus": "Human b",
                   "n": n, "agreement": acc, "kappa": k})
    n, acc, k = agreement(tf["a"].reindex(ids_order), tf["b"].reindex(ids_order))
    output.append({"dimension": "topic_fit", "person": "Human a", "versus": "Human b",
                   "n": n, "agreement": acc, "kappa": k})

    # Summarize Yes/No/Unclear counts within each sampled topic.
    key = read_csv(OUT / "human_topic_key.csv")
    rows = []
    for a in ANNOTATORS:
        for topic, group in key.groupby("topic"):
            vc = tf[a].reindex(group.id).value_counts()
            rows.append({"annotator": a, "topic": int(topic), "n": len(group),
                         **{v.lower(): int(vc.get(v, 0)) for v in FIT.values()}})

    # Collect qualitative disagreement cases without deciding which label is correct.
    # Use comment IDs to align sheets, rather than relying on CSV row order.
    topic_sheet = read_csv(HUMAN / "annotator_a_topic.csv")
    if not {"id", "topic_name"}.issubset(topic_sheet.columns):
        raise ValueError("annotator_a_topic.csv requires id and topic_name")
    topic_names = topic_sheet.set_index("id")["topic_name"].reindex(ids_order)

    cases = blind[["id", "text"]].copy().set_index("id")
    cases["topic_name"] = topic_names
    cases["human_a_stance"] = h["a"].reindex(ids_order)
    cases["human_b_stance"] = h["b"].reindex(ids_order)
    cases["llm_a"] = llm["label_a"]
    cases["llm_b"] = llm["label_b"]
    cases["human_a_fit"] = tf["a"].reindex(ids_order)
    cases["human_b_fit"] = tf["b"].reindex(ids_order)

    cases["stance_disagreement"] = cases.human_a_stance.ne(cases.human_b_stance)
    cases["topic_fit_disagreement"] = cases.human_a_fit.ne(cases.human_b_fit)
    cases["human_llm_disagreement"] = (
        cases.human_a_stance.ne(cases.llm_a)
        | cases.human_a_stance.ne(cases.llm_b)
        | cases.human_b_stance.ne(cases.llm_a)
        | cases.human_b_stance.ne(cases.llm_b)
    )
    flags = ["stance_disagreement", "topic_fit_disagreement", "human_llm_disagreement"]
    disagreements = cases.loc[cases[flags].any(axis=1)].reset_index()

    metrics = pd.DataFrame(output)
    topic_summary = pd.DataFrame(rows)
    outputs = (
        OUT / "human_agreement.csv",
        OUT / "human_topic_fit_summary.csv",
        OUT / "human_disagreements.csv",
    )
    if any(p.exists() for p in outputs):
        raise FileExistsError("Evaluation output already exists; refusing to overwrite")
    save_new(metrics, outputs[0])
    save_new(topic_summary, outputs[1])
    save_new(disagreements, outputs[2])
    print(f"\nDisagreement cases: {len(disagreements)} / {len(blind)}")
    print("\nAgreement (descriptive; selected 25-comment sample only):")
    print(metrics.to_string(index=False))
    print("\nTopic fit counts:")
    print(topic_summary.to_string(index=False))
    print("No adjudication performed. Do not treat these results as population accuracy.")


def main():
    """Run either sampling or evaluation from the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("sample", "evaluate"))
    args = parser.parse_args()
    {"sample": sample, "evaluate": evaluate}[args.command]()


if __name__ == "__main__":
    main()
