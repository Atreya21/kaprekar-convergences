#!/usr/bin/env python3
"""
Comprehensive Verification Suite for Kaprekar's Routine Theorems 1-4

Verifies:
  1. Theorem 1 (Dupleic zero-attractor collapse for x = 2..20)
  2. Theorem 2 (All 21,193 parametric instances across x = 1..100 are valid fixed points)
  3. Theorem 3 (C ∩ D intersection occurs iff 9 | x, x >= 9 -> 11 overlaps in x = 1..100)
  4. Theorem 4 (Exact O(x) generating-function count N_param(x) matches Diophantine solvers
     across x = 1..100 with 0 mismatches, and N_param(x) / (x^3/1296) -> 1 asymptotically)
  5. Exhaustive multiset coverage check for x = 1..max_exhaustive (default 10; pass --exhaustive 14 or 17)

Usage:
  python3 verify_all_kaprekar_theorems.py
  python3 verify_all_kaprekar_theorems.py --exhaustive 14
"""

from __future__ import annotations

import itertools
import re
import sys

from theorem4_fixed_point_counter import count_parametric_fixed_points


def expand_notation(notation_str: str) -> str:
    tokens = re.findall(r"(\d+)\(([^)]+)\)", notation_str)
    out = []
    for digit, expr in tokens:
        count = int(eval(expr, {"__builtins__": None}, {}))
        if count > 0:
            out.append(digit * count)
    return "".join(out)


def is_fixed_point(num_str: str) -> bool:
    x = len(num_str)
    desc = "".join(sorted(num_str, reverse=True))
    asc = "".join(sorted(num_str))
    diff = str(int(desc) - int(asc)).zfill(x)
    return diff == num_str


