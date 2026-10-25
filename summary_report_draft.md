# Summary Report (Draft v1): Developer Concerns and Expectations toward Generative AI

**Dataset:** 1,014 Hacker News comments from 12 threads | **Pipeline:** notebooks 01–04 | **Date:** October 24, 2026

> **Status: first-pass results, not final.** All labels come from LLM reviewers and no human spot check has been done yet. Numbers will change as the analysis is refined. See Section 5 for limitations.

## 1. Summary

- **Reviewers agree closely.** Two blind LLM reviewers agreed on 90.4% of comments (κ = 0.87). Both judged 57.6% of comments relevant to developer work, and 52.7% (534 comments) received the same relevant label from both. Stance results use only those 534 comments.
- **Overall, Concern outweighs Benefit.** Among the 534 agreed-relevant comments, 36.9% are Concern, 19.9% Benefit, 11.2% Mixed and 32.0% Neutral. Concern minus Benefit is +17.0 points (thread-level 95% interval 5.6 to 28.1).
- **Topic models.** BERTopic gives more stable and more distinct topics than LDA but leaves roughly 31–32% of comments unassigned and has lower NPMI coherence. Seven of the 14 topics draw at least 40% of their comments from a single thread.
- **By topic, the lean is Concern, never Benefit.** Pricing and inference costs (+30.2) and agents and code comments (+28.6) lean Concern, and so do the catch-all and unassigned groups. No topic leans Benefit. Most topics are inconclusive, and the leaning topics sit close to what their own threads show overall.
- **Off-the-shelf sentiment tools do poorly** at recovering the reviewers' labels (macro-F1 0.24 for VADER and 0.33 for GoEmotions, against 0.13 for always guessing Concern). A supervised model on embeddings reaches 0.45, which is better but still modest.

## 2. Data and methods

**Data.** A convenience sample of 12 discussion-rich Hacker News threads (33 to 97 comments each), covering searches from October 2025 to October 2026. Text is pseudonymized public text. The unit of analysis is the comment, not the person.

**Labels.** Two blind reviewers (Claude Sonnet 5.5, medium effort, separate fresh chats, labeled 2026-10-22) labeled every comment as Concern, Benefit, Mixed, Neutral or Irrelevant under a strict rule: a comment is relevant only if it ties generative AI to developer work. Because every comment is labeled, no sampling weights or classifier are needed. Stance shares use *agreed-relevant* comments: both reviewers gave the same non-Irrelevant label.

**Topics.** LDA (K = 4, 6, 8, 10) and BERTopic (MiniLM embeddings, UMAP, HDBSCAN, minimum cluster size 10, 15, 20, 25), each with five seeds. The default rule picked, among settings with topic diversity of at least 0.8, the one with the highest NPMI, and fell back to NPMI alone if none qualified. No setting was changed by hand. The final topics use seed 42. Topic names were drafted with an LLM following the naming guidelines in the project README; they are readings of the topics, not validated labels.

**Stance by topic.** For each topic, Concern share minus Benefit share in percentage points, with two 95% bootstrap intervals: one resampling comments, and one resampling whole threads (more honest, since comments in a thread are related, but rough with only 12 threads). A topic is *leaning* if its comment-level interval excludes zero and *thread-robust* if the thread-level interval does too. Topics with fewer than 15 usable comments are not interpreted.

**Sentiment baselines.** Majority class, VADER (±0.05), GoEmotions (threshold 0.3) and logistic regression on embeddings, scored against the reviewers' agreed labels. Settings were fixed in advance. The supervised model is evaluated only on threads held out of training.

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

Overall shares among the 534 agreed-relevant comments (95% Wilson intervals): Concern 36.9% (32.9–41.1), Benefit 19.9% (16.7–23.4), Mixed 11.2% (8.8–14.2), Neutral 32.0% (28.2–36.1). The Concern-minus-Benefit gap of +17.0 points has a comment-level interval of 10.7 to 23.2 and a much wider thread-level interval of 5.6 to 28.1, which still excludes zero. These are shares of comments, not of developers, and high agreement shows the reviewers are consistent, not that they are correct.

