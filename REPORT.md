# Developer Stances Toward Generative AI

**Dataset:** 1,014 Hacker News comments from 12 threads | **Pipeline:** notebooks 01–04 | **Date:** October 24, 2026

> **Status: exploratory course results, reviewed October 24, 2026.** All labels are machine generated; the human spot check and topic-name validation have not been completed. Topic assignments and classifier predictions were supplied by Ran. Counts and classification metrics were independently checked; stance intervals and paired method comparisons were recomputed from the saved data. See [the review](docs/REVIEW_2026-10-24.md) for changes and [artifact_manifest.json](results/artifact_manifest.json) for provenance.

## 1. Summary

- **Reviewers agree closely.** Two blind LLM reviewers agreed on 90.4% of comments (κ = 0.87). Both judged 57.6% of comments relevant to developer work, and 52.7% (534 comments) received the same relevant label from both. Stance results use only those 534 comments.
- **Concern is more frequent within the machine-reference subset.** Among the 534 agreed-relevant comments, 36.9% are Concern, 19.9% Benefit, 11.2% Mixed and 32.0% Neutral. Concern minus Benefit is +17.0 points (thread-level 95% interval 5.6 to 28.1).
- **Topic models.** BERTopic gives more stable and more distinct topics than LDA but leaves roughly 31–32% of comments unassigned and has lower NPMI coherence. Seven of the 14 topics draw at least 40% of their comments from a single thread.
- **Supported raw topic gaps are on the Concern side.** Pricing and inference costs (+30.2) and agents and code comments (+28.6) lean Concern, and so do the catch-all and unassigned groups. No sufficiently supported topic has an interval wholly on the Benefit side. Most topics are inconclusive, and the leaning topics sit close to what their own threads show overall.
- **Baselines show different agreement** with the reviewers' labels (macro-F1 0.24 for VADER and 0.33 for GoEmotions, against 0.13 for always guessing Concern). A supervised model on embeddings reaches 0.45, which is better but still modest.

## 2. Data and methods

**Data.** A convenience sample of 12 discussion-rich Hacker News threads (33 to 97 comments each), covering searches from October 2025 to October 2026. Text is pseudonymized public text. The unit of analysis is the comment, not the person.

**Labels.** Two blind reviewers (reported by Ran as Claude Sonnet 5.5, medium effort, separate fresh chats, labeled 2026-10-22) labeled every comment as Concern, Benefit, Mixed, Neutral or Irrelevant under a strict rule: a comment is relevant only if it ties generative AI to developer work. Because every comment is labeled, no sampling weights or classifier are needed. Stance shares use *agreed-relevant* comments: both reviewers gave the same non-Irrelevant label.

**Topics.** LDA (K = 4, 6, 8, 10) and BERTopic (MiniLM embeddings, UMAP, HDBSCAN, minimum cluster size 10, 15, 20, 25), each with five seeds. The default rule picked, among settings with topic diversity of at least 0.8, the one with the highest NPMI, and fell back to NPMI alone if none qualified. No setting was changed by hand. The final topics use seed 42. Full model fitting was not repeated during review; the saved model outputs were inherited from Ran. Topic names were drafted with an LLM following the naming guidelines in the project README; they are readings of the topics, not validated labels.

**Stance by topic.** For each topic, Concern share minus Benefit share in percentage points, with two exploratory 95% resampling intervals: one resampling comments and one resampling whole threads. Both describe sensitivity within this selected sample; neither validates population coverage. Thread intervals retain every nonempty replicate, need not be wider, and are rough with only 12 selected threads. A topic is *leaning* if its comment-level interval excludes zero and *thread-robust* if the thread-level interval does too. Topics with fewer than 15 usable comments are not interpreted.

**Sentiment baselines.** Majority class, VADER (±0.05), GoEmotions (threshold 0.3) and logistic regression on embeddings, scored against the reviewers' agreed labels. Default thresholds are recorded; no independent preregistration record was verified during review. The supervised model is evaluated only on threads held out of training.

