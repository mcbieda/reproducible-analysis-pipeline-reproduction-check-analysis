"""Logistic regression model for iris classification."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from matplotlib.colors import ListedColormap

COLORS = {
    "Iris-setosa":     ("#0072B2", "o"),
    "Iris-versicolor": ("#E69F00", "s"),
    "Iris-virginica":  ("#CC79A7", "^"),
}

BG_COLORS = {
    "Iris-setosa":     "#b3d4e8",
    "Iris-versicolor": "#f5e0b3",
    "Iris-virginica":  "#ecd4e3",
}


def run_logistic_regression(data, report_path, plot_path, scatter_path):
    classes = sorted(data.keys())
    short_names = [cls.split("-")[1] for cls in classes]
    n_classes = len(classes)

    # Build X (petal_length, petal_width) and y (class index)
    X_list, y_list = [], []
    for i, cls in enumerate(classes):
        n = len(data[cls]["petal_length"])
        for j in range(n):
            X_list.append([data[cls]["petal_length"][j], data[cls]["petal_width"][j]])
            y_list.append(i)

    X = np.array(X_list)
    y = np.array(y_list)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )

    clf = LogisticRegression(max_iter=200)
    clf.fit(X_train, y_train)

    test_acc = clf.score(X_test, y_test)
    full_acc = clf.score(X, y)

    # Confusion matrix on test set
    y_pred = clf.predict(X_test)
    cm = [[0] * n_classes for _ in range(n_classes)]
    for true, pred in zip(y_test, y_pred):
        cm[true][pred] += 1

    # Format text report
    title = "Logistic Regression — petal length + petal width"
    sep = "=" * len(title)
    col_w = 12
    cm_header = " " * col_w + "".join(f"{name:>{col_w}}" for name in short_names)
    cm_lines = [cm_header]
    for i, name in enumerate(short_names):
        row_str = f"{name:<{col_w}}" + "".join(f"{cm[i][j]:>{col_w}}" for j in range(n_classes))
        cm_lines.append(row_str)

    lines = [
        title, sep,
        f"Train size: {len(X_train)}",
        f"Test size:  {len(X_test)}",
        f"Accuracy (test set):        {test_acc:.4f}",
        f"Accuracy (full dataset):    {full_acc:.4f}",
        "",
        "Confusion matrix:",
        *cm_lines,
    ]
    report_text = "\n".join(lines)

    with open(report_path, "w") as f:
        f.write(report_text + "\n")

    # Decision boundary meshgrid (400x400, padded by 0.3)
    pad = 0.3
    xx, yy = np.meshgrid(
        np.linspace(X[:, 0].min() - pad, X[:, 0].max() + pad, 400),
        np.linspace(X[:, 1].min() - pad, X[:, 1].max() + pad, 400),
    )
    Z = clf.predict(np.c_[xx.ravel(), yy.ravel()]).reshape(xx.shape)

    bg_color_list = [BG_COLORS[cls] for cls in classes]
    cmap_bg = ListedColormap(bg_color_list)

    def _draw_background(ax):
        ax.pcolormesh(xx, yy, Z, cmap=cmap_bg, vmin=0, vmax=n_classes - 1, shading="nearest")
        ax.contour(xx, yy, Z, levels=[0.5, 1.5], colors="grey", linestyles="--", linewidths=0.8)

    # Plot 1: test set only
    fig, ax = plt.subplots(figsize=(8, 6))
    _draw_background(ax)
    for i, cls in enumerate(classes):
        color, marker = COLORS[cls]
        mask = y_test == i
        ax.scatter(X_test[mask, 0], X_test[mask, 1],
                   c=color, marker=marker, s=70, alpha=0.9,
                   edgecolors="white", linewidths=0.5, label=cls)
    ax.set_xlabel("Petal length (cm)")
    ax.set_ylabel("Petal width (cm)")
    ax.set_title(f"Logistic regression decision boundary (test set, acc={test_acc:.2f})")
    ax.legend()
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(plot_path, dpi=150)
    plt.close(fig)

    # Plot 2: full dataset
    fig, ax = plt.subplots(figsize=(8, 6))
    _draw_background(ax)
    for i, cls in enumerate(classes):
        color, marker = COLORS[cls]
        mask = y == i
        ax.scatter(X[mask, 0], X[mask, 1],
                   c=color, marker=marker, s=60, alpha=0.75,
                   edgecolors="white", linewidths=0.4, label=cls)
    ax.set_xlabel("Petal length (cm)")
    ax.set_ylabel("Petal width (cm)")
    ax.set_title(f"Logistic regression decision boundary (all data, acc={full_acc:.2f})")
    ax.legend()
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(scatter_path, dpi=150)
    plt.close(fig)

    return report_text
