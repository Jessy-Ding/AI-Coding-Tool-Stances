# Topic refinement: results for team review

**Recommendation:** use the 26-comment regrouping once we agree on it. Keep automatic Unassigned reassignment as an exploratory comparison, not a final assignment change.

## Proposed grouping

The [14 proposed names and definitions](proposed_names_v2.csv) retain the shared draft's other 13 names and replace Miscellaneous with **Personal projects and applications**. Assign comments by their main subject; a project example alone does not make Topic 12 the best fit.

The [26-row proposal](topic12_proposed_grouping_v2.csv), based on Mengyuan's review, gives:

| Destination | Comments |
|---|---:|
| Personal projects and applications (12) | 12 |
| Claude, Codex and model comparisons (7) | 3 |
| AI agents and code comments (2) | 2 |
| Code quality, understanding and productivity (1) | 2 |
| Personal coding model setups and usage (3) | 1 |
| Insufficient context | 6 |

Mengyuan confirmed rows **10, 15 and 18** on December 5; they are included in Topic 12 and no longer pending review. The six context-limited comments remain in the dataset as unresolved.

## Already rerun

Using saved embeddings and labels, I reran both v1 and v2 stance-by-topic analyses for the original grouping, this proposal, and an automatic Unassigned reassignment preview. Original files remain unchanged.

- **Agents still leans toward Concern at comment level:** Concern minus Benefit changes from **32.6 to 28.9 percentage points**. The thread-level interval still crosses zero (**−16.7 to 42.0**).
- **Topic 12 cannot support a stance conclusion:** its 12 comments include only **1 usable v2 stance label**. Confirming rows 10, 15 and 18 does not change the stance counts.
- **Overall v2 counts remain 401 usable comments**, including 331 assigned to named topics. This is expected because stance labels were not changed.
- **Automatic Unassigned preview:** cosine ≥0.50 and top-two gap ≥0.10 propose **17 moves**, leaving 311 original outliers plus 6 reviewed unresolved comments. Six threshold settings yield **6–74** candidates.
- **Keep these automatic moves experimental.** An AI read-through found learning/employment comments routed into General AI. This preview makes General AI appear Concern-leaning under both interval types, but similarity does not establish that the new assignments are correct.

## Next steps

1. Ran and Tiantian check the final names and regrouping; rows 10, 15 and 18 are already confirmed by Mengyuan.
2. Merge this branch into `ran-fukazawa` and use the **`review26`** results to update the paper's topic tables/figures and presentation: v2 stance labels as the main analysis, v1 as sensitivity analysis.
3. Keep the 328 original Unassigned comments and six context-limited comments unresolved in that analysis. Put the automatic reassignment experiment in the appendix, without treating its candidates as accepted assignments.

This is a targeted refinement; other assigned comments have not been reclassified under the new definitions.

Results: [scenario summary](scenario_summary.csv) · [stance tables](stance_comparison.csv) · [automatic candidates](unassigned_candidates.csv) · [threshold comparison](threshold_sensitivity.csv).

Reproduce: `python scripts/refine_topics.py` (NumPy/pandas). All comparisons use current notebook 04 settings: 2,000 bootstrap replicates, seed 0, nonempty thread replicates, ≥80% valid. Historical intervals differ; original point estimates match. [Run manifest](run_manifest.json) records settings and hashes. This proposal is AI-assisted and awaits group confirmation.
