# Known Ambiguities in Codebooks v1.1 and v1.2

This note records the ambiguities found when the codebook was tested and used: v1.1 on 8 fresh comments (round 2), v1.2 on a combined set of 18 comments (v1.2 validation), the full v2 relabel, and the human audit of the v2 labels (last sections). It does not change any codebook. `codebook_v1.1_frozen.md` stays as it is, and any further change would be a new version with a new file name and tag.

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
| **Tooling and hardware comments** | The GPU-memory, local search setup and installer comments were labeled Irrelevant under the strict relevance rule, although both original reviewers had labeled them Neutral. The installer comment split the runs because the tool may be an AI CLI, but the text does not say so. | Intended. The original reviewer instructions already had a strict relevance rule, but v1.2 adds "do not infer a link to development work", so some comments move to Irrelevant. Show it in the v1-to-v2 transition table. |
| **Unresolved fragments** | Replies that lack their antecedent (a fragment, a forecast that agrees with an unseen comment) were Unresolved: 2 of the 10 Neutral candidates. | Excluded from the stance shares and counted separately. The relabel will show how large this share is. |

## How these are handled in the relabel

- Review flags and Unresolved comments are kept and counted. Report stance shares with and without Review-flagged comments, and without Unresolved comments.
- Compare the original and new labels in the v1-to-v2 transition table. Expect a new Unresolved group, some comments moving to Irrelevant, and changes at the Mixed boundary (some one-sided comments may become Mixed, as in the two round 2 flips, and the reverse).
- The human audit oversamples boundary comments, so the types above get a human check.

## Limits of this test

- Ten Neutral candidates and eight round 2 comments, with two runs of the same model. Agreement shows consistency, not correctness.
- The original Neutral labels came from the older definitions and are not ground truth.
- Qualifiers appeared on most non-Neutral comments again, so check whether they separate comments on the full relabel.

---

# v2 relabel observations

From the full relabel of 1,014 comments with the frozen v1.2 codebook (`labels_summary_v2.json`, `label_transitions_v1_v2.csv`):

| Topic | What happened | How it is handled |
|---|---|---|
| **Relevance shift** | 108 comments that both v1 reviewers called relevant became agreed Irrelevant in v2 (Concern 49, Neutral 41, Benefit 16, Mixed 2). The usable set fell from 534 to 401. | Report v1 and v2 side by side. `relevance_shift_v1_v2.csv` lists the comments. The human audit checked a sample (see below). |
| **Review flag used often** | At least one reviewer flagged 479 comments (47%), both reviewers 317 (31%), so the flag is a weak signal of true borderline cases. | Stance shares barely change when flagged comments are dropped (`label_sensitivity_v2*.csv`). Treat the flag as a coarse signal. |
| **Reviewer A is more inclusive on relevance** | A called 487 comments relevant and B 459. Neutral vs. Irrelevant is the largest disagreement: 25 of 87, in 23 cases A Neutral and B Irrelevant. | Report both reviewers. Compare them in the audit. |
| **Unresolved is rare** | 6 comments were agreed Unresolved (A 7, B 13). | Excluded from the stance shares and counted separately. |
| **Mixed roughly doubled** | Agreed Mixed went from 60 to 85 (11.2% to 21.2% of usable comments). 50 v1 Mixed comments stayed Mixed, and 35 came from other classes. | The v1.2 reading of G2 was accepted. Report Mixed shares next to Concern minus Benefit. |

---

# Human audit of the v2 labels

## Setup

- **Sample:** 40 comments from a frame of 968 (the 1,014 comments minus the 46 development comments), in seven mutually exclusive groups: relevance_shift 6, boundary 5, mixed 9, concern 6, benefit 6, neutral 5, irrelevant_other 3. Fixed seed (2026), spread across threads, sampling fractions (n/N) and weights (N/n) in `results/human_audit/audit_strata.csv`.
- **Labeling:** three team members, each comment labeled blind by two of them (pairs split by hand: 13, 14 and 13 comments per pair; every comment has exactly two labelers). They saw only the text, with the frozen v1.2 codebook and a short guide. Independent sheets were kept unedited. The 20 disputed comments were settled together by applying the codebook wording.
- **Comparison with the LLM reviewers:** a human label matches if it equals reviewer A's or reviewer B's label.
- Full results are in `audit_summary_report.md`.

