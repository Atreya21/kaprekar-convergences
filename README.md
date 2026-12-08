# Kaprekar Convergences: Parametric Fixed-Point Families, Diophantine Multiplicity, and Theorem 4 Generating-Function Evaluator

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.15624440.svg)](https://doi.org/10.5281/zenodo.15624440)

**Authors:** Atreya Ghoshal & Dr. Kalpna Sharma  
**Affiliation:** Department of Mathematics and Statistics, Manipal University Jaipur  
**Recognition:** **Best Poster Award**, ICEWSTEAM 2025 (Sponsored by ACS & IOP Publishing)  
**Prior Archival Record (Zenodo):** [10.5281/zenodo.15624440](https://doi.org/10.5281/zenodo.15624440)  
**Live Interactive Platform:** [Atreya21.github.io/kaprekar](https://Atreya21.github.io/kaprekar/)  
**Status:** Extended Manuscript Under Peer Review  

---

## 1. Overview & Mathematical Contributions

This public verification repository accompanies our extended manuscript *"Kaprekar's Routine: Parametric Fixed-Point Families, Diophantine Multiplicity, and Zero-Attractor Characterization"*.

In addition to our earlier archival scripts on Zenodo, this repository hosts the **Theorem 4 Generating-Function Evaluator** (`theorem4_fixed_point_counter.py`) and the **Complete Theorem 1–4 Verification Suite** (`verify_all_kaprekar_theorems.py`), enabling any reader or referee to directly compute the exact parametric fixed-point multiplicity $N_{\mathrm{param}}(x)$ from the digit length $x$ alone and independently verify every claim in the paper.

### Core Theorems Implemented & Verified
1. **Theorem 1 (Zero-Attractor Collapse for Dupleic Numbers):** Any $x$-digit number made of $(x - 1)$ copies of $A$ and one $B$ (or vice versa) with $A = B + 1$ collapses to $9(x - 1) = 10^{x-1} - 1$ on step 1, and to $0$ at its natural $(x - 1)$-digit repdigit length (whereas fixed-width zero padding enters the $x$-digit attractor basin).
2. **Theorem 2 (Five Infinite Parametric Fixed-Point Families A–E):** Using the Complementary Block-Subtraction Lemma (Lemma 1), every non-negative integer solution $(n, n_1, n_2, n_3, n_4 \ge 0)$ to the five linear Diophantine equations yields an exact $x$-digit Kaprekar fixed point:
   - **Family A:** $3n + 3 = x$ ($495, 549945, 554999445, \dots$)
   - **Family B:** $2n + 4 = x$ ($6174, 631764, 63317664, \dots$)
   - **Family C:** $9n_1 + 2n_2 + 9 = x$ ($864197532, 86431976532, \dots$)
   - **Family D:** $9n_1 + 14n_2 + 9 = x$ ($864197532, \dots$)
   - **Family E:** $2n_1 + 9n_2 + 6n_3 + 2n_4 + 8 = x$ ($97508421, \dots$)
3. **Theorem 3 (Exact Family Intersection):** Families A–E are pairwise disjoint except for $C \cap D$, which produces identical fixed points if and only if $n_2 = 0$, i.e., precisely when $9 \mid x$ and $x \ge 9$.
4. **Theorem 4 (Ordinary Generating Functions & Cubic Growth $x^3 / 1296$):**
   $$G_A(t) = \frac{t^3}{1-t^3}, \quad G_B(t) = \frac{t^4}{1-t^2}, \quad G_C(t) = \frac{t^9}{(1-t^9)(1-t^2)}, \quad G_D(t) = \frac{t^9}{(1-t^9)(1-t^{14})}, \quad G_E(t) = \frac{t^8}{(1-t^2)^2(1-t^6)(1-t^9)}$$
   Summing the coefficients and subtracting $\mathbf{1}_{9 \mid x,\, x \ge 9}$ gives the exact count $N_{\mathrm{param}}(x)$ in $O(x)$ arithmetic operations without enumerating $10^x$ candidates, proving cubic asymptotic growth $N_{\mathrm{param}}(x) \sim x^3 / 1296$ dominated by Family E.

---

## 2. Verified Computational Test Results

All checks below were executed and verified using `verify_all_kaprekar_theorems.py` and `theorem4_fixed_point_counter.py`:

### A. Exact Diophantine & Theorem 4 Verification ($x = 1 \dots 100$)
| Verification Metric | Result | Interpretation |
| :--- | :--- | :--- |
| **Theorem 1 (Dupleic Collapse, $x = 2 \dots 20$)** | **0 failures** | Every $(x-1, 1)$ dupleic number with $A = B + 1$ yields $9(x-1)$ on step 1 |
| **Theorem 2 (Parametric Validity, $x = 1 \dots 100$)** | **21,193 instances, 0 invalid** | A: 33, B: 49, C: 261, D: 42, E: 20,808 — 100% satisfy $K_x(N) = N$ |
| **Theorem 3 ($C \cap D$ Overlaps, $x = 1 \dots 100$)** | **11 overlaps** | Occur exclusively at $x = 9, 18, 27, \dots, 99$, yielding **21,182 distinct** fixed points |
| **Theorem 4 ($O(x)$ Direct Counter, $x = 1 \dots 100$)** | **0 mismatches** | `count_parametric_fixed_points(x)` matches Diophantine solvers for all 100 lengths |
| **OEIS A099009 Reconciliation ($x = 1 \dots 80$)** | **8,923 non-zero (8,924 w/ 0)** | Matches the exact 8,924-term OEIS A099009 record through 80 digits (0 missing) |

### B. Exhaustive Multiset Enumeration ($x = 1 \dots 17$)
Exhaustive search over all $\binom{x+9}{9}$ sorted $x$-digit multisets confirms that Families A–E capture **100.00% (36 of 36)** of all non-zero Kaprekar fixed points across $x = 1 \dots 17$, with **0 sporadic exceptions**:
- $x \in \{1, 2, 5, 7\}$: **0** non-zero fixed points (at $x = 5, 7$ only limit cycles occur, not fixed points).
- $x = 1 \dots 14$: **24 / 24** captured (`[0, 0, 1, 1, 0, 2, 0, 2, 2, 3, 1, 5, 1, 6]`).
- $x = 15$: **2 / 2** captured (0 sporadic).
- $x = 16$: **8 / 8** captured (0 sporadic).
- $x = 17$: **2 / 2** captured (0 sporadic).

### C. Asymptotic Convergence to $x^3 / 1296$
| Digit Length $x$ | Exact $N_{\mathrm{param}}(x)$ | Asymptotic $x^3 / 1296$ | Ratio $N_{\mathrm{param}}(x) / (x^3 / 1296)$ |
| ---: | ---: | ---: | ---: |
| **10** | 3 | 0.77 | 3.8880 |
| **50** | 136 | 96.45 | 1.4100 |
| **100** | 919 | 771.60 | 1.1910 |
| **500** | 99,964 | 96,450.62 | 1.0364 |
| **1,000** | 785,576 | 771,604.94 | 1.0181 |
| **5,000** | 96,798,250 | 96,450,617.28 | **1.0036** |

### Elaborated Interpretation of Results
1. **Why $N_{\mathrm{param}}(x)$ sits slightly above $x^3 / 1296$ at finite $x$:** The leading term $x^3 / 1296$ is derived from $[t^x]\frac{1}{216(1-t)^4} = \frac{(x+3)(x+2)(x+1)}{1296}$. Expanding that numerator produces a positive $+O(x^2)$ lower-order boundary term ($\approx +6x^2/1296$), alongside the linear $+x/18$ contribution from Family C. As $x \to \infty$, those lower-order terms vanish relative to $x^3$, and the ratio converges monotonically to $1.0000$ (already $1.0036$ at $x = 5{,}000$).
2. **Why Family E dominates:** Families A and B have 1 free variable ($O(1)$, at most 1 fixed point per $x$); Families C and D have 2 free variables ($\Theta(x)$ linear growth); Family E has 4 free variables ($\Theta(x^3)$ cubic growth). Thus Family E accounts for $20{,}808 / 21{,}182 \approx 98.2\%$ of all distinct parametric fixed points already by $x = 100$.
3. **Scope for $x \ge 18$:** For arbitrary large $x$ (such as in OEIS A099009), sporadic non-family fixed points can also emerge outside Families A–E; thus $N_{\mathrm{param}}(x)$ serves as the exact count of the five parametric families and a rigorous lower bound on total fixed-point multiplicity.

---

## 3. Quickstart / Reproducibility

```bash
# 1. Compute exact Kaprekar fixed-point counts directly from digit length x (Theorem 4)
python3 theorem4_fixed_point_counter.py 12
python3 theorem4_fixed_point_counter.py 1 100

# 2. Run the full Theorem 1-4 verification suite (default exhaustive check up to x=10)
python3 verify_all_kaprekar_theorems.py

# 3. Run with deeper exhaustive multiset verification (e.g., x=1..14 or x=1..17)
python3 verify_all_kaprekar_theorems.py --exhaustive 14
```
