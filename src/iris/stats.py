"""Hand-rolled descriptive statistics for the iris analysis."""
import math
from iris.data import COLUMNS


def mean(xs):
    return sum(xs) / len(xs)


def median(xs):
    s = sorted(xs)
    n = len(s)
    mid = n // 2
    if n % 2 == 1:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2


def sd(xs):
    m = mean(xs)
    n = len(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))


def format_stats(data):
    lines = []
    for cls in sorted(data.keys()):
        sep = "=" * 60
        lines.append(sep)
        lines.append(cls)
        lines.append(sep)
        lines.append(f"{'variable':<16} {'mean':>10} {'median':>10} {'sd':>10}")
        for col in COLUMNS:
            xs = data[cls][col]
            lines.append(
                f"{col:<16} {mean(xs):>10.4f} {median(xs):>10.4f} {sd(xs):>10.4f}"
            )
        lines.append("")
    return "\n".join(lines)
