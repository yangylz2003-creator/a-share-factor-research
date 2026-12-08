"""Tests for src/evaluation.py — run with: python -m pytest tests/ -q
or: python tests/test_evaluation.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from evaluation import lift, rank_ic, topk_hit_rate


def test_rank_ic_perfect():
    assert abs(rank_ic([1, 2, 3, 4], [1, 2, 3, 4]) - 1.0) < 1e-9


def test_rank_ic_reversed():
    assert abs(rank_ic([1, 2, 3, 4], [4, 3, 2, 1]) + 1.0) < 1e-9


def test_topk_hit_rate():
    hit, top = topk_hit_rate([0.1, 0.9, 0.5, 0.8], [0, 1, 0, 1], k=2)
    assert hit == 1.0
    assert top == [1, 3]


def test_lift():
    abs_lift, ratio = lift(0.4711, 0.0564)
    assert abs(abs_lift - 0.4147) < 1e-4
    assert abs(ratio - 8.35) < 0.05


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"ok: {name}")
    print("all tests passed")
