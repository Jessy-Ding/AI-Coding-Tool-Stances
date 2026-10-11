"""Analyze the shared, cleaned comments locally."""

import argparse
import csv
import hashlib
import importlib.metadata
import json
import os
import platform
import re
import time
from collections import Counter
from pathlib import Path

import numpy as np
from gensim.corpora import Dictionary
from gensim.models import CoherenceModel
from scipy.sparse import save_npz
from sklearn.decomposition import LatentDirichletAllocation
from sklearn.feature_extraction.text import CountVectorizer, ENGLISH_STOP_WORDS
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

ROOT = Path(__file__).resolve().parents[1]
SEEDS = (42, 43)
EXTRA_STOP = {
    "think", "know", "really", "like", "just", "people", "thing", "things",
    "want", "say", "said", "does", "using", "use", "used", "going", "lot",
    "don", "ve", "ll", "isn", "didn", "wouldn", "let", "got", "url", "email",
    "mention", "code_block", "s", "t", "m", "d", "y", "doesn", "aren", "wasn",
    "weren", "couldn", "shouldn", "hasn", "haven", "hadn", "won", "would",
    "redacted", "person", "phone", "address", "identifier", "secret",
    "personal_detail", "age", "location", "ip_address", "local_path",
}
POSITIVE = {
    "approval", "admiration", "caring", "excitement", "gratitude", "joy",
    "optimism", "pride", "relief",
}
NEGATIVE = {
    "anger", "annoyance", "disapproval", "disappointment", "disgust", "fear",
    "nervousness", "sadness",
}
PACKAGES = (
    "numpy", "scipy", "scikit-learn", "gensim", "vaderSentiment", "torch",
    "transformers", "sentence-transformers", "bertopic", "umap-learn", "hdbscan",
)


def read_csv(path, fields):
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != list(fields):
            raise ValueError(f"{path.name}: expected columns {list(fields)}")
        rows = list(reader)
    if not rows:
        raise ValueError(f"{path.name}: no rows")
    if any(None in row or any(value is None for value in row.values()) for row in rows):
        raise ValueError(f"{path.name}: malformed row")
    return rows


def write_csv(path, rows, fields=None):
    if not rows and fields is None:
        raise ValueError(f"Cannot infer columns for empty {path.name}")
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields or list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def versions():
    result = {}
    for package in PACKAGES:
        try:
            result[package] = importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError:
            result[package] = None
    return result