## 3. Results

### 3.1 Reviewer labels

| Measure | Value |
|---|---|
| Agreement (5 labels) | 90.4% (917 of 1,014; 97 disagreements) |
| Cohen's κ | 0.870 (95% CI 0.844 to 0.894) |
| Relevance-only κ | 0.90 |
| Both reviewers: relevant | 584 (57.6%) |
| Agreed-relevant (used for stance) | 534 (52.7%) |
| Agreed-relevant by class | Concern 197, Neutral 171, Benefit 106, Mixed 60 |

Overall shares among the 534 agreed-relevant comments (95% Wilson intervals): Concern 36.9% (32.9–41.1), Benefit 19.9% (16.7–23.4), Mixed 11.2% (8.8–14.2), Neutral 32.0% (28.2–36.1). The Concern-minus-Benefit gap of +17.0 points has a comment-level interval of 11.0 to 23.4 and a much wider thread-level interval of 5.6 to 28.1, which still excludes zero. These are shares of comments, not of developers, and high agreement shows the reviewers are consistent, not that they are correct.

### 3.2 Topic models

| Model (setting) | Mean topics | Mean unassigned | Mean NPMI | Mean diversity | Matched top-word overlap | Mean ARI, all comments | Mean top-thread share |
|---|---:|---:|---:|---:|---:|---:|---:|
| BERTopic (25) | 11.8 | 30.8% | 0.083 | 0.808 | 0.677 | 0.619 | 45.4% |
| BERTopic (20) | 14.0 | 30.6% | 0.046 | 0.828 | 0.642 | 0.621 | 47.1% |
| BERTopic (15) | 17.2 | 31.1% | 0.012 | 0.839 | 0.575 | 0.572 | 46.2% |
| BERTopic (10) | 25.0 | 30.1% | -0.022 | 0.853 | 0.692 | 0.603 | 46.8% |
| LDA (4) | 4.0 | 0.0% | 0.112 | 0.640 | 0.428 | 0.045 | 17.5% |
| LDA (10) | 10.0 | 0.0% | 0.091 | 0.484 | 0.357 | 0.013 | 17.4% |

*Values are averages over five seeds. Higher is better for NPMI, diversity, overlap and ARI; lower for unassigned share and top-thread share.*

- **BERTopic has more stable partitions on this sample.** For the selected setting, mean all-comment ARI is 0.619, compared with 0.045 for LDA. BERTopic's additional shared-nonoutlier ARI is 0.824; that conditional value is not directly comparable with LDA's all-comment ARI. All-comment ARI treats outliers as a shared label, while matched word overlap does not penalize unmatched extra topics. Diversity is higher for the selected BERTopic setting (0.808 versus 0.640). LDA's K = 4 was selected using NPMI because no LDA setting met the 0.8 diversity condition; this is an exploratory model-selection rule.

- **BERTopic is not better on coherence.** Its NPMI (0.083) is lower than LDA's (0.112), and both are low in absolute terms. It also leaves about 31% of comments unassigned (328, or 32.3%, in the seed 42 run used below).
- **The selected setting is at the edge of the grid.** BERTopic's NPMI rose steadily with minimum cluster size (−0.022 at 10 to 0.083 at 25), and 25 was the largest value tried. The number of topics varies by seed (11.8 on average at size 25; 14 with seed 42).
- **Topics are thread-dependent.** On average 45% of a BERTopic topic's comments come from a single thread, against 18% for LDA. In the final run, "Local coding model setups" is 88% one thread and "Copilot ads in pull requests" is 92%.

The final BERTopic run has 14 topics (25 to 112 comments each) plus the unassigned group.

### 3.3 Stance by topic

![Concern minus Benefit by topic](results/forest_stance_by_topic.png)

*Dark bars: comment-level 95% intervals. Light bars: thread-level 95% intervals. Dark dots: comment-level interval excludes zero. Numbers in brackets: usable comments. Topics with fewer than 15 are omitted.*

