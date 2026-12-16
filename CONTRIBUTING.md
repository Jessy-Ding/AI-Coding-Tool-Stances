# Working with the analysis

The [collection record](docs/DATA_COLLECTION.md) documents the sample and its checksum. Keep [comments.csv](data/comments.csv) fixed so the saved embeddings, labels, and topic assignments stay aligned.

## Notebook guide

| Stage | Entry point | Output |
| --- | --- | --- |
| Topic modeling | [01](01_embed_topics.ipynb) | MiniLM embeddings, LDA and BERTopic comparisons, and cluster assignments |
| Stance labeling | [02](02_labels.ipynb), [02b](02b_mixed_discovery_sampling.ipynb), [02c](02c_relabel_v2.ipynb) | Original labels, codebook development samples, and revised labels |
| Classification | [03](03_sentiment_baselines.ipynb) | Predictions and Macro-F1 against agreed labels |
| Topic analysis | [04](04_stance_by_topic.ipynb) | Stance shares and bootstrap intervals by comment and thread |
| Human review | [05](05_human_audit.ipynb), [06](06_topic_name_check.ipynb) | Label audit and reviewed topic names |

For a new topic run, review cluster names before running 04. The labeling and review notebooks include manual steps and saved samples. Reuse the checked-in decisions for the published tables. Private sampling keys are excluded from Git.

## Sensitivity checks

The [main analysis](summary_report_v2.md) uses the original topic assignments and v2 labels. For the [v1 comparison](REPORT.md), set `LABELS_FILE = "labels_all.csv"` and `OUT_SUFFIX = ""` in 03 and 04. The v2 defaults are `"labels_all_v2.csv"` and `"_v2"`.

The [26-comment regrouping](results/topic_refinement/README.md) examines a single cluster. Keep new experiments in [appendix/](appendix/) and write their outputs to `results/appendix/`. Record the input version, settings, evaluation split, and limitations in the pull request.

Keep raw exports, platform identifiers, credentials, and private review keys out of Git. Share aggregate results when discussing the sample.

## Project history

[Original proposal](docs/Project_Proposal.docx) · [October review](docs/REVIEW_2026-10-24.md) · [First analysis draft](summary_report_draft.md)