### 3.2 Topic models

| Model (setting) | Topics | Unassigned | NPMI | Diversity | Top-word overlap across seeds | ARI across seeds (assigned only) | Mean top-thread share |
|---|---|---|---|---|---|---|---|
| **BERTopic** (min cluster size 25, selected) | 11.8 | 31% | 0.083 | 0.81 | 0.68 | 0.82 | 45% |
| BERTopic (20) | 14.0 | 31% | 0.046 | 0.83 | 0.64 | 0.88 | 47% |
| BERTopic (15) | 17.2 | 31% | 0.012 | 0.84 | 0.57 | 0.86 | 46% |
| BERTopic (10) | 25.0 | 30% | -0.022 | 0.85 | 0.69 | 0.86 | 47% |
| **LDA** (K = 4, selected) | 4.0 | 0% | 0.112 | 0.64 | 0.43 | 0.04 | 18% |
| LDA (K = 10) | 10.0 | 0% | 0.091 | 0.48 | 0.36 | 0.01 | 17% |

*Values are averages over five seeds. Higher is better for NPMI, diversity, overlap and ARI; lower for unassigned share and top-thread share.*

- **BERTopic is far more stable.** Top-word overlap across seeds is 0.68 against 0.43 for LDA, and its cluster assignments agree across seeds (ARI 0.82) while LDA's are close to random (ARI 0.01 to 0.05). BERTopic topics are also more distinct (diversity 0.81 vs. 0.64). No LDA setting reached the 0.8 diversity threshold, so LDA's K = 4 was chosen on NPMI alone and its topics should not be interpreted.
- **BERTopic is not better on coherence.** Its NPMI (0.083) is lower than LDA's (0.112), and both are low in absolute terms. It also leaves about 31% of comments unassigned (328, or 32.3%, in the seed 42 run used below).
- **The selected setting is at the edge of the grid.** BERTopic's NPMI rose steadily with minimum cluster size (−0.022 at 10 to 0.083 at 25), and 25 was the largest value tried. The number of topics varies by seed (11.8 on average at size 25; 14 with seed 42).
- **Topics are thread-dependent.** On average 45% of a BERTopic topic's comments come from a single thread, against 18% for LDA. In the final run, "Local coding model setups" is 88% one thread and "Copilot ads in pull requests" is 92%.

The final BERTopic run has 14 topics (25 to 112 comments each) plus the unassigned group.

### 3.3 Stance by topic

![Concern minus Benefit by topic](results/forest_stance_by_topic.png)

*Dark bars: comment-level 95% intervals. Light bars: thread-level 95% intervals. Dark dots: comment-level interval excludes zero. Numbers in brackets: usable comments. Topics with fewer than 15 are omitted.*

