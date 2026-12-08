# Human Audit of the v2 Labels: Summary

**Sample:** 40 comments (hard cases oversampled) | **Labelers:** three team members, two per comment | **Codebook:** v1.2 (frozen) | **Updated:** December 8, 2026

> **Status.** The audit is complete and the 20 disputed comments have been adjudicated. This is the detailed write-up behind section 4.8 of `summary_report_v2.md`, which now includes the audit; the ambiguities it found are recorded in `codebook/known_ambiguities.md`. The audit is small (40 comments, 3 to 9 per group), so every number below is a diagnostic, not a precise estimate. The humans also wrote the codebook, so they are not fully independent of it.

## 1. Summary

- **Humans disagree a lot among themselves.** Pairs agree on 46% to 54% of comments (kappa 0.32 to 0.36), and 20 of the 40 comments were disputed before adjudication. Agreement on relevance alone is higher (69% to 93%). 17 of the 20 disputes involve Neutral.
- **After adjudication, the humans match at least one LLM reviewer on 27 of 40 comments (67.5%).** The weighted estimate over the frame is 0.68 (95% interval 0.41 to 0.87), which is very wide. Per-group results matter more than this number, because the sample oversamples hard cases.
- **Relevance is the clearest finding.** For the 6 comments that both v1 reviewers called relevant but both v2 reviewers called Irrelevant, the humans judged **5 of 6 relevant** (Wilson interval 44% to 97%). Humans were less strict than the v2 rule: in the whole sample they called 6 of the 9 comments that both v2 reviewers labeled Irrelevant relevant, and at most 2 comments went the other way.
- **Stance labels held up well where the LLM reviewers saw a clear judgment.** Concern matched on 5 of 6 comments, Neutral on 5 of 5, Mixed on 6 of 9, Benefit on 4 of 6. When humans and the reviewers differ on stance, in 5 of 6 cases the reviewers saw more substance (a benefit or concern) than the humans did.
- **What this means for the results.** The strict relevance rule probably removed some comments that people consider relevant, so the v2 relevance rule may be too strict. The 401 and 534 counts come from two different operational label schemes and are not lower and upper bounds on a true usable-set size. This supports reporting v1 and v2 side by side and describing v2 as the stricter reading.

## 2. Design

- **Frame:** the 1,014 comments minus the 46 development comments used to build and test the codebook (968).
- **Seven mutually exclusive groups,** drawn with a fixed seed (2026), spread across threads, with sampling fractions (n/N) and weights (N/n) recorded in `results/human_audit/audit_strata.csv`:

| Group | Definition | Drawn |
|---|---|---:|
| relevance_shift | both v1 reviewers called it relevant, both v2 reviewers Irrelevant | 6 |
| boundary | the v2 reviewers disagreed, or both said Unresolved | 5 |
| mixed | agreed Mixed | 9 |
| concern | agreed Concern | 6 |
| benefit | agreed Benefit | 6 |
| neutral | agreed Neutral | 5 |
| irrelevant_other | agreed Irrelevant, not in the relevance-shift group | 3 |

- **LLM reviewers:** two separate fresh chats of Claude Sonnet 5.5 (medium effort), the same model as the v1 labels, using the frozen v1.2 prompt.
- **Labeling:** each comment was labeled blind by two of the three team members, who saw only the text, with the frozen codebook and a short guide. The pairs were split by hand (13, 14 and 13 comments per pair; 27, 26 and 27 labels per person), and every comment ended up with exactly two labelers. The independent sheets were kept unedited, and the 20 disputes were settled together by applying the codebook wording (final labels in `audit_adjudication.csv`). The `assignment` field in `audit_summary.json` reads `pairs`; the split itself was made by hand, so `audit_assignment.csv` (if present) is not the record of who labeled what, and the filled sheets are.
- **Comparison with the LLM reviewers:** a human label counts as matching if it equals reviewer A's label or reviewer B's. For the 35 comments where the reviewers agreed, this is simply agreement with both; for the 5 boundary comments it shows which reviewer the humans sided with.

## 3. Results

### 3.1 Agreement among the humans (before adjudication)

| Pair | Comments | Agree on 6 labels | Kappa | Agree on relevance |
|---|---:|---:|---:|---:|
| Mengyuan–Ran | 13 | 0.46 | 0.33 | 0.85 |
| Mengyuan–tiantian | 14 | 0.50 | 0.32 | 0.93 |
| Ran–tiantian | 13 | 0.54 | 0.36 | 0.69 |
| Pooled (not weighted) | 40 | 0.50 | | |

The 20 disputes are spread evenly over the pairs (7, 7 and 6), so no one labeler drives them. By label pair: Benefit vs. Neutral 6, Irrelevant vs. Neutral 6, Concern vs. Neutral 3, Mixed vs. Neutral 2, Benefit vs. Mixed 2, Benefit vs. Irrelevant 1. The hard questions are whether a comment makes a substantive judgment, and whether it is relevant at all. Each pair covers only 13 or 14 comments, so the kappa values are unstable. On these same 40 comments the LLM reviewers agreed on at least 35, so LLM agreement overstates how clearly people can apply the labels.

### 3.2 Humans vs. the LLM reviewers (after adjudication)

| Group | Comments | Human label matches either reviewer | Matches reviewer A | Matches reviewer B | Humans call it relevant |
|---|---:|---:|---:|---:|---:|
| relevance_shift | 6 | 1 | 1 | 1 | 5 |
| boundary | 5 | 4 | 3 | 1 | 4 |
| mixed | 9 | 6 | 6 | 6 | 9 |
| concern | 6 | 5 | 5 | 5 | 5 |
| benefit | 6 | 4 | 4 | 4 | 6 |
| neutral | 5 | 5 | 5 | 5 | 5 |
| irrelevant_other | 3 | 2 | 2 | 2 | 1 |
| **All (unweighted)** | **40** | **27 (0.675)** | **26 (0.65)** | **24 (0.60)** | |

