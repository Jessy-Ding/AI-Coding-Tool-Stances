"""Shared helpers for the 1,014-comment HN project.

Import from a notebook in the project root with:

    import sys; sys.path.append("src")
    from utils import *

Sections:
    1. Loading the corpus
    2. Reviewer labeling (batches, parsing, merging)
    3. Statistics (Wilson interval, bootstrap, cluster bootstrap)
    4. Topic-model evaluation (NPMI, stability, thread concentration, examples)

Folder convention: read the dataset from DATA, write everything else to RESULTS.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from datetime import datetime, timezone
from math import sqrt
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path("data")           # inputs: the shared dataset (comments.csv), never written to
RESULTS = Path("results")     # outputs: embeddings, topic tables, labels, figures
LABELS = ["Concern", "Benefit", "Mixed", "Neutral"]            # relevant stance labels
ALL_LABELS = LABELS + ["Irrelevant"]                            # what reviewers may output

# ---------------------------------------------------------------------------
# 1. Loading the corpus
# ---------------------------------------------------------------------------

_PLACEHOLDER_RE = re.compile(r"\[[A-Z_]+\]")                    # [URL], [CODE_BLOCK], [MENTION], ...


def load_corpus(path: str | Path = DATA / "comments.csv") -> pd.DataFrame:
    """Load comments.csv with the column names the rest of the pipeline expects.

    comments.csv has:  doc_id, thread_group, text
    returned columns:  id, story_title, text_clean, n_words

    `story_title` holds the anonymised thread key (it plays the role the HN story
    title played before), so thread-grouped code keeps working unchanged.
    """
    d = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = {"doc_id", "thread_group", "text"} - set(d.columns)
    if missing:
        raise ValueError(f"{path} is missing columns: {sorted(missing)}")
    d = d.rename(columns={"doc_id": "id", "thread_group": "story_title", "text": "text_clean"})
    d = d[["id", "story_title", "text_clean"]].copy()
    if d.empty:
        raise ValueError("the corpus is empty")
    for column in ("id", "story_title", "text_clean"):
        if d[column].isna().any() or d[column].str.strip().eq("").any():
            raise ValueError(f"some comments have missing or blank {column}")
    for column in ("id", "story_title"):
        if d[column].ne(d[column].str.strip()).any():
            raise ValueError(f"{column} values contain surrounding whitespace")
    if not d["id"].is_unique:
        raise ValueError("doc_id values are not unique")
    d["n_words"] = d["text_clean"].str.split().str.len()
    return d.reset_index(drop=True)


def file_sha256(path: str | Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def corpus_fingerprint(corpus: pd.DataFrame) -> str:
    """Hash exact IDs, thread keys and text in their current row order."""
    records = corpus[["id", "story_title", "text_clean"]].values.tolist()
    payload = json.dumps(records, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def cache_sidecar(path: str | Path) -> Path:
    return Path(str(path) + ".meta.json")


def write_cache_metadata(path: str | Path, corpus: pd.DataFrame, config: dict, *,
                         model_revision: str | None, origin: str = "generated",
                         tokenization: dict | None = None, evidence: dict | None = None) -> dict:
    """Record a newly generated cache, or an explicitly audited one-time adoption.

    Existing caches must be adopted by a separate audit utility, never merely
    because IDs match. Unknown model revisions must be passed as None.
    """
    if origin not in {"generated", "adopted_existing_cache"}:
        raise ValueError("unknown cache origin")
    if origin == "adopted_existing_cache" and not evidence:
        raise ValueError("cache adoption requires explicit verification evidence")
    path = Path(path)
    metadata = dict(schema_version=1, artifact=path.name, artifact_sha256=file_sha256(path),
                    corpus_sha256=corpus_fingerprint(corpus), n_comments=len(corpus),
                    config=config, model_revision=model_revision, origin=origin,
                    recorded_at_utc=datetime.now(timezone.utc).isoformat())
    if tokenization is not None:
        metadata["tokenization"] = tokenization
    if evidence is not None:
        metadata["evidence"] = evidence
    cache_sidecar(path).write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return metadata


def validate_cache_metadata(path: str | Path, corpus: pd.DataFrame, config: dict) -> dict:
    """Reject absent, changed or incompatible metadata instead of blessing old IDs."""
    path = Path(path)
    sidecar = cache_sidecar(path)
    if not sidecar.exists():
        raise ValueError(f"{path.name} has no provenance sidecar. Explicitly audit/adopt it with a separate utility, or remove it and regenerate it.")
    metadata = json.loads(sidecar.read_text(encoding="utf-8"))
    expected = dict(schema_version=1, artifact=path.name, artifact_sha256=file_sha256(path),
                    corpus_sha256=corpus_fingerprint(corpus), n_comments=len(corpus), config=config)
    if any(metadata.get(key) != value for key, value in expected.items()):
        raise ValueError(f"{path.name}: cache content, current text/order, or model configuration changed; regenerate or explicitly audit it")
    if "model_revision" not in metadata or metadata.get("origin") not in {"generated", "adopted_existing_cache"}:
        raise ValueError(f"{path.name}: incomplete cache provenance")
    if metadata["origin"] == "adopted_existing_cache" and not metadata.get("evidence"):
        raise ValueError(f"{path.name}: adopted cache has no verification evidence")
    return metadata


def validate_embeddings(embeddings: np.ndarray, corpus: pd.DataFrame, dimension: int = 384) -> None:
    if embeddings.shape != (len(corpus), dimension) or not np.issubdtype(embeddings.dtype, np.floating):
        raise ValueError("embedding array has an unexpected shape or dtype")
    if not np.isfinite(embeddings).all() or np.any(np.linalg.norm(embeddings, axis=1) == 0):
        raise ValueError("embedding array contains non-finite or zero vectors")


def validate_emotion_scores(scores: pd.DataFrame, corpus: pd.DataFrame, emotion_labels: list[str]) -> None:
    if list(scores.columns).count("id") != 1 or set(scores.columns) != {"id", *emotion_labels}:
        raise ValueError("emotion cache has missing or unexpected columns")
    if scores.id.tolist() != corpus.id.tolist() or not scores.id.is_unique:
        raise ValueError("emotion cache IDs/order do not match the corpus")
    values = scores[emotion_labels].to_numpy(dtype=float)
    if not np.isfinite(values).all() or np.any((values < 0) | (values > 1)):
        raise ValueError("emotion scores must be finite probabilities in [0, 1]")


def write_output_provenance(path: str | Path, *, inputs: list[Path], outputs: list[Path], settings: dict) -> None:
    """Tie a newly saved result set to the files and declared settings it used."""
    metadata = dict(recorded_at_utc=datetime.now(timezone.utc).isoformat(),
                    inputs_sha256={str(p): file_sha256(p) for p in inputs},
                    outputs_sha256={str(p): file_sha256(p) for p in outputs}, settings=settings)
    Path(path).write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def strip_placeholders(text: str) -> str:
    """Remove redaction placeholders such as [URL] and [CODE_BLOCK].

    Use this only for word-count features (CountVectorizer / BERTopic's vectorizer).
    Do NOT use it for embeddings or for the text shown to reviewers.
    """
    return re.sub(r"\s+", " ", _PLACEHOLDER_RE.sub(" ", text)).strip()


# ---------------------------------------------------------------------------
# 2. Reviewer labeling
# ---------------------------------------------------------------------------

def validate_label_input(order: pd.DataFrame, corpus: pd.DataFrame) -> None:
    """Keep reviewer numbering fixed and verify the exact text shown to them."""
    if list(order.columns) != ["id", "text_clean"] or not order.id.is_unique:
        raise ValueError("label_input.csv must contain unique id,text_clean rows")
    if len(order) != len(corpus) or set(order.id) != set(corpus.id):
        raise ValueError("label_input.csv IDs do not match the current corpus")
    current = corpus.set_index("id").text_clean
    if order.text_clean.isna().any() or not order.text_clean.eq(order.id.map(current)).all():
        raise ValueError("label_input.csv text differs from the current corpus; do not reuse reviewer labels")


def make_batches(df: pd.DataFrame, instructions: str, out_dir: str | Path,
                 size: int = 50, text_col: str = "text_clean",
                 number_col: str | None = None) -> int:
    """Write numbered batch files (instructions + '[n] comment text'). Returns #batches.

    By default comments are numbered 1..len(df) in row order, which is what
    `merge_labels` expects. To re-send only some comments (for example the ones a
    reviewer skipped) pass `number_col` naming a column that holds their ORIGINAL
    numbers, so the replies still line up.
    """
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    d = df.reset_index(drop=True)
    nums = d[number_col].astype(int) if number_col else pd.Series(np.arange(1, len(d) + 1))
    n_batches = -(-len(d) // size)
    for b in range(n_batches):
        rows = range(b * size, min((b + 1) * size, len(d)))
        body = "\n\n".join(f"[{nums[i]}] {d.loc[i, text_col]}" for i in rows)
        (out_dir / f"batch_{b + 1}.txt").write_text(instructions + "\n" + body, encoding="utf-8")
    return n_batches


def parse_reply(path: str | Path, expected_numbers=None) -> dict[int, str]:
    """Parse a reviewer reply with lines like '12,Concern', '[12]: benefit' or '12. Mixed'.

    Nonblank malformed lines, invalid labels, conflicting duplicates and numbers
    outside expected_numbers are errors. An identical repeated label is harmless.
    """
    valid = {l.capitalize() for l in ALL_LABELS}
    out: dict[int, str] = {}
    expected = set(expected_numbers) if expected_numbers is not None else None
    for line_number, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        m = re.fullmatch(r"\s*(?:\[(\d+)\]|(\d+))\s*[,:.)\-]\s*(\w+)\s*", line)
        if not m or m.group(3).capitalize() not in valid:
            raise ValueError(f"{Path(path).name}: unrecognized reply at line {line_number}")
        number, label = int(m.group(1) or m.group(2)), m.group(3).capitalize()
        if number < 1 or (expected is not None and number not in expected):
            raise ValueError(f"{Path(path).name}: comment number {number} is out of range")
        if number in out and out[number] != label:
            raise ValueError(f"{Path(path).name}: conflicting labels for comment {number}")
        out[number] = label
    return out


def merge_labels(df: pd.DataFrame, reply_a: str | Path, reply_b: str | Path) -> pd.DataFrame:
    """Attach label_a / label_b to df (same row order that make_batches used).

    Prints how many labels were parsed and which comment numbers are missing.
    """
    d = df.reset_index(drop=True).copy()
    d["n"] = np.arange(1, len(d) + 1)
    a, b = parse_reply(reply_a, d.n), parse_reply(reply_b, d.n)
    print(f"parsed A: {len(a)}  B: {len(b)}  (want {len(d)} each)")
    print("missing A:", sorted(set(d.n) - set(a))[:20], "| missing B:", sorted(set(d.n) - set(b))[:20])
    d["label_a"], d["label_b"] = d.n.map(a), d.n.map(b)
    return d


# ---------------------------------------------------------------------------
# 3. Statistics
# ---------------------------------------------------------------------------

def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson score interval for a proportion k/n."""
    if n == 0:
        return (np.nan, np.nan)
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return round(c - h, 3), round(c + h, 3)


def boot_ci(y_true, y_pred, fn, B: int = 2000, seed: int = 0) -> np.ndarray:
    """Percentile bootstrap 95% interval of fn(y_true, y_pred), resampling comments."""
    rng = np.random.default_rng(seed)
    y_true, y_pred = np.asarray(y_true), np.asarray(y_pred)
    vals = []
    for _ in range(B):
        i = rng.integers(0, len(y_true), len(y_true))
        vals.append(fn(y_true[i], y_pred[i]))
    return np.percentile(vals, [2.5, 97.5])


def cluster_bootstrap(df: pd.DataFrame, stat_fn, group_col: str = "story_title",
                      B: int = 2000, seed: int = 0) -> np.ndarray:
    """Percentile bootstrap 95% interval of stat_fn(df), resampling whole threads.

    Resamples dependent comments together; the interval need not be wider than
    a comment-level interval. With 12 selected threads it is a sensitivity check.
    """
    rng = np.random.default_rng(seed)
    groups = {g: x for g, x in df.groupby(group_col)}
    keys = list(groups)
    vals = []
    for _ in range(B):
        pick = rng.choice(len(keys), len(keys), replace=True)
        vals.append(stat_fn(pd.concat([groups[keys[i]] for i in pick], ignore_index=True)))
    return np.nanpercentile(vals, [2.5, 97.5])


def concern_minus_benefit(labels) -> float:
    """Concern share minus Benefit share, in percentage points."""
    s = pd.Series(labels)
    return 100 * ((s == "Concern").mean() - (s == "Benefit").mean()) if len(s) else np.nan


def paired_method_comparisons(predictions: pd.DataFrame, B: int = 2000,
                              seed: int = 20261024) -> pd.DataFrame:
    """Paired whole-thread bootstrap differences of saved held-out predictions.

    Predictions stay fixed; these intervals do not include model-refit variation.
    Positive differences favor method_a. This is a descriptive 12-thread check.
    """
    methods = ["majority", "vader", "goemotions", "supervised_cv", "supervised_loto"]
    if predictions.empty or not predictions.id.is_unique:
        raise ValueError("paired comparison needs nonempty, unique reference IDs")
    if predictions.story_title.isna().any() or predictions.story_title.astype(str).str.strip().eq("").any():
        raise ValueError("paired comparison needs nonblank thread groups")
    if not predictions[["label", *methods]].isin(LABELS).all().all():
        raise ValueError("paired comparison contains missing or unknown labels")
    groups = sorted(predictions.story_title.unique())
    counts = np.zeros((len(groups), len(methods), len(LABELS), len(LABELS)))
    for ti, thread in enumerate(groups):
        rows = predictions[predictions.story_title == thread]
        for mi, method in enumerate(methods):
            for actual, predicted in zip(rows.label, rows[method]):
                counts[ti, mi, LABELS.index(actual), LABELS.index(predicted)] += 1

    def metrics(cm):
        diagonal = np.diagonal(cm, axis1=-2, axis2=-1)
        accuracy = diagonal.sum(-1) / cm.sum((-2, -1))
        denominator = cm.sum(-2) + cm.sum(-1)
        macro_f1 = np.divide(2 * diagonal, denominator, out=np.zeros_like(diagonal),
                             where=denominator > 0).mean(-1)
        return {"accuracy": accuracy, "macro_f1": macro_f1}

    weights = np.random.default_rng(seed).multinomial(
        len(groups), np.ones(len(groups)) / len(groups), size=B)
    boot = metrics(np.einsum("bt,tmij->bmij", weights, counts))
    observed = metrics(counts.sum(0))
    pairs = [("goemotions", "vader"), ("supervised_cv", "goemotions"),
             ("supervised_loto", "goemotions"), ("supervised_cv", "majority")]
    rows = []
    for method_a, method_b in pairs:
        ia, ib = methods.index(method_a), methods.index(method_b)
        for name, values in boot.items():
            lo, hi = np.percentile(values[:, ia] - values[:, ib], [2.5, 97.5])
            rows.append(dict(method_a=method_a, method_b=method_b, metric=name,
                             n_reference=len(predictions), n_threads=len(groups), replicates=B, seed=seed,
                             delta_observed=float(observed[name][ia] - observed[name][ib]),
                             delta_ci_lo=float(lo), delta_ci_hi=float(hi)))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------
# 4. Topic-model evaluation
# ---------------------------------------------------------------------------

def npmi_coherence(topic_words, B, vocab: dict, eps: float = 1e-12):
    """Mean NPMI coherence. B = binary doc-term matrix (docs x vocab); vocab = term -> column."""
    N = B.shape[0]
    per_topic = []
    for tw in topic_words:
        idx = [vocab[w] for w in tw if w in vocab]
        sub = B[:, idx].toarray()
        p = sub.mean(0)
        co = (sub.T @ sub) / N
        vals = []
        for i in range(len(idx)):
            for j in range(i + 1, len(idx)):
                pij = co[i, j]
                vals.append(-1.0 if pij <= 0 else np.log(pij / (p[i] * p[j] + eps)) / (-np.log(pij + eps)))
        per_topic.append(np.mean(vals) if vals else np.nan)
    return float(np.nanmean(per_topic)) if per_topic else np.nan, per_topic


def thread_stats(assign: np.ndarray, threads: np.ndarray, tid: int) -> dict:
    """Thread concentration of one topic.

    dominant_share : share of the topic's comments from its largest thread
    lift           : dominant_share / that thread's share of the whole corpus
                     (1 = no concentration beyond thread size)
    eff_threads    : inverse Simpson index, the 'effective number' of threads
    """
    t = threads[assign == tid]
    counts = Counter(t)
    thread, n = counts.most_common(1)[0]
    share = n / len(t)
    overall = float((threads == thread).mean())
    p = np.array(list(counts.values())) / len(t)
    return dict(dominant_thread=thread, dominant_share=share, lift=share / overall,
                eff_threads=float(1 / np.sum(p ** 2)))


def summarize_run(run: dict, B, vocab: dict, threads: np.ndarray) -> dict:
    """One row of the comparison table for a single run."""
    assign, tids, ws = run["assign"], run["topic_ids"], run["words"]
    npmi, _ = npmi_coherence(ws, B, vocab)
    allw = [w for x in ws for w in x]
    shares = [thread_stats(assign, threads, t)["dominant_share"] for t in tids]
    return dict(n_topics=len(tids), outlier_frac=float((assign == -1).mean()), npmi=npmi,
                diversity=len(set(allw)) / len(allw) if allw else np.nan,
                thread_share_mean=float(np.mean(shares)) if shares else np.nan,
                thread_share_max=float(np.max(shares)) if shares else np.nan)


def pair_stability(a: dict, b: dict) -> tuple[float, float, float]:
    """Compare two runs of the same method: (matched top-word Jaccard, ARI all, ARI non-outliers)."""
    from scipy.optimize import linear_sum_assignment
    from sklearn.metrics import adjusted_rand_score

    if not a["words"] or not b["words"]:
        return (np.nan, np.nan, np.nan)
    J = np.zeros((len(a["words"]), len(b["words"])))
    for i, x in enumerate(a["words"]):
        for j, y in enumerate(b["words"]):
            J[i, j] = len(set(x) & set(y)) / len(set(x) | set(y))
    r, c = linear_sum_assignment(-J)
    ok = (a["assign"] != -1) & (b["assign"] != -1)
    ari_ok = adjusted_rand_score(a["assign"][ok], b["assign"][ok]) if ok.sum() > 1 else np.nan
    return (float(J[r, c].mean()), adjusted_rand_score(a["assign"], b["assign"]), ari_ok)


def mean_stability(runs_same_setting: list[dict]) -> dict:
    """Average pair_stability over all pairs of seeds (needs >= 2 runs)."""
    from itertools import combinations
    vals = np.array([pair_stability(a, b) for a, b in combinations(runs_same_setting, 2)], dtype=float)
    m = np.nanmean(vals, axis=0)
    return dict(topic_word_jaccard=m[0], ari_all=m[1], ari_non_outlier=m[2], n_pairs=len(vals))


def representatives(assign: np.ndarray, tid: int, emb: np.ndarray, k: int = 2) -> np.ndarray:
    """Indices of the k comments closest (cosine) to the topic's mean embedding."""
    idx = np.where(assign == tid)[0]
    c = emb[idx].mean(0)
    sims = (emb[idx] @ c) / (np.linalg.norm(emb[idx], axis=1) * np.linalg.norm(c) + 1e-12)
    return idx[np.argsort(-sims)[:k]]


def topic_table(run: dict, docs: list[str], emb: np.ndarray, threads: np.ndarray, k_examples: int = 2) -> pd.DataFrame:
    """Per-topic table: size, top words, thread concentration, representative comments."""
    if not run["topic_ids"]:
        return pd.DataFrame(columns=["topic", "size", "share", "top_words", "dominant_thread",
                                     "dominant_share", "lift", "eff_threads", "example_1", "example_2"])
    rows = []
    for t, ws in zip(run["topic_ids"], run["words"]):
        idx = np.where(run["assign"] == t)[0]
        ts = thread_stats(run["assign"], threads, t)
        reps = representatives(run["assign"], t, emb, k_examples)
        row = dict(topic=t, size=len(idx), share=round(len(idx) / len(docs), 3),
                   top_words=", ".join(ws),
                   dominant_thread=ts["dominant_thread"],
                   dominant_share=round(ts["dominant_share"], 2),
                   lift=round(ts["lift"], 1), eff_threads=round(ts["eff_threads"], 1))
        for i in range(k_examples):
            row[f"example_{i + 1}"] = docs[reps[i]][:220] if i < len(reps) else ""
        rows.append(row)
    return pd.DataFrame(rows).sort_values("size", ascending=False).reset_index(drop=True)