| Topic | Comments | % relevant | Usable | Concern/Benefit/Mixed/Neutral (%) | Concern − Benefit, pts [comment interval] | Thread interval | Topic minus own-thread baseline [paired interval] | Reading |
|---|---:|---:|---:|---|---|---|---|---|
| Consumer choice and regulation | 31 | 6% | 2 | 100/0/0/0 | +100.0 [100.0, 100.0] | n/a | +66.0 n/a | Too few usable comments |
| Copilot ads in pull requests | 25 | 12% | 3 | 67/0/0/33 | +66.7 [0.0, 100.0] | n/a | -3.3 n/a | Too few usable comments |
| Pricing, costs and inference economics | 57 | 88% | 43 | 44/14/0/42 | +30.2 [9.3, 51.2] | [22.2, 60.0] | +0.8 [-15.4, 50.2] | Concern-leaning; both raw intervals exclude zero |
| Agents and code comments | 61 | 87% | 49 | 37/8/12/43 | +28.6 [12.2, 44.9] | [0.0, 38.9] | -2.0 [-20.9, 9.8] | Concern-leaning |
| Claude, Codex and model comparisons | 39 | 79% | 28 | 39/14/4/43 | +25.0 [0.0, 50.0] | [10.0, 43.3] | +7.1 [-12.7, 33.6] | inconclusive |
| General AI and coding discussion | 112 | 69% | 69 | 48/23/16/13 | +24.6 [5.8, 44.9] | [3.5, 49.1] | +6.5 [-8.5, 26.9] | Concern-leaning; both raw intervals exclude zero |
| Unassigned | 328 | 40% | 117 | 44/25/7/25 | +18.8 [3.4, 33.3] | [1.4, 36.4] | +0.1 [-10.0, 13.1] | Concern-leaning; both raw intervals exclude zero; diagnostic group |
| Code understanding and productivity | 87 | 77% | 61 | 44/30/18/8 | +14.8 [-6.6, 37.7] | [-10.8, 65.8] | +1.2 [-21.9, 44.0] | inconclusive |
| OpenCode and terminal agent tools | 34 | 91% | 29 | 21/7/10/62 | +13.8 [-3.4, 31.0] | [0.0, 18.2] | -4.3 [-26.9, -0.8] | inconclusive |
| Testing and AI-generated tests | 28 | 79% | 20 | 35/30/20/15 | +5.0 [-30.1, 40.0] | [-38.5, 38.9] | -6.6 [-45.1, 23.7] | inconclusive |
| Local coding model setups | 60 | 93% | 53 | 11/8/9/72 | +3.8 [-7.5, 17.0] | [0.0, 33.3] | -10.0 [-12.0, 14.5] | inconclusive |
| Vibe coding vs. software engineering | 54 | 74% | 40 | 28/25/25/22 | +2.5 [-20.0, 25.0] | [-13.9, 28.6] | -14.0 [-38.3, 16.1] | inconclusive |
| Miscellaneous | 26 | 42% | 10 | 10/20/10/60 | -10.0 [-40.0, 20.0] | [-50.0, 25.0] | -17.7 [-72.4, 35.4] | Too few usable comments |
| Learning to program and careers | 39 | 18% | 7 | 43/57/0/0 | -14.3 [-71.4, 71.4] | [-100.0, 100.0] | -37.8 [-100.0, 76.9] | Too few usable comments |
| Honesty and good faith in discussion | 33 | 9% | 3 | 0/33/0/67 | -33.3 [-100.0, 0.0] | [-100.0, 0.0] | -39.3 [-79.5, 4.0] | Too few usable comments |

*"Usable" means agreed-relevant comments. All intervals are exploratory resampling intervals, conditional on the stored machine labels and topic assignments. The paired interval resamples the topic and its own-thread baseline together. n/a means fewer than 80% of replicates have comparable support. Rows below 15 usable comments are retained as diagnostics, not interpreted.*

