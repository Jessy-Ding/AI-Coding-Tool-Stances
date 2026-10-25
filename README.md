# Developer Concerns and Expectations toward Generative AI

Practical NLP final project. We analyze 1,014 public Hacker News comments about generative AI in software development: what topics developers discuss, and which topics lean towards **Concern** or **Benefit**.

The proposal is [docs/Project_Proposal.docx](docs/Project_Proposal.docx). Read [REPORT.md](REPORT.md) for the current results and [the review](docs/REVIEW_2026-10-24.md) for verification and limitations.

The pipeline is four notebooks that share one helper module. Labels come from two blind LLM reviewers, so most of the work is topic modeling, label agreement, and checking that off-the-shelf sentiment tools can or cannot recover those labels.

## Project layout

```
data/
  comments.csv              the dataset: doc_id, thread_group, text (read-only, never written to)
  dataset_info.json         how the data was sampled, with a checksum
src/
  utils.py                  shared helpers (loading, batching, label parsing, statistics, topic metrics)
01_embed_topics.ipynb       embeddings, LDA vs. BERTopic, topic tables
02_labels.ipynb             reviewer batches, merge, agreement
03_sentiment_baselines.ipynb  VADER, GoEmotions, supervised baseline vs. the reviewer labels
04_stance_by_topic.ipynb    main result: stance by topic
results/                    every output the notebooks produce (created automatically)
requirements.txt
README.md
```

Rule: the dataset lives in `data/` and nothing writes there. Everything generated goes to `results/`.

## Dataset

- **Source:** Hacker News comments from 12 discussion-rich threads, a convenience sample (at most the newest 100 candidates per thread), search window 2025-10-09 to 2026-10-09.
- **Search terms:** AI coding, coding assistant, AI programmer, LLM code, vibe coding, Copilot.
- **Fields:** `doc_id` (random key), `thread_group` (random thread key), `text` (cleaned; case, punctuation and negation kept).
- **Privacy:** pseudonymized public text, not guaranteed anonymous. Author names are not in the file. Check course rules before sharing it publicly.
- Quoted text from parent comments is kept inline (about 11% of comments start with `>`), and removed links and code appear as `[URL]` and `[CODE_BLOCK]`.

## Setup

```bash
python3.12 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m ipykernel install --user --name hn-project
jupyter lab                          # pick the "hn-project" kernel
```

- Python 3.12 is recommended. If `hdbscan` fails to build on a newer Python, switch to 3.12.
- `requirements.txt` uses lower bounds, not exact versions. After a successful install, run `pip freeze > requirements-lock.txt` and share it so everyone has identical packages.
- `gensim` is optional (only for the C_v coherence cell in notebook 01).
- First runs download models: MiniLM (notebook 01) and the GoEmotions RoBERTa model (notebook 03, a few hundred MB).

Start every notebook from the project root so `data/` and `results/` resolve correctly.

## Run order

```
01_embed_topics  ──┐
                   ├──> 03_sentiment_baselines   (needs 01 embeddings + 02 labels)
02_labels ─────────┤
                   └──> 04_stance_by_topic       (needs 01 topics + 02 labels + topic_names.csv)
```

Notebooks 01 and 02 do not depend on each other, so two people can work on them in parallel. Notebook 04 does not need 03.

### Manual steps (not automated)

1. **Reviewer labeling (notebook 02).**
   - Run the notebook up to the batch cell. It writes `results/label_batches/batch_*.txt` (about 21 files of 50 comments).
   - Open **two separate fresh chats**, one per reviewer, on the same model and settings. Paste each batch in turn, with no extra comments.
   - Paste the replies, in order, into `results/replies/reply_a.txt` and `reply_b.txt`.
   - Edit the `REVIEWERS` dictionary in the config cell so the exact model and settings are recorded.
   - Run the rest. If a reviewer skipped comments, the notebook writes small re-send batches in `results/label_batches_redo/`; append those replies to the same reply file.
   - Never run with `FORCE_REGENERATE = True` after labeling has started; it renumbers the comments.