## Results

- **Humans disagree among themselves.** Pairs agree on 46% to 54% of comments (kappa 0.32 to 0.36); 20 of 40 were disputed. Relevance agreement alone is 69% to 93%. 17 of the 20 disputes involve Neutral (Benefit vs. Neutral 6, Irrelevant vs. Neutral 6, Concern vs. Neutral 3, Mixed vs. Neutral 2).
- **After adjudication,** the human label matches at least one reviewer on 27 of 40 comments (reviewer A 26, reviewer B 24). Per group: relevance_shift 1 of 6, boundary 4 of 5, mixed 6 of 9, concern 5 of 6, benefit 4 of 6, neutral 5 of 5, irrelevant_other 2 of 3. The weighted estimate is 0.68 (95% interval 0.41 to 0.87).
- **Final human labels:** Neutral 14, Mixed 8, Benefit 7, Concern 6, Irrelevant 5, Unresolved 0.

## Ambiguities recorded from the audit

| Topic | What happened | How it is handled |
|---|---|---|
| **Relevance rule is stricter than the humans** | For the 6 comments that both v1 reviewers called relevant and both v2 reviewers Irrelevant, humans judged 5 relevant (Wilson interval 44% to 97%). Across the sample, humans called 6 of the 9 agreed-Irrelevant comments relevant (4 as Neutral, 2 as Mixed), and at most 2 comments went the other way. | Accepted as a known limitation of the v1.2 relevance rule. Present v1 and v2 side by side; 401 and 534 are outputs of two different label schemes, not bounds on a true usable-set size. The codebook stays frozen. A second, larger audit of this group would test it better. |
| **Neutral boundary (substantive judgment)** | 17 of the 20 human disputes involve Neutral. When humans and the reviewers differ on stance (6 comments), in 5 the reviewers saw more substance than the humans (Mixed vs. Benefit 2, Benefit vs. Neutral 2, Mixed vs. Neutral 1); in 1, the humans saw a benefit where the reviewers saw none. | Consistent with the G2 ambiguity recorded above: the reviewers count general but meaningful statements as substantive more readily than the humans. Keep the v1.2 reading, report the sensitivity tables, and say that people disagree most about this boundary. |
| **Human agreement is low** | Pairwise agreement 46% to 54% on the 6 labels, against 91.4% between the LLM reviewers. The LLM reviewers agreed on at least 35 of these same 40 comments. | LLM agreement shows consistency, not that the labels are unambiguous. Report the human agreement as it is, pooled, and note the pairs have only 13 to 14 comments each. |
| **Reviewer A vs. B** | In the boundary group, humans sided with A on 3 comments and with B on 1. Humans labeled 4 of the comments A called Irrelevant as Neutral, and 6 of those B called Irrelevant. | Fits A being more inclusive on relevance. The counts are tiny, so report them only as a pattern. |
| **Unresolved** | Not used in any final human label (humans never needed it in 40 comments). One reviewer used it for a comment the humans labeled Benefit. | Unresolved stays rare and excluded from the stance shares. |

## How these are handled

- The codebooks are not edited. Any change would be a v1.3 with a new file name and tag and a new relabel.
- Adjudicated labels come from the people who wrote the codebook, so agreement with the reviewers after adjudication is not independent of it, and is not comparable to the human-human agreement.
- The weighted estimate depends heavily on two groups that are large in the frame but small in the sample (`irrelevant_other` and `relevance_shift`), so report per-group results first.

## Limits of the audit

- Forty comments in seven groups of 3 to 9, so each group-level number has a wide interval.
- Humans may infer relevance from context (they know the project is about AI coding), which is the inference the v2 rule tells reviewers not to make.
- Hard cases were oversampled, so the pooled agreement is not corpus accuracy.