- **Discovered topics and leftover comments are counted separately.** Of 14 discovered topics, nine have at least 15 usable comments. Three have a comment interval wholly above zero: pricing/costs, agents/code comments, and general discussion. Pricing and general discussion also have raw thread intervals above zero. Unassigned has a positive raw gap but is a separate diagnostic group, not a discovered topic.
- **A raw positive gap does not establish a topic effect.** Pricing has a gap of +30.2 points but an own-thread baseline of +29.4, a difference of only +0.8. Its paired interval includes zero. General discussion and Unassigned also have paired intervals including zero. Their positive raw gaps can reflect the threads contributing their comments.
- **No robust Benefit prevalence claim is supported.** No sufficiently supported topic has a wholly negative raw interval. This does not establish that the selected communities lack positive views; rare topics, excluded disagreements and topic construction affect the comparison.
- **Some topics are mostly technical setup discussion.** Local models are 72% Neutral and terminal tools 62% Neutral among usable comments. Five discovered topics have fewer than 15 usable comments and are not interpreted.
- **Multiple comparisons.** Nine discovered topics meet the support threshold, plus the separately reported Unassigned group. These are unadjusted exploratory intervals; individual borderline results should not be treated as confirmed discoveries.

### 3.4 Off-the-shelf sentiment tools vs. reviewer labels

Scored on the 534 agreed-relevant comments, so every number is agreement with the reviewers' consensus.

| Method | Accuracy [95% CI] | Macro-F1 [95% CI] | F1: Concern / Benefit / Mixed / Neutral |
|---|---|---|---|
| Majority class (always Concern) | 0.37 [0.33, 0.41] | 0.13 [0.12, 0.14] | 0.54 / 0.00 / 0.00 / 0.00 |
| VADER (±0.05) | 0.31 [0.27, 0.35] | 0.24 [0.21, 0.27] | 0.37 / 0.35 / 0.00 / 0.23 |
| GoEmotions (τ = 0.3) | 0.41 [0.37, 0.45] | 0.33 [0.29, 0.36] | 0.31 / 0.44 / 0.06 / 0.49 |
| Embeddings + logistic regression (4-fold, grouped by thread) | 0.48 [0.44, 0.52] | 0.45 [0.40, 0.49] | 0.50 / 0.31 / 0.34 / 0.64 |
| Embeddings + logistic regression (leave-one-thread-out) | 0.48 [0.44, 0.52] | 0.44 [0.40, 0.48] | 0.51 / 0.30 / 0.29 / 0.66 |

- **VADER does worse than guessing the majority class on accuracy** (0.31 vs. 0.37), and it never predicts Mixed. On macro-F1 it beats the majority baseline.
- **GoEmotions has higher observed Macro-F1 than VADER** (0.33 vs. 0.24) but nearly misses Mixed (F1 0.06) and is weak on Concern (0.31).
- **The supervised model has the highest observed scores** (Macro-F1 0.45, accuracy 0.48) and the result is similar when each thread is held out in turn. It is still weak on Benefit (0.31) and Mixed (0.34).
- We have not yet examined which comments each method gets wrong, so we cannot say why they fail. Plausible explanations, such as analytical wording or positive words in technical text, are untested here.

### 3.5 Paired whole-thread method comparison

The same held-out predictions are compared using 2,000 resamples of the 12 threads, seed 20261024. This accounts for pairing between methods and explores thread dependence; the models are not refit within bootstrap replicates.

- Supervised grouped CV minus GoEmotions, accuracy: 95% resampling interval [-0.029, 0.168].
- Supervised grouped CV minus GoEmotions, macro_f1: 95% resampling interval [0.017, 0.201].

Macro-F1 and accuracy support different statements: the Macro-F1 difference stays positive under this sensitivity check, whereas the accuracy difference includes zero. These intervals remain conditional on the selected comments and machine reference labels. See `results/paired_method_comparisons.csv`.

## 4. Interpretation so far

