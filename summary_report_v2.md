# Summary Report (v2 main analysis): Developer Concerns and Expectations toward Generative AI

**Dataset:** 1,014 Hacker News comments from 12 threads | **Pipeline:** notebooks 01–04, 02b, 02c, 05 and 06 | **Updated:** December 8, 2026

> **Status: main analysis uses v2 stance labels and original BERTopic assignments with human-reviewed topic names.** v1 stance labels are a sensitivity analysis. The 40-comment human audit and topic-name review are complete; neither validates every label or assignment. Notebook 04 was rerun for both label sets after the names were applied. The targeted `review26` regrouping is supplementary, and automatic Unassigned reassignment is an exploratory appendix experiment. Earlier versions remain in Git history.

## 1. Summary

- **What changed in the project.** The frozen codebook v1.2 produced the v2 labels. The team has now reviewed all 14 topic names and changed eight names while retaining the original BERTopic assignments (686 assigned comments and 328 Unassigned). Main and supplementary topic results were recomputed with the same notebook 04 settings.
- **The reviewers are still consistent.** Agreement is 91.4% (κ = 0.870), against 90.4% (κ = 0.870) in v1. There are 87 disagreements, down from 97.
- **The biggest change is relevance, not stance.** The codebook adds "do not infer a link to development work". Comments that both v1 reviewers called relevant became agreed Irrelevant in 108 cases, so the usable set (same relevant label from both reviewers) fell from **534 to 401 comments**. Concern lost more than Benefit (197 to 130 vs. 106 to 88).
- **Mixed is about twice as common.** Mixed is 21.2% of usable comments in v2 against 11.2% in v1, because the codebook counts general but meaningful benefits and concerns as substantive.
- **Overall, Concern still outweighs Benefit, but less.** Concern minus Benefit is +10.5 points in v2 (thread-level 95% interval 0.0 to 22.1), against +17.0 in v1 (5.6 to 28.1). The thread-level interval now touches zero.
- **Topic-level findings are thinner.** Among discovered topics, v1 has three comment-level Concern-leaning topics and two that also exclude zero under thread resampling; v2 has one and zero, respectively. **AI agents and code comments** leans Concern in both versions (+28.6 and +32.6). Pricing has 19 usable comments in v2, above the 15-comment threshold, but its interval includes zero. Unassigned is reported separately as a diagnostic residual, not as a discovered topic.
- **Off-the-shelf sentiment tools have limited agreement with the reference labels.** The descriptive ranking is similar under both label versions, but these are different selected reference sets. Overlapping intervals alone do not test a v1/v2 difference or establish equivalence.
- **The topic-name check found two real mismatches.** Of 112 primary ratings, 54% fit the name, 35% fit partly and 12% did not; only *Consumer choice and regulation* and *Testing* were genuine mismatches, and most other flags were names that were related but imprecise (section 4.4b).
- **The human audit suggests the stricter relevance rule may be too strict.** For the 6 sampled comments that both v1 reviewers called relevant and both v2 reviewers called Irrelevant, humans judged 5 relevant (interval 44% to 97%, very wide). Across the audit sample, humans match at least one LLM reviewer on 27 of 40 comments. Human agreement is low (pairs agree on 46% to 54%, κ 0.32 to 0.36, 20 of 40 comments disputed before adjudication), mostly around the Neutral boundary. The 401 and 534 counts describe two operational label schemes; they do not bound an unknown true usable-set size.
- **Presentation decision:** v2 is the main stance analysis and v1 is sensitivity analysis, both with original topic assignments and finalized names. `review26` assesses the effect of a targeted manual regrouping. Remaining work is paper/presentation integration.

## 2. What happened since the first summary

| Step | What was done | Outcome |
|---|---|---|
| Development set (02b, round 1) | 28 comments: 16 labeled Mixed by either v1 reviewer, 4 Mixed-related disagreements, 8 controls with an agreed Concern, Benefit or Neutral label. Spread across threads, fixed seed. | The set is a project choice, not a statistical sample. These comments are excluded from the human audit. |
| Discovery | Two separate fresh chats described each comment's benefits and concerns with no categories (prompt `B v2`). The team consolidated the outputs. | Candidate codebook, then **v1.1** frozen: five labels plus Unresolved, guidelines G1 to G6, optional qualifiers (Scoped, Mitigated, Reframed, Trade-off). |
| Test of v1.1 on 8 fresh comments | Two blind runs applied v1.1. | Identical labels, qualifiers and flags in both runs. 0 of 2 controls came out Mixed. Four comments flagged Review. |
| v1.2 | The Neutral definition was too narrow (it listed what Neutral describes, not the absence of a judgment) and was rewritten. Nothing else changed. Validation on 18 comments: the 8 above plus 10 that both v1 reviewers labeled Neutral. | Runs agreed on 17 of 18 labels. 6 of the 8 labels unchanged; 2 moved to Mixed. Only 4 to 5 of the 10 Neutral candidates stayed Neutral; the rest became Irrelevant, Unresolved or Benefit. The team kept v1.2 as final because of time. |
| Relabel (02c) | All 1,014 comments, 21 batches of 50, two blind reviewers, the same prompt that was tested. | `labels_all_v2.csv` |
| Analysis (03, 04) | Rerun on the v2 labels, with v1 outputs kept side by side (`_v2` suffix). | Sections 4.3 to 4.6. |
| Topic-name review (06, December 5; section 4.4b) | 14 topics checked against primary and second-reader examples; eight names updated, original assignments retained. | Notebook 04 rerun for v1 and v2; `review26` retained as a supplement. |
| Human audit (05) | 40 comments in 7 groups (hard cases oversampled, development comments excluded). Three team members, two labelers per comment, then the 20 disputes adjudicated together. | Human pairs agree on 46% to 54%. Humans match at least one reviewer on 27 of 40. 5 of 6 relevance-shift comments judged relevant. See 4.8. |

