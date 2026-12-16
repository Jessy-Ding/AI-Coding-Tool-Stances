# Exploring Developer Stances Toward Generative AI

Authors: Mengyuan Ding, Ran Fukazawa, Tiantian Ma

We analyzed [1,014 Hacker News comments](data/comments.csv) from [12 threads](docs/DATA_COLLECTION.md) about AI coding tools. Two LLM runs agreed on a stance for 401 comments. Concern was the largest category in that subset (32.4%).

[Report](summary_report_v2.md) · [Human audit](audit_summary_report.md) · [Stance by topic](results/stance_distributions_v2.png)

Use Python 3.12 and the saved v2 labels.

```bash
python -m pip install -r requirements.txt
jupyter lab
```

Open [03](03_sentiment_baselines.ipynb) to compare classifiers or [04](04_stance_by_topic.ipynb) to analyze stance by topic.