Within the 534 agreed-relevant comments, the stored machine labels assign more Concern than Benefit. Pricing and agents/code-comment discussions have positive raw gaps, but comparison with their own threads does not establish a separate topic effect. Generic sentiment tools reproduce the machine reference labels less closely than the task-specific baseline on Macro-F1. None of these results establishes human-validated classification accuracy, population stance prevalence, or actual effects on productivity or employment.

## 5. Limitations of this version

- **LLM-only labels.** Both reviewers are the same model family with the same prompt, so they may share errors. κ = 0.87 shows consistency, not accuracy. No human check has been done yet.
- **Small, hand-picked sample.** The data is 12 threads, so results do not generalize to Hacker News, to developers, or to the year. Threads differ a lot, and the thread-level intervals rest on only 12 clusters.
- **Subset of comments.** Stance uses 534 of 1,014 comments (52.7%). The other 480 are 383 that both reviewers called Irrelevant and 97 disagreements (50 where both saw relevance but chose different labels, 47 where only one called it Irrelevant). The disagreements are probably the harder cases, so the subset is easier than the full corpus.
- **Small counts per topic.** Interpretable topics have 20 to 69 usable comments (117 for the unassigned group), giving wide intervals. Five of 14 topics have fewer than 15 and are not interpreted.
- **Topic model.** About a third of comments are unassigned. The topic count changes with the seed. The selected setting sits at the edge of the grid. NPMI is low for both models. Only five seeds were run, and LDA topics are unstable.
- **Topic names are LLM-drafted** and human validation has not been recorded.
- **Topics and threads are entangled.** Several topics come mostly from one thread, and the leaning topics are close to their thread baselines, so topic effects cannot be separated from thread effects here.
- **Sentiment evaluation.** The reference set is the selected agreed-relevant subset. The main metric intervals resample comments and ignore thread dependence; a separate paired whole-thread sensitivity comparison is now included. Neither procedure measures machine-label error. Error examples have been printed, but not systematically audited.
- **Not yet examined:** the effect of quoted text kept inline in about 11% of comments, sarcasm, missing thread context, and any time trend (the dataset has no dates). Hacker News skews towards tech-industry voices.

## 6. Next steps

1. Run the human spot check (about 40 comments per person) and add the agreement with the reviewers.
2. Check every topic name against about 10 comments.
3. Read comments from the leaning topics, and examine the reviewer disagreements and the sentiment-tool errors.
4. Extend the BERTopic grid beyond a minimum cluster size of 25 and test whether the topics stay stable.
5. Consider a second labeling source (different model family or human labels) to reduce shared-bias risk.
6. Decide how to handle thread dependence in the final claims, for example by reporting thread-level intervals as primary.

## Appendix: run details

- Reviewers, as reported by Ran: Claude Sonnet 5.5, medium effort, two separate fresh chats, 2026-10-22. Exact provider model identity and full chat context were not independently verified; instruction hash `c7b5cb6f61`; batch size 50; shuffle seed 11.
- Topic models: seeds 42–46, final seed 42; LDA K = 4 and BERTopic min cluster size 25 selected by the default rule (no manual overrides); min_df 3, max_df 0.5; embeddings `all-MiniLM-L6-v2`.
- Original software versions recorded by Ran: Python 3.12.5, BERTopic 0.17.4, sentence-transformers 6.2.0, scikit-learn 1.9.1.
- Source files: `labels_summary.json`, `topic_run_config.json`, `topic_model_comparison.csv`, `topics_bertopic_mcs25.csv`, `topic_names.csv`, `stance_by_topic.csv`, `stance_overall.csv`, `stance_by_thread.csv`, `sentiment_metrics.csv`, `forest_stance_by_topic.png`.
## Reproduction after review

Run notebook 04 to reproduce the current stance statistics and plot; its random streams are independent of cell execution history. Run the last paired-comparison cell of notebook 03 to reproduce the saved-prediction method comparison without fitting a model. The original topic fits, embeddings, GoEmotions scores and classifier predictions have been retained and checked for joins and consistency rather than re-inferred during this review. Model revisions of inherited caches remain unknown and are marked explicitly in cache sidecars.
