"""Run supplementary topic-refinement comparisons using saved embeddings.

From the repository root: python scripts/refine_topics.py
Dependencies: numpy, pandas. Original assignments and stance labels are untouched.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from utils import LABELS, corpus_fingerprint, file_sha256, load_corpus, validate_embeddings

OUT = ROOT / "results/topic_refinement"
N_BOOT, SEED, MIN_USABLE, MIN_VALID = 2000, 0, 15, 0.8
COSINE, MARGIN = 0.50, 0.10  # Exploratory defaults; not calibrated probabilities.
GRID = [(s, m) for s in (0.40, 0.50, 0.60) for m in (0.05, 0.10)]
NO_CONTEXT = -2  # Separate from original BERTopic outlier -1.


def rng_for(key):
    digest = hashlib.sha256(f"{SEED}:{key}".encode()).digest()
    return np.random.default_rng(int.from_bytes(digest[:8], "little"))


def read_labels(filename, corpus):
    lab = pd.read_csv(ROOT / "results" / filename)
    assert lab.id.is_unique and set(lab.id) == set(corpus.id)
    lab["_source_order"] = np.arange(len(lab))
    lab = lab.set_index("id").loc[corpus.id].reset_index()
    assert lab.story_title.tolist() == corpus.story_title.tolist()
    for col in ("agreed_rel", "both_rel"):
        assert lab[col].dtype == bool, f"{col} must be Boolean"
    expected = lab.label_a.eq(lab.label_b) & lab.label_a.isin(LABELS)
    assert expected.equals(lab.agreed_rel), "usable-label definition changed"
    return lab


def stance_table(lab, assignment, names):
    """Notebook 04 statistics, including its latest nonempty-replicate rule.

    Same deterministic streams, 2,000 replicates, and paired thread-baseline
    comparison. Thread intervals are conditional descriptive sensitivity checks.
    """
    d = lab.copy()
    d["topic"] = assignment
    # Notebook 04 resamples the labels in their saved-file order. Preserve it
    # so identical random draws reproduce its finite-bootstrap intervals.
    d = d.sort_values("_source_order")
    u = d[d.agreed_rel]
    threads, topics = sorted(d.story_title.unique()), sorted(d.topic.unique())
    ti, ki = {v: i for i, v in enumerate(threads)}, {v: i for i, v in enumerate(topics)}
    cnt = np.zeros((len(threads), len(topics), len(LABELS)))
    for (th, tp, lb), n in u.groupby(["story_title", "topic", "label_a"]).size().items():
        cnt[ti[th], ki[tp], LABELS.index(lb)] = n
    n3 = cnt.sum(2)
    weights = rng_for("thread-bootstrap").multinomial(
        len(threads), np.ones(len(threads)) / len(threads), size=N_BOOT)
    c, b, n = weights @ cnt[:, :, 0], weights @ cnt[:, :, 1], weights @ n3
    boot = np.where(n >= 1, 100 * (c - b) / np.maximum(n, 1), np.nan)
    valid = (n >= 1).mean(0)
    rows = []
    for k in topics:
        j = ki[k]
        g, gu = d[d.topic == k], u[u.topic == k]
        s = gu.label_a.to_numpy(dtype=object)
        n_use = len(s)
        counts = {label: int((s == label).sum()) for label in LABELS}
        cb = 100 * (counts["Concern"] - counts["Benefit"]) / n_use if n_use else np.nan
        lo = hi = tlo = thi = np.nan
        if n_use >= 2:
            draws = s[rng_for(f"topic-comment:{k}").integers(0, n_use, (N_BOOT, n_use))]
            lo, hi = np.percentile(100 * ((draws == "Concern").mean(1)
                                         - (draws == "Benefit").mean(1)), [2.5, 97.5])
        if n_use and valid[j] >= MIN_VALID:
            tlo, thi = np.nanpercentile(boot[:, j], [2.5, 97.5])
        num = (cnt[:, :, 0].sum(1) - cnt[:, j, 0]) - (cnt[:, :, 1].sum(1) - cnt[:, j, 1])
        den = n3.sum(1) - n3[:, j]
        by_thread = np.where(den > 0, 100 * num / np.maximum(den, 1), np.nan)
        w = n3[:, j]
        ok = (w > 0) & np.isfinite(by_thread)
        base = np.average(by_thread[ok], weights=w[ok]) if ok.any() else np.nan
        base_boot = np.full(N_BOOT, np.nan)
        if ok.any():
            rw = weights[:, ok] * w[ok]
            np.divide(rw @ by_thread[ok], rw.sum(1), out=base_boot, where=rw.sum(1) > 0)
        delta = boot[:, j] - base_boot
        pv = np.isfinite(delta).mean()
        dlo, dhi = np.nanpercentile(delta, [2.5, 97.5]) if pv >= MIN_VALID else (np.nan, np.nan)
        lean = ("too few" if n_use < MIN_USABLE else "Concern-leaning" if lo > 0
                else "Benefit-leaning" if hi < 0 else "inconclusive")
        if k < 0:
            lean = "diagnostic residual"
        robust = (lean == "Concern-leaning" and tlo > 0) or (lean == "Benefit-leaning" and thi < 0)
        rows.append(dict(topic=int(k), name=names[int(k)], n_comments=len(g),
                         pct_relevant=round(100 * g.both_rel.mean()), n_usable=n_use,
                         **{f"n_{l}": counts[l] for l in LABELS},
                         **{l: round(100 * counts[l] / n_use) if n_use else np.nan for l in LABELS},
                         C_minus_B=round(cb, 1), ci_lo=round(lo, 1), ci_hi=round(hi, 1),
                         tci_lo=round(tlo, 1), tci_hi=round(thi, 1),
                         thread_baseline=round(base, 1), vs_baseline=round(cb - base, 1),
                         vs_baseline_ci_lo=round(dlo, 1), vs_baseline_ci_hi=round(dhi, 1),
                         thread_boot_valid_frac=round(float(valid[j]), 4),
                         paired_boot_valid_frac=round(float(pv), 4),
                         n_threads=int((w > 0).sum()),
                         top_thread=round(w.max() / w.sum(), 2) if w.sum() else np.nan,
                         lean=lean, thread_robust=bool(robust)))
    result = pd.DataFrame(rows)
    assert result.n_comments.sum() == len(lab)
    assert result.n_usable.sum() == lab.agreed_rel.sum()
    return result


def main():
    corpus = load_corpus(ROOT / "data/comments.csv")
    ta = pd.read_csv(ROOT / "results/topic_assignments.csv")
    assert ta.id.is_unique and set(ta.id) == set(corpus.id)
    original = ta.set_index("id").loc[corpus.id, "bertopic_topic"].to_numpy(dtype=int)
    ids = pd.read_csv(ROOT / "results/embedding_ids.csv").id.tolist()
    assert ids == corpus.id.tolist(), "embedding row order differs"
    emb = np.load(ROOT / "results/embeddings_minilm.npy", allow_pickle=False).astype(float)
    validate_embeddings(emb, corpus)
    meta_path = ROOT / "results/embeddings_minilm.npy.meta.json"
    if meta_path.exists():
        meta = json.loads(meta_path.read_text())
        assert meta["artifact_sha256"] == file_sha256(ROOT / "results/embeddings_minilm.npy")
        assert meta["corpus_sha256"] == corpus_fingerprint(corpus)
    x = emb / np.linalg.norm(emb, axis=1, keepdims=True)

    scheme = pd.read_csv(OUT / "proposed_names_v2.csv")
    review = pd.read_csv(OUT / "topic12_proposed_grouping_v2.csv", keep_default_na=False)
    assert review.doc_id.is_unique and len(review) == 26
    assert set(review.doc_id) == set(corpus.loc[original == 12, "id"])
    assert review.text.eq(review.doc_id.map(corpus.set_index("id").text_clean)).all()
    assert scheme.topic.tolist() == list(range(14))
    names = scheme.set_index("topic").proposed_name.to_dict()
    names.update({-1: "Unassigned (BERTopic)", NO_CONTEXT: "Insufficient context (review)"})
    main_names = pd.read_csv(ROOT / "results/topic_names.csv").set_index("topic").name.to_dict()
    assert all(names[k] == main_names[k] for k in range(14) if k != 12)
    main_names[-1] = "Unassigned (BERTopic)"
    positions = {v: i for i, v in enumerate(corpus.id)}
    revised = original.copy()
    review_status = np.full(len(corpus), "unchanged", dtype=object)
    for r in review.itertuples():
        i = positions[r.doc_id]
        target = int(float(r.proposed_topic_id)) if r.proposed_topic_id != "" else NO_CONTEXT
        revised[i] = target
        review_status[i] = r.decision_status
    assert not review.decision_status.eq("provisional_fit").any()

    # Only topic memberships supply prototypes. Names, stance labels and the
    # human stance-audit labels are not classifier inputs. The three former
    # provisional rows are now confirmed by Mengyuan and included in Topic 12.
    # A score is similarity, not a probability.
    members = [revised == k for k in range(14)]
    sums = np.stack([x[m].sum(0) for m in members])
    assert all(m.sum() > 1 for m in members)
    centers = sums / np.linalg.norm(sums, axis=1, keepdims=True)
    scores = x @ centers.T
    # Leave self out when screening already assigned training examples.
    for k, mask in enumerate(members):
        loo = sums[k] - x[mask]
        scores[mask, k] = np.einsum("ij,ij->i", x[mask], loo) / np.linalg.norm(loo, axis=1)
    ranks = np.argsort(-scores, axis=1, kind="stable")
    best, second = ranks[:, 0], ranks[:, 1]
    top_score = scores[np.arange(len(corpus)), best]
    next_score = scores[np.arange(len(corpus)), second]
    margin = top_score - next_score
    selected = (original == -1) & (top_score >= COSINE) & (margin >= MARGIN)
    auto = revised.copy()
    auto[selected] = best[selected]
    assert np.array_equal(auto[original != -1], revised[original != -1])

    assignments = pd.DataFrame(dict(id=corpus.id, original_topic=original,
                                    review26_topic=revised,
                                    review26_plus_auto_topic=auto, review_status=review_status,
                                    auto_candidate=selected))
    assignments.to_csv(OUT / "assignments_preview.csv", index=False)
    screen = pd.DataFrame(dict(id=corpus.id, original_topic=original, proposed_topic=revised,
                               best_topic=best, best_name=[names[k] for k in best],
                               cosine=top_score, second_topic=second,
                               second_name=[names[k] for k in second], margin=margin,
                               selected_for_preview=selected, text=corpus.text_clean))
    screen[original == -1].sort_values(["selected_for_preview", "cosine"], ascending=False).to_csv(
        OUT / "unassigned_candidates.csv", index=False, float_format="%.6f")
    boundary = (original >= 0) & (original != 12) & (best != revised) & (top_score >= COSINE) & (margin >= MARGIN)
    screen[boundary].sort_values("margin", ascending=False).to_csv(
        OUT / "other_topic_flags.csv", index=False, float_format="%.6f")

    labs = {"v1": read_labels("labels_all.csv", corpus),
            "v2": read_labels("labels_all_v2.csv", corpus)}
    scenarios = dict(original=original, review26=revised, review26_plus_auto=auto)
    tables, summary, transitions = [], [], []
    for scenario, a in scenarios.items():
        transitions.append(pd.DataFrame(dict(original_topic=original, preview_topic=a))
                           .groupby(["original_topic", "preview_topic"]).size().reset_index(name="n")
                           .assign(scenario=scenario))
        for version, lab in labs.items():
            table = stance_table(lab, a, main_names if scenario == "original" else names)
            table.insert(0, "stance_version", version)
            table.insert(0, "scenario", scenario)
            tables.append(table)
            eligible = table[(table.topic >= 0) & (table.n_usable >= MIN_USABLE)]
            summary.append(dict(scenario=scenario, stance_version=version,
                                assigned_comments=int((a >= 0).sum()),
                                original_outliers_remaining=int(((original == -1) & (a == -1)).sum()),
                                reviewed_context_unresolved=int((a == NO_CONTEXT).sum()),
                                assigned_usable=int(((a >= 0) & lab.agreed_rel).sum()),
                                all_usable=int(lab.agreed_rel.sum()),
                                eligible_topics=len(eligible),
                                comment_leaning_topics=";".join(map(str, eligible.loc[
                                    eligible.lean.isin(["Concern-leaning", "Benefit-leaning"]), "topic"])),
                                thread_robust_topics=";".join(map(str, eligible.loc[eligible.thread_robust, "topic"]))))
    all_tables = pd.concat(tables, ignore_index=True)
    all_tables.to_csv(OUT / "stance_comparison.csv", index=False)
    pd.DataFrame(summary).to_csv(OUT / "scenario_summary.csv", index=False)
    pd.concat(transitions, ignore_index=True).to_csv(OUT / "topic_transitions.csv", index=False)

    # Main and supplementary intervals must use the same current notebook 04
    # settings and input order. Rerun notebook 04 before this script.
    check_cols = ["n_comments", "n_usable", *LABELS, "C_minus_B", "thread_baseline", "n_threads", "top_thread"]
    validation = {}
    for version, suffix in [("v1", ""), ("v2", "_v2")]:
        saved = pd.read_csv(ROOT / f"results/stance_by_topic{suffix}.csv").set_index("topic")
        now = all_tables[(all_tables.scenario == "original") & (all_tables.stance_version == version)].set_index("topic")
        assert np.allclose(saved[check_cols].sort_index().to_numpy(float),
                           now[check_cols].sort_index().to_numpy(float), equal_nan=True)
        ci_cols = ["ci_lo", "ci_hi", "tci_lo", "tci_hi"]
        mismatch = ~np.isclose(saved[ci_cols].sort_index().to_numpy(float),
                               now[ci_cols].sort_index().to_numpy(float), equal_nan=True)
        assert not mismatch.any(), f"{version}: main intervals differ; rerun notebook 04 with the same settings"
        validation[version] = dict(original_point_estimates_match=True,
                                   main_interval_cells_differ=int(mismatch.sum()))

    sensitivity = []
    for cosine, gap in GRID:
        choose = (original == -1) & (top_score >= cosine) & (margin >= gap)
        a = revised.copy()
        a[choose] = best[choose]
        tab = stance_table(labs["v2"], a, names)
        eligible = tab[(tab.topic >= 0) & (tab.n_usable >= MIN_USABLE)]
        sensitivity.append(dict(cosine_threshold=cosine, margin_threshold=gap,
                                added_outlier_candidates=int(choose.sum()),
                                added_v2_usable=int((choose & labs["v2"].agreed_rel).sum()),
                                assigned_comments=int((a >= 0).sum()),
                                assigned_usable=int(((a >= 0) & labs["v2"].agreed_rel).sum()),
                                comment_leaning_topics=";".join(map(str, eligible.loc[
                                    eligible.lean.isin(["Concern-leaning", "Benefit-leaning"]), "topic"])),
                                thread_robust_topics=";".join(map(str, eligible.loc[eligible.thread_robust, "topic"]))))
    pd.DataFrame(sensitivity).to_csv(OUT / "threshold_sensitivity.csv", index=False)

    inputs = [ROOT / p for p in ("data/comments.csv", "results/topic_assignments.csv",
              "results/topic_names.csv", "results/embeddings_minilm.npy", "results/embedding_ids.csv",
              "results/labels_all.csv", "results/labels_all_v2.csv", "04_stance_by_topic.ipynb")]
    inputs += [OUT / "proposed_names_v2.csv", OUT / "topic12_proposed_grouping_v2.csv", Path(__file__)]
    outputs = sorted(p for p in OUT.glob("*.csv") if p not in inputs)
    config = dict(status="SUPPLEMENT: review26 is a targeted comparison; automatic candidates remain unvalidated",
                  analysis_roles={"original": "main topic analysis, v2 stance primary and v1 sensitivity",
                                  "review26": "supplementary targeted regrouping",
                                  "review26_plus_auto": "exploratory appendix, unvalidated candidates"},
                  base_commit="a6717e13cece56e3cb144dd7be3508d70380ca22",
                  method="L2-normalized cached MiniLM vectors; normalized topic centroid; cosine and top-two gap",
                  model_id="all-MiniLM-L6-v2 (existing cache); no new inference",
                  model_revision=None, prototype_sizes={str(k): int(m.sum()) for k, m in enumerate(members)},
                  prototype_exclusions="6 insufficient-context reviewed comments; original outliers excluded",
                  confirmed_review_rows=review.loc[review.decision_status.eq("confirmed_fit"),
                                                   ["review_id", "approval_status"]].to_dict("records"),
                  default_cosine=COSINE, default_margin=MARGIN,
                  threshold_selection="exploratory fixed defaults, not tuned against stance or validation accuracy",
                  threshold_grid=GRID, other_topic_flags=int(boundary.sum()),
                  other_topic_flags_applied=False, no_context_sentinel=NO_CONTEXT,
                  new_external_api_calls=0, stance_labels_modified=False,
                  bootstrap_replicates=N_BOOT, seed=SEED, minimum_usable=MIN_USABLE,
                  thread_replicate_min_comments=1, min_valid_fraction=MIN_VALID,
                  rng_policy="statistic-specific deterministic streams, as current notebook 04",
                  validation=validation, versions={"numpy": np.__version__, "pandas": pd.__version__},
                  corpus_sha256=corpus_fingerprint(corpus),
                  inputs_sha256={str(p.relative_to(ROOT)): file_sha256(p) for p in inputs},
                  outputs_sha256={str(p.relative_to(ROOT)): file_sha256(p) for p in outputs})
    (OUT / "run_manifest.json").write_text(json.dumps(config, indent=2) + "\n")
    print(pd.DataFrame(summary).to_string(index=False))
    print("\nThreshold sensitivity (v2 stance):")
    print(pd.DataFrame(sensitivity).to_string(index=False))
    print("\nOriginal point estimates verified:", validation)
    print("Other-topic review flags (not moved):", int(boundary.sum()))


if __name__ == "__main__":
    main()
