# Stage 1 (Probe D): Cold Hostile Audit of `sm3` `row 2551` (*"1 and 2 Families for Every Law"*)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-29  
**Pre-Registration Custody:** [`EXPECT_ROW2551_HOSTILE.md`](./EXPECT_ROW2551_HOSTILE.md) committed strictly cold at **`3dc47575e`** before fetching `origin/sm3/banking` or reading `ONE_AND_TWO.md` / `M98/REPORT.md` §5 (`one_and_two.py` and `neutral_ones.py` never read or executed).  
**Standalone Verifier:** [`stage1_hostile_row2551.py`](./stage1_hostile_row2551.py) $\to$ [`stage1_run.txt`](./stage1_run.txt) (`exit 0`, built 100% from scratch using direct `2k`-generator group cohomology on closed hyperbolic Fibonacci manifolds $M_5, M_7, M_9$).  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Verdict: **STANDS — With Three Sharp Mathematical Clarifications (Including a Flat-Space Counterexample `NC3`)**

`sm3`'s `row 2551` (`ONE_AND_TWO.md` and `M98/REPORT.md` §5, previously marked **`ATTACKED BY NOBODY`**) **STANDS on its core theorems**:
1. On **closed, strictly hyperbolic (non-flat evenly curved)** odd 3-manifolds with $T^2 = 1$ and `2` equal-sign isolated fixed points, the net chiral cohomology index of sort $s$ ($\mathcal{H}_{s-1}(\mathbb{R}^{3,1}) = \operatorname{Sym}^{s-1}_0(\mathbb{R}^{3,1})$, $\dim = s^2$) is **exact**: $\operatorname{Tr}(T^* | H^1(M_3; \mathcal{H}_{s-1} \otimes \mathbb{R}_\sigma)) = (-1)^s s$ (`0` for $s = 1$ untwisted, where $H^0 = \mathbb{R}$ stands in its place). Verified **`24 / 24`** exact matches across $M_5 = F(2, 10)$, $M_7 = F(2, 14)$, and $M_9 = F(2, 18)$ (untwisted + all three invariant $\mathbb{Z}_2$ Wilson signs on $M_9$), for all $s = 1, 2, 3, 4$ with **`0` vector-like pairs** and **zero numerical roughness even at $s = 4$** (boosted $O(3)$ frame + direct `2k`-generator presentation, `err <= 1.34e-13`).
2. The alternating cohomology sign $(-1)^s$ and the fixed-point spin-$s$ parity $(-1)^s$ multiply to **$(-1)^s \cdot (-1)^s \equiv +1$**, rigorously proving that sort $s = J$ and sort $s = J + 1$ always have the **exact same 4D chirality** (`J + (J + 1) = 2J + 1` families; `1 + 2 = 3` for $J = 1$).
3. `M98` §5's light active-neutrino Type-I seesaw table $M_{\text{light}} = Y_\nu M_R^{-1} Y_\nu^T = \begin{pmatrix} m_{00} & p (B w)^T \\ p (B w) & k (B B^T) \end{pmatrix}$ holds to `5.33e-15` across `500` random `(B, w, a, c, M_0, M_b)` (and fails by `9.40e-2` in the negative control with a nonzero `size-bending` entry in $M_R$).

