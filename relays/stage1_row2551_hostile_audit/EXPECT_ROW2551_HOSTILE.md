# Pre-Registration & Cold Expectations: Stage 1 (Probe D) — Hostile Audit of `sm3` `row 2551` (*"1 and 2 Families for Every Law"*)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-29  
**Target:** `sm3` `row 2551` (`ONE_AND_TWO.md`, `one_and_two.py`, `M98/REPORT.md` §5, `neutral_ones.py` — marked **`ATTACKED BY NOBODY`** in `9e8a0d849:docs/HARVEST_LEDGER.md`).  
**Blinding Custody:** Committed **strictly before** fetching or opening any of `sm3`'s files (`ONE_AND_TWO.md`, `one_and_two.py`, `neutral_ones.py`, or `M98/REPORT.md`). Only the 3-line summary in `9e8a0d849:docs/HARVEST_LEDGER.md` row `2551` has been seen.  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## 1. First-Principles Expectations (Derived Cold Before Reading `sm3`)

1. **E1 (Exact Lefschetz Fixed-Point Index Formula — Core Theorem Expected to STAND):**
   - On any closed orientable 3-manifold $M_3$ with an orientation-reversing involution $T$ ($T^2 = 1$) having $2$ isolated fixed points $p_1, p_2$ (where $dT_{p_a} = -I_3$, so $\det(I_3 - dT_{p_a}) = 8$) and **equal** orbifold lift signs at $p_1, p_2$:
   - For a 7D spinor carrying auxiliary $\mathrm{Spin}(3) = SU(2)$ spin-$j$ (with half-integer $j = s - 1/2$, $s \in \{1, 2, 3, \dots\}$), the 3D bundle $S_3 \otimes V_j \cong V_{j-1/2} \oplus V_{j+1/2}$ is a genuine $SO(3)$ tensor bundle of total dimension $2(2j + 1) = 4s$.
   - By the Atiyah–Bott–Segal–Singer equivariant Lefschetz fixed-point theorem, the net chiral index of **any** $T$-equivariant elliptic first-order operator acting on $S_3 \otimes V_j$ is
     $$\operatorname{ind}_{\text{chiral}}(V_j) = n_+ - n_- = \sum_{a=1}^2 \frac{4s}{8} = 2 \cdot \frac{s}{2} = \mathbf{s} = j + \tfrac{1}{2}.$$
   - For an auxiliary spin-$J$ label tensored with the history's own spin $1/2$: $V_{1/2} \otimes V_J \cong V_{J - 1/2} \oplus V_{J + 1/2}$ ($s_1 = J, s_2 = J + 1$), giving **$J$ and $J + 1$ net chiral families** (`1` and `2` for $J = 1$) of the **same** 4D hand!
   - **Expected verdict on the core index:** **STANDS** for every $T$-equivariant elliptic operator that preserves the $V_{J-1/2} \oplus V_{J+1/2}$ block decomposition (and as a topological index, it does NOT even require constant curvature!).

2. **E2 (Four Hostile Stress Tests Where `row 2551` Could Crack or Have Unstated Premises):**
   - **Attack 1 (Off-Diagonal Derivative Mixing $V_{1/2} \leftrightarrow V_{3/2}$ on Evenly Curved Space):**
     - Even on a **strictly evenly curved** 3-manifold (constant curvature $S^3$, $T^3$, or $H^3/\Gamma$), the covariant derivative $\nabla$ transforms as spin-$1$, so $P_{3/2} \nabla P_{1/2}$ is a **nonzero $SO(3)$-covariant first-order operator** directly coupling $V_{1/2}$ and $V_{3/2}$ (exactly as in the 3D Rarita–Schwinger operator!).
     - **Sharp prediction:** On the combined bundle $V_{1/2} \oplus V_{3/2}$ (`dim 6`), a generic $SO(3)$-covariant first-order law with nonzero off-diagonal coupling $c_{12} \neq 0$ **still preserves the total net index $1 + 2 = 3$**, **HOWEVER** we will explicitly test on concrete evenly curved closed 3-manifolds (`T^3 / Z_2` with `Pbca` 3 ticks AND round $S^3 / \Gamma$ AND a hyperbolic 3-manifold!) whether the **zero modes themselves** remain strictly unmixed (`1` pure $V_{1/2}$ + `2` pure $V_{3/2}$) or **mix** between $V_{1/2}$ and $V_{3/2}$, AND whether special coupling ratios (Rarita–Schwinger gauge degeneracy!) break ellipticity!
   - **Attack 2 (Relative Fixed-Point Sign / Twisted Spin Structure):**
     - If a non-trivial $\mathbb{Z}_2$ bundle twist assigns **opposite** signs to the two fixed points $p_1, p_2$ (which happens for flat $\mathbb{Z}_2$ holonomy *heard* at one point, e.g., odd-trace histories or twisted spin structures), the net index becomes $s/2 - s/2 = \mathbf{0}$ (negative control!). We will check whether `sm3` states the equal-sign / even-trace / trivial-twist premise explicitly.
   - **Attack 3 (Net Index vs. Zero Vector-Like Pairs):**
     - Index theory guarantees $n_+ - n_- = s$, NOT $n_- = 0$. On curved spaces (or for non-standard elliptic laws with mass/curvature shifts), accidental vector-like pairs $(s + k, k)$ can arise; we will verify whether `row 2551` claims only net difference $n_+ - n_- = s$ or zero vector-like pairs.
   - **Attack 4 (Neutral Light Table — "hangs on three numbers for every law"):**
     - On `1` family in $V_{1/2}$ + `2` families in $V_{3/2}$ (both of the same 4D hand), a general $3 \times 3$ complex symmetric Majorana mass matrix has `6` complex = `12` real parameters (reduced by $U(3)$ basis choice to `3` real singular values — wait: **ANY** $3 \times 3$ complex symmetric matrix has 3 Takagi singular values! What is special about `1 + 2` for *every law*?). We will check whether `sm3`'s "three numbers" is a **real symmetry restriction** (e.g., $V_{1/2}$ and $V_{3/2}$ decoupling into `1 + 2` block-diagonal, or real symmetric / 3 independent overlap integrals) vs. a generic fact about `3` families, and test it against arbitrary $SO(3)$-covariant laws!

3. **Negative Controls (Must Fail / Break `1 + 2`):**
   - **NC1:** Opposite fixed-point signs $\implies$ net index $= 0$ (not $s$).
   - **NC2:** Orientation-preserving (even) involution $\implies$ net index $= 0$ (vector-like).
   - **NC3:** Anisotropic (squashed) metric with traceless Ricci spin-2 coupling $\implies$ explicitly mixes $V_{1/2}$ and $V_{3/2}$ even for diagonal kinetic laws!

0 of 19.