| Topic | Comments | % relevant | Usable | Concern/Benefit/Mixed/Neutral (%) | Concern − Benefit, pts [comment-level 95% CI] | Thread-level 95% CI | Top-thread share | Reading |
|---|---|---|---|---|---|---|---|---|
| Pricing, costs and inference economics | 57 | 88% | 43 | 44/14/0/42 | +30.2 [9.3, 51.2] | [22.2, 57.9] | 56% | **Concern-leaning**, thread-robust |
| Agents and code comments | 61 | 87% | 49 | 37/8/12/43 | +28.6 [12.2, 44.9] | [0.0, 38.3] | 53% | **Concern-leaning**; thread-level interval reaches 0 |
| Claude, Codex and model comparisons | 39 | 79% | 28 | 39/14/4/43 | +25.0 [0.0, 50.0] | [9.4, 44.4] | 25% | Inconclusive. Borderline: comment-level interval reaches 0 |
| General AI and coding discussion | 112 | 69% | 69 | 48/23/16/13 | +24.6 [5.8, 43.5] | [3.2, 49.0] | 22% | **Concern-leaning**, thread-robust. Catch-all topic, not a specific theme |
| Unassigned | 328 | 40% | 117 | 44/25/7/25 | +18.8 [5.1, 32.5] | [1.0, 36.4] | 15% | **Concern-leaning**, thread-robust. Leftover group, not a topic |
| Code understanding and productivity | 87 | 77% | 61 | 44/30/18/8 | +14.8 [-6.6, 36.1] | [-11.1, 63.9] | 36% | Inconclusive |
| OpenCode and terminal agent tools | 34 | 91% | 29 | 21/7/10/62 | +13.8 [-3.4, 31.0] | n/a | 72% | Inconclusive. 62% Neutral (setup talk) |
| Testing and AI-generated tests | 28 | 79% | 20 | 35/30/20/15 | +5.0 [-30.0, 40.0] | [-33.3, 35.0] | 45% | Inconclusive |
| Local coding model setups | 60 | 93% | 53 | 11/8/9/72 | +3.8 [-7.5, 15.1] | n/a | 89% | Inconclusive. 72% Neutral; one thread supplies 89% |
| Vibe coding vs. software engineering | 54 | 74% | 40 | 28/25/25/22 | +2.5 [-20.0, 25.0] | [-14.0, 27.8] | 22% | Inconclusive |
| Miscellaneous | 26 | 42% | 10 | 10/20/10/60 | n/a | n/a | 30% | Too few usable comments (<15) |
| Learning to program and careers | 39 | 18% | 7 | 43/57/0/0 | n/a | n/a | 43% | Too few usable comments (<15) |
| Copilot ads in pull requests | 25 | 12% | 3 | 67/0/0/33 | n/a | n/a | 100% | Too few usable comments (<15) |
| Honesty and good faith in discussion | 33 | 9% | 3 | 0/33/0/67 | n/a | n/a | 33% | Too few usable comments (<15) |
| Consumer choice and regulation | 31 | 6% | 2 | 100/0/0/0 | n/a | n/a | 100% | Too few usable comments (<15) |

*"Usable" = agreed-relevant comments. Top-thread share is the largest thread's share of the topic's usable comments. n/a: too few usable comments, or too few thread resamples with data.*

- **Concern-leaning topics.** Four groups have a comment-level interval that excludes zero: pricing, costs and inference economics (+30.2), agents and code comments (+28.6), general AI and coding discussion (+24.6) and the unassigned group (+18.8). All but agents and code comments are also thread-robust (its thread-level interval reaches 0.0). The last two are a catch-all and a leftover group, so the substantive findings are pricing and agents/code comments.
- **No Benefit-leaning topic.** All ten groups with enough comments have point estimates on the Concern side (+2.5 to +30.2), but six of the ten intervals include zero. Claude/Codex model comparisons is borderline (+25.0, interval 0.0 to 50.0). Absence of a Benefit-leaning topic is weak evidence given 20 to 69 usable comments per topic.
- **Setup-talk topics are mostly Neutral.** Local coding model setups (72% Neutral) and OpenCode and terminal agent tools (62%) mostly describe tools and configurations.
- **Thread effects.** For pricing (29.4) and agents (30.5), the value expected from their own threads is almost the same as the observed lean (+30.2 and +28.6). Their lean may therefore reflect which threads discuss them as much as the topic itself. Between threads, Concern minus Benefit ranges from -22.2 to +69.2 (median 22.9; positive in 9 of 12 threads), and the relevant share ranges from 15% to 81%. The two highest values come from threads with only 12 to 13 usable comments.
- **Five topics have too few usable comments to interpret.** These are mostly low-relevance topics (6% to 42% relevant), such as honesty in discussion and consumer choice.
- **Multiple comparisons.** Ten topics were tested, so about 0.5 intervals would exclude zero by chance alone. Treat single borderline results cautiously.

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
- **GoEmotions is better than VADER** (macro-F1 0.33 vs. 0.24) but nearly misses Mixed (F1 0.06) and is weak on Concern (0.31).
- **The supervised model is best** (macro-F1 0.45, accuracy 0.48) and the result is similar when each thread is held out in turn. It is still weak on Benefit (0.31) and Mixed (0.34).
- We have not yet examined which comments each method gets wrong, so we cannot say why they fail. Plausible explanations, such as analytical wording or positive words in technical text, are untested here.