### Three Sharpenings / Unstated Premises Exposed by Hostile Testing
1. **Flat Space (`K = 0`, `Pbca` 3 ticks) BREAKS `H^1 = s` (`NC3`):** *"Evenly curved"* in `ONE_AND_TWO.md` §2 MUST be narrowed to **strictly curved (hyperbolic, Zariski-dense $\mathrm{SO}^+(3,1)$ holonomy)**! On flat 3-ticks `Pbca` (which has constant curvature $K = 0$, holonomy $V_4 \subset SO(3)$), the Lefschetz identity $2(\operatorname{Tr}(P|H^0) - \operatorname{Tr}(P|H^1)) = 2(-1)^{s-1} s$ STILL holds identically for all `8/8` cases, **but** $H^0(M_3; \mathcal{H}_{s-1}) \neq 0$ for $s \ge 2$ steals trace from $H^1$:
   - Untwisted `Pbca`: $s=2 \implies \dim H^0 = 1, \operatorname{Tr}(P|H^1) = \mathbf{+3}$ (not $+2$!); $s=3 \implies \dim H^0 = 3, \operatorname{Tr}(P|H^1) = \mathbf{0}$ (not $-3$!); $s=4 \implies \operatorname{Tr}(P|H^1) = \mathbf{+6}$ (not $+4$!).
   - Twisted `Pbca` (`Z_2` sign $x$): $s=2 \implies \dim H^0 = 1, \operatorname{Tr}(P|H^1) = \mathbf{+1}$ (not $+2$!); $s=4 \implies \operatorname{Tr}(P|H^1) = \mathbf{+2}$ (not $+4$!).
   - *Takeaway:* Flat 3-ticks does **not** split `3` into `1 + 2` by `ONE_AND_TWO.md` §2; strictly non-zero (hyperbolic) curvature is load-bearing!
2. **Equal Fixed-Point Signs & Orientation-Reversing Involution (`NC1`, `NC2`):** The proof relies explicitly on (a) orientation-reversing $T$ (giving Poincaré duality $\operatorname{Tr}(T^*|H^2) = -\operatorname{Tr}(T^*|H^1)$ so $H^1$ and $H^2$ *add* instead of cancelling as in `NC2`), and (b) equal orbifold lift signs at $p_1, p_2$ (`B2087`, else `NC1` gives `0` identically).
3. **`M98` §5 `w` Identification:** In `M98` §5, $M_{\text{light}}$'s off-diagonal block $p(B w)$ uses the **same** $w$ as in `d` and `e` specifically because there is only **one** light `step` wave (so the spatial overlap $w_i = \langle \text{step} | \text{bend}_i \rangle$ is shared across `d, e, nu` up to overall flavor/Yukawa scalars, even though the scalar prefactors differ!).

---

## Verification Summary Table (`stage1_run.txt`, `exit 0`)

| Closed Hyperbolic Odd Manifold | $\mathbb{Z}_2$ Sign | $s=1$ (`dim 1`) | $s=2$ (`dim 4`) | $s=3$ (`dim 9`) | $s=4$ (`dim 16`) | VL Pairs |
|---|---|---:|---:|---:|---:|---:|
| $M_5 = F(2, 10)$ (`phi=1.762960`) | untwisted | `0` ($H^0=1$) | **`+2`** | **`-3`** | **`+4`** | `0` |
| $M_7 = F(2, 14)$ (`phi=1.446990`) | untwisted | `0` ($H^0=1$) | **`+2`** | **`-3`** | **`+4`** | `0` |
| $M_9 = F(2, 18)$ (`phi=1.301509`) | untwisted | `0` ($H^0=1$) | **`+2`** | **`-3`** | **`+4`** | `0` |
| $M_9 = F(2, 18)$ | `(-1, 1)` | **`-1`** | **`+2`** | **`-3`** | **`+4`** | `0` |
| $M_9 = F(2, 18)$ | `(1, -1)` | **`-1`** | **`+2`** | **`-3`** | **`+4`** | `0` |
| $M_9 = F(2, 18)$ | `(-1, -1)` | **`-1`** | **`+2`** | **`-3`** | **`+4`** | `0` |
| **Control `NC3`: Flat `Pbca`** | untwisted | `0` ($H^0=1$) | `+3` ($H^0=1$, **FAILS `s`**) | `0` ($H^0=3$, **FAILS `s`**) | `+6` ($H^0=4$, **FAILS `s`**) | — |
| **Control `NC3`: Flat `Pbca`** | `Z_2 sign x` | `-1` ($H^0=0$) | `+1` ($H^0=1$, **FAILS `s`**) | `-3` ($H^0=2$) | `+2` ($H^0=4$, **FAILS `s`**) | — |

0 of 19.