- **Weighted estimate** (each comment weighted by N/n, the inverse of its group's sampling fraction n/N; stratified bootstrap): 0.679, 95% interval 0.41 to 0.87. Two groups, `irrelevant_other` and `relevance_shift`, are large in the frame but small in the sample, so each sampled comment stands for many, and the estimate depends heavily on them. For example, the 3 `irrelevant_other` comments alone (sampling fraction 0.007, weight 137) can move it between 0.40 (none match) and 0.82 (all match); this is a sensitivity range, not a confidence interval. Report the per-group numbers first.
- **The unweighted pooled number is not corpus accuracy.** The sample oversamples hard cases on purpose.

### 3.3 Where the humans and the LLM reviewers differ

The final human labels were Neutral for 14 of the 40 comments, Mixed for 8, Benefit for 7, Concern for 6, Irrelevant for 5 and Unresolved for none. 13 comments match neither reviewer (14 differ from reviewer A). They fall into three kinds:

| Kind | Comments (vs. reviewer A) | What happened |
|---|---:|---|
| Humans find the comment relevant, the reviewers say Irrelevant | 6 | Humans labeled 4 Neutral and 2 Mixed. 5 are in the relevance-shift group, 1 in `irrelevant_other`. |
| Humans say Irrelevant, the reviewers say relevant | 2 | Reviewer A called one Concern and the other Neutral. Reviewer B agreed on the Concern one and called the other Irrelevant, like the humans. |
| Disagreement on stance | 6 | In 5 the reviewers saw more substance than the humans (Mixed vs. Benefit 2, Benefit vs. Neutral 2, Mixed vs. Neutral 1). In 1, humans saw a benefit where the reviewers saw none. |

- **Relevance:** humans were less strict than the v2 rule. The relevance-shift result (5 of 6) is suggestive, but a group of 6 has a very wide interval (44% to 97%). In the ordinary Irrelevant group, humans agreed with the reviewers on 2 of 3.
- **Stance:** the reviewers apply the "general but meaningful statements count" reading of v1.2 more generously than the humans do, which is the G2 ambiguity recorded earlier. The reviewers also confirmed all 5 Neutral comments and 5 of 6 Concern comments.
- **Reviewer A vs. B:** in the boundary group (5 comments, where the reviewers disagreed), humans sided with A on 3 and with B on 1. Humans labeled 4 of the comments that A called Irrelevant as Neutral, and 6 of those that B called Irrelevant. This fits reviewer A being more inclusive on relevance, but the counts are tiny.
- **Unresolved** was not used in any final human label, and the reviewers used it rarely (6 agreed comments).

## 4. What this means for the results

1. **Report v2 and v1 together.** v2 is the frozen, documented codebook, but the audit suggests its relevance rule may exclude comments people consider relevant. Present v1 as the more inclusive reading. Do not describe 401 and 534 as bounds on a true usable-set size: they are outputs of two different operational schemes.
2. **Do not claim the strict relevance rule is correct or wrong.** Say the audit found humans less strict on 5 of 6 shifted comments, with a very wide interval.
3. **Treat Mixed with care.** v2 doubled Mixed, and humans were more conservative about substantive benefits and concerns than the reviewers. The sensitivity table (with and without Review-flagged comments) already shows the shares barely move; add that the humans disagreed most about the Neutral boundary.
4. **Report human agreement as it is.** It is low (46% to 54%), which means the labels are hard for people to apply. The LLM reviewers' high agreement (91.4%) shows consistency, not that the labels are unambiguous.
5. **Keep the codebook frozen.** The patterns here are recorded in `codebook/known_ambiguities.md`. Any change would be a v1.3 and a new relabel.

## 5. Limitations

- **40 comments in 7 groups.** The groups have 3 to 9 comments each, so every group-level number has a wide interval. The overall weighted estimate has a 95% interval of 0.41 to 0.87.
- **Not independent of the codebook.** The labelers wrote it, and they adjudicated the 20 disputes by applying its wording. Agreement with the LLM reviewers after adjudication is not comparable to the human-human agreement (0.50).
- **Humans may infer relevance from context.** They know the project is about AI coding and may read a reply as part of that discussion, which is the inference the v2 rule tells reviewers not to make.
- **Hard cases were oversampled,** and the group weights make the estimate sensitive to groups with 3 and 6 comments.
- **Small pairs.** Each pair labeled 13 or 14 comments, so pairwise kappa is noisy. Report it pooled.
- **Hand-made pair split.** The split was fixed by hand but covered every comment exactly twice, so it did not change the design.

## 6. Next steps

1. **Optional second audit wave** on the relevance groups: add about 10 comments to `irrelevant_other` and 5 to `relevance_shift` to stabilize the relevance finding. This is a new draw, so keep the first sample as it is and document it as a second wave.
2. **Decide with the team how to present v1 and v2** (decided: v2 as the main result and v1 as a sensitivity analysis, with 401 and 534 described as outputs of two label schemes, not bounds).

## Appendix: files

This note is the detailed write-up behind section 4.8 of `summary_report_v2.md`.

`results/human_audit/`: `audit_strata.csv` and `audit_config.json` (design), `sheets/` and `filled/` (blank and filled sheets), `audit_adjudication.csv` (final labels for the 20 disputes), `audit_summary.json` (numbers above), and, kept private until now, `audit_sample_private.csv` and `audit_discrepancies_private.csv` (LLM labels and the comments where humans match neither reviewer).