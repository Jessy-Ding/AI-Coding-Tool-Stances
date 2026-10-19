"""Summarize existing VADER sentiment by the saved seed-42 BERTopic topics."""

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_COMMENTS = ROOT / "data/comments.csv"
DEFAULT_ASSIGNMENTS = ROOT / "results/BERTopic_seed42_assignments.csv"
DEFAULT_PREDICTIONS = ROOT / "results/vader_predictions.csv"
DEFAULT_OUTPUT_DIR = ROOT / "results/topic_sentiment"
SENTIMENTS = ("Positive", "Negative", "Neutral")
DEFAULT_REVIEW_TOPICS = (1, 6, 8)

TOPIC_DESCRIPTIONS = {
    0: "Broad AI, human work, and generated code",
    1: "LLM code understanding and productivity",
    2: "Coding tools and agents",
    3: "Code comments, agents, and context",
    4: "Local models and hardware requirements",
    5: "Copilot, advertising, and pull requests",
    6: "Model pricing and infrastructure costs",
    7: "Vibe coding and software creation",
    8: "Programming education and self-teaching",
    9: "Business and consumer discussion",
    10: "Reading, books, and miscellaneous tools",
    11: "Testing, coverage, and time",
    12: "Ambiguous general discussion",
    13: "Interfaces and desktop/terminal tools",
    14: "Jobs and workplace arrangements",
}


def read_input(
    path: Path,
    required_columns: set[str],
    expected_comments: int | None,
) -> pd.DataFrame:
    frame = pd.read_csv(
        path,
        dtype={"doc_id": "string", "thread_group": "string"},
    )
    missing_columns = required_columns - set(frame.columns)
    if missing_columns:
        raise ValueError(f"{path.name}: missing columns {sorted(missing_columns)}")
    if frame.empty:
        raise ValueError(f"{path.name}: no records")
    if expected_comments is not None and len(frame) != expected_comments:
        raise ValueError(
            f"{path.name}: expected {expected_comments} records, found {len(frame)}"
        )
    if (
        frame["doc_id"].isna().any()
        or frame["doc_id"].str.strip().eq("").any()
        or frame["doc_id"].duplicated().any()
    ):
        raise ValueError(f"{path.name}: doc_id values must be present and unique")
    if (
        frame["thread_group"].isna().any()
        or frame["thread_group"].str.strip().eq("").any()
    ):
        raise ValueError(f"{path.name}: thread_group values must be present")
    return frame


def require_matching_rows(
    merged: pd.DataFrame,
    other_thread_column: str,
    expected_comments: int | None,
) -> None:
    if expected_comments is not None and len(merged) != expected_comments:
        raise ValueError(
            f"Join produced {len(merged)} rows, expected {expected_comments}"
        )
    if merged["thread_group"].ne(merged[other_thread_column]).any():
        raise ValueError(f"thread_group values do not match in {other_thread_column}")


def load_merged_data(
    comments_path: Path,
    assignments_path: Path,
    predictions_path: Path,
    expected_comments: int | None,
) -> pd.DataFrame:
    comments = read_input(
        comments_path,
        {"doc_id", "thread_group", "text"},
        expected_comments,
    )
    assignments = read_input(
        assignments_path,
        {"doc_id", "thread_group", "topic_id"},
        expected_comments,
    )
    predictions = read_input(
        predictions_path,
        {"doc_id", "thread_group", "compound"},
        expected_comments,
    )

    merged = comments.merge(
        assignments,
        on="doc_id",
        how="outer",
        suffixes=("", "_topic"),
        indicator=True,
        validate="one_to_one",
    )
    if not merged["_merge"].eq("both").all():
        raise ValueError(
            f"{comments_path.name} and {assignments_path.name} have "
            "different doc_id sets"
        )
    merged = merged.drop(columns="_merge")
    require_matching_rows(merged, "thread_group_topic", expected_comments)

    merged = merged.merge(
        predictions,
        on="doc_id",
        how="outer",
        suffixes=("", "_vader"),
        indicator=True,
        validate="one_to_one",
    )
    if not merged["_merge"].eq("both").all():
        raise ValueError(
            f"{comments_path.name} and {predictions_path.name} have "
            "different doc_id sets"
        )
    merged = merged.drop(columns="_merge")
    require_matching_rows(merged, "thread_group_vader", expected_comments)

    if merged["text"].isna().any() or merged["text"].str.strip().eq("").any():
        raise ValueError("comments.csv contains empty text")
    merged["topic_id"] = pd.to_numeric(merged["topic_id"], errors="raise")
    if merged["topic_id"].isna().any() or merged["topic_id"].mod(1).ne(0).any():
        raise ValueError("topic_id values must be integers")
    merged["topic_id"] = merged["topic_id"].astype(int)
    merged["compound"] = pd.to_numeric(merged["compound"], errors="raise")
    if (
        merged["compound"].isna().any()
        or (~merged["compound"].between(-1, 1)).any()
    ):
        raise ValueError("compound scores must be present and between -1 and 1")

    merged["sentiment"] = "Neutral"
    merged.loc[merged["compound"] >= 0.05, "sentiment"] = "Positive"
    merged.loc[merged["compound"] <= -0.05, "sentiment"] = "Negative"
    return merged


