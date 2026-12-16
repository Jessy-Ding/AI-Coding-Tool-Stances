"""
Generate a stacked bar chart of v2 stance distributions across all
BERTopic groups, including Unassigned. Groups with fewer than 15 usable
comments are shown with lighter shading for descriptive purposes only.

Output: results/stance_distributions_v2.png
"""

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from matplotlib.patches import Patch

RESULTS = Path("results")
LABELS = ["Benefit", "Concern", "Mixed", "Neutral"]
COLORS = ["#4C956C", "#CC7474", "#D5AC59", "#929BA8"]
MIN_USABLE = 15

# Load existing results
labels = pd.read_csv(
    RESULTS / "labels_all_v2.csv", dtype={"id": str}
)
topics = pd.read_csv(
    RESULTS / "topic_assignments.csv", dtype={"id": str}
)
names = pd.read_csv(RESULTS / "topic_names.csv")

# Merge labels and original BERTopic assignments
d = labels.merge(
    topics[["id", "bertopic_topic"]],
    on="id",
    validate="one_to_one"
)

# Keep agreed relevant comments
u = d[d.agreed_rel].copy()

# Count stances within each topic
counts = pd.crosstab(
    u["bertopic_topic"], u["label_a"]
).reindex(columns=LABELS, fill_value=0)

# Include all 14 topics and Unassigned
counts = counts.reindex(range(-1, 14), fill_value=0)

n = counts.sum(axis=1)

# Calculate percentages, handling groups with no usable comments
shares = counts.div(n.replace(0, float("nan")), axis=0) * 100
shares = shares.fillna(0)

# Sort nonempty groups by Concern-minus-Benefit difference
contrast = shares["Concern"] - shares["Benefit"]
order = contrast[n > 0].sort_values().index.tolist()

# Place groups with no usable comments at the bottom
order = n[n == 0].index.tolist() + order

shares = shares.loc[order]

# Use finalized topic names
topic_names = names.set_index("topic")["name"].to_dict()
topic_names[-1] = "Unassigned"

shares.index = [
    f"{topic_names[t]} (n={n[t]})"
    for t in shares.index
]

# Plot stacked bar chart
ax = shares.plot(
    kind="barh",
    stacked=True,
    figsize=(10, 5),
    color=COLORS,
    width=0.7
)

# Use lighter shading for groups below the interpretation threshold
for container in ax.containers:
    for bar, topic_id in zip(container.patches, order):
        if n[topic_id] < MIN_USABLE:
            bar.set_alpha(0.35)

# Configure axes
ax.set_xlabel("Share of usable comments")
ax.set_ylabel("")
ax.set_xlim(0, 100)
ax.xaxis.set_major_formatter(PercentFormatter(100))

# Create legend handles using the original colors
# to avoid inheriting the transparency of individual bars
handles = [
    Patch(facecolor=color, label=label)
    for color, label in zip(COLORS, LABELS)
]

ax.legend(
    handles=handles,
    loc="upper center",
    bbox_to_anchor=(0.5, 1.12),
    ncol=4,
    frameon=False
)

# Annotate groups with no usable comments
for i, name in enumerate(shares.index):
    if "(n=0)" in name:
        ax.text(
            2, i, "No usable comments",
            va="center",
            color="gray",
            fontsize=9,
            style="italic"
        )

# Save and display the figure
plt.tight_layout()
plt.savefig(
    RESULTS / "stance_distributions_v2.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()