# Topic names and supplementary regrouping

**Main analysis:** original BERTopic assignments with finalized names; v2 stance labels are primary and v1 is sensitivity analysis. **`review26` is supplementary.** Automatic Unassigned reassignment remains an unvalidated appendix experiment.

## Completed

- Finalized all 14 names, including Topic 1 **Code quality, understanding and productivity** and Topic 2 **AI agents and code comments**.
- Applied notebook 06's naming cell without redrawing review items, then fully reran notebook 04 for v1 and v2. The original assignments and stance labels are unchanged.
- Reran the supplementary comparisons. Their original-assignment point estimates and confidence intervals now match the main outputs exactly.

## Topic 12 and `review26`

In the main analysis, **Personal projects and development experiences** describes all 26 original members. The broader name does not imply every comment fits cleanly.

The [26-row supplementary map](topic12_proposed_grouping_v2.csv) retains 12 under **Personal projects and applications**, moves 8 to other topics (3 to Topic 7, 2 each to Topics 2 and 1, and 1 to Topic 3), and marks 6 context-insufficient. All 26 were reviewed; **14 topic IDs change**. Mengyuan confirmed rows 10, 15 and 18. The [supplementary definitions](proposed_names_v2.csv) remain a working interpretation rather than validated labels.

| v2 result | Original assignments: main | `review26`: supplement |
|---|---:|---:|
| Usable stance comments, all groups | 401 | 401 |
| Topic 12 comments / usable | 26 / 6 | 12 / 1 |
| Agents: Concern minus Benefit | +32.6 points | +28.9 points |
| Agents: thread interval | −16.7 to 48.3 | −16.7 to 42.0 |
| Thread-robust discovered topics | 0 | 0 |

Agents remains Concern-leaning at comment level; its thread interval includes zero in both versions. Topic 12 has too few usable comments for a stance conclusion. Only Topic 12 was fully regrouped, which is why `review26` is supplementary.

## Automatic experiment

The fixed cosine ≥0.50 / margin ≥0.10 rule proposes 17 of 328 Unassigned comments for reassignment. Some suggestions conflict with the definitions, and the preview makes General AI pass both interval criteria. Keep this as evidence of assignment sensitivity, not a validated new finding. Six threshold settings produce 6–74 candidates.

## Next

Merge these changes into `ran-fukazawa`, then use the main [report](../../summary_report_v2.md), tables and figures for the paper/presentation. Cite `review26` as a supplementary comparison and the automatic candidates only as an appendix experiment.

[Stance tables](stance_comparison.csv) · [Scenario summary](scenario_summary.csv) · [Automatic candidates](unassigned_candidates.csv) · [Threshold comparison](threshold_sensitivity.csv)

Reproduce: notebook 04 for both label versions, then `python scripts/refine_topics.py` (NumPy/pandas). All comparisons use 2,000 replicates, seed 0 and the same nonempty-thread-replicate rule. [Run manifest](run_manifest.json) records inputs, settings and checks.