def build_summary(
    data: pd.DataFrame,
    topic_descriptions: dict[int, str],
) -> pd.DataFrame:
    counts = (
        data.groupby(["topic_id", "sentiment"])
        .size()
        .unstack(fill_value=0)
        .reindex(columns=SENTIMENTS, fill_value=0)
    )
    rows = []
    topic_ids = sorted(topic_id for topic_id in counts.index if topic_id != -1)
    if -1 in counts.index:
        topic_ids.append(-1)

    for topic_id in topic_ids:
        topic_counts = counts.loc[topic_id]
        topic_size = int(topic_counts.sum())
        description = (
            "Outliers (unassigned)"
            if topic_id == -1
            else topic_descriptions.get(topic_id, "No saved description")
        )
        row = {
            "topic_id": topic_id,
            "topic_description": description,
            "topic_size": topic_size,
        }
        for sentiment in SENTIMENTS:
            row[f"{sentiment.lower()}_count"] = int(topic_counts[sentiment])
            row[f"{sentiment.lower()}_percentage"] = (
                100 * topic_counts[sentiment] / topic_size
            )
        rows.append(row)
    return pd.DataFrame(rows)


def save_chart(summary: pd.DataFrame, output_path: Path, title: str) -> None:
    plot_data = summary.copy()
    plot_data["_order"] = plot_data["topic_id"].map(
        lambda topic_id: (1, topic_id) if topic_id == -1 else (0, topic_id)
    )
    plot_data = plot_data.sort_values("_order").reset_index(drop=True)
    positions = range(len(plot_data))
    labels = [
        f"Topic {row.topic_id}: {row.topic_description} (n={row.topic_size})"
        for row in plot_data.itertuples()
    ]
    colors = {
        "Positive": "#2a9d8f",
        "Negative": "#e76f51",
        "Neutral": "#9aa0a6",
    }

    fig, ax = plt.subplots(figsize=(13, max(7.5, len(plot_data) * 0.48)))
    left = pd.Series(0.0, index=plot_data.index)
    for sentiment in SENTIMENTS:
        values = plot_data[f"{sentiment.lower()}_percentage"]
        bars = ax.barh(
            positions,
            values,
            left=left,
            color=colors[sentiment],
            label=sentiment,
            edgecolor="white",
            linewidth=0.5,
        )
        for bar, value, start in zip(bars, values, left):
            if value >= 8:
                ax.text(
                    start + value / 2,
                    bar.get_y() + bar.get_height() / 2,
                    f"{value:.0f}%",
                    ha="center",
                    va="center",
                    fontsize=8,
                    color="white",
                )
        left += values

    if -1 in plot_data["topic_id"].values:
        outlier_position = plot_data.index[plot_data["topic_id"].eq(-1)][0]
        if outlier_position > 0:
            ax.axhline(outlier_position - 0.5, color="#555555", linestyle="--", linewidth=0.8)

    ax.set_yticks(list(positions), labels)
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel("Comments within topic (%)")
    ax.grid(axis="x", alpha=0.2)
    ax.set_axisbelow(True)
    fig.suptitle(title, y=0.97)
    fig.legend(
        *ax.get_legend_handles_labels(),
        title="VADER sentiment",
        loc="upper center",
        bbox_to_anchor=(0.5, 0.93),
        ncol=3,
    )
    fig.subplots_adjust(left=0.48, right=0.98, top=0.85, bottom=0.08)
    fig.savefig(output_path, dpi=180)
    plt.close(fig)


