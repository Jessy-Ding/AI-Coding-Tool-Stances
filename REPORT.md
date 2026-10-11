# Developer Concerns and Benefits in AI Coding Discussions

**Exploratory report for the Practical NLP course project**  
**Report date:** October 10, 2026  
**Analysis input:** [`data/comments.csv`](data/comments.csv)

## Summary

This experiment asks whether a fixed collection of public technical discussions can support an NLP project about generative AI in developer work. We analyze **1,014 cleaned Hacker News comments from 12 discussion threads**, compare two topic modeling approaches, and examine whether general sentiment and emotion tools can approximate judgments about AI's benefits and concerns.

The pipeline completed successfully. BERTopic produced **15 topics with seed 42 and 13 with seed 43**, with mean topic coherence of **0.476**, compared with **0.431** for the strongest LDA configuration by mean coherence, K = 6. However, BERTopic left **23.1–25.7%** of comments outside its clusters. Some clusters describe useful technical themes; others capture tangential conversations or one particular thread.

VADER mapped **65.3%** of all comments to Benefit through a positive-sentiment rule. This does **not** establish that 65.3% of participants support AI. In a small comparison against machine reference labels, VADER and the GoEmotions mapping each matched **9 of 27 comments (33.3%)**, with Macro-F1 scores of **0.269** and **0.173**, respectively. The two methods agreed with each other on only **6 of those 27 comments**.

**The direction is feasible for a course project, especially for exploring topics and analyzing method limitations. The current experiment does not establish a reliable estimate of developers' attitudes.** The shared data can support other methods; this pipeline is one completed exploratory approach.

## 1. Introduction and motivation

Generative AI tools can assist with writing code, understanding unfamiliar codebases, prototyping, and testing. Discussions about these tools also raise questions about correctness, maintenance, costs, skill development, and employment. Our motivation is to examine how these issues appear in technical discussions, rather than treating every positive or negative sentence as a clear opinion about AI.

For example, a person can describe an assistant's productivity benefits while expressing concern about reviewing its output. A single positive/negative score can hide this combination. A technical explanation of local model requirements may also be relevant without expressing an attitude.

We investigate three questions:

1. **Topic discovery:** What recurring subjects emerge from the discussion text?
2. **Method comparison:** How do word-count topics from LDA compare with embedding-based topics from BERTopic?
3. **Task alignment:** How closely do sentiment and emotion mappings agree with machine judgments about benefits, concerns, mixed views, and neutral technical discussion?

The unit of analysis is a **comment**, not a person. We cannot verify that every participant is a professional developer, determine the number of unique authors, or generalize these discussions to all software engineers.

## 2. Background on the methods

