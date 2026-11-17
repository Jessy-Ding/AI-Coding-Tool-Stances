# Known Ambiguities in Codebook v1.1

This note records the ambiguities found when the frozen codebook was tested on 8 fresh comments (round 2). It does not change the codebook. `codebook_v1.1_frozen.md` stays as it is, and any change would be a new version (v1.2) with a new file name and tag.

## Test setup

- **Codebook:** `codebook/codebook_v1.1_frozen.md` (SHA-256 `53b6d8e9b9a5d7a3670c5ee3552178f75ffde0f75d9b821c6fd407717bbd0d8e`)
- **Input:** `results/mixed_dev/round2_codebook_label_input.txt`: instructions, codebook rules and examples up to Appendix A, reply format, and 8 comments. Appendix B onward (provisional labels, borderline notes, open questions) was left out.
- **Runs:** two separate fresh chats, same model (Opus 5.5 Medium), 2026-11-16, raw replies saved unedited in `results/mixed_dev/round2_runs/`.
- **Comparison:** `results/mixed_dev/round2_run_comparison.csv`

## Results

- The two runs agreed on the label, qualifiers and Review flag for all 8 comments.
- Labels (each run): 4 Mixed, 2 Benefit, 2 Concern. No Neutral, Irrelevant or Unresolved.
- Both runs flagged the same four comments for Review and added a `doesnt_fit` note: 2, 3, 5 and 6.
- Controls (comments whose original reviewers agreed on one stance): 0 of 2 were labeled Mixed.
- The sample is enriched with Mixed-related comments, so the share flagged for Review is not a corpus-wide rate.

## The four flagged comments

Numbers are the round 2 comment numbers (1-8), not the 28 round 1 comments. "Alternative reading" is what the label would be if the ambiguity were resolved the other way.

| # | Label given (both runs) | What is ambiguous | Alternative reading |
|---|---|---|---|
| 2 | Mixed (Mitigated, Trade-off) | The link to GenAI and the concern are both implied, not stated. The cost drop of custom linters and the point that agents do not produce great code without them are read as a benefit and a concern. | If implied links or concerns are not accepted, it is no longer Mixed. |
| 3 | Concern (Scoped, Mitigated) | "very, very helpful" could be a substantive benefit or a generic concession. The runs treated it as generic because no effect is stated. | Mixed, if the praise counts as substantive. |
| 5 | Benefit (Scoped, Mitigated) | The point that AI handles complex tasks "inconsistently" on its own could be an affirmed concern or only a condition that limits the benefit. The runs read it as a condition. | Mixed, if it is an affirmed concern. |
| 6 | Mixed (Reframed, Trade-off) | Whether getting better at steering LLMs counts as a substantive benefit of GenAI for development work. | Concern, if it does not. |

All four sit on the boundary of what counts as a substantive benefit or concern (Mixed vs. one-sided labels), where the codebook asks for a Review flag.

## How these are handled

- The codebook is not edited. The Review flag exists for these cases, and the relabel records it.
- Comments flagged Review keep their label in the main analysis. Report how many were flagged.
- As a sensitivity check, also report the stance shares without Review-flagged comments.
- The human audit oversamples boundary cases, so these types of comments get a human check.
- If the relabel shows a pattern the codebook cannot express (for example many Unresolved comments for the same reason), record it and consider v1.2.

## Limits of this test

- Eight comments and two runs of the same model show consistency, not correctness.
- Only two controls, so this does not test over-use of Mixed well.
- Qualifiers were applied to 7 of 8 comments (Mitigated on 6 of 8), so they may not separate comments well. Check this on the full relabel.
- The open questions listed in the codebook file remain as written.
