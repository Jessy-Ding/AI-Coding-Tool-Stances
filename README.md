# AI Coding Discussions

Practical NLP course project. The group can use the shared data to explore other methods.

Read [REPORT.md](REPORT.md) for the dataset, methods, results, discussion and conclusions.

## Files

- `data/comments.csv`: 1,014 cleaned comments. Columns: `doc_id`, `thread_group`, `text`.
- `data/machine_reviews.csv`: machine reference labels for 60 sampled comments.
- `data/review_protocol.json`: sampling and labeling rules.
- `src/run_analysis.py`: VADER, LDA, BERTopic and GoEmotions.
- `src/evaluate.py`: topic diagnostics and comparisons with machine reference labels.
- `results/`: outputs and intermediate files from the shared comments.

## Run

Python 3.12:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/run_analysis.py --topics --emotions --output-dir results/my_run
python src/evaluate.py --results-dir results/my_run
```

Add `--offline` to use cached model weights. Choose an empty output directory.

## Intermediate files

- `count_matrix.npz`: word counts. Rows follow `document_index.csv`, columns follow `vocabulary.csv`.
- `LDA_*_document_weights.npy`: document topic weights in the same row order.
- `embeddings.npy`: MiniLM vectors. Rows follow `embedding_index.csv`.
- `*_assignments.csv`, `topic_words.json`: topic assignments and topic words.
- `vader_predictions.csv`, `goemotions_predictions.csv`: scores and mapped labels.
- `topic_metrics.csv`, `topic_stability.csv`, `proxy_diagnostics.csv`: evaluation results.

Machine reference labels are not human ground truth. Text remains pseudonymized. Keep the data repository private.
