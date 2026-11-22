# Known Ambiguities in Codebooks v1.1 and v1.2

This note records the ambiguities found when the codebook was tested: v1.1 on 8 fresh comments (round 2), and v1.2 on a combined set of 18 comments (v1.2 validation, last section). It does not change any codebook. `codebook_v1.1_frozen.md` stays as it is, and any further change would be a new version with a new file name and tag.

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

---

# v1.2 validation

v1.2 changes only the Neutral definition (see the version history in `codebook_v1.2_frozen.md`). The team decided to keep v1.2 as the final codebook for the relabel (Option A below), because of the project timeline.

## Test setup

- **Codebook:** `codebook/codebook_v1.2_frozen.md` (SHA-256 `a5ecccadae7d317cfa37aae26cbe42fe08c2fb1426e3c45bb554b019fd4638b9`). Appendix B onward (provisional labels, borderline notes, open questions) and the version history were left out of the prompt.
- **Input:** `results/mixed_dev/validation_v1_2_label_input.txt`: 18 comments, shuffled and numbered. They are the 8 round 2 comments (regression check) plus 10 round 3 comments that both original reviewers labeled Neutral, excluding the development comments. `validation_v1_2_map.csv` links the numbers to rounds and ids.
- **Runs:** two separate fresh chats, same model (Opus 5.5 Medium), 2026-11-20. Raw replies are saved unedited in `results/mixed_dev/validation_v1_2_runs/`. The comparison is `results/mixed_dev/validation_v1_2_run_comparison.csv`.

## Results

- **Agreement between the runs:** labels 17 of 18, qualifiers 18 of 18, flags 17 of 18. The only label disagreement is the installer-update comment (Neutral in run 1, Irrelevant in run 2). The only flag difference is on the "very, very helpful" comment.
- **Round 2 comments, v1.1 vs. v1.2:** 6 of 8 labels are unchanged. Two changed to Mixed in both runs: round 2 comment 3 ("very, very helpful", Concern in v1.1) and round 2 comment 5 ("inconsistently on its own", Benefit in v1.1).
- **Neutral candidates (10):** run 1 labeled 5 Neutral and run 2 labeled 4. None moved to Concern or Mixed. The others went to:
  - Irrelevant: the GPU-memory comment and the local search setup comment (both runs), and the installer comment (run 2).
  - Unresolved: a context-less fragment and the "24 to 36" forecast (both runs).
  - Benefit: the comment citing a 6-12% throughput figure from Meta (both runs, flagged Review).
- **What landed in Neutral:** a preference about natural-language coding, a paper's claim about prompting rules, a description of Copilot's PR behavior, and the author's own test-review step. Descriptions, observations and preferences with no stated judgment now land in Neutral, as intended.

## Interpretation

- The Neutral wording does what it was meant to do. The candidates that left Neutral did so because of other rules working as written: the strict relevance rule (Irrelevant) and the rule that unclear direction is Unresolved. No relevant, no-stance comment ended up with nowhere to go.
- There is no v1.1 baseline for the 10 Neutral candidates, so this test does not show that v1.2 improved Neutral. It only shows that the new wording places these comments sensibly.
- The two round 2 flips are the known ambiguities listed above, now resolved toward Mixed in both runs. The cause cannot be separated: the wording change, the larger 18-comment context, or borderline instability (the v1.1 test used 8 comments). Both runs moved the same way, so it is not run-to-run noise.

## Decision

Option A: keep v1.2 as is and proceed to the relabel. This accepts the v1.2 reading that general but meaningful benefits or concerns can count as substantive, which is the concern raised about G2. G2 is not changed. The alternative (tightening G2 into a v1.3 and re-testing) was not chosen because of time.

## Ambiguities recorded from the v1.2 validation

| Topic | What happened | How it is handled |
|---|---|---|
| **General but meaningful statements (G2)** | "Very, very helpful" counted as a substantive benefit, so Concern became Mixed. "Inconsistently on its own" counted as an affirmed concern, so Benefit became Mixed. | Accepted as the intended reading. Expect Mixed to be somewhat more common than under v1.1. |
| **Cited sources** | A figure cited as the author's evidence (the Meta throughput figure) was labeled Benefit (Scoped, Review). A paper's claim reported without the author's own evaluation was labeled Neutral. The line between adopting and reporting a claim is unclear. | Keep the Review flag. Report these in the sensitivity check. |
| **Tooling and hardware comments** | The GPU-memory, local search setup and installer comments were labeled Irrelevant under the strict relevance rule, although both original reviewers had labeled them Neutral. The installer comment split the runs because the tool may be an AI CLI, but the text does not say so. | Intended. Expect more Irrelevant than in the original labels, and show it in the v1-to-v2 transition table. |
| **Unresolved fragments** | Replies that lack their antecedent (a fragment, a forecast that agrees with an unseen comment) were Unresolved: 2 of the 10 Neutral candidates. | Excluded from the stance shares and counted separately. The relabel will show how large this share is. |

## How these are handled in the relabel

- Review flags and Unresolved comments are kept and counted. Report stance shares with and without Review-flagged comments, and without Unresolved comments.
- Compare the original and new labels in the v1-to-v2 transition table. Expect fewer Mixed boundary cases to be one-sided, more Irrelevant, and a new Unresolved group.
- The human audit oversamples boundary comments, so the types above get a human check.

## Limits of this test

- Ten Neutral candidates and eight round 2 comments, with two runs of the same model. Agreement shows consistency, not correctness.
- The original Neutral labels came from the older definitions and are not ground truth.
- Qualifiers appeared on most non-Neutral comments again, so check whether they separate comments on the full relabel.
