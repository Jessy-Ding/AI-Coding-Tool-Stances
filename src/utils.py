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

import re
from collections import Counter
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
    d = pd.read_csv(path, dtype={"doc_id": str, "thread_group": str})
    missing = {"doc_id", "thread_group", "text"} - set(d.columns)
    if missing:
        raise ValueError(f"{path} is missing columns: {sorted(missing)}")
    d = d.rename(columns={"doc_id": "id", "thread_group": "story_title", "text": "text_clean"})
    d = d[["id", "story_title", "text_clean"]].copy()
    if not d["id"].is_unique:
        raise ValueError("doc_id values are not unique")
    if d["text_clean"].isna().any():
        raise ValueError("some comments have empty text")
    d["n_words"] = d["text_clean"].str.split().str.len()
    return d.reset_index(drop=True)


def strip_placeholders(text: str) -> str:
    """Remove redaction placeholders such as [URL] and [CODE_BLOCK].

    Use this only for word-count features (CountVectorizer / BERTopic's vectorizer).
    Do NOT use it for embeddings or for the text shown to reviewers.
    """
    return re.sub(r"\s+", " ", _PLACEHOLDER_RE.sub(" ", text)).strip()


# ---------------------------------------------------------------------------
# 2. Reviewer labeling
# ---------------------------------------------------------------------------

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


def parse_reply(path: str | Path) -> dict[int, str]:
    """Parse a reviewer reply with lines like '12,Concern', '[12]: benefit' or '12. Mixed'.

    Lines that do not match are ignored. If a number appears twice the last one wins,
    so replies to re-sent comments can simply be appended to the same file.
    """
    valid = {l.capitalize() for l in ALL_LABELS}
    out: dict[int, str] = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*\[?(\d+)\]?\s*[,:.)\-]\s*(\w+)", line)
        if m and m.group(2).capitalize() in valid:
            out[int(m.group(1))] = m.group(2).capitalize()
    return out


def merge_labels(df: pd.DataFrame, reply_a: str | Path, reply_b: str | Path) -> pd.DataFrame:
    """Attach label_a / label_b to df (same row order that make_batches used).

    Prints how many labels were parsed and which comment numbers are missing.
    """
    d = df.reset_index(drop=True).copy()
    d["n"] = np.arange(1, len(d) + 1)
    a, b = parse_reply(reply_a), parse_reply(reply_b)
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

    Wider than a comment-level bootstrap because comments in one thread are not
    independent. With only 12 threads treat it as a rough sensitivity check.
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