The ambiguities found along the way, and how they are handled, are in `codebook/known_ambiguities.md`.

## 3. Methods

**Data and topic assignments.** Same 12 threads and same BERTopic run (14 topics plus 328 Unassigned comments, seed 42). The original LDA/BERTopic model-comparison metrics still apply to these original assignments. LLM-drafted topic names were checked by the team and finalized in `results/topic_check/topic_names_decisions.csv`; notebook 06 applied them without reclustering. Topic 12 is **Personal projects and development experiences** in the main analysis. This broad name is an interpretive description, not proof that all 26 comments form a coherent semantic category.

**Labels.** v1 uses the original five-label instructions; v2 uses frozen codebook v1.2 with qualifiers, Review flags and an Unresolved label. Both use the same comment order. Both label sets were produced by Claude Sonnet 5.5 (medium effort, two separate fresh chats each; v1 on 2026-10-22, v2 on 2026-11-21). The codebook tests used Opus 5.5 Medium. Because v1 and v2 used the same model, differences between them reflect the codebook and the new protocol (longer prompt, new reply format), not a change of model. Exact provider model identities were taken from our own records, not independently verified.

**What differs between v1 and v2 labels.**
- A new label, **Unresolved**, for comments whose direction cannot be read from the text (fragments, replies that lack their antecedent). It counts as relevant but is never usable for stance.
- A relevance rule that adds "if the text does not establish a link to development work, do not infer one". The original rule was already strict, so this is an added restriction.
- Guidelines for what counts as a substantive benefit or concern (for example, general but meaningful statements count, and a workaround counts as a concern only if the author says what goes wrong without it).
- A broader Neutral definition (v1.2) and optional qualifiers, which do not change the stance label.
- Usable comments are those where both reviewers gave the same Benefit, Concern, Mixed or Neutral label (v1: the same non-Irrelevant label).

**Analysis settings.** Notebook 04 was fully rerun for both label sets on December 5. Concern minus Benefit uses all four usable stance classes in the denominator. There are 2,000 bootstrap replicates with seed 0 and statistic-specific random streams. Thread intervals retain nonempty replicates and require at least 80% valid replicates. A topic is Concern/Benefit-leaning when its comment interval excludes zero, and thread-robust only when both intervals exclude zero in that direction. Interpretation requires at least 15 usable comments. Unassigned is a diagnostic residual, excluded from discovered-topic counts. Baseline predictions were not changed by topic renaming.