def solutions_eq1(x: int) -> list[dict[str, int]]:
    return [{"a": (x - 3) // 3}] if x >= 3 and (x - 3) % 3 == 0 else []


def solutions_eq2(x: int) -> list[dict[str, int]]:
    return [{"a": (x - 4) // 2}] if x >= 4 and (x - 4) % 2 == 0 else []


def solutions_eq3(x: int) -> list[dict[str, int]]:
    sols = []
    for a in range((x - 9) // 9 + 1):
        rem = x - 9 - 9 * a
        if rem >= 0 and rem % 2 == 0:
            sols.append({"a": a, "b": rem // 2})
    return sols


def solutions_eq4(x: int) -> list[dict[str, int]]:
    sols = []
    for a in range((x - 9) // 9 + 1):
        rem = x - 9 - 9 * a
        if rem >= 0 and rem % 14 == 0:
            sols.append({"a": a, "b": rem // 14})
    return sols


def solutions_eq5(x: int) -> list[dict[str, int]]:
    sols = []
    for b in range((x - 8) // 9 + 1):
        rem_b = x - 8 - 9 * b
        for c in range(rem_b // 6 + 1):
            rem_c = rem_b - 6 * c
            if rem_c % 2 == 0:
                target = rem_c // 2
                for a in range(target + 1):
                    sols.append({"a": a, "b": b, "c": c, "d": target - a})
    return sols


def generate_family_strings(x: int) -> dict[str, list[str]]:
    res = {"A": [], "B": [], "C": [], "D": [], "E": []}
    for s in solutions_eq1(x):
        a = s["a"]
        res["A"].append(expand_notation(f"5({a})4(1)9({a+1})4({a})5(1)"))
    for s in solutions_eq2(x):
        a = s["a"]
        res["B"].append(expand_notation(f"6(1)3({a})1(1)7(1)6({a})4(1)"))
    for s in solutions_eq3(x):
        a, b = s["a"], s["b"]
        res["C"].append(
            expand_notation(
                f"8({a+1})6({a+1})4({a+1})3({b})2({a})1(1)"
                f"9({a+1})7({a+1})6({b})5({a+1})3({a+1})1({a})2(1)"
            )
        )
    for s in solutions_eq4(x):
        a, b = s["a"], s["b"]
        res["D"].append(
            expand_notation(
                f"8({a+1})7(2*{b})6({a+1})5({b})4({a+b+1})3({b})2({a+b})1(1)"
                f"9({a+2*b+1})7({a+b+1})6({b})5({a+b+1})4({b})3({a+1})2(2*{b})1({a})2(1)"
            )
        )
    for s in solutions_eq5(x):
        a, b, c, d = s["a"], s["b"], s["c"], s["d"]
        res["E"].append(
            expand_notation(
                f"9({a+1})8({b})7({c+1})6({b})5({c+1})4({b})3({d})2({b})1({c})0(1)"
                f"9({b})8({c+1})7({b})6({d})5({b})4({c+1})3({b})2({c+1})1({b})0({a})1(1)"
            )
        )
    return res


def main() -> None:
    max_exh = 10
    if "--exhaustive" in sys.argv:
        idx = sys.argv.index("--exhaustive")
        if idx + 1 < len(sys.argv):
            max_exh = int(sys.argv[idx + 1])

    # 1. Theorem 1: Dupleic zero-attractor collapse
    dupleic_failures = 0
    for x in range(2, 21):
        for B in range(0, 9):
            A = B + 1
            for s in (str(A) + str(B) * (x - 1), str(A) * (x - 1) + str(B)):
                diff = int("".join(sorted(s, reverse=True))) - int("".join(sorted(s)))
                if str(diff) != "9" * (x - 1):
                    dupleic_failures += 1
    print(f"[Theorem 1] Dupleic first-step collapse (x=2..20): failures={dupleic_failures}")

    # 2, 3, 4. Theorems 2, 3, 4 across x = 1..100
    fam_totals = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}
    invalid = 0
    distinct_total = 0
    cd_overlaps = 0
    t4_mismatches = 0

    for x in range(1, 101):
        fams = generate_family_strings(x)
        all_inst = []
        for k in ("A", "B", "C", "D", "E"):
            fam_totals[k] += len(fams[k])
            for val in fams[k]:
                all_inst.append(val)
                if len(val) != x or not is_fixed_point(val):
                    invalid += 1
        distinct = set(all_inst)
        distinct_total += len(distinct)
        overlap = set(fams["C"]) & set(fams["D"])
        cd_overlaps += len(overlap)
        if bool(overlap) != (x >= 9 and x % 9 == 0):
            t4_mismatches += 1
        if count_parametric_fixed_points(x)["N_param"] != len(distinct):
            t4_mismatches += 1

    total_inst = sum(fam_totals.values())
    print(f"[Theorem 2] x=1..100 instances={total_inst} {fam_totals}, invalid={invalid}, distinct={distinct_total}")
    print(f"[Theorem 3] x=1..100 C∩D overlaps={cd_overlaps} (expected 11 at x=9,18,...,99)")
    print(f"[Theorem 4] x=1..100 generating-function mismatches={t4_mismatches}")
    sum_80 = sum(count_parametric_fixed_points(x)["N_param"] for x in range(1, 81))
    print(f"[OEIS A099009] x=1..80 sum N_param(x)={sum_80} non-zero FPs (+0 => {sum_80 + 1} total terms)")

    # Asymptotic convergence check
    print("[Theorem 4] Asymptotic ratio N_param(x) / (x^3 / 1296):")
    for x in (10, 50, 100, 500, 1000, 5000):
        r = count_parametric_fixed_points(x)
        print(f"  x={x:>4}: N_param={r['N_param']:>9}, x^3/1296={r['asymptotic_x3_1296']:>11.2f}, ratio={r['N_param']/r['asymptotic_x3_1296']:.4f}")

    # 5. Exhaustive multiset check up to max_exh
    exh_total = 0
    exh_sporadic = 0
    for x in range(1, max_exh + 1):
        fams = generate_family_strings(x)
        fam_set = set().union(*fams.values())
        found = set()
        for comb in itertools.combinations_with_replacement("0123456789", x):
            asc = "".join(comb)
            diff = int(asc[::-1]) - int(asc)
            if diff == 0:
                continue
            s_diff = str(diff).zfill(x)
            if tuple(sorted(s_diff)) == comb:
                found.add(s_diff)
        exh_total += len(found)
        exh_sporadic += len(found - fam_set)
    print(f"[Exhaustive] x=1..{max_exh}: total non-zero FPs={exh_total}, sporadic={exh_sporadic} (100% captured={exh_sporadic == 0})")


if __name__ == "__main__":
    main()
