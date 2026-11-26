# Appendix Experiments

## 1. Topic-level Stance Distribution
### Purpose
Add a supplementary visualization to the topic-level stance analysis in [04_stance_by_topic.ipynb](../04_stance_by_topic.ipynb).
### Method
Reuse the stance distribution calculated in [Notebook 04](../04_stance_by_topic.ipynb) to visualize the proportions of Concern, Benefit, Mixed, and Neutral across BERTopic topics.

Run the command from the project root directory:

```
python appendix/topic_stance_distribution.py
```
### Settings
Use the existing [`results/stance_by_topic.csv`](../results/stance_by_topic.csv). Include all topics, with unassigned comments displayed separately.
### Results
Generate a 100% stacked bar chart saved to [`results/appendix/topic_stance_distribution.png`](../results/appendix/topic_stance_distribution.png). The chart displays the four stance categories.
### Limitations
- This analysis depends on the output of Notebook 04. If `stance_by_topic.csv` is updated, the script must be rerun to update the visualization.
- The distributions are based on agreed-relevant LLM labels rather than human-verified ground truth.

## 2. Topic-stratified Human Review (Optional)

### Purpose
Conduct a small exploratory human review to assess the agreement between human and LLM stance labels and examine the interpretability of BERTopic topic assignments.

### Method
Randomly select 5 assigned BERTopic topics (excluding topic -1), then sample 5 comments from each topic (25 comments total).

Two human annotators independently review the same comments in two stages:

- **Stage 1 — Blind Stance Labeling:** Assign Concern, Benefit, Mixed, Neutral, or Irrelevant without viewing topic assignments or LLM labels.
- **Stage 2 — Topic Fit Review:** Assess whether each comment fits its assigned BERTopic topic (Yes / No / Unclear).

After annotation, calculate agreement and Cohen's Kappa for Human–Human and Human–LLM stance comparisons, as well as Human–Human topic-fit agreement. Export disagreement cases for qualitative inspection.

See [Human Review SOP](HUMAN_REVIEW_SOP.md) for annotation guidelines.

### Settings
- Random seed: 42
- Sampling: 5 topics × 5 comments = 25 comments
- Annotators: 2
- Stance labels: Concern / Benefit / Mixed / Neutral / Irrelevant
- Topic fit: Yes / No / Unclear

Run from the project root:

```bash
python appendix/human_review.py sample
```

After both annotators complete the review:

```bash
python appendix/human_review.py evaluate
```

### Results
The sampling script generates four annotation templates under `results/appendix/human_checks/`, along with `results/appendix/human_topic_key.csv`.

Once human annotation is completed, the evaluation script generates:

- `results/appendix/human_agreement.csv`
- `results/appendix/human_topic_fit_summary.csv`
- `results/appendix/human_disagreements.csv`

Human review results are pending.

### Limitations
- The 25-comment sample covers only 5 randomly selected assigned topics and is not representative of all comments or topics.
- Human annotations are exploratory judgments rather than definitive ground truth.
- No adjudication is performed, and the small sample limits the interpretation of agreement statistics.