LDA represents documents as mixtures of topics and topics as distributions over words. It provides a classical approach to discovering recurring word patterns. See [Blei, Ng, and Jordan's LDA paper](https://www.jmlr.org/papers/v3/blei03a.html).

BERTopic groups document embeddings and uses class-based TF-IDF to identify words that describe each cluster. This allows the grouping stage to use information beyond individual word counts. See the [BERTopic documentation](https://maartengr.github.io/BERTopic/index.html).

VADER uses a sentiment lexicon and language rules. GoEmotions provides a different starting point: the pretrained RoBERTa checkpoint used here predicts multiple emotions. Neither tool was trained in this project to classify concerns and benefits about developer use of AI. See the [VADER repository](https://github.com/cjhutto/vaderSentiment) and [SamLowe model card](https://huggingface.co/SamLowe/roberta-base-go_emotions).

Our experiment applies these existing techniques and studies their fit to this task. We do not train a new sentiment or emotion model.

## 3. Dataset

### 3.1 Source and sampling

The source is public Hacker News discussion text. The thread-search window was **October 9, 2025 inclusive to October 9, 2026 exclusive**, using the America/Los_Angeles timezone. Search terms included `AI coding`, `coding assistant`, `AI programmer`, `LLM code`, `vibe coding`, and `Copilot`.

The snapshot is a convenience sample of **12 discussion-rich threads**, with at most the newest 100 candidate comments considered per thread. The shared analysis starts from the fixed cleaned CSV. No data collection or API client code is included.

This sampling favors active discussions and newer replies within selected threads. It is not a random sample of Hacker News, developers, or the full year's conversation. Exact comment timestamps are not retained, so the search window should not be interpreted as a verified date range for every individual comment.

### 3.2 Shared fields and cleaning

| Field | Meaning | Use |
|---|---|---|
| `doc_id` | Random local document key; not a platform or user ID | Join comments to predictions |
| `thread_group` | Random local discussion-group key | Track thread concentration and sample across threads |
| `text` | Cleaned comment body | Input for NLP methods |

User identifiers, source links, exact timestamps, and raw code blocks are excluded from the shared data. Detected contact details, identifying spans, and similar material have been masked. The natural-language text retains case, punctuation, and negation so sentiment and embedding methods can use them.

Removing identifiers reduces exposure, but distinctive public text can still be recognizable or searchable. The data is **pseudonymized, not guaranteed anonymous**.

### 3.3 Data profile

| Measure | Result |
|---|---:|
| Cleaned comments | 1,014 |
| Discussion groups | 12 |
| Comments per group | 33–97 |
| Minimum comment length | 10 words |
| 25th percentile length | 26 words |
| Median length | 50 words |
| 75th percentile length | 88 words |
| 95th percentile length | 219 words |
| Maximum length | 1,048 words |
| Duplicate normalized comment texts | 0 |
| Topic-model vocabulary | 2,119 terms |

Source details are in [`dataset_info.json`](data/dataset_info.json); computed counts are in [`data_profile.json`](results/data_profile.json).

## 4. Experimental workflow

The analysis has two branches:

1. **All 1,014 comments:** run VADER; build a word-count matrix; fit LDA and BERTopic; evaluate topic coherence, diversity, coverage, and stability.
2. **A 60-comment sample:** run GoEmotions; obtain two separate LLM reviews; compare mapped predictions with the machine reference labels.

The 60 comments were sampled using seed 42, with **five comments from each of the 12 threads**. This gives every thread equal representation in the audit, even though thread sizes differ. The audit is therefore not proportional to the full corpus.

The LLM reviews are a third component, separate from VADER and GoEmotions:

| Component | What it produces | Scope |
|---|---|---|
| VADER | Sentiment score, then a rule-based task label | 1,014 comments |
| GoEmotions RoBERTa | Emotion probabilities, then a rule-based task label | 60 comments |
| Two Codex LLM review contexts | Direct judgments using the project's label definitions | The same 60 comments |

The shared Python pipeline runs the first two components locally. It contains no LLM API calls. The LLM review labels are stored in [`machine_reviews.csv`](data/machine_reviews.csv) and read by the evaluation script.

## 5. NLP methods

### 5.1 Word representation and LDA

For topic word counts, `CountVectorizer` lowercases text and removes English stopwords, additional common words, contraction fragments, and redaction placeholders. Terms must occur in at least three comments and in no more than 90% of comments. The vocabulary limit is 4,000; **2,119 terms** remain. The resulting matrix has **1,014 rows × 2,119 columns**.

These transformations apply to the word-count representation. VADER, the embedding model, and GoEmotions receive the cleaned natural text without this stopword filtering.

We fit scikit-learn LDA with **K = 4, 6, and 8 topics**, **30 batch-learning iterations**, and random seeds **42 and 43**. LDA estimates several topic weights per comment. For assignment tables and stability analysis, we select the topic with the largest weight. The complete weight matrices are retained.

This representation loses word order, and its stopword list includes negation words. It can discover recurring vocabulary but should not be used to infer a comment's stance directly.

### 5.2 Embeddings and BERTopic

The [`all-MiniLM-L6-v2` encoder](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) converts each cleaned comment into a **384-dimensional vector**. A vector is a list of numbers used to represent aspects of the comment's meaning.

BERTopic then uses:

- **UMAP:** reduces the vectors to five dimensions; 15 neighbors, minimum distance 0, cosine input distance, seeds 42 and 43.
- **HDBSCAN:** groups nearby vectors; minimum cluster size 20 and minimum samples 5.
- **Class-based TF-IDF:** extracts distinguishing topic words using the shared vocabulary.

The number of topics emerges from clustering; it is not fixed to LDA's K values. Topic ID **−1** means a comment was not assigned to a cluster. It does not mean negative sentiment, irrelevance, or a concern about AI.

The encoder's input limit is 256 tokens. **64 of 1,014 comments (6.3%)** exceed it and are truncated for embedding inference. Tokens are model text units and are not identical to words. This can remove later parts of long comments.

### 5.3 VADER sentiment mapping

VADER produces a compound sentiment score between **−1 and +1**. We apply the following heuristic:

| Compound score | Assigned label |
|---|---|
| At least +0.05 | Benefit |
| At most −0.05 | Concern |
| Between −0.05 and +0.05 | Neutral |

VADER's sentiment score describes the wording. Our additional rule treats positive wording as a possible benefit and negative wording as a possible concern. That rule is an assumption, not a trained task classifier. **VADER cannot output Mixed under this mapping.**

For illustration, the invented sentence “I am happy we stopped using that unreliable assistant” expresses positive emotion about discontinuing a tool. Positive emotion alone does not establish a benefit from using AI.

### 5.4 GoEmotions mapping

We use the pretrained **`SamLowe/roberta-base-go_emotions`** checkpoint. It outputs probabilities for 27 emotions plus neutral, and multiple emotion labels can be active for one comment. The model card describes a typical threshold of **0.5**; we use that threshold here. We do not fine-tune the model on this dataset. See the [checkpoint model card](https://huggingface.co/SamLowe/roberta-base-go_emotions).

Our task mapping uses these selected emotions:

| Set | Emotions |
|---|---|
| Positive | admiration, approval, caring, excitement, gratitude, joy, optimism, pride, relief |
| Negative | anger, annoyance, disappointment, disapproval, disgust, fear, nervousness, sadness |

An emotion is active when its probability is at least 0.5. Negative emotions alone produce Concern; positive emotions alone produce Benefit; both sets active produce Mixed; neither set active produces Neutral.

The last rule deserves attention: **Neutral means no selected positive or negative emotion passed our threshold.** It does not require the model's own `neutral` probability to pass the threshold, and it does not establish that the author has a neutral view about AI. Unmapped emotions or probabilities below 0.5 can also lead to Neutral.

GoEmotions is run on the 60-comment sample. Its input limit is 512 tokens; **one sampled comment (1.7%)** exceeds this limit. VADER's 0.05 threshold and GoEmotions' 0.5 threshold refer to different quantities and cannot be compared directly.

## 6. Evaluation design

### 6.1 Topic evaluation

We evaluate the ten highest-ranked words per topic using:

- **C_v coherence:** a word co-occurrence measure computed with Gensim on the shared tokenized corpus. Higher values can indicate more coherent word sets; they are not accuracy percentages. See [Gensim's coherence documentation](https://radimrehurek.com/gensim/models/coherencemodel.html).
- **Topic diversity:** the number of unique top words divided by the total number of top-word slots. Higher values mean less repetition across topic descriptions.
- **Outlier fraction:** the proportion of comments assigned topic −1.
- **Adjusted Rand Index (ARI):** agreement between the two seeds' comment groupings, accounting for chance. Identical partitions score 1; unrelated random partitions have an expected score near 0. Topic numbers can differ without changing this measure. See [scikit-learn's ARI documentation](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.adjusted_rand_score.html).
- **Matched top-word Jaccard:** overlap between topic word sets after matching topics across seeds. It measures description consistency, separately from comment assignments.
- **Thread concentration:** the largest single thread's share of each topic.

BERTopic's outlier topic is excluded from coherence and diversity. Both approaches use the same corpus for coherence evaluation, but their topic counts and coverage differ. We do not have human reference topic assignments.

### 6.2 Machine reference review

Two separate Codex LLM review contexts received the same 60 cleaned comment bodies. They did not see thread titles, parent replies, VADER/GoEmotions predictions, or each other's labels. Each selected one of five labels:

| Label | Task definition |
|---|---|
| Concern | A substantive risk or negative judgment about generative AI in developer work, without a substantive benefit |
| Benefit | A perceived or expected advantage in developer work, without a substantive concern |
| Mixed | Both substantive benefits and concerns |
| Neutral | Relevant factual or technical discussion without a clear impact judgment |
| Irrelevant | No relevant generative AI claim about developer work or workflows |

These are **machine reference labels**, not human ground truth. The two review contexts are not evidence of two different independent model families. Their exact model identifier was not recorded, so the labeling step cannot be fully reproduced from a model name. The stored labels and evaluation calculations can be reproduced. The sampling and definitions are in [`review_protocol.json`](data/review_protocol.json).

We report agreement and Cohen's kappa across all five labels. For the primary four-label model comparison, we keep comments where both reviews agree on a relevant label. We also compare against each review separately as a sensitivity check.

### 6.3 Reading the classification metrics

**Accuracy** here is the fraction of predictions that exactly match a machine reference. **Precision** asks how many predictions of a class match that reference. **Recall** asks how many reference instances of a class the method finds. **F1** balances precision and recall: `2 × precision × recall / (precision + recall)`.

**Macro-F1** is the average of the four class-specific F1 scores, giving Concern, Benefit, Mixed, and Neutral equal weight. Missing predicted classes receive zero F1 in our evaluation. It is not computed by combining the already-averaged precision and recall. See [scikit-learn's F1 documentation](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.f1_score.html).

Because the reference is machine generated, these metrics measure **agreement with that reference**, not established real-world correctness.

## 7. Results

### 7.1 Topic coherence, diversity, and coverage

| Method | Seed | Topics, excluding outliers | C_v | Top-10 diversity | Outliers |
|---|---:|---:|---:|---:|---:|
| LDA, K = 4 | 42 | 4 | 0.311 | 0.750 | 0.0% |
| LDA, K = 4 | 43 | 4 | 0.397 | 0.750 | 0.0% |
| LDA, K = 6 | 42 | 6 | 0.456 | 0.583 | 0.0% |
| LDA, K = 6 | 43 | 6 | 0.406 | 0.550 | 0.0% |
| LDA, K = 8 | 42 | 8 | 0.396 | 0.575 | 0.0% |
| LDA, K = 8 | 43 | 8 | 0.358 | 0.600 | 0.0% |
| BERTopic | 42 | 15 | 0.481 | 0.853 | 25.7% |
| BERTopic | 43 | 13 | 0.470 | 0.854 | 23.1% |

Mean coherence across the two seeds is **0.354** for LDA K = 4, **0.431** for K = 6, **0.377** for K = 8, and **0.476** for BERTopic. Increasing K did not consistently improve LDA coherence.

BERTopic has higher coherence and diversity in this experiment. However, seed 42 assigns only **753 comments** to substantive clusters and leaves **261** as outliers; seed 43 assigns **780** and leaves **234** as outliers. LDA assigns all 1,014 comments by construction. These differences prevent a simple claim that BERTopic is universally better.

Exact values are in [`topic_metrics.csv`](results/topic_metrics.csv).

### 7.2 Stability across random seeds

| Method | ARI, all 1,014 comments | Comments clustered in both seeds | ARI on that subset | Matched top-word Jaccard |
|---|---:|---:|---:|---:|
| LDA, K = 4 | 0.067 | 1,014 | 0.067 | 0.325 |
| LDA, K = 6 | 0.020 | 1,014 | 0.020 | 0.306 |
| LDA, K = 8 | 0.023 | 1,014 | 0.023 | 0.294 |
| BERTopic | 0.553 | 695 | 0.797 | 0.668 |

BERTopic's grouping is more consistent across these two seeds. Its higher subset ARI applies only to the **695 comments assigned a cluster in both runs**; it does not describe the entire corpus. The all-comment ARI also treats outliers as one shared label, although those comments need not form a meaningful topic.

LDA's dominant-topic assignments change substantially. This warns against treating a single LDA run's topic membership as stable. The result concerns the largest topic weight per comment, not the entire mixture of weights. Only two seeds were tested, so this is a limited stability check.

The BERTopic word-overlap score averages 13 matched topic pairs. It does not penalize the two additional seed-42 topics left unmatched, so it should not be read as stability of every discovered topic.

Exact values are in [`topic_stability.csv`](results/topic_stability.csv).

### 7.3 What BERTopic grouped together

The following table shows **every non-outlier topic from seed 42**. Theme names are tentative interpretations of the saved top words, not validated labels or conclusions about sentiment. The thread-share column shows how much of each topic comes from its largest contributing thread.

| Topic | Tentative theme from words | Comments | Selected top words | Largest thread share |
|---|---|---:|---|---:|
| 0 | Broad AI, human work, and generated code | 102 | ai, human, code, work, generated | 17.6% |
| 1 | LLM code understanding and productivity | 91 | llm, llms, code, understanding, productivity | 34.1% |
| 2 | Coding tools and agents | 79 | claude, opencode, codex, opus, agent | 38.0% |
| 3 | Code comments, agents, and context | 65 | comments, code, agent, agents, context | 53.8% |
| 4 | Local models and hardware requirements | 59 | ollama, model, qwen3, ram, coder | 89.8% |
| 5 | Copilot, advertising, and pull requests | 59 | ads, copilot, tips, pr, microsoft | 64.4% |
| 6 | Model pricing and infrastructure costs | 56 | models, price, cost, hardware, pricing | 50.0% |
| 7 | Vibe coding and software creation | 43 | vibe, software, care, code, making | 23.3% |
| 8 | Programming education and self-teaching | 41 | taught, programming, self, programmers, cs | 26.8% |
| 9 | Business and consumer discussion | 32 | business, airbnb, educated, customers, consumer | 37.5% |
| 10 | Reading, books, and miscellaneous tools | 31 | book, read, scroll, library, ruby | 41.9% |
| 11 | Testing, coverage, and time | 26 | tests, code, minutes, hours, coverage | 42.3% |
| 12 | Ambiguous general discussion | 25 | exist, term, humans, users, adds | 20.0% |
| 13 | Interfaces and desktop/terminal tools | 23 | microsoft, tui, desktop, ui, windows | 56.5% |
| 14 | Jobs and workplace arrangements | 21 | job, remote, jobs, employees, office | 66.7% |
| **Total assigned** | | **753** | | |

The technical clusters provide useful places to investigate the project questions: code understanding, tooling, local deployment, costs, and testing. However, “jobs” does not by itself demonstrate fear of replacement, and “productivity” does not establish a positive opinion. The ambiguous and tangential clusters also show that selecting an AI-related thread does not make every reply relevant.

The local-model cluster has **53 of its 59 comments (89.8%)** from one thread. It may primarily reflect that thread's subject rather than a widely recurring theme across discussions. This is why thread concentration matters alongside coherence.

Full words are in [`topic_words.json`](results/topic_words.json); counts and concentration are in [`topic_thread_concentration.csv`](results/topic_thread_concentration.csv).

### 7.4 Sentiment and emotion output distributions

**VADER on all 1,014 comments:**

| Mapped label | Comments | Share |
|---|---:|---:|
| Benefit | 662 | 65.3% |
| Concern | 234 | 23.1% |
| Neutral | 118 | 11.6% |
| Mixed | 0 | 0.0% |

These are sentiment-derived labels on the entire corpus, including potentially irrelevant replies. They are not counts of verified opinions or unique people.

**Both methods on the same 60-comment audit sample:**

| Mapped label | VADER | GoEmotions |
|---|---:|---:|
| Benefit | 31 | 5 |
| Concern | 16 | 1 |
| Neutral | 13 | 54 |
| Mixed | 0 | 0 |
| **Total** | **60** | **60** |

GoEmotions maps **90%** of this sample to Neutral under our threshold and emotion selection. No Mixed prediction occurs, although its mapping allows Mixed. This differs from VADER, whose mapping cannot produce Mixed at all.

The 60-comment GoEmotions distribution should not be compared directly with the 1,014-comment VADER distribution as if both covered the same corpus. On the common sample, they agree on **16 of 60 labels (26.7%)**.

Predictions are in [`vader_predictions.csv`](results/vader_predictions.csv) and [`goemotions_predictions.csv`](results/goemotions_predictions.csv).

### 7.5 Machine review agreement and the comparison subset

| Reference label | Review A | Review B |
|---|---:|---:|
| Concern | 9 | 9 |
| Benefit | 8 | 7 |
| Mixed | 5 | 6 |
| Neutral | 13 | 12 |
| Irrelevant | 25 | 26 |
| **Total** | **60** | **60** |

The two reviews give identical labels to **51 of 60 comments (85.0%)**, with **Cohen's kappa = 0.794**. Kappa adjusts observed agreement for agreement expected from the reviewers' label frequencies. It does not establish that either reviewer is correct, and the reviewers can share biases.

The primary evaluation subset is formed as follows:

| Step | Comments |
|---|---:|
| Initial sample | 60 |
| Exclude disagreements between reviews | −9 |
| Exclude agreed Irrelevant comments | −24 |
| **Agreed relevant comments used for comparison** | **27** |

These 27 references contain **7 Concern, 7 Benefit, 4 Mixed, and 9 Neutral** labels. Removing disagreements selects a more agreeable subset and may change the apparent model performance. The sample is small, and its relevance proportions should not be extrapolated to the corpus.

The complete summary is in [`ai_audit_summary.json`](results/ai_audit_summary.json).

### 7.6 Agreement with the 27 machine references

| Method | Exact matches | Accuracy against reference | Macro-precision | Macro-recall | Macro-F1 |
|---|---:|---:|---:|---:|---:|
| VADER mapping | 9 / 27 | 33.3% | 0.288 | 0.298 | 0.269 |
| GoEmotions mapping | 9 / 27 | 33.3% | 0.205 | 0.258 | 0.173 |

For context, assigning **Neutral to all 27 comments** would also match 9 references, giving 33.3% accuracy and Macro-F1 **0.125**. This diagnostic baseline is calculated from the reference counts; it is not an additional trained model. It illustrates why accuracy alone does not describe performance across all classes.

Class-specific results are:

| Reference class | Reference count | VADER F1 | GoEmotions F1 |
|---|---:|---:|---:|
| Concern | 7 | 0.286 | 0.000 |
| Benefit | 7 | 0.364 | 0.222 |
| Mixed | 4 | 0.000 | 0.000 |
| Neutral | 9 | 0.429 | 0.471 |

The confusion tables below show where the predictions went. **Rows are machine reference labels; columns are model predictions.** A diagonal cell is a match.

**VADER:**

| Reference (rows) / Prediction (columns) | Concern | Benefit | Mixed | Neutral |
|---|---:|---:|---:|---:|
| Concern | 2 | 4 | 0 | 1 |
| Benefit | 3 | 4 | 0 | 0 |
| Mixed | 0 | 3 | 0 | 1 |
| Neutral | 2 | 4 | 0 | 3 |

**GoEmotions:**

| Reference (rows) / Prediction (columns) | Concern | Benefit | Mixed | Neutral |
|---|---:|---:|---:|---:|
| Concern | 0 | 0 | 0 | 7 |
| Benefit | 0 | 1 | 0 | 6 |
| Mixed | 0 | 0 | 0 | 4 |
| Neutral | 0 | 1 | 0 | 8 |

GoEmotions predicts Neutral for **25 of these 27 comments**, including every reference Concern and Mixed comment. VADER predicts Benefit for 15, Concern for 7, and Neutral for 5. The models themselves agree on just **6 of 27 predictions (22.2%)**. Their identical accuracy therefore does not mean they make identical judgments.

VADER's higher Macro-F1 describes greater agreement with this particular machine reference under the chosen mappings. It does not prove a general advantage over RoBERTa or show that the pretrained emotion model is intrinsically poor.

### 7.7 Sensitivity to the reference reviewer

We also evaluate each model against each review's own relevant comments, without requiring agreement between reviews:

| Reference | Relevant comments | Method | Accuracy | Macro-F1 |
|---|---:|---|---:|---:|
| Review A | 35 | VADER | 34.3% | 0.274 |
| Review A | 35 | GoEmotions | 37.1% | 0.180 |
| Review B | 34 | VADER | 29.4% | 0.239 |
| Review B | 34 | GoEmotions | 35.3% | 0.181 |

These checks show that the metrics depend on the reference and selected comments. They do not add an independent validation source. All six comparisons are in [`proxy_diagnostics.csv`](results/proxy_diagnostics.csv); detailed class metrics are in [`proxy_class_reports.json`](results/proxy_class_reports.json).

## 8. Discussion and error analysis

### 8.1 What the experiment supports

The data and code support a complete course workflow: inspect a real dataset, create representations, apply existing NLP methods, compare configurations, evaluate outputs, and discuss limitations. BERTopic provides interpretable entry points into several technical subjects, and the saved intermediate files let teammates investigate how the outputs were produced.

The task-alignment experiment also produces a useful finding: these general sentiment/emotion mappings do not closely reproduce the machine reference judgments on this subset. The distributions and confusion tables identify concrete problems with the mapping design.

### 8.2 What the diagnostic evidence shows

**Mixed views are poorly represented.** Four machine references are Mixed, but neither method predicts Mixed on those comments. VADER's limitation is structural. For GoEmotions, the selected emotion sets do not jointly pass the threshold in this sample.

**The GoEmotions mapping strongly favors Neutral.** Its 25 Neutral predictions in the 27-comment comparison account for most mismatches. A developer may express a concern in calm technical language without a selected negative emotion passing 0.5. The result could also reflect the threshold, emotion selection, model domain, missing context, or incorrect machine references. The current experiment does not isolate these causes.

**VADER frequently maps references to Benefit.** It maps four of seven reference concerns and four of nine reference neutral comments to Benefit. This demonstrates divergence between the sentiment rule and the task reference; it does not establish which judgment is correct.

**Topic clarity and task relevance are different.** A coherent cluster about books or interfaces may be understandable but not answer a question about AI's impact on developer work. Similarly, a cluster concentrated in one thread can have strong word coherence without showing a general concern across communities.

### 8.3 Remaining uncertainties

Sarcasm, quoted opinions, engineering slang, and compound statements are plausible failure mechanisms. This experiment has not measured their individual contribution through a systematic human error audit. Parent replies and thread titles are absent, so some standalone comments can be difficult for any method to interpret.

The reference is generated by LLM review contexts using the same assistant infrastructure. Agreement between them can reflect shared interpretations or shared mistakes. There is no human gold set, no independently validated task classifier, and no statistical test establishing a meaningful model ranking.

No causal or population conclusion follows from these results: we have not measured actual productivity gains, job displacement, or the proportion of all developers who welcome or fear AI.

## 9. Ethics and limitations

The main considerations are:

- **Privacy:** retain only the cleaned shared snapshot and local join keys. Public text can remain recognizable after identifiers are removed; the data repository stays private for group coursework.
- **Selection bias:** active Hacker News discussions, chosen threads, and newer replies differ from the broader developer population. Quiet users and other communities are not represented.
- **Dependence between comments:** replies within a thread share context; several comments may come from the same author. Without user identifiers, we cannot quantify author-level repetition.
- **Model and language bias:** informal technical language can differ from the tools' training domains. Emotion categories and our mappings impose assumptions about how attitudes are expressed.
- **Incomplete evaluation:** machine agreement is useful for exploratory diagnostics but cannot replace a validated reference when making claims about classification correctness.

For the course report, these limitations are part of the analysis. Strong performance is not required to explain what the methods do, what the outputs mean, and where the evidence stops.

## 10. Conclusion and possible next steps

**The project is workable using the fixed cleaned dataset.** Topic discovery is a promising central analysis: BERTopic exposes several interpretable technical themes and is more consistent than the tested LDA dominant-topic assignments across the two seeds. Its outliers, thread concentration, and tangential topics must remain visible in the interpretation.

The concern/benefit classification branch is exploratory. VADER and GoEmotions are useful baselines for understanding the difference between sentiment, emotion, and task-specific judgment. Their agreement scores do not yet support a reliable summary of developers' concerns versus expectations.

The group can choose a manageable final direction:

1. Center the project on topic discovery and stability, using the sentiment/emotion comparison to discuss task mismatch.
2. Improve relevance filtering and investigate topics across threads, while preserving the original cleaned snapshot as the common input.
3. If accurate concern/benefit classification becomes a central claim, add a small human-reviewed evaluation sample or another clearly justified validation source. A 150-comment annotation effort is not necessary merely to demonstrate this exploratory pipeline, but claims of real classification accuracy need stronger evidence.

The completed work already demonstrates the course's main activities: a real-world question, appropriate text data, existing NLP techniques, evaluation, interpretation, and consideration of ethics.

## 11. Reproducing and exploring the analysis

Run from the repository root with Python 3.12, using a new output directory:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/run_analysis.py --topics --emotions --output-dir results/my_run
python src/evaluate.py --results-dir results/my_run
```

The reported run used cached model weights with `--offline`. For a first run without cached weights, the libraries download model files; the inference code runs locally. The scripts read the existing data and stored machine labels rather than collecting new comments or calling a labeling API.

[`provenance.json`](results/provenance.json) records Python/package versions and the input checksum. Model revisions, token limits, and truncation counts are recorded in [`embedding_metadata.json`](results/embedding_metadata.json) and [`emotion_metadata.json`](results/emotion_metadata.json). Revisions are recorded for this run but are not pinned in the loading code, so later online downloads or library changes may produce different outputs.

The analyzed comments file has SHA-256:

```text
4d5ec8b30c59348e41236a6cf15cf792b66a896d5c54cddd168e7addbebc6fd4
```

Useful files for teammates:

| File or pattern | What it lets you inspect |
|---|---|
| [`comments.csv`](data/comments.csv) | The common cleaned text for your own NLP methods |
| [`count_matrix.npz`](results/count_matrix.npz), [`vocabulary.csv`](results/vocabulary.csv), [`document_index.csv`](results/document_index.csv) | Word-count features and their row/column meanings |
| `LDA_*_document_weights.npy` | Every comment's mixture of LDA topic weights |
| [`embeddings.npy`](results/embeddings.npy), [`embedding_index.csv`](results/embedding_index.csv) | Numeric text representations and comment alignment |
| `*_assignments.csv`, [`topic_words.json`](results/topic_words.json) | Topic membership and top words |
| [`vader_predictions.csv`](results/vader_predictions.csv) | Sentiment scores and mapped labels |
| [`goemotions_predictions.csv`](results/goemotions_predictions.csv) | Emotion probabilities, active emotions, and mapped labels |
| [`machine_reviews.csv`](data/machine_reviews.csv), [`audited_predictions.csv`](results/audited_predictions.csv) | The two references and corresponding method outputs |
| [`topic_metrics.csv`](results/topic_metrics.csv), [`topic_stability.csv`](results/topic_stability.csv), [`proxy_diagnostics.csv`](results/proxy_diagnostics.csv) | Evaluation numbers used in this report |

## 12. References

1. Blei, D. M., Ng, A. Y., and Jordan, M. I. (2003). [Latent Dirichlet Allocation](https://www.jmlr.org/papers/v3/blei03a.html). *Journal of Machine Learning Research*, 3, 993–1022.
2. Grootendorst, M. [BERTopic documentation](https://maartengr.github.io/BERTopic/index.html).
3. Hutto, C. J., and Gilbert, E. [VADER: official implementation and method references](https://github.com/cjhutto/vaderSentiment).
4. SamLowe. [roberta-base-go_emotions model card](https://huggingface.co/SamLowe/roberta-base-go_emotions).
5. Sentence Transformers. [all-MiniLM-L6-v2 model card](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2).
6. Gensim. [Topic coherence pipeline documentation](https://radimrehurek.com/gensim/models/coherencemodel.html).
7. Scikit-learn. [Adjusted Rand Index documentation](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.adjusted_rand_score.html) and [F1 score documentation](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.f1_score.html).

Method references explain the underlying tools. Experimental counts, metrics, and conclusions in this report come from the shared data and result files linked above.
