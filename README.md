# Exploring Developer Stances Toward Generative AI

How do developers weigh the benefits and drawbacks of AI coding tools? We analyzed [1,014 Hacker News comments](docs/DATA_COLLECTION.md) from 12 discussions using topic modeling, stance classification, and human review.

## Findings

- **Topics.** We compared LDA and BERTopic. BERTopic produced more stable clusters across runs, assigning 686 comments to 14 topics and leaving 328 unassigned.
- **Stance.** Two runs of the same language model applied our [codebook](codebook/codebook_v1.2_frozen.md) and agreed on a stance for 401 comments. Concern led at 32.4%, followed by Neutral (24.4%), Benefit (21.9%), and Mixed (21.2%).
- **Classification.** Logistic regression on MiniLM embeddings scored 0.421 Macro-F1 with entire threads held out. GoEmotions scored 0.284 and VADER scored 0.221 against the same reference labels.

In the AI agents topic, Concern exceeded Benefit by 32.6 percentage points. One discussion supplied 58% of the usable comments. Resampling whole threads widened the 95% interval to −16.7 to +48.3 points, so the direction of the difference remains uncertain across discussions.

[Full report](summary_report_v2.md) · [Human audit](audit_summary_report.md) · [Stance by topic](results/stance_distributions_v2.png) · [Classifier scores](results/sentiment_metrics_v2.csv)

## Run the analysis

From the repository root, use a Python 3.12 virtual environment.

```bash
python -m pip install -r requirements.txt
jupyter lab
```

The saved [inputs](results/) let you run [classifier evaluation](03_sentiment_baselines.ipynb) and [stance by topic](04_stance_by_topic.ipynb) independently. Both use v2 labels by default. See the [analysis guide](CONTRIBUTING.md) for topic modeling, manual review, and sensitivity checks.

## Origins

Mengyuan Ding, Ran Fukazawa, and Tiantian Ma developed this project for CS6120 Practical Natural Language Processing at Northeastern University, Oakland, in Fall 2026.
