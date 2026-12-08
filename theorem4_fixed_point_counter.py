#!/usr/bin/env python3
"""
Theorem 4 Direct Kaprekar Fixed-Point Counter (Generating-Function Evaluator)

Computes the exact number of distinct parametric Kaprekar fixed points N_param(x)
for any digit length x >= 1 directly from the ordinary generating functions
G_A(t) through G_E(t) proved in Theorem 4 of:

  Atreya Ghoshal & Kalpna Sharma,
  "Kaprekar's Routine: Parametric Fixed-Point Families, Diophantine Multiplicity,
   and Zero-Attractor Characterization"

Usage:
  python3 theorem4_fixed_point_counter.py 12
  python3 theorem4_fixed_point_counter.py 1 100
  python3 theorem4_fixed_point_counter.py        # interactive prompt
"""

from __future__ import annotations

import sys


def _coin_change_count(target: int, coins: list[int]) -> int:
    """Return [t^target] prod_{k in coins} 1/(1 - t^k) in O(target * len(coins)) time."""
    if target < 0:
        return 0
    dp = [0] * (target + 1)
    dp[0] = 1
    for coin in coins:
        for s in range(coin, target + 1):
            dp[s] += dp[s - coin]
    return dp[target]


def count_parametric_fixed_points(x: int) -> dict[str, int | float]:
    """
    Evaluate Theorem 4 generating functions at digit length x.

    Returns per-family counts (A..E), the C∩D overlap indicator 1_{9|x, x>=9},
    the exact distinct parametric count N_param(x), and the asymptotic x^3 / 1296.
    """
    if x < 1:
        return {
            "x": x,
            "A": 0,
            "B": 0,
            "C": 0,
            "D": 0,
            "E": 0,
            "overlap": 0,
            "N_param": 0,
            "asymptotic_x3_1296": 0.0,
        }

    c_a = 1 if x >= 3 and (x - 3) % 3 == 0 else 0
    c_b = 1 if x >= 4 and (x - 4) % 2 == 0 else 0
    c_c = _coin_change_count(x - 9, [9, 2])
    c_d = _coin_change_count(x - 9, [9, 14])
    c_e = _coin_change_count(x - 8, [2, 2, 6, 9])
    overlap = 1 if x >= 9 and x % 9 == 0 else 0
    total = c_a + c_b + c_c + c_d + c_e - overlap

    return {
        "x": x,
        "A": c_a,
        "B": c_b,
        "C": c_c,
        "D": c_d,
        "E": c_e,
        "overlap": overlap,
        "N_param": total,
        "asymptotic_x3_1296": (x ** 3) / 1296.0,
    }


def main() -> None:
    if len(sys.argv) >= 3:
        start, end = int(sys.argv[1]), int(sys.argv[2])
    elif len(sys.argv) == 2:
        start = end = int(sys.argv[1])
    elif sys.stdin.isatty():
        raw = input("Enter digit length x (or 'start end', e.g. '1 20'): ").strip().split()
        if len(raw) >= 2:
            start, end = int(raw[0]), int(raw[1])
        elif len(raw) == 1:
            start = end = int(raw[0])
        else:
            start, end = 1, 20
    else:
        start, end = 1, 20

    print(f"{'x':>5} | {'A':>3} {'B':>3} {'C':>4} {'D':>4} {'E':>7} | {'C∩D':>3} | {'N_param(x)':>10} | {'x^3/1296':>10}")
    print("-" * 68)
    for x in range(start, end + 1):
        r = count_parametric_fixed_points(x)
        print(
            f"{r['x']:>5} | {r['A']:>3} {r['B']:>3} {r['C']:>4} {r['D']:>4} {r['E']:>7} | "
            f"{r['overlap']:>3} | {r['N_param']:>10} | {r['asymptotic_x3_1296']:>10.2f}"
        )


if __name__ == "__main__":
    main()
