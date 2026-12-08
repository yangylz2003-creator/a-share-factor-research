"""Core evaluation metrics — runnable demo on synthetic data.

Implements the three metrics used most often in this repo:
RankIC, TopK hit rate, and lift over the base rate.

Run:  python src/evaluation.py
No third-party dependencies; only the standard library.
"""

from __future__ import annotations

import math
import random
from statistics import mean


def _rank(values):
    """Average ranks, 0-based, handling ties by averaging."""
    order = sorted(range(len(values)), key=lambda i: values[i])
    ranks = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        avg = (i + j) / 2.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    return ranks


def _pearson(xs, ys):
    n = len(xs)
    mx, my = mean(xs), mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(
        sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)
    )
    return num / den if den else 0.0


def rank_ic(factor, forward_return):
    """Spearman correlation between factor values and forward returns."""
    if len(factor) != len(forward_return) or len(factor) < 3:
        raise ValueError("need at least 3 matched observations")
    return _pearson(_rank(factor), _rank(forward_return))


def topk_hit_rate(factor, labels, k=3):
    """Hit rate among the top-k names by factor value.

    labels: 1 for a hit (e.g. T+1 strict up move), else 0.
    """
    if k <= 0 or k > len(factor):
        raise ValueError("k out of range")
    top = sorted(range(len(factor)), key=lambda i: factor[i], reverse=True)[:k]
    return sum(labels[i] for i in top) / k, top


def lift(hit_rate, base_rate):
    """Absolute lift (pp) and ratio over the base rate."""
    return hit_rate - base_rate, (hit_rate / base_rate if base_rate else float("nan"))


def demo(seed=7, n=200):
    rng = random.Random(seed)
    # Synthetic day: factor is weakly informative, not a real signal.
    factor = [rng.gauss(0, 1) for _ in range(n)]
    fwd = [0.4 * f + rng.gauss(0, 1) for f in factor]
    labels = [1 if r > 1.0 else 0 for r in fwd]  # strict-ish up move
    base_rate = sum(labels) / n

    ic = rank_ic(factor, fwd)
    hit, top = topk_hit_rate(factor, labels, k=10)
    abs_lift, ratio = lift(hit, base_rate)

    print(f"n={n}  base_rate={base_rate:.3f}")
    print(f"RankIC={ic:.3f}")
    print(f"Top10 hit_rate={hit:.3f}  lift={abs_lift:+.3f} ({abs_lift*100:+.1f}pp)  ratio={ratio:.2f}x")
    print(f"Top10 indices (first 5): {top[:5]}")
    return {"rank_ic": ic, "hit_rate": hit, "base_rate": base_rate}


if __name__ == "__main__":
    demo()