def topic_analysis(docs, output, include_bertopic, offline):
    texts = [row["text"] for row in docs]
    vectorizer = CountVectorizer(
        stop_words=sorted(set(ENGLISH_STOP_WORDS) | EXTRA_STOP),
        token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z0-9_+#]*\b",
        min_df=3,
        max_df=0.90,
        max_features=4000,
    )
    matrix = vectorizer.fit_transform(texts)
    vocabulary = vectorizer.get_feature_names_out()
    save_npz(output / "count_matrix.npz", matrix)
    write_csv(output / "document_index.csv", [
        {"row_index": index, "doc_id": row["doc_id"], "thread_group": row["thread_group"]}
        for index, row in enumerate(docs)
    ])
    write_csv(output / "vocabulary.csv", [
        {"column_index": index, "term": str(term)}
        for index, term in enumerate(vocabulary)
    ])
    tokenize = vectorizer.build_analyzer()
    tokenized = [
        [word for word in tokenize(text) if word in vectorizer.vocabulary_]
        for text in texts
    ]
    dictionary = Dictionary(tokenized)
    metrics, topic_words = [], []
    metadata = {
        "count_matrix_shape": list(matrix.shape),
        "stop_words": sorted(set(ENGLISH_STOP_WORDS) | EXTRA_STOP),
        "seeds": list(SEEDS),
        "lda_k": [4, 6, 8],
        "lda_max_iter": 30,
    }

    def record(name, seed, topics, assignments, elapsed):
        real_topics = [topic for topic in topics if topic["topic_id"] != -1]
        terms = [topic["words"] for topic in real_topics if topic["words"]]
        coherence = float(CoherenceModel(
            topics=terms, texts=tokenized, dictionary=dictionary,
            coherence="c_v", processes=1,
        ).get_coherence()) if terms else None
        diversity = len({word for words in terms for word in words}) / sum(
            len(words) for words in terms
        ) if terms else None
        metrics.append({
            "model": name,
            "seed": seed,
            "n_topics": len(real_topics),
            "c_v": coherence,
            "top10_diversity": diversity,
            "outlier_fraction": float(np.mean(np.asarray(assignments) == -1)),
            "seconds": round(elapsed, 3),
            "n_docs": len(docs),
            "vocabulary_size": len(vocabulary),
        })
        topic_words.append({"model": name, "seed": seed, "topics": topics})
        write_csv(output / f"{name}_seed{seed}_assignments.csv", [
            {"doc_id": row["doc_id"], "thread_group": row["thread_group"], "topic_id": int(topic)}
            for row, topic in zip(docs, assignments)
        ])
        write_csv(output / "topic_metrics.csv", metrics)
        write_json(output / "topic_words.json", topic_words)
        display_coherence = "n/a" if coherence is None else f"{coherence:.3f}"
        print(f"{name}, seed {seed}: {len(real_topics)} topics, c_v={display_coherence}", flush=True)

    for k in (4, 6, 8):
        for seed in SEEDS:
            start = time.monotonic()
            model = LatentDirichletAllocation(
                n_components=k, random_state=seed, max_iter=30,
                learning_method="batch", n_jobs=1,
            )
            weights = model.fit_transform(matrix)
            np.save(output / f"LDA_K{k}_seed{seed}_document_weights.npy", weights)
            assignments = weights.argmax(axis=1)
            topics = [{
                "topic_id": index,
                "words": [str(vocabulary[column]) for column in component.argsort()[-10:][::-1]],
                "n_comments": int(np.sum(assignments == index)),
            } for index, component in enumerate(model.components_)]
            record(f"LDA_K{k}", seed, topics, assignments, time.monotonic() - start)

    if include_bertopic:
        from bertopic import BERTopic
        from hdbscan import HDBSCAN
        from sentence_transformers import SentenceTransformer
        from umap import UMAP

        class TechnicalBERTopic(BERTopic):
            def _preprocess_text(self, documents):
                # Keep technical characters compatible with the fixed vocabulary.
                return [str(text).replace("\n", " ").replace("\t", " ") or "emptydoc" for text in documents]

        model_name = "sentence-transformers/all-MiniLM-L6-v2"
        encoder = SentenceTransformer(model_name, device="cpu", local_files_only=offline)
        start = time.monotonic()
        embeddings = encoder.encode(texts, batch_size=64, show_progress_bar=True, normalize_embeddings=True)
        np.save(output / "embeddings.npy", embeddings)
        write_csv(output / "embedding_index.csv", [
            {"row_index": index, "doc_id": row["doc_id"]}
            for index, row in enumerate(docs)
        ])
        lengths = [len(tokens) for tokens in encoder.tokenizer(
            texts, truncation=False, add_special_tokens=True,
        )["input_ids"]]
        embedding_metadata = {
            "model": model_name,
            "revision": getattr(encoder[0].auto_model.config, "_commit_hash", None),
            "shape": list(embeddings.shape),
            "seconds": round(time.monotonic() - start, 3),
            "max_tokens": encoder.max_seq_length,
            "n_over_limit": sum(length > encoder.max_seq_length for length in lengths),
            "input_sha256": sha256(ROOT / "data/comments.csv"),
            "offline": offline,
        }
        write_json(output / "embedding_metadata.json", embedding_metadata)
        metadata["embedding"] = embedding_metadata
        metadata["bertopic"] = {
            "umap_neighbors": 15, "umap_dimensions": 5, "umap_min_dist": 0.0,
            "hdbscan_min_cluster_size": 20, "hdbscan_min_samples": 5,
        }
        for seed in SEEDS:
            start = time.monotonic()
            reducer = UMAP(
                n_neighbors=15, n_components=5, min_dist=0.0,
                metric="cosine", random_state=seed, n_jobs=1,
            )
            clusterer = HDBSCAN(min_cluster_size=20, min_samples=5, metric="euclidean", prediction_data=False)
            fixed = CountVectorizer(
                vocabulary=vectorizer.vocabulary_, stop_words=vectorizer.stop_words,
                token_pattern=vectorizer.token_pattern,
            )
            model = TechnicalBERTopic(
                embedding_model=None, umap_model=reducer, hdbscan_model=clusterer,
                vectorizer_model=fixed, calculate_probabilities=False, verbose=False,
            )
            assignments, _ = model.fit_transform(texts, embeddings)
            topics = [{
                "topic_id": int(topic),
                "words": [word for word, _ in (model.get_topic(topic) or [])[:10] if word],
                "n_comments": int(sum(int(value) == int(topic) for value in assignments)),
            } for topic in sorted(set(assignments))]
            record("BERTopic", seed, topics, assignments, time.monotonic() - start)
    write_json(output / "topic_settings.json", metadata)
    return metadata


