"""Market-state classification — runnable demo on synthetic data.

Three pre-registered states, all known at D0 close:
RISK_ON / NEUTRAL / RISK_OFF, from a 5-day smoothed index
return plus market breadth and a downside-diffusion measure.

This is a *demonstration* of the state definition. It uses
synthetic inputs and illustrative thresholds, not live data
and not the production thresholds.

Run:  python src/regime.py
No third-party dependencies; only the standard library.
"""

from __future__ import annotations

import random
from statistics import mean


def smooth(values, window=5):
    """Simple moving average, same length, front-padded with the first value."""
    out = []
    for i in range(len(values)):
        start = max(0, i - window + 1)
        out.append(mean(values[start : i + 1]))
    return out


def classify_state(smoothed_return, breadth, down_diff):
    """Classify one day.

    breadth: share of names up, 0..1.
    down_diff: downside-diffusion measure, higher = more names falling.
    Thresholds here are illustrative only.
    """
    if smoothed_return > 0.008 and breadth > 0.55 and down_diff < 0.30:
        return "RISK_ON"
    if smoothed_return < -0.008 and breadth < 0.45 and down_diff > 0.45:
        return "RISK_OFF"
    return "NEUTRAL"


def demo(seed=11, n=60):
    rng = random.Random(seed)
    index_ret = [rng.gauss(0, 0.012) for _ in range(n)]
    breadth = [min(1.0, max(0.0, 0.5 + 8 * r + rng.gauss(0, 0.08))) for r in index_ret]
    down_diff = [min(1.0, max(0.0, 0.4 - 6 * r + rng.gauss(0, 0.08))) for r in index_ret]
    smoothed = smooth(index_ret, window=5)

    counts = {"RISK_ON": 0, "NEUTRAL": 0, "RISK_OFF": 0}
    for s, b, d in zip(smoothed, breadth, down_diff):
        counts[classify_state(s, b, d)] += 1

    print(f"n={n} days (synthetic)")
    print(f"smoothed index return, last 5: {[round(x, 4) for x in smoothed[-5:]]}")
    print(f"states: {counts}")
    return counts


if __name__ == "__main__":
    demo()