2. **Name the topics (after notebook 01).** Copy `results/topic_names_draft.csv` to `results/topic_names.csv` and fill in the `name` column, following the [topic naming guidelines](#topic-naming-guidelines) below. Keep the `size` and `top_words` columns: notebook 04 uses `size` to warn if the names file is out of date.
3. **Optional human spot check (end of notebook 02).** Each teammate labels the same 40 comments from `results/human_spot_check.csv` without seeing the reviewers' labels, saves it as `results/human/<name>.csv`, and the last cell compares everyone.

If you re-run notebook 01 with different settings, topic ids change. Redo the naming step before running notebook 04.

## Topic naming guidelines

Topic models return word lists and clusters, not names, so the names in `results/topic_names.csv` are our interpretation.

**Process**

1. Open the topic table `results/topics_bertopic_mcs*.csv` from notebook 01. Each topic has its top words, size, two representative comments, and thread concentration. The representatives are the comments closest to the topic's center; inspect additional comments before interpreting the topic.
2. Read more than two comments per topic: about 10, including some from the edges. Filter `topic_assignments.csv` joined to `comments.csv` to pull them. A topic can look clean from its top words and turn out to be a mix.
3. Write a short descriptive name, about 2 to 6 words, that says what people are talking about (for example "Local models and hardware" or "Pricing and usage limits").

**Rules**

- Do not put stance in the name. Avoid names like "Developer fears about code quality", because stance is what notebook 04 measures.
- Do not name topic -1. The notebook labels it "Unassigned" automatically.
- Be honest about messy topics. If a topic has no coherent theme, call it "General discussion" or "Mixed" instead of forcing a category.
- Check the `dominant_share` column. If a topic comes mostly from one thread, name it for what it covers (for example the specific tool or story) and note that it reflects that thread.

**How the names for this project were made** (fill in before submitting)

- Names are LLM-drafted, using the model/settings reported by Ran. Exact model identity is self-reported.
- Human checking of approximately ten comments per topic has not been recorded. Names remain provisional until the team completes this step.
- Do not paste the LLM output without reading the comments yourself; the names are only as good as that check.

## What each notebook produces (all in `results/`)

| Notebook | Main outputs |
|---|---|
| 01 | `embeddings_minilm.npy`, `embedding_ids.csv`, `topic_assignments.csv`, `topic_model_comparison.csv`, `topics_lda_K*.csv`, `topics_bertopic_mcs*.csv`, `topic_names_draft.csv`, `topic_run_config.json` |
| 02 | `label_instructions.txt`, `label_input.csv`, `label_batches/`, `labels_all.csv`, `label_disagreements.csv`, `labels_summary.json`, `human_spot_check.csv`, `human_agreement.csv` |
| 03 | `sentiment_scores_all.csv`, `sentiment_predictions.csv`, `sentiment_metrics.csv`, `sentiment_config.json`, `goemotions_scores.csv` (cache) |
| 04 | `stance_by_topic.csv`, `stance_by_thread.csv`, `stance_overall.csv`, `forest_stance_by_topic.png` |

## Where to find the numbers for the paper

| Claim | File |
|---|---|
| Reviewer agreement, kappa, how many comments are usable | `labels_summary.json` |
| Agreement with human spot check | `human_agreement.csv` |
| BERTopic vs. LDA (coherence, diversity, stability, outliers) | `topic_model_comparison.csv` |
| Topic list with sizes, words, thread concentration | `topics_bertopic_mcs*.csv` |
| Off-the-shelf tools vs. reviewer labels | `sentiment_metrics.csv` |
| Overall class shares | `stance_overall.csv` |
| Concern vs. Benefit by topic, with intervals | `stance_by_topic.csv`, `forest_stance_by_topic.png` |
| Differences between threads | `stance_by_thread.csv` |

## Key design decisions

- **Every comment is labeled.** There is no relevance classifier, sampling, or weighting. The reviewers' Irrelevant label does the relevance filtering, and shares are plain counts.
- **Stance shares use agreed-relevant comments only:** both reviewers gave the same non-Irrelevant label. Disagreements and Irrelevant comments are excluded from the shares but counted in the relevance columns.
- **No fixed train/test split.** The off-the-shelf tools are not trained on our data, so every labeled comment is a test comment. The supervised baseline uses thread-grouped cross-validation, so comments from one thread never appear in both training and testing.
- **Settings are fixed in advance** (VADER ±0.05, GoEmotions threshold 0.3). The sensitivity tables are descriptive; do not use them to pick a winner.
- **Two kinds of uncertainty.** Comment-level intervals treat comments as independent. Thread-level intervals resample whole threads and provide a dependence sensitivity check for these 12 selected threads; they need not be wider. A topic is called thread-robust only if both exclude zero.
- **Thread baseline.** Notebook 04 shows what a topic's lean would be if its comments leaned like the rest of their own threads, as a descriptive comparison. The paired topic-minus-baseline interval is reported separately; it does not establish a causal topic effect.

## Limitations to state in the paper

- All labels come from LLM reviewers of the same model family. Agreement shows consistency, not correctness. The human spot check, if done, is only about 40 comments.
- The data is 12 hand-picked threads, so results do not generalize to Hacker News, all developers, or the whole year. The unit is a comment, not a person.
- Only comments where both reviewers agree on a relevant label enter the stance shares, which is an easier subset than the full corpus.
- Topics come from BERTopic with an unassigned group, tested over five seeds. Topic names were drafted with an LLM and still require team checking against example comments; they are readings of the topics, not validated labels.
- Quoted text is inline, so a comment may contain another person's words. Sarcasm and missing thread context were not audited systematically.
- Hacker News skews towards tech-industry voices.

## Troubleshooting

- `FileNotFoundError` about replies in notebook 02: the reply files from the manual labeling step are missing.
- Warning about names in notebook 04: `topic_names.csv` is missing or from an older run of notebook 01. Redo the naming step.
- `embedding cache is inconsistent` in notebook 03: re-run notebook 01. It rebuilds the cache whenever `comments.csv` changes.
- GoEmotions `top_k=None` rejected: use `return_all_scores=True` instead (comment in the notebook).
- To recompute GoEmotions scores, delete `results/goemotions_scores.csv`.

## Reproducibility notes

- Seeds are set in each notebook's config cell. Notebook 01 saves its settings and package versions to `topic_run_config.json`; notebook 02 saves the reviewer details and a hash of the exact prompt to `labels_summary.json`.
- The LLM labeling step is manual and cannot be reproduced exactly. The raw replies in `results/replies/` are the record, so keep them.
- Run "Restart & Run All" before sharing a notebook. Notebook 04 uses a separate deterministic random stream per statistic, so cell reruns cannot change intervals through hidden random state.
- Existing model caches were adopted after verifying exact source text, IDs, shapes and score ranges. Their `.meta.json` sidecars explicitly say `adopted_existing_cache`; their original model revisions remain unknown. New runs check cache bytes, full text/order, and model settings.
- `results/artifact_manifest.json` identifies which artifacts were supplied by Ran and which statistics were recomputed. Full encoder/topic-model/classifier fitting was not repeated during review.
- `results/paired_method_comparisons.csv` compares methods on the same held-out predictions using whole-thread resampling; separate interval overlap is not a pairwise significance test.
- `story_title` in current result files is a legacy column name for the random `thread_group` key, not a source title.
- See [CONTRIBUTING.md](CONTRIBUTING.md) before adding appendix experiments.
