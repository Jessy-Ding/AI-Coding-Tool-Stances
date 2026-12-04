# Human Review SOP

## 1. Purpose

Conduct an exploratory human review to evaluate LLM-derived stance labels and BERTopic topic assignments.

## 2. Sampling

- Randomly select 5 assigned BERTopic topics (excluding Unassigned, topic -1).
- Randomly sample 5 comments from each selected topic (25 comments total).
- Use random seed 42.
- Sample from all comments in the selected topics, regardless of LLM labels.

## 3. Annotators

Two human annotators (Annotator A and Annotator B) independently review the same 25 comments.

Both annotators must complete Stage 1 before viewing the topic assignments. They should not view each other's annotations or the LLM reviewers' labels before completing both stages.

No third-party adjudication is performed.

## 4. Stage 1 — Blind Stance Labeling

Read each comment without viewing its assigned topic or LLM labels.

Assign exactly one label in the `human_label` column.

First determine whether the comment meaningfully discusses GenAI in developer work. If not, label it Irrelevant. If it is relevant but expresses no clear benefit or concern, label it Neutral.

| Input | Label | Definition |
|---|---|---|
| `c` | Concern | Expresses concerns, risks, limitations, or negative expectations about GenAI in developer work. |
| `b` | Benefit | Expresses benefits, opportunities, or positive expectations about GenAI in developer work. |
| `m` | Mixed | Expresses both meaningful benefits and concerns. |
| `n` | Neutral | Relevant to GenAI in developer work but does not express a clear positive or negative stance. |
| `i` | Irrelevant | Not meaningfully related to GenAI in developer work. |

Full labels are also accepted.

Judge the meaning of the comment rather than individual positive or negative words. Record uncertain cases in the `notes` column.

## 5. Stage 2 — Topic Fit Review

After both annotators complete Stage 1, review the same comments with their assigned BERTopic names. Evaluate topic fit for all 25 comments, including those labeled Irrelevant in Stage 1. Topic fit and stance relevance are evaluated independently.

Assign exactly one value in the `topic_fit` column.

| Input | Label | Definition |
|---|---|---|
| `y` | Yes | The comment clearly discusses the assigned topic. |
| `n` | No | The comment does not meaningfully fit the assigned topic. |
| `u` | Unclear | The topic fit is ambiguous or difficult to determine. |

Full labels are also accepted.

Do not change the Stage 1 labels after viewing topic assignments. Record uncertain cases in the `notes` column.


## 6. Workflow

Run from the repository root:

**Generate annotation files:**

```bash
python appendix/human_review.py sample
```

The script generates four files under `results/appendix/human_checks/`:

- `annotator_a_stance.csv`
- `annotator_b_stance.csv`
- `annotator_a_topic.csv`
- `annotator_b_topic.csv`

The script also generates `results/appendix/human_topic_key.csv` to preserve the sampled topic assignments for evaluation.

**Stage 1:** Annotator A and Annotator B independently complete their respective stance CSV files.

**Stage 2:** After both finish Stage 1, complete the respective topic CSV files.

**Evaluate:**

```bash
python appendix/human_review.py evaluate
```

The evaluation script converts abbreviations into full labels before comparison.

## 7. Evaluation

- Compare each annotator's stance labels with LLM Reviewer A, Reviewer B, and the subset where both LLM reviewers agree (including agreed Irrelevant labels).
- Calculate Human–Human agreement and Cohen's Kappa for stance labels.
- Calculate Human–Human agreement and Cohen's Kappa for Topic Fit.
- Summarize Topic Fit judgments (Yes / No / Unclear) for the selected topics.
- Export individual disagreement cases for qualitative inspection, including Human–Human stance disagreements, Human–Human topic-fit disagreements, and Human–LLM stance disagreements.

The evaluation generates three files under `results/appendix/`:

- `human_agreement.csv`: Agreement and Cohen's Kappa results.
- `human_topic_fit_summary.csv`: Topic Fit label counts for each selected topic.
- `human_disagreements.csv`: Individual disagreement cases for qualitative inspection.

Disagreements are not automatically treated as errors. 

## 8. Limitations

This review uses a small sample of 25 comments from 5 randomly selected topics. It is intended as an exploratory quality check, not a precise estimate of model accuracy.

Unassigned comments and unselected topics are not evaluated. No adjudication is performed, and human annotations are not treated as definitive ground truth.