def save_review_sample(
    data: pd.DataFrame,
    output_path: Path,
    review_topics: tuple[int, ...],
    sample_size: int,
) -> None:
    sample_parts = []
    for topic_id in review_topics:
        topic_data = data.loc[data["topic_id"].eq(topic_id)]
        if len(topic_data) < sample_size:
            raise ValueError(
                f"Topic {topic_id} has {len(topic_data)} comments; "
                f"at least {sample_size} required"
            )
        sample_parts.append(topic_data.sample(n=sample_size, random_state=42))

    review = pd.concat(sample_parts, ignore_index=True)
    review["topic_relevant"] = ""
    review["human_sentiment"] = ""
    review["notes"] = ""
    review = review[
        [
            "doc_id",
            "topic_id",
            "text",
            "compound",
            "sentiment",
            "topic_relevant",
            "human_sentiment",
            "notes",
        ]
    ]
    review.to_csv(output_path, index=False)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--comments", type=Path, default=DEFAULT_COMMENTS)
    parser.add_argument("--assignments", type=Path, default=DEFAULT_ASSIGNMENTS)
    parser.add_argument("--predictions", type=Path, default=DEFAULT_PREDICTIONS)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    parser.add_argument(
        "--expected-comments",
        type=int,
        help="optionally require this many records in each input and in the join",
    )
    parser.add_argument(
        "--topic-descriptions",
        type=Path,
        help="optional JSON object mapping topic IDs to descriptions",
    )
    parser.add_argument(
        "--chart-title",
        default="VADER Sentiment Distribution by BERTopic Topic (Seed 42)",
    )
    parser.add_argument(
        "--review-topics",
        type=int,
        nargs="+",
        default=DEFAULT_REVIEW_TOPICS,
        metavar="TOPIC_ID",
        help="topic IDs to sample for manual review (default: 1 6 8)",
    )
    parser.add_argument(
        "--review-sample-size",
        type=int,
        default=5,
        help="comments to sample per review topic (default: 5)",
    )
    parser.add_argument(
        "--skip-review-sample",
        action="store_true",
        help="do not create a manual-review CSV",
    )
    args = parser.parse_args()
    if args.expected_comments is not None and args.expected_comments < 1:
        parser.error("--expected-comments must be greater than zero")
    if args.review_sample_size < 1:
        parser.error("--review-sample-size must be greater than zero")
    return args


def load_topic_descriptions(path: Path | None) -> dict[int, str]:
    if path is None:
        return TOPIC_DESCRIPTIONS.copy()
    with path.open(encoding="utf-8") as handle:
        descriptions = json.load(handle)
    if not isinstance(descriptions, dict):
        raise ValueError(f"{path.name}: expected a JSON object of topic descriptions")

    parsed = {}
    for topic_id, description in descriptions.items():
        try:
            parsed_topic_id = int(topic_id)
        except (TypeError, ValueError) as error:
            raise ValueError(
                f"{path.name}: topic IDs must be integers, got {topic_id!r}"
            ) from error
        if not isinstance(description, str) or not description.strip():
            raise ValueError(
                f"{path.name}: description for topic {topic_id!r} must be nonempty text"
            )
        parsed[parsed_topic_id] = description
    return parsed


def main() -> None:
    args = parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    data = load_merged_data(
        args.comments,
        args.assignments,
        args.predictions,
        args.expected_comments,
    )
    summary = build_summary(data, load_topic_descriptions(args.topic_descriptions))

    summary_path = args.output_dir / "topic_sentiment_summary.csv"
    chart_path = args.output_dir / "topic_sentiment_distribution.png"
    review_path = args.output_dir / "topic_sentiment_review.csv"

    summary.to_csv(summary_path, index=False, float_format="%.2f")
    save_chart(summary, chart_path, args.chart_title)
    if args.skip_review_sample:
        print("Skipped manual-review sample.")
    else:
        save_review_sample(
            data,
            review_path,
            tuple(args.review_topics),
            args.review_sample_size,
        )
        print(f"Saved local review sample: {review_path}")
    print(f"Validated and analyzed {len(data)} comments.")
    print(f"Saved topic summary: {summary_path}")
    print(f"Saved topic chart: {chart_path}")


if __name__ == "__main__":
    main()
