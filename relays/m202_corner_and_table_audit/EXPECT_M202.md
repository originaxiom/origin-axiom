# Pre-Run Expectations & Plan: Card `M202` (Testing `main`'s 4-Point Reading of `M199`, Converged Group-Sum Corner $\vec{b}$ for `LFLFLFFF` `01`, & Pushing Data File)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `e48286e13` (`Card M202`, `row 2623`; head of `B2132` opened as explicitly instructed by `M202` AFTER our blind `M201` push at `53eb59eb1`)  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Pre-Run Expectations (Before Running Any `M202` Code)

1. **`main`'s 4-Point Reading of `M199`'s Three Tables:**
   - **Points 1–3 (`M1 = 0`, `M2` $\chi$-twisted / non-global, rank inflation from normalizing noise):** We **AGREE 100%** (having independently proved $M_1 \equiv 0$ on ALL closed hyperbolic 3-manifolds via Codazzi + harmonicity and dropped $\chi$-twisted `M2` in `M201` at `53eb59eb1` before `M202` arrived).
   - **Point 4 (Uniqueness of `M0` at one place without derivatives, AND our `M201` Theorem 3 extending collapse to local 2-deriv $\varepsilon$-odd bulk integrals):** Holds for local bulk integrals, **HOWEVER** we will explicitly test across **3 independent Dirichlet cut-outs** of `LFLFLFFF` (`01`) and across the chiral mirror pair `LLFFLFFF`/`LLFFFLFF` whether the **non-local 1-loop geodesic sum** (`K_XY(x)`, `T_XY(x)`, `T_SM(x)`) truly converges to a **cut-out-independent** `(3/2, 3/2)` table **distinct from `M0`** (rather than being a cut-out artifact!).
   - We will also explicitly verify the $u$-sector 0-derivative vs 1-loop / 2-derivative $\kappa = k_u / k_d$ claim in $6 \times 6$ spin-label $\times$ `SU(5)` algebra.

2. **Converged Group-Sum Corner $\vec{b}$ for `LFLFLFFF` (`01`):**
   - **Exact Reversal-Symmetry Prediction:** Because `LFLFLFFF` (`01`) is self-reverse with a reversal-kept $\mathbb{Z}_2$ sign, the exact reversal isometry $U_0$ preserves $T_{XY}^{ij}(x)$ for **every** kernel $w(d)$ and **every** basepoint-independent cutoff $d_{\text{cut}}$. Hence as the group sum converges, $\hat{b}$ MUST lock onto the unique **$U_0$-even twisted bending eigenvector** $h^{(t)}_+$ — giving a **cut-out-independent, kernel-independent** angle of **either exact `0°` (exact floor `R = 0.51`) OR exact `90°` (exact pole `R = inf`)** relative to $M_0 \hat{a}$!
   - We will compute $\hat{b}$ directly from a converged group sum over $\gamma \in \pi_1(M) \setminus \{1\}$ across **3 distinct Dirichlet cut-outs** of `LFLFLFFF` (`01`), across cutoffs $d_{\text{cut}} = 1.5, 2.0, 2.5, 3.0, 3.5$, and across **4 independent kernels** (heat kernel $t = 0.25, 0.5$, exact 7D massless propagator $w_{7\text{D}}(d)$, and massive Yukawa $e^{-2d}/\sinh d$), and check directly whether $\hat{b}$ comes to rest and which exact angle (`0°` vs `90°`) it selects!

3. **Data File Delivery:**
   - We will commit and push the exact JSON Dirichlet cache read by our `M202` programs (and re-verify `ZERO_NON_RELAY_DIFFS = 0`).

0 of 19.