**How the baselines map to stance labels** (answering the TA's question). Neither tool measures stance toward AI; they measure the tone of the wording, and these mappings are assumptions fixed in advance.

| Tool | Mapping to Concern / Benefit / Mixed / Neutral |
|---|---|
| VADER | Compound score at least +0.05 gives Benefit; at most −0.05 gives Concern; otherwise Neutral. It cannot produce Mixed. |
| GoEmotions (threshold 0.3) | Positive score = strongest of admiration, amusement, approval, caring, excitement, gratitude, joy, love, optimism, pride, relief, desire. Negative score = strongest of anger, annoyance, disappointment, disapproval, disgust, embarrassment, fear, grief, nervousness, remorse, sadness. Both at least 0.3 gives Mixed; only positive gives Benefit; only negative gives Concern; neither gives Neutral. |

## 4. Results

### 4.1 Reviewer labels: v1 and v2

| Measure | v1 | v2 |
|---|---|---|
| Agreement (labels) | 90.4% (917 of 1,014; 97 disagreements) | 91.4% (927 of 1,014; 87 disagreements) |
| Cohen's κ | 0.870 (95% CI 0.844 to 0.894) | 0.870 (95% CI 0.84 to 0.90) |
| Relevance-only κ | 0.90 | 0.917 |
| Both reviewers: relevant | 584 (57.6%) | 452 (44.6%) |
| Agreed-relevant (usable for stance) | 534 (52.7%) | 401 (39.5%; Wilson CI 36.6 to 42.6) |
| Agreed-relevant by class | Concern 197, Neutral 171, Benefit 106, Mixed 60 | Concern 130, Neutral 98, Benefit 88, Mixed 85 |
| Unresolved | n/a | A 7, B 13, both 6 |
| Review flag used | n/a | A 381, B 415, both 317, either 479 (47%) |
| Agreed Irrelevant | 383 | 520 |

- **Reviewer A is more inclusive on relevance** (487 relevant comments against 459 for B). Neutral vs. Irrelevant is the largest source of disagreement: 25 of the 87 (A Neutral and B Irrelevant in 23 cases).
- **Unresolved is rare** (6 comments both reviewers agree on), so it has little effect on the shares.
- **The Review flag is used often** (47% of comments by at least one reviewer, 31% by both), so it is a weak signal of which comments are truly borderline.
- **Qualifiers** appear on 220 comments (either reviewer): Mitigated 205, Scoped 167, Trade-off 51, Reframed 35 (counted per reviewer). They are used far less than in the small development tests, where most comments had at least one.
- High agreement shows the reviewers are consistent, not correct. Both are the same model family.

### 4.2 What moved between v1 and v2

Where the 917 comments that both v1 reviewers agreed on ended up in v2:

| v1 consensus | n | Same label in v2 | Other stance label | Irrelevant | Unresolved | Reviewers disagree |
|---|---:|---:|---:|---:|---:|---:|
| Concern | 197 | 106 | 15 | 49 | 1 | 26 |
| Neutral | 171 | 76 | 25 | 41 | 0 | 29 |
| Benefit | 106 | 67 | 12 | 16 | 0 | 11 |
| Mixed | 60 | 50 | 6 | 2 | 0 | 2 |
| Irrelevant | 383 | 372 | 7 | n/a | 0 | 4 |
| *v1 disagreement* | 97 | n/a | 37 | 40 | 5 | 15 |

- **Of the 534 v1 usable comments**, 299 (56%) have the same stance label in v2, 108 (20%) became agreed Irrelevant, 58 (11%) moved to a different stance label, 1 became Unresolved and 68 (13%) are now reviewer disagreements.
- **The relevance shift hits Concern and Neutral hardest:** 25% of v1 agreed Concern and 24% of v1 agreed Neutral are now Irrelevant, against 15% of Benefit.
- **Mixed is the most stable v1 class** (50 of 60 stay Mixed), and v2 Mixed grows from 60 to 85: 50 stayed, and 35 came from other classes (Concern 9, Neutral 9, Benefit 6, v1 disagreements 11). This matches the two round 2 comments that moved to Mixed during the codebook tests.
- **Irrelevant is stable** (372 of 383 stay Irrelevant).
- **Reading the relevance shift.** A quick informal read of 17 of the 108 shifted comments suggested roughly 5 clearly off-topic or not tied to GenAI by the text, about 10 replies whose link to AI coding depends on the thread, and 2 to 3 probably wrongly Irrelevant. The human audit then judged 5 of the 6 sampled shifted comments relevant (section 4.8), which points the same way as the second and third groups, but 6 comments is a very small sample.

### 4.3 Overall stance

| Measure | v1 sensitivity | v2 main |
|---|---|---|
| Concern | 36.9% (32.9 to 41.1) | 32.4% (28.0 to 37.1) |
| Benefit | 19.9% (16.7 to 23.4) | 21.9% (18.2 to 26.3) |
| Mixed | 11.2% (8.8 to 14.2) | 21.2% (17.5 to 25.5) |
| Neutral | 32.0% (28.2 to 36.1) | 24.4% (20.5 to 28.9) |
| Concern − Benefit, points (comment-level interval) | +17.0 (11.0 to 23.4) | +10.5 (3.2 to 18.0) |
| Concern − Benefit, points (thread-level interval) | +17.0 (5.6 to 28.1) | +10.5 (0.0 to 22.1) |

Shares use 534 comments in v1 and 401 in v2. All intervals above come from the December 5 notebook 04 reruns; do not mix them with older saved intervals.

- Concern exceeds Benefit descriptively in both reference sets; the v2 whole-thread interval touches zero.
- The gap falls from 91 comments (197 − 106) to 42 (130 − 88). The relevance rule and other differences between the two protocols (instructions and reply format) can affect this comparison.
- Mixed and Neutral stay in the denominator but contribute neither to the Concern count nor to the Benefit count; report their shares alongside the contrast.

### 4.4 Stance by topic

![v2: Concern minus Benefit by topic](results/forest_stance_by_topic_v2.png)

Original BERTopic assignments with finalized names. Dark bars show comment-level intervals; light bars show whole-thread intervals. Unassigned is shown as a separate diagnostic group. The v1 sensitivity figure is `results/forest_stance_by_topic.png`.

| Topic | Usable v1 → v2 | % both relevant v1 → v2 | Concern − Benefit v1 [comment CI] | Concern − Benefit v2 [comment CI] | v2 C/B/M/N (%) | v2 reading |
|---|---|---|---|---|---|---|
| AI agents and code comments | 49 → 43 | 87 → 80 | +28.6 [12.2, 44.9] | +32.6 [9.3, 51.2] | 47/14/19/21 | Concern-leaning |
| Claude, Codex and model comparisons | 28 → 26 | 79 → 77 | +25.0 [0.0, 50.0] | +23.1 [-3.8, 50.0] | 38/15/15/31 | inconclusive |
| General AI and coding discussion | 69 → 56 | 69 → 62 | +24.6 [5.8, 44.9] | +17.9 [-1.8, 37.5] | 39/21/27/12 | inconclusive |
| OpenCode and terminal agent tools | 29 → 28 | 91 → 85 | +13.8 [-3.4, 31.0] | +14.3 [-3.6, 32.1] | 21/7/11/61 | inconclusive |
| Code quality, understanding and productivity | 61 → 57 | 77 → 71 | +14.8 [-6.6, 37.7] | +12.3 [-8.8, 31.6] | 35/23/32/11 | inconclusive |
| Pricing, costs and inference economics | 43 → 19 | 88 → 37 | +30.2 [9.3, 51.2] | +10.5 [-26.3, 47.4] | 37/26/0/37 | inconclusive |
| Unassigned | 117 → 70 | 40 → 25 | +18.8 [3.4, 33.3] | +5.7 [-11.4, 24.3] | 33/27/20/20 | diagnostic residual |
| Personal coding model setups and usage | 53 → 38 | 93 → 70 | +3.8 [-7.5, 17.0] | +2.6 [-13.2, 18.4] | 16/13/26/45 | inconclusive |
| Vibe coding and engineering practices | 40 → 31 | 74 → 61 | +2.5 [-20.0, 25.0] | -6.5 [-32.3, 19.4] | 23/29/29/19 | inconclusive |
| Testing and AI agent workflows | 20 → 14 | 79 → 50 | +5.0 [-30.1, 40.0] | not interpreted (<15) | 21/43/14/21 | too few usable (<15) |
| Copilot ads in pull requests | 3 → 6 | 12 → 24 | not interpreted (<15) | not interpreted (<15) | 83/0/0/17 | too few usable (<15) |
| Personal projects and development experiences | 10 → 6 | 42 → 31 | not interpreted (<15) | not interpreted (<15) | 0/33/33/33 | too few usable (<15) |
| Programming learning and work | 7 → 5 | 18 → 13 | not interpreted (<15) | not interpreted (<15) | 20/80/0/0 | too few usable (<15) |
| Honesty and good faith in discussion | 3 → 2 | 9 → 9 | not interpreted (<15) | not interpreted (<15) | 0/50/0/50 | too few usable (<15) |
| Company and consumer behavior | 2 → 0 | 6 → 0 | not interpreted (<15) | not interpreted (<15) | n/a | no usable comments |

- **Discovered topics:** nine meet the support threshold in v1 and eight in v2. Three lean Concern at comment level in v1 (General AI, Pricing, Agents), compared with Agents alone in v2. Two are thread-robust in v1 (General AI and Pricing), and none in v2. Unassigned is excluded from these counts.
- **Agents:** v2 Concern minus Benefit is +32.6, with comment interval [9.3, 51.2] and thread interval [-16.7, 48.3]. Its excess over its own-thread baseline is +19.2 points, with paired interval [-27.1, 35.2]. The latter includes zero, so this does not establish an effect specific to the topic.
- **Pricing remains eligible but inconclusive:** 19 usable v2 comments, with a comment interval crossing zero. This is not a failure to meet the support threshold.
- **Topic 12:** all 26 original members remain together under the broader name, but only six have usable v2 stance labels. It is not interpreted for stance.
- **No sufficiently supported topic leans Benefit.** This is weak evidence about the wider population; eight v2 topic intervals are exploratory and unadjusted for multiple comparisons.

**Supplementary regrouping (`review26`).** All 26 Topic 12 comments were reviewed; 12 remain in the narrower Personal projects and applications group, eight move to other topics, and six become context-insufficient. Thus 14 topic IDs change, not all 26. Only this original cluster received a complete manual regrouping, so it is supplementary rather than the main analysis. Agents changes from +32.6 to +28.9 points under v2 labels; it remains comment-level Concern-leaning, and no discovered topic is thread-robust in either original or regrouped v2 results. Topic 12 then has only one usable v2 label. Both label versions and matching intervals are in [the supplementary comparison](results/topic_refinement/README.md).

**Automatic Unassigned experiment.** Seventeen embedding-based candidates are recorded separately. They are not validated and are not applied to the main or `review26` analysis; under this preview, General AI meets both interval criteria. This illustrates assignment sensitivity, not an established new finding.

### 4.4b Topic-name check

The 14 LLM-drafted topic names had not been read against the comments by anyone, so the team checked them (notebook 06). The topic model and the names do not depend on the stance labels, so the check applies to both v1 and v2. Three reviewers each took five topics. For each topic they read 8 comments: the 2 representative comments, 3 random comments from the v2 usable set (the comments behind the stance numbers) and 3 random comments from the whole topic. Four key topics (Agents, Pricing, General AI, Code quality) also had a second reader with 5 further comments. Reviewers saw no stance labels. Unassigned has no name; 8 of its comments were skimmed.

**Results (14 topics, 112 primary ratings):** 60 comments fit the name (54%), 39 fit partly (35%) and 13 did not (12%). Only two topics were real mismatches: *Consumer choice and regulation* (1 of 8 fit; regulation barely appears) and *Testing and AI-generated tests* (4 of 8 did not fit; about half the comments are about agent setup and time saved). Most other flags were names that were related but imprecise. By the preset rule (at least 6 of 8 fit and no rename verdict), 3 topics were kept and 11 went to discussion, mainly because "partly" counted as not fitting.

| Topic | Final name | Previous name | Fit (yes / partly / no of 8) | Why |
|---|---|---|---|---|
| 0 | General AI and coding discussion | (unchanged) | 6 / 2 / 0 | Broad by design; spread across threads |
| 1 | Code quality, understanding and productivity | Code understanding and productivity | 4 / 4 / 0 | Comments also cover quality and maintainability |
| 2 | AI agents and code comments | Agents and code comments | 5 / 3 / 0 | Clearer when the name stands alone in plots |
| 3 | Personal coding model setups and usage | Local coding model setups | 5 / 2 / 1 | Some comments are about usage or cloud models; 88% from one thread |
| 4 | Pricing, costs and inference economics | (unchanged) | 6 / 1 / 1 | Kept; almost half from one thread |
| 5 | Vibe coding and engineering practices | Vibe coding vs. software engineering | 4 / 4 / 0 | "vs." overstated a contrast |
| 6 | Programming learning and work | Learning to program and careers | 4 / 4 / 0 | Old name too narrow |
| 7 | Claude, Codex and model comparisons | (unchanged) | 7 / 1 / 0 | Umbrella for named tools and models |
| 8 | OpenCode and terminal agent tools | (unchanged) | 5 / 3 / 0 | Kept; 68% from one thread |
| 9 | Honesty and good faith in discussion | (unchanged) | 3 / 4 / 1 | Kept; also tone, bots and source bias; only 2 usable comments |
| 10 | Company and consumer behavior | Consumer choice and regulation | 1 / 1 / 6 | Old name did not match the comments |
| 11 | Testing and AI agent workflows | Testing and AI-generated tests | 3 / 1 / 4 | Topic covers agent setup as well as tests |
| 12 | Personal projects and development experiences | Miscellaneous | 3 / 5 / 0 | Broader name suits all 26 comments kept together |
| 13 | Copilot ads in pull requests | (unchanged) | 4 / 4 / 0 | Kept; 92% from one thread |

**Caveats**
- **Name fit differs between the two sampling sources for three topics that carry results.** Each reviewer's 8 comments came from two sources: 3 drawn from the v2 usable pool and 5 from other draws (2 representative comments plus random comments from the whole topic). For Agents, Personal coding model setups and OpenCode, 1 of the 3 usable-pool draws fit the name, against 4 of the 5 other draws. These are sampling sources, not usable versus non-usable comments: the other draws can also be usable (for Agents, all eight reviewed comments are usable), so the check cannot show that usable comments fit worse. With 3 and 5 comments the difference is weak evidence. Agents is the one topic that leans Concern, so its name may describe the topic's core better than some of the comments behind its stance numbers.
- **Several topics come mostly from one thread** (Copilot ads 92%, local setups 88%, OpenCode 68%, Agents 54%), so those names partly describe one thread.
- **Unassigned** (8 comments skimmed) spans several themes and shows no single missing topic.
- **The check validates names, not cluster membership,** and it rests on 8 comments per topic read by the people who proposed the new names.

Files: `results/topic_check/` (`topic_check_summary.csv`, `topic_names_decisions.csv`, the filled sheets); original names in `results/topic_names_original.csv`.

### 4.5 Threads

- Concern minus Benefit by thread ranges from −22.2 to +69.2 in v1 and from −19.6 to +76.9 in v2. It is positive in 9 of 12 threads in both (median 22.9 in v1, 9.5 in v2).
- The relevant share per thread ranges from 15% to 81% in v1 and from 16% to 63% in v2.
- The Neutral-heavy thread `g_1a3767a5c681` flips from +4.2 to −2.2.
- Thread differences remain large, so thread-level intervals stay wide.

### 4.6 Off-the-shelf sentiment tools vs. reviewer labels

Scored against the usable comments (n = 534 in v1, 401 in v2), so every number is agreement with the reviewers' consensus. Intervals overlap for every method between v1 and v2.

| Method | Accuracy v1 → v2 | Macro-F1 v1 → v2 | v2 F1: Concern / Benefit / Mixed / Neutral |
|---|---|---|---|
| Majority class (always Concern) | 0.369 → 0.324 | 0.135 → 0.122 | 0.49 / 0.00 / 0.00 / 0.00 |
| VADER (±0.05) | 0.311 → 0.292 | 0.238 → 0.221 | 0.32 / 0.37 / 0.00 / 0.19 |
| GoEmotions (τ = 0.3) | 0.408 → 0.332 | 0.326 → 0.284 | 0.28 / 0.41 / 0.07 / 0.39 |
| Embeddings + LR (4-fold grouped CV) | 0.483 → 0.441 | 0.447 → 0.421 | 0.58 / 0.25 / 0.30 / 0.55 |
| Embeddings + LR (leave-one-thread-out) | 0.483 → 0.451 | 0.438 → 0.431 | 0.58 / 0.26 / 0.36 / 0.53 |

- **The ranking is the same.** The supervised model beats GoEmotions, which beats VADER. VADER's accuracy is below the majority class in both (0.292 vs. 0.324 in v2), but its macro-F1 stays above it.
- **GoEmotions drops the most.** In v2 its accuracy (0.332, interval 0.289 to 0.377) is no better than always predicting Concern, and its Neutral F1 falls from 0.49 to 0.39. Neutral is now a smaller class (98 comments vs. 171).
- **Mixed is still hard to recover.** VADER cannot produce it, and GoEmotions reaches about 0.07 F1. The supervised model reaches 0.30 to 0.36 in v2, about the same as in v1, even though Mixed is now 85 comments.
- **The supervised model gains about the same over the majority baseline** (+0.12 to +0.13 in v2, +0.11 in v1).
- We have not yet examined which comments each method gets wrong, so we cannot say why they fail. Wording-versus-stance mismatch is the plausible explanation, but it is untested here.

### 4.7 Sensitivity to the Review flag

Stance counts among usable comments, with and without comments the reviewers flagged for Review:

| | All usable (401) | Without comments flagged by both (293) | Without comments flagged by either (222) |
|---|---|---|---|
| Benefit | 21.9% | 21.8% | 23.0% |
| Concern | 32.4% | 33.8% | 32.9% |
| Mixed | 21.2% | 21.8% | 22.5% |
| Neutral | 24.4% | 22.5% | 21.6% |

The class shares barely move when flagged comments are dropped, so the flagged comments do not drive the result, including the larger Mixed share.

### 4.8 Human audit of the v2 labels

**Design.** 40 comments drawn from the 968 comments that were not used to build the codebook, in seven mutually exclusive groups (relevance shift 6, boundary 5, Mixed 9, Concern 6, Benefit 6, Neutral 5, other Irrelevant 3), with a fixed seed and sampling fractions and weights recorded in `results/human_audit/audit_strata.csv`. Three team members labeled blind with the frozen codebook, two per comment (pairs split by hand: 13, 14 and 13 comments per pair; every comment got exactly two labelers). The 20 comments where the pair disagreed were settled together by applying the codebook wording. A human label counts as matching if it equals either LLM reviewer's label. Full details: `audit_summary_report.md`.

**Humans among themselves (before adjudication)**

| Pair | Comments | Agree on 6 labels | Kappa | Agree on relevance |
|---|---:|---:|---:|---:|
| Mengyuan–Ran | 13 | 0.46 | 0.33 | 0.85 |
| Mengyuan–tiantian | 14 | 0.50 | 0.32 | 0.93 |
| Ran–tiantian | 13 | 0.54 | 0.36 | 0.69 |

20 of the 40 comments were disputed, spread evenly over the pairs. 17 of the 20 involved Neutral (Benefit vs. Neutral 6, Irrelevant vs. Neutral 6, Concern vs. Neutral 3, Mixed vs. Neutral 2). On the same 40 comments the LLM reviewers agreed on at least 35, so LLM agreement overstates how clearly people can apply the labels.

**Humans vs. the LLM reviewers (after adjudication)**

| Group | Comments | Matches either reviewer | Humans call it relevant |
|---|---:|---:|---:|
| relevance_shift | 6 | 1 | 5 |
| boundary | 5 | 4 | 4 |
| mixed | 9 | 6 | 9 |
| concern | 6 | 5 | 5 |
| benefit | 6 | 4 | 6 |
| neutral | 5 | 5 | 5 |
| irrelevant_other | 3 | 2 | 1 |
| **All (unweighted)** | **40** | **27 (0.675)** | |

Matching reviewer A: 26 of 40; reviewer B: 24 of 40. The weighted estimate is 0.68 (95% stratified-bootstrap interval 0.41 to 0.87). One group, other Irrelevant, is 42.5% of the frame but only 3 of its comments were drawn (sampling fraction 0.007, weight 137), so those 3 comments alone can move the estimate anywhere between 0.40 (none match) and 0.82 (all match). This 0.40 to 0.82 is a sensitivity range, with the other groups held at their observed results, not a confidence interval. Report the per-group numbers first, and do not read the weighted estimate as corpus agreement. The unweighted number is not corpus accuracy.

**Groups and weights.** The frame is the 968 comments not used to build the codebook. The sampling fraction is n/N (number drawn over group size in the frame). Each sampled comment is weighted by N/n, the inverse of its group's sampling fraction (`results/human_audit/audit_strata.csv`, column `sampling_prob`):

| Group | Size in the frame (N) | Drawn (n) | Sampling fraction (n/N) | Weight (N/n) | Share of the frame |
|---|---:|---:|---:|---:|---:|
| relevance_shift | 104 | 6 | 0.058 | 17.3 | 10.7% |
| boundary | 85 | 5 | 0.059 | 17.0 | 8.8% |
| mixed | 65 | 9 | 0.139 | 7.2 | 6.7% |
| concern | 125 | 6 | 0.048 | 20.8 | 12.9% |
| benefit | 83 | 6 | 0.072 | 13.8 | 8.6% |
| neutral | 95 | 5 | 0.053 | 19.0 | 9.8% |
| irrelevant_other | 411 | 3 | 0.007 | 137.0 | 42.5% |
| **Total** | **968** | **40** | | | |

**Final human labels (after adjudication):** Neutral 14, Mixed 8, Benefit 7, Concern 6, Irrelevant 5, Unresolved 0 (of 40).

**Where the humans and the LLM reviewers differ.** 13 comments match neither reviewer (14 differ from reviewer A):

| Kind | Comments (vs. reviewer A) | Detail |
|---|---:|---|
| Humans: relevant; reviewers: Irrelevant | 6 | Humans labeled 4 Neutral and 2 Mixed; 5 are in the relevance-shift group |
| Humans: Irrelevant; reviewers: relevant | 2 | Reviewer A called one Concern and one Neutral; reviewer B agreed on the Concern one and called the other Irrelevant |
| Stance disagreement | 6 | In 5, the reviewers saw more substance than the humans (Mixed vs. Benefit 2, Benefit vs. Neutral 2, Mixed vs. Neutral 1); in 1, humans saw a benefit where the reviewers saw none |

- **Relevance:** humans were less strict than the v2 rule. They called 5 of 6 relevance-shift comments relevant (Wilson interval 44% to 97%), and 6 of the 9 comments both v2 reviewers labeled Irrelevant. The table above shows the comments where relevance differed.
- **Stance:** the reviewers confirmed all 5 Neutral comments and 5 of 6 Concern comments. The stance disagreements are in the table above; in most the reviewers saw more substance than the humans, which is the G2 ambiguity in `codebook/known_ambiguities.md`.
- **Reviewer A vs. B:** in the boundary group, humans sided with A on 3 comments and with B on 1, consistent with A being more inclusive on relevance (counts are tiny).
- **Unresolved** was not used in any final human label.

## 5. Interpretation so far

**What holds under both label sets:** Concern outweighs Benefit overall; no topic leans Benefit; agents and code comments is the most consistently Concern-leaning topic; thread differences are large; sentiment tools do not recover the reviewer labels, and a supervised model on embeddings does better but still modestly (macro-F1 about 0.42 to 0.45).

**What changed:** the usable reference set shrank; the overall Concern-minus-Benefit gap weakened from +17.0 to +10.5 and the v2 thread interval touches zero; Mixed increased; the two v1 thread-robust discovered-topic findings are absent in v2. Pricing remains eligible for analysis but inconclusive. Renaming alone changes none of these point estimates.

**What the audit adds:** the human judgments suggest that the strict v2 relevance rule can exclude relevant comments (5 of 6 sampled relevance-shift comments were judged relevant). That small group cannot establish the true usable-set size. The 401 and 534 counts are outputs of different operational schemes, not lower/upper bounds. Use v2 as the main result and v1 as sensitivity analysis. Human agreement of 46%–54% and LLM agreement of 91.4% describe consistency under different conditions, not classification accuracy.

## 6. Limitations of this version

- **Labels come mostly from LLM reviewers.** Both are the same model family, so they may share errors. κ = 0.87 shows consistency, not accuracy. The human audit (4.8) is only 40 comments in groups of 3 to 9, the humans wrote the codebook and settled the 20 disputes by applying it, so it is not an independent measure of accuracy.
- **Relevance judged from the comment text alone.** Replies whose link to AI coding depends on the thread are likely to be Irrelevant. This is a deliberate rule with a measurable cost (108 comments).
- **Codebook built on little data.** 28 development comments, then tests on 8 and 18 more, with two runs of the same model each time. The Mixed boundary moved between v1.1 and v1.2 on two comments, and v1.2 treats general but meaningful statements as substantive. That reading was accepted for time reasons, and it roughly doubled Mixed.
- **The Review flag is used on 47% of comments**, and qualifiers on about a fifth, so neither is a clean signal. Treat qualifier analysis as exploratory.
- **The codebook was tested on a different model from the one that applied it.** The tests used Opus 5.5 Medium, and the relabel used Sonnet 5.5 (the same model as v1). The v1-to-v2 change reflects the codebook and the new protocol, not a change of model, but the test results may not transfer exactly to the model that did the relabel.
- **Low human agreement.** Pairs agree on 46% to 54% of audit comments (kappa 0.32 to 0.36, 13 to 14 comments per pair), so a single human label is itself uncertain, and the audit's comparison with the LLM reviewers uses adjudicated labels.
- **Humans may infer relevance from context.** They know the project is about AI coding and may read a reply as part of that discussion, which is the inference the v2 relevance rule tells reviewers not to make.
- **The audit's weighted estimate depends on one group.** Other Irrelevant is 42.5% of the frame but only 3 of its comments were drawn (sampling fraction 0.007), so per-group results come first. The 0.40 to 0.82 range is a sensitivity range, not a confidence interval.
- **Small, hand-picked sample.** 12 threads, so results do not generalize to Hacker News, developers, or the year. Thread-level intervals rest on 12 clusters.
- **Stance uses a subset.** 401 of 1,014 comments (39.5%) in v2. The rest are 520 agreed Irrelevant, 87 disagreements and 6 agreed Unresolved. Disagreements are probably the harder cases, so the subset is easier than the full corpus.
- **Small counts per topic.** The eight interpretable discovered topics have 19–57 usable v2 comments; Unassigned has 70 and is separate. Other topics have 14 or fewer. Intervals are wide.
- **Topic assignments remain unsupervised and imperfect.** Names have been reviewed, but renaming does not validate cluster membership. About a third of comments are Unassigned; several topics are dominated by one thread. The targeted `review26` regrouping is supplementary because other clusters were not subjected to the same complete manual reassignment.
- **Not yet examined:** baseline error patterns, quoted text kept inline (about 11% of comments), sarcasm, missing thread context, and any time trend.

## 7. Next steps

1. Update the final paper and presentation from this report: original topic assignments with v2 stance labels as the main analysis, v1 stance sensitivity, `review26` as a supplement, and automatic Unassigned candidates only as an appendix experiment.
2. Larger audits, broader clustering grids and a second model family remain future work; no extra annotation round is needed for this topic-name update.

## Appendix: run details

- **Codebooks:** `codebook/codebook_v1.1_frozen.md` (SHA-256 `53b6d8e9b9a5d7a3670c5ee3552178f75ffde0f75d9b821c6fd407717bbd0d8e`) and `codebook/codebook_v1.2_frozen.md` (SHA-256 `a5ecccadae7d317cfa37aae26cbe42fe08c2fb1426e3c45bb554b019fd4638b9`). Tests used Opus 5.5 Medium, 2026-11-16 (round 2) and 2026-11-20 (validation). Git tags mark the frozen codebooks and the v2 results.
- **v1 labels:** Claude Sonnet 5.5, medium effort, two separate fresh chats, 2026-10-22; instruction hash `c7b5cb6f61`; batch size 50; shuffle seed 11.
- **v2 labels:** Claude Sonnet 5.5, medium effort, two separate fresh chats, 2026-11-21. The saved metadata files first recorded Opus 5.5 because of an unedited default placeholder in the 02c config cell, and they were corrected afterwards (no labels or results changed). Batch size 50, 21 batches per reviewer, same comment order as v1; prompt-header hash is in the config file.
- **Human audit:** seed 2026; 40 comments from a frame of 968; three labelers, two per comment (hand-made pairs); 20 disputes adjudicated; files in `results/human_audit/` (`audit_summary.json`, `audit_strata.csv`, `audit_adjudication.csv`, `sheets/`, `filled/`); the LLM labels and discrepancies are in the private files `audit_sample_private.csv` and `audit_discrepancies_private.csv`.
- **Development comments:** 46 in total (round 1: 28, round 2: 8, round 3: 10 Neutral candidates), listed in `results/mixed_dev/dev_ids_private.csv`; excluded from the human audit.
- **Analysis settings:** notebooks 03 and 04 with `LABELS_FILE = "labels_all_v2.csv"` and `OUT_SUFFIX = "_v2"`; the v1 outputs are the unsuffixed files. Bootstrap B = 2000.
- **Source files (v2):** `labels_summary_v2.json`, `labels_all_v2.csv`, `label_transitions_v1_v2.csv`, `label_sensitivity_v2.csv`, `label_sensitivity_v2_flagboth.csv`, `relevance_shift_v1_v2.csv`, `stance_by_topic_v2.csv`, `stance_overall_v2.csv`, `stance_by_thread_v2.csv`, `sentiment_metrics_v2.csv`, `sentiment_config_v2.json`, `forest_stance_by_topic_v2.png`.
- **Source files (v1):** `labels_summary.json`, `stance_by_topic.csv`, `stance_overall.csv`, `stance_by_thread.csv`, `sentiment_metrics.csv`, `forest_stance_by_topic.png`.
- **Topic-name application and stance reruns (December 5):** decisions in `results/topic_check/topic_names_decisions.csv`, original names in `results/topic_names_original.csv`, current names in `results/topic_names.csv`. Notebook 06's apply cell was run without redrawing review items. Notebook 04 was fully rerun separately for v1 and v2; exact inputs/settings are in `stance_config.json` and `stance_config_v2.json`. Supplementary comparisons and provenance are in `results/topic_refinement/`.