def emotion_analysis(docs, output, offline):
    import torch
    from transformers import AutoModelForSequenceClassification, AutoTokenizer

    sample = read_csv(ROOT / "data/machine_reviews.csv", ("doc_id", "label_a", "label_b"))
    sample_ids = [row["doc_id"] for row in sample]
    lookup = {row["doc_id"]: row for row in docs}
    if len(sample_ids) != len(set(sample_ids)) or not set(sample_ids) <= set(lookup):
        raise ValueError("Review sample contains duplicate or unknown doc_id values")
    texts = [lookup[doc_id]["text"] for doc_id in sample_ids]
    model_name = "SamLowe/roberta-base-go_emotions"
    tokenizer = AutoTokenizer.from_pretrained(model_name, local_files_only=offline)
    model = AutoModelForSequenceClassification.from_pretrained(model_name, local_files_only=offline)
    model.eval()
    lengths = [len(tokens) for tokens in tokenizer(texts, truncation=False, add_special_tokens=True)["input_ids"]]
    results = []
    for begin in range(0, len(sample), 8):
        inputs = tokenizer(texts[begin:begin + 8], return_tensors="pt", padding=True, truncation=True, max_length=512)
        with torch.inference_mode():
            scores = torch.sigmoid(model(**inputs).logits).cpu().numpy()
        for doc_id, row_scores in zip(sample_ids[begin:begin + 8], scores):
            emotions = {model.config.id2label[index]: float(score) for index, score in enumerate(row_scores)}
            active = {emotion for emotion, score in emotions.items() if score >= 0.5}
            negative, positive = bool(active & NEGATIVE), bool(active & POSITIVE)
            label = "Mixed" if negative and positive else "Concern" if negative else "Benefit" if positive else "Neutral"
            top = sorted(emotions, key=emotions.get, reverse=True)[:3]
            results.append({
                "doc_id": doc_id,
                "emotion_proxy_label": label,
                "active_emotions": ";".join(sorted(active)),
                "top3": ";".join(f"{emotion}:{emotions[emotion]:.5f}" for emotion in top),
                "scores_json": json.dumps({emotion: round(score, 5) for emotion, score in emotions.items()}),
            })
    write_csv(output / "goemotions_predictions.csv", results)
    metadata = {
        "model": model_name,
        "revision": getattr(model.config, "_commit_hash", None),
        "n_comments": len(results),
        "threshold": 0.5,
        "max_tokens": 512,
        "n_over_limit": sum(length > 512 for length in lengths),
        "positive_mapping": sorted(POSITIVE),
        "negative_mapping": sorted(NEGATIVE),
        "mapping_is_heuristic_not_validated": True,
        "offline": offline,
    }
    write_json(output / "emotion_metadata.json", metadata)
    print(f"GoEmotions: {len(results)} sampled comments", flush=True)
    return metadata


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--topics", action="store_true", help="Also run BERTopic with local sentence embeddings")
    parser.add_argument("--emotions", action="store_true", help="Also run GoEmotions on the review sample")
    parser.add_argument("--offline", action="store_true", help="Load model weights from the local cache only")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "results")
    args = parser.parse_args()
    os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
    if args.offline:
        os.environ["HF_HUB_OFFLINE"] = "1"
        os.environ["TRANSFORMERS_OFFLINE"] = "1"
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    if any(output.iterdir()):
        raise ValueError("Output directory is not empty; choose a new --output-dir to prevent stale results")
    data_path = ROOT / "data/comments.csv"
    docs = read_csv(data_path, ("doc_id", "thread_group", "text"))
    ids = [row["doc_id"] for row in docs]
    if len(ids) != len(set(ids)) or any(not all(row.values()) for row in docs):
        raise ValueError("Comments contain duplicate doc_id values or empty fields")
    provenance = {
        "input_file": "data/comments.csv",
        "input_sha256": sha256(data_path),
        "n_comments": len(docs),
        "python": platform.python_version(),
        "package_versions": versions(),
        "settings": {"topics": args.topics, "emotions": args.emotions, "offline": args.offline},
        "status": "running",
        "clean_input_only": True,
    }
    review_path = ROOT / "data/machine_reviews.csv"
    if review_path.exists():
        provenance["machine_reviews_sha256"] = sha256(review_path)
    write_json(output / "provenance.json", provenance)
    try:
        word_counts = [len(re.findall(r"\b\w+\b", row["text"])) for row in docs]
        write_json(output / "data_profile.json", {
            "n_comments": len(docs),
            "n_thread_groups": len({row["thread_group"] for row in docs}),
            "comments_by_group": dict(Counter(row["thread_group"] for row in docs)),
            "word_count_quantiles": {str(q): float(np.quantile(word_counts, q)) for q in (0, .25, .5, .75, .95, 1)},
            "duplicate_normalized_texts": len(docs) - len({re.sub(r"\s+", " ", row["text"].lower()).strip() for row in docs}),
        })
        analyzer = SentimentIntensityAnalyzer()
        sentiment = []
        for row in docs:
            scores = analyzer.polarity_scores(row["text"])
            compound = scores["compound"]
            label = "Benefit" if compound >= 0.05 else "Concern" if compound <= -0.05 else "Neutral"
            sentiment.append({"doc_id": row["doc_id"], "thread_group": row["thread_group"], **scores, "vader_proxy_label": label})
        write_csv(output / "vader_predictions.csv", sentiment)
        write_json(output / "sentiment_distribution.json", dict(Counter(row["vader_proxy_label"] for row in sentiment)))
        provenance["topic_analysis"] = topic_analysis(docs, output, args.topics, args.offline)
        if args.emotions:
            provenance["machine_reviews_sha256"] = sha256(ROOT / "data/machine_reviews.csv")
            provenance["emotion_analysis"] = emotion_analysis(docs, output, args.offline)
        provenance["status"] = "success"
    except Exception as error:
        provenance["status"] = "failed"
        provenance["error_type"] = type(error).__name__
        raise
    finally:
        write_json(output / "provenance.json", provenance)
    print(f"Saved analysis to {output}", flush=True)


if __name__ == "__main__":
    main()
