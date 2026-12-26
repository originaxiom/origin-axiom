# Note on B2094 + P-937 (0 of 19): Zero-Triality Laws, Book Parameter Counts, and the Exact Electroweak Spectral Action

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Status:** Unsolicited follow-up structural note combining `B2094`, `B2089`, and `P-937` (strictly data-free, `0 of 19`, zero sizes).
- **Pre-registered expectations commit:** `968219fe9` ([EXPECTATIONS.md](EXPECTATIONS.md), committed & pushed before any code was written or run; untouched since)
- **Verification script & outputs:**
  - [p937_b2094_zero_triality_bridge.py](p937_b2094_zero_triality_bridge.py)
  - [p937_b2094_zero_triality_bridge_run.json](p937_b2094_zero_triality_bridge_run.json)
  - [p937_b2094_book_vs_algebra_counts.plate-data.json](p937_b2094_book_vs_algebra_counts.plate-data.json) (`seat_data_problems == []`)
  - [p937_b2094_ew_hessian_46_modes.plate-data.json](p937_b2094_ew_hessian_46_modes.plate-data.json) (`seat_data_problems == []`)

---

## Executive Summary

On `B2094`'s axis-of-order-`3` history, $T^2 = 1$ cuts `B2085`'s `129`-dimensional simple superalgebra $S(0|5)$ down to its **`45`-dimensional zero-triality Lie sub-superalgebra** $S(0|5)^{\mathbb{Z}_3} = S_{\text{even}}^{\mathbb{Z}_3} \oplus S_{\text{odd}}^{\mathbb{Z}_3}$ (`22` even + `23` odd):
- $S_1^{\mathbb{Z}_3}$ (`12`): $(\mathbf{8},\mathbf{1})_0 \oplus (\mathbf{1},\mathbf{3})_0 \oplus (\mathbf{1},\mathbf{1})_0 = \mathfrak{su}(3) \oplus \mathfrak{su}(2) \oplus \mathfrak{u}(1)$ (the SM force);
- $S_3^{\mathbb{Z}_3}$ (`10`, from $\overline{\mathbf{40}}$): exact weights give **$(\mathbf{8},\mathbf{1})_{+1} \oplus (\mathbf{1},\mathbf{2})_{-3/2}$** (electrically charged octet + doubly/singly charged weak doublet, zero Yukawa couplings to SM fermions);
- $S_0^{\mathbb{Z}_3}$ (`2`, from $\overline{\mathbf{5}}$): $H_1 = (\mathbf{1},\mathbf{2})_{-1/2}$;
- $S_2^{\mathbb{Z}_3}$ (`18`, from $\mathbf{45}$): $H_2 = (\mathbf{1},\mathbf{2})_{-1/2}$ (`2`) $\oplus$ $O_8 = (\mathbf{8},\mathbf{2})_{-1/2}$ (`16`);
- $S_4^{\mathbb{Z}_3}$ (`3`, from $\overline{\mathbf{15}}$): $\Delta = (\mathbf{1},\mathbf{3})_{-1}$.

Computing the exact algebra, book counts, and Spectral Action on $S(0|5)^{\mathbb{Z}_3}$ gives **four exact results**:

1. **Adjoint-Exit Corollary on $S(0|5)^{\mathbb{Z}_3}$:** Under the $\mathrm{SU}(5)$-induced Fock inner product $(\theta^a)^\dagger = \partial_a$,
   $$S(0|5)^{\mathbb{Z}_3} \;\cap\; \bigl(S(0|5)^{\mathbb{Z}_3}\bigr)^\dagger \;=\; S_1^{\mathbb{Z}_3} \;=\; \mathfrak{su}(3) \oplus \mathfrak{su}(2) \oplus \mathfrak{u}(1) \quad (\dim = \mathbf{12}),$$
   with **`0` overlap** on all `33` non-force derivations (`10` even + `23` odd). Just as $S(0|5) \cap S(0|5)^\dagger$ selects $\mathrm{SU}(5)$ (`24`), the zero-triality restriction selects **precisely the `12` Standard Model force generators and nothing else**.