## 4. Interpretation so far

Comments in this sample voice more concern than benefit, most clearly around pricing and costs and around agents and code comments, but much of that lean tracks the threads the comments come from. Neither generic sentiment tool recovers the reviewer judgments, so the stance analysis depends on the reviewer labels. A supervised model trained on them could support a corpus-wide extension, though at about 48% accuracy it is far from reliable yet.

## 5. Limitations of this version

- **LLM-only labels.** Both reviewers are the same model family with the same prompt, so they may share errors. κ = 0.87 shows consistency, not accuracy. No human check has been done yet.
- **Small, hand-picked sample.** The data is 12 threads, so results do not generalize to Hacker News, to developers, or to the year. Threads differ a lot, and the thread-level intervals rest on only 12 clusters.
- **Subset of comments.** Stance uses 534 of 1,014 comments (52.7%). The other 480 are 383 that both reviewers called Irrelevant and 97 disagreements (50 where both saw relevance but chose different labels, 47 where only one called it Irrelevant). The disagreements are probably the harder cases, so the subset is easier than the full corpus.
- **Small counts per topic.** Interpretable topics have 20 to 69 usable comments (117 for the unassigned group), giving wide intervals. Five of 14 topics have fewer than 15 and are not interpreted.
- **Topic model.** About a third of comments are unassigned. The topic count changes with the seed. The selected setting sits at the edge of the grid. NPMI is low for both models. Only five seeds were run, and LDA topics are unstable.
- **Topic names are LLM-drafted** and not validated.
- **Topics and threads are entangled.** Several topics come mostly from one thread, and the leaning topics are close to their thread baselines, so topic effects cannot be separated from thread effects here.
- **Sentiment evaluation.** The reference set is the easier agreed-relevant subset, comment-resampled intervals treat comments as independent (too narrow), and error patterns have not been examined.
- **Not yet examined:** the effect of quoted text kept inline in about 11% of comments, sarcasm, missing thread context, and any time trend (the dataset has no dates). Hacker News skews towards tech-industry voices.

## 6. Next steps

1. Run the human spot check (about 40 comments per person) and add the agreement with the reviewers.
2. Check every topic name against about 10 comments.
3. Read comments from the leaning topics, and examine the reviewer disagreements and the sentiment-tool errors.
4. Extend the BERTopic grid beyond a minimum cluster size of 25 and test whether the topics stay stable.
5. Consider a second labeling source (different model family or human labels) to reduce shared-bias risk.
6. Decide how to handle thread dependence in the final claims, for example by reporting thread-level intervals as primary.

## Appendix: run details

- Reviewers: Claude Sonnet 5.5, medium effort, two separate fresh chats, 2026-10-22; instruction hash `c7b5cb6f61`; batch size 50; shuffle seed 11.
- Topic models: seeds 42–46, final seed 42; LDA K = 4 and BERTopic min cluster size 25 selected by the default rule (no manual overrides); min_df 3, max_df 0.5; embeddings `all-MiniLM-L6-v2`.
- Software: Python 3.12.5, BERTopic 0.17.4, sentence-transformers 6.2.0, scikit-learn 1.9.1.
- Source files: `labels_summary.json`, `topic_run_config.json`, `topic_model_comparison.csv`, `topics_bertopic_mcs25.csv`, `topic_names.csv`, `stance_by_topic.csv`, `stance_overall.csv`, `stance_by_thread.csv`, `sentiment_metrics.csv`, `forest_stance_by_topic.png`.