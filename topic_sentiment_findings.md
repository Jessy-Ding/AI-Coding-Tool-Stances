# Topic-Level Sentiment Analysis

## Workflow

1. Run `python src/topic_sentiment_analysis.py`.
2. Complete the review columns in `results/topic_sentiment/topic_sentiment_review.csv`.
3. Summarize the review results here.

### Input files

- `data/comments.csv` — comment IDs, thread groups, and comment text.
- `results/BERTopic_seed42_assignments.csv` — saved BERTopic seed-42 topic assignments.
- `results/vader_predictions.csv` — saved VADER `compound` scores and related predictions; only `compound` is used to create sentiment labels.

### Output files

The script writes these files to `results/topic_sentiment/` by default:

- `topic_sentiment_summary.csv` — sentiment counts and percentages by topic.
- `topic_sentiment_distribution.png` — 100% stacked topic chart.
- `topic_sentiment_review.csv` — local manual-review sample, excluded from Git.

Use `--comments`, `--assignments`, `--predictions`, and `--output-dir` to specify alternate paths. Optional sampling and description settings are shown by `python src/topic_sentiment_analysis.py --help`.

## Purpose

Examine how general VADER sentiment is distributed across the existing BERTopic seed-42 topics. This analysis reuses saved topic assignments and VADER scores; it does not retrain either model.

## Method and Results

The script joins the comments, seed-42 assignments, and VADER predictions by `doc_id`. It labels saved VADER `compound` scores as Positive (`>= 0.05`), Negative (`<= -0.05`), or Neutral (otherwise).

Among assigned topics, positive proportions range from 28.57% (Topic 14, *Jobs and workplace arrangements*, n=21) to 80.00% (Topic 12, *Ambiguous general discussion*, n=25).  Topic `-1` contains 261 outliers: 61.69% Positive, 26.82% Negative, and 11.49% Neutral. 
Please see the The distribution graph in `results/topic_sentiment/topic_sentiment_distribution.png`

## Human review evaluation

The sample contained five comments each from Topics 1, 6, and 8. For topic relevance, the reviewer judged whether each comment fit its assigned BERTopic topic. For sentiment, the table compares human labels with VADER labels. Sentiment agreement counts only exact label matches after normalizing capitalization; composite human labels (e.g., Neutral/Positive) are not exact matches.

| Topic | Topic relevance (human) | Human sentiment | VADER sentiment | Human–VADER exact match |
|---|---|---|---|---:|
| 1 | Relevant 5/5 | Negative 3; Positive 1; Neutral/Positive 1 | Positive 5 | 1/5 |
| 6 | Relevant 3; Not relevant 1; No/unclear 1 | Negative 3; Neutral 2 | Positive 4; Negative 1 | 1/5 |
| 8 | Relevant 3; Not relevant 1; Unclear 1 | Neutral 3; Positive 1; Negative 1 | Positive 4; Negative 1 | 1/5 |

Overall, exact sentiment agreement was 3/15 (2/11 among comments marked relevant). The review covered only these sampled comments, not all comments in each topic.

## Limitations

 VADER measures general textual sentiment, which does not necessarily indicate an attitude toward AI. Human review covered only 15 comments, so it should not be generalized to entire topics. And there is only 1 human reviewer for now.