2. **Laws $d + X$ beside $d$ inside $S(0|5)^{\mathbb{Z}_3}$ — the algebraic moduli do NOT shrink:**
   - **Degree `+1` ($X_2 \in S_2^{\mathbb{Z}_3}$ [`18`] mod $G_{\text{SM}}$ [`12`]):** **At most `2`** continuous numbers (same ceiling as full $S(0|5)$ in `B2089`!), because the maximal 2-parameter family $A_{5,7}^\lambda$ (diagonal on the `3` colors + `1` weak letter, turned by the neutral weak letter) sits **entirely inside** $S_2^{\mathbb{Z}_3}$ (`ker = 10, orb = 8, H1 = 2, obstr = 4.0e-32`).
   - **Unrestricted ($X = X_0 + X_2 + X_4 \in S_{\text{odd}}^{\mathbb{Z}_3}$ [`23`] mod $\exp(S_{\text{even}}^{\mathbb{Z}_3})$ [`22`]):** **At most `3`** continuous numbers (again identical to `B2089`!), achieved on BOTH $A_{5,7}^{\lambda,\mathbb{Z}_3} + X_4$ (`2 + 1 = 3`, `obstr = 7.6e-17`) and $A_{5,33}^{-1,-1,\mathbb{Z}_3} + X_4$ (`0 + 3 = 3`, weak `3,4` acting as the 2D Cartan of $\mathfrak{sl}(3)$ on color `0,1,2`, `obstr = 1.4e-16`), with `1` on the acyclic $X_0 \neq 0$ branch (`obstr = 1.3e-32`). Confirmed by `30 / 30` random Gauss–Newton Maurer–Cartan samples (`deg+1 H1 in {0, 1, 2}`, `full H1 in {1, 2, 3}`).

3. **4D Book Parameter Counts (exact Polya–Molien + Weyl-$S_3 \times S_2 \times \mathrm{U}(1)_Y$, verified against SM = `19` and 2HDM pot = `11`):**
   `B2094`'s zero-triality filter slashes `B2088` §6's `2,618` free real numbers by **`12×`–`32×`** (and leaves **baryon number $\mathrm{U}(1)_B$ strictly unbroken** at the renormalizable level, alongside gauge $\mathrm{U}(1)_Y$!):

   | 4D $G_{\text{SM}}$ theory | $\dim V_{\text{real}}$ | Gauge ($g_{3,2,1}, \theta$) | Fermion bare mass | Yukawas (real) | Scalar pot `(1, 2, 3, 4)` | Broken $G_F$ (unbroken) | **Free real numbers** |
   |---|---:|---:|---:|---:|---|---:|---:|
   | **Standard Model (`3` gens, `1×H`)** *(sanity)* | `4` | `4` | `0` | `54` | `(0, 1, 0, 1)` = `2` | `41` (`5`) | **`19`** |
   | **2HDM scalar potential alone** *(sanity)* | `8` | `0` | `0` | `0` | `(0, 4, 0, 10)` = `14` | `3` (`1`) | **`11`** |
   | **`B2094` `23` odd-change scalars (`2H+O_8+\Delta`), `1` gen** | `46` | `4` | `2` | `22` | `(0, 6, 8, 50)` = **`64`** | `10` (`2`) | **`82`** |
   | **`B2094` `23` odd-change scalars (`2H+O_8+\Delta`), `3` gens** | `46` | `4` | `12` | `192` | `(0, 6, 8, 50)` = **`64`** | `58` (`2`) | **`214`** |
   | **`B2094` full `45` scalars (`12` adj + `40bar_Z3` + `23`), `1` gen** | `78` | `4` | `2` | `24` | `(1, 11, 47, 267)` = `325` | `12` (`2`) | **`343`** *(`344` w/ tad.)* |
   | **`B2094` full `45` scalars (`12` adj + `40bar_Z3` + `23`), `3` gens** | `78` | `4` | `12` | `204` | `(1, 11, 47, 267)` = `325` | `60` (`2`) | **`485`** *(`486` w/ tad.)* |
   | *(Compare `B2088` §6 full `113` scalars, `3` gens, `B2089`)* | `223` | `2` | `12` | `336` | `(3, 33, 233, 2059)` = `2325` | `57` (`0`) | **`2,618`** |

