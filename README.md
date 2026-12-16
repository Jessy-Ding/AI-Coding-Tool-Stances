# Exploring Developer Stances Toward Generative AI

CS6120 Practical Natural Language Processing · Northeastern University · Fall 2026

We analyzed [1,014 pseudonymized Hacker News comments](data/comments.csv) from [12 selected threads](docs/DATA_COLLECTION.md) about AI coding tools. After [comparing LDA and BERTopic](01_embed_topics.ipynb), we used BERTopic to group 686 comments into 14 topics. The remaining 328 were unassigned.

Using our [codebook](codebook/codebook_v1.2_frozen.md), two runs of the same LLM agreed on a stance for 401 comments. Concern was the most common stance in this subset (32.4%), followed by Neutral (24.4%), Benefit (21.9%), and Mixed (21.2%).

[Main report](summary_report_v2.md) · [Human audit](audit_summary_report.md) · [Stance by topic](results/stance_distributions_v2.png) · [Classifier scores](results/sentiment_metrics_v2.csv)

## Run the analysis

From the repository root on macOS or Linux, start JupyterLab with Python 3.12.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab
```

Run either notebook independently using the [saved inputs](results/). Both default to v2 labels. We use v1 for sensitivity checks.

- [03 · Stance classification](03_sentiment_baselines.ipynb) compares VADER, GoEmotions, and logistic regression.
- [04 · Stance by topic](04_stance_by_topic.ipynb) estimates stance shares and compares intervals from resampling comments or entire threads.
