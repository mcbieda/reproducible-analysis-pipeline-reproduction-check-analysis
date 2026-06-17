"""Visualization functions for the iris analysis."""
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from iris.data import COLUMNS

COLORS = {
    "Iris-setosa":     ("#0072B2", "o"),
    "Iris-versicolor": ("#E69F00", "s"),
    "Iris-virginica":  ("#CC79A7", "^"),
}


def _mean(xs):
    return sum(xs) / len(xs)


def _sd(xs):
    m = _mean(xs)
    n = len(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))


def save_chart(data, path):
    """Grouped bar chart: one group per measurement, one bar per class, ±1 SD error bars."""
    fig, ax = plt.subplots(figsize=(10, 6))
    classes = sorted(data.keys())
    n_classes = len(classes)
    bar_width = 0.25
    offsets = [(i - (n_classes - 1) / 2) * bar_width for i in range(n_classes)]
    x = list(range(len(COLUMNS)))

    for i, cls in enumerate(classes):
        means = [_mean(data[cls][col]) for col in COLUMNS]
        sds = [_sd(data[cls][col]) for col in COLUMNS]
        positions = [xi + offsets[i] for xi in x]
        color, _ = COLORS.get(cls, ("#999999", "o"))
        ax.bar(positions, means, bar_width, yerr=sds, label=cls,
               color=color, capsize=4, error_kw={"linewidth": 1.2})

    ax.set_xticks(x)
    ax.set_xticklabels([col.replace("_", "\n") for col in COLUMNS])
    ax.set_ylabel("cm")
    ax.set_title("Iris: mean ± SD by measurement and class")
    ax.legend()
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def save_scatter(data, path):
    """Scatter plot of petal_length vs petal_width for all samples."""
    fig, ax = plt.subplots(figsize=(8, 6))
    for cls in sorted(data.keys()):
        color, marker = COLORS.get(cls, ("#999999", "o"))
        ax.scatter(data[cls]["petal_length"], data[cls]["petal_width"],
                   c=color, marker=marker, s=60, alpha=0.75,
                   edgecolors="white", linewidths=0.4, label=cls)
    ax.set_xlabel("Petal length (cm)")
    ax.set_ylabel("Petal width (cm)")
    ax.set_title("Iris: petal width vs petal length")
    ax.legend()
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