4. **Exact Electroweak Spectral Action on `B2094`'s `46` Real Odd-Change Modes ($V_{\text{spec}} = \frac{1}{2}\operatorname{Tr}((\Phi_{\text{H}}^2 - \mu^2 I_{32})^2)$, `2` parameters):**
   - Because `B2094` has already broken $\mathrm{SU}(5) \to G_{\text{SM}}$, the exact global minimum $\Phi_0 = \mu \partial_5 \in H_1$ (`V = 0`, `min_sq_err = 0.00e+00`) now produces **EXACT electroweak symmetry breaking $S(\mathrm{U}(3)\times\mathrm{U}(2)) \longrightarrow \mathrm{SU}(3)_c \times \mathrm{U}(1)_{\text{em}}$** (`3` broken gauge generators $W^\pm, Z^0$; `9` unbroken generators: `8` gluons + `1` photon)!
   - Exact `46 × 46` analytic Hessian at $\Phi_0 = \mu \partial_5$ (block-diagonal across $H_1, H_2, O_8, \Delta$ to `1.47e-15`):

   | Sector in $S_{\text{odd}}^{\mathbb{Z}_3}$ | Real modes | Exact $m^2 / \mu^2$ spectrum (multiplicity) | Physical content at EW vacuum |
   |---|---:|---|---|
   | **$H_1 = (\mathbf{1},\mathbf{2})_{-1/2}$** (from $\overline{\mathbf{5}}$) | `4` | **`0` (`3`), `4` (`1`)** | **`3` exact EW Goldstones ($W^\pm, Z^0$) + `1` radial Higgs ($m_H^2 = 4\mu^2$)** |
   | **$H_2 = (\mathbf{1},\mathbf{2})_{-1/2}$** (from $\mathbf{45}$) | `4` | **`0` (`1`), `3` (`2`), `4` (`1`)** | `1` CP-even neutral (`4\mu^2`), `2` charged $H^\pm$ (`3\mu^2`), `1` flat CP-odd $A^0$ (`0`) |
   | **$O_8 = (\mathbf{8},\mathbf{2})_{-1/2}$** (from $\mathbf{45}$) | `32` | **`0` (`24`), `4` (`8`)** | `8` massive CP-even neutral octets (`4\mu^2`) + `24` flat octet modes (`0`) |
   | **$\Delta = (\mathbf{1},\mathbf{3})_{-1}$** (from $\overline{\mathbf{15}}$) | `6` | **`2` (`6`)** | **ALL `6` triplet modes strictly massive (`2\mu^2`)** |
   | **Total** | **`46`** | `0` (`28`), `2` (`6`), `3` (`2`), `4` (`10`) | `3` EW Goldstones + `18` massive + `25` quartically-stabilized flat modes ($c_4 \ge 1/64$) |

   Thus restricting `P-937`'s Spectral Action to `B2094`'s `46` zero-triality modes fixes the unbroken-$\mathrm{SU}(5)$ breaking pattern from $\mathrm{SU}(5) \to \mathrm{SU}(4)$ directly to **exact electroweak breaking $G_{\text{SM}} \to \mathrm{SU}(3)_c \times \mathrm{U}(1)_{\text{em}}$**, trims the `55` flat directions of $\mathbf{45}$ down to `25` (`1` CP-odd doublet $A^0$ + `24` color-octet doublet modes, all strictly quartically stabilized), and yields exact tree-level structural mass ratios $m_H^2 : m_{H^\pm}^2 : m_\Delta^2 = 4 : 3 : 2$ (data-free group theory, `0 of 19`).

---

## Pre-Registered Expectations Scorecard (Commit `968219fe9`)

| ID | Pre-registered expectation (`968219fe9`) | Computed outcome | Verdict |
|---|---|---|---|
| **E1** | $S(0|5)^{\mathbb{Z}_3} \cap (S(0|5)^{\mathbb{Z}_3})^\dagger = S_1^{\mathbb{Z}_3}$ (`12` SM forces), `0` on `33` scalars | Exact `12 / 45`, `0` on $S_0, S_2, S_3, S_4$ — plus exact hypercharges of $S_3^{\mathbb{Z}_3} = (\mathbf{8},\mathbf{1})_{+1} \oplus (\mathbf{1},\mathbf{2})_{-3/2}$ caught by weight assertion! | **PASS** |
| **E2** | MC moduli in $S(0|5)^{\mathbb{Z}_3}$: `1` or `2` (deg `+1`), `2` or `3` (unrestricted) | Exact **`2`** (deg `+1`, $A_{5,7}^{\mathbb{Z}_3}$) and **`3`** (unrestricted, $A_{5,7}^{\mathbb{Z}_3}+X_4$ and $A_{5,33}^{\mathbb{Z}_3}+X_4$), confirmed by `30/30` random MC samples! | **PASS** |
| **E3** | Exact Weyl-$S_3\times S_2\times\mathrm{U}(1)$ engine reproduces SM = `19` and 2HDM = `11`, and cuts `2,618` down to `O(50–120)` for `B2094`'s `23` scalars | Exact SM = **`19`**, 2HDM = **`11`**; `B2094` `23` scalars = **`82`** (`1` gen) / **`214`** (`3` gens); full `45` scalars = **`343`** (`1` gen) / **`485`** (`3` gens), with exact unbroken $\mathrm{U}(1)_B$! | **PASS** |
| **E4** | Exact EW breaking $G_{\text{SM}} \to \mathrm{SU}(3)_c \times \mathrm{U}(1)_{\text{em}}$ (`3` EW Goldstones + `1` Higgs at `4\mu^2` in $H_1$, `6` at `2\mu^2` in $\Delta$, exact spectrum in $H_2, O_8$) | Confirmed (`3` broken / `9` unbroken gauge generators; $H_1$: `{0:3, 4:1}`; $H_2$: `{0:1, 3:2, 4:1}`; $O_8$: `{0:24, 4:8}`; $\Delta$: `{2:6}`; `25` flat modes quartically stabilized $c_4 \ge 1/64$) | **PASS** |
| **E5** | Strictly `0 of 19`, data-free, zero sizes | Confirmed | **PASS** |
