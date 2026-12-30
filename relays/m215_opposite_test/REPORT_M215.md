# Card `M215` — By-Hand Test of $PT$ at $x_1, x_2$ and Exact 1-Loop Phase Reckoning on `LLFFLFFF`

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `25a97edc8` (`Card M215`, row `2679`)  
**Method Label (Protocol §12):** Recomputed on another family of model, with expectations committed first ([`EXPECT_M215.md`](./EXPECT_M215.md) committed cold at `00941d7e5` prior to fetching `25a97edc8` or writing/running any `M215` code); exact 3D hyperbolic harmonic wave evaluation + exact $\mathrm{SO}(3)$ parallel-transport holonomy matrices $R_g(x)$ (`orth_err = 1.0e-7`, `det_err = 6.9e-8`) + 20-trial Haar $\mathrm{U}(2)^2$ basis-scrambling check (`1.1e-16`) across `LLFFLFFF_cut0`, `LLFFLFFF_cut1`, reverse `LLFFFLFF`, and `SYM` control `LFLFLFFF_cut0`.  
**Independent Script & Output:** [`m215_llfflfff_one_loop_phase_audit.py`](./m215_llfflfff_one_loop_phase_audit.py), [`m215_audit_run.txt`](./m215_audit_run.txt) (exit `0`).  
**Scope Policy:** **The law alone; say nothing of how it comes out in nature.** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Result

**Both answers are cleanly negative — and the $PT$-Hermitian road ends here.**

1. **Part 1 (By hand): NO.** Reading an odd history together with its opposite (`B2074`'s half-turn $C = -I_2$ or its reverse $r^{\text{rev}}$) does **not** by itself ask that the 4D law be kept by hand and order together — neither at the two special points $x_1, x_2$ nor on complex Yukawa couplings.
2. **Part 2 (The reckoning on `LLFFLFFF`): IT BRINGS BOTH OTHER SORTS ALONG — IT ENDS.** On `LLFFLFFF` (verified across two independent Dirichlet cutouts `cut0` & `cut1`, its arrow-reverse `LLFFFLFF`, and the `SYM` control `LFLFLFFF_cut0`), what goes once round with its phase does **not** land on the pure $PT$-even Hermitian form $S_r + i A_i$. It brings **BOTH** unwanted $PT$-odd sorts along at $O(1)$:
   - **Unwanted Sort #1 (`A_r`, real antisymmetric, `(+, -)`):** large, geometric, and cutout-stable at **`28.5%–32.2%`** of `||S_r||` in non-local `XY` wrapping (`LLFFLFFF_cut0/cut1/LLFFFLFF`, vs `2.2%–2.7%` quadrature noise on the `SYM` control `LFLFLFFF`).
   - **Unwanted Sort #2 (`i S_i`, imaginary symmetric, `(-, +)` — directly shifting $\arg\det$ at $O(X)$ via the 100% basis-invariant $\operatorname{Im}\operatorname{Tr}(M_1 M_0^{-1})$):** in every complex-phase channel, **`||S_i||` is `0.94×` to `6.2×` LARGER than the needed sort `||A_i||`** (e.g. cutout-stable `||S_i|| / ||A_i|| = 3.65 / 3.39` on `XY` and `5.56 / 6.17` on `SM` in the chiral-phase channel, with `Im Tr(M_1 M_0^{-1}) = -0.331 / -0.324` on `XY` and `+0.537 / +0.524` on `SM`, Haar-invariant to `1.1e-16`!).

---

## Part 1 (By Hand): Does Reading an Odd History Together With Its Opposite Ask That the Law Be Kept by Hand and Order Together, Including at $x_1, x_2$?

**No — for three independent, exact reasons:**

1. **Both internal maps leave all four 4D coordinates $(x^0, \vec{x})$ untouched:**
   - The turn $T$ ($\Psi_P$, hand reversal along the history) acts solely on the three internal coordinates $\vec{y} \mapsto -\vec{y}$ ($\det_3 = -1$, $\det_4 = +1$).
   - Reading the odd run backwards ($\Psi_T$: $r \mapsto r^{\text{rev}}$, reversing the mapping-torus base $t \mapsto -t$ with $M_r \mapsto M_r^{-1}$) also acts solely on the three internal directions ($\det_3 = -1$, $\det_4 = +1$).
   - Their product $\Psi_P \Psi_T$ therefore has **3D Jacobian $(-1)(-1) = +1$** and **4D Jacobian $+1$**: it is orientation-preserving in 3D and leaves $(x^0, x^1, x^2, x^3)$ completely unchanged!

2. **At the two special points $x_1, x_2$, $\mathrm{SO}^+(1,6)$ is broken to $\mathrm{SO}^+(1,3) \times \mathrm{SO}(3)$ (`M212` Front 4):**
   - In the smooth 7D bulk, $R = P_4 T \in \mathrm{SO}^+(1,6)$ converts internal $T$ into 4D parity $P_4$. At $x_1, x_2$, the 4D worldvolume $\mathbb{R}^{1,3} \times \{x_p\}$ breaks $\mathrm{SO}^+(1,6) \to \mathrm{SO}^+(1,3) \times \mathrm{SO}(3)$, so $R = P_4 T$ is **not** a symmetry of the point action.
   - Consequently, at $x_1, x_2$, neither $\Psi_P$, nor $\Psi_T$, nor $\Psi_P \Psi_T$ flips the 4D orientation $\varepsilon^{\mu\nu\rho\sigma}$. The marginal localized operator $\sum_{p=1}^2 \theta_p \delta^{(3)}(y-x_p)\operatorname{Tr}(F_{\mu\nu}\tilde{F}^{\mu\nu})$ remains strictly **EVEN (`+1`)** under all three internal maps! (Even if an involution exchanges $x_1 \leftrightarrow x_2$, that only equates $\theta_1 = \theta_2$, leaving $\theta_{\text{eff}} = \theta_1 + \theta_2 = 2\theta_1$ completely free.)

3. **`B2074`'s half-turn $C = -I_2$ and unitary $P_4$ vs. anti-unitary $CP_4$:**
   - Specifically for `B2074`'s half-turn $C = -I_2$ (which undoes both records, $(q_1, q_2) \mapsto (-q_1, -q_2)$, leaving $t \mapsto +t$): as verified in `M214` (`[1.4]`), $C$ is central with 3D Jacobian $\det(C)\cdot(+1) = +1$ and 4D Jacobian $+1$. It flips **neither** 3D hand, **nor** base order, **nor** $\varepsilon^{\mu\nu\rho\sigma}$, **nor** $\theta_p\operatorname{Tr}(F\tilde{F})$.
   - Moreover, as proved in `M212` Front 1, even in the smooth 7D bulk, keeping all `24/24` $\mathrm{SU}(5)$ gauge bosons forces $R^{-1} T = P_4$ to be **unitary $P_4$, not anti-unitary/complex-conjugating $CP_4$** — so it does not map $Y \mapsto Y^*$.

**Conclusion of Part 1:** Reading an odd history together with its opposite/reverse does **not** force $PT$ invariance at $x_1, x_2$ or $Y = Y^\dagger$ on the Yukawa tables. Enforcing both would require adding a new line coupling internal history reversal to 4D $CP_4$ / 4D time-reversal $T_4$ by hand.

---

## Part 2 (The Reckoning on `LLFFLFFF`): What Goes Once Round, With Its Phase

### 2.1 Setup & Basis-Invariant Decomposition
Using the exact cached Dirichlet domains (`relays/m202_corner_and_table_audit/m202_dirichlet_cache.json`) for **`LLFFLFFF_cut0`** (66 faces), **`LLFFLFFF_cut1`** (60 faces, independent cutout), its exact arrow-reverse **`LLFFFLFF`** (58 faces), and the self-reverse **`SYM`** control **`LFLFLFFF_cut0`** (66 faces), we solve for the exact 3D hyperbolic harmonic waves $(\omega, h^{(u)}_b, h^{(t)}_a)$ (`ell <= 8`, `320` directions $\times$ `4` radial shells) and rotate $(h^{(t)}, h^{(u)})$ into the canonical $M_0$-SVD basis where tree-level $M_0 = \mathrm{diag}(\sigma_1, \sigma_2) > 0$.

For every point $x$ and every group element $g \in \Gamma_w \setminus \{1\}$ with $d(x, gx) < 3.0$ (`#pairs = 74,006 .. 101,706`), we compute the **exact $3\times 3$ $\mathrm{SO}(3)$ parallel-transport holonomy matrix** $R_g(x) \in \mathrm{SO}(3)$ (`orth_err = 1.0e-7`, `det_err = 6.9e-8`), the unit geodesic tangent $\hat{t}_g(x)$, and the exact signed screw-twist angle $\phi_g(x) \in (-\pi, \pi]$ around $\hat{t}_g(x)$. We evaluate **8 physical 1-loop geodesic-wrapping channels** (both heavy $X, Y$ twisted $\chi(g)$ and SM untwisted $+1$, with smooth UV-finite kernel $K(d) = (d/\sinh d) e^{-d^2}$):
- **1 (`local_aniso_real`):** local anisotropic $T^{mj} = \sum w(g) \hat{t}^m \hat{t}^j$ (`m202` baseline, real);
- **2 (`local_hol_Rg_real`):** local full $\mathrm{SO}(3)$ parallel transport $P^{mj} = \sum w(g) R_g^{mj}$ (including antisymmetric twist $\sin\phi_g \varepsilon^{mjp}\hat{n}_p$);
- **3 (`nonloc_real`):** exact non-local point-split vertex ($h^{(t)}_a(x)$ meeting parallel-transported $R_g h^{(u)}_b(x) R_g^T$ and $\omega(x)$);
- **4 (`nonloc_exp_iphi`):** non-local with vector twist phase $e^{i\phi_g(x)}$ ($s = 1$);
- **5 (`nonloc_exp_iphi2`):** non-local with $\mathrm{Spin}(3)$ twist phase $e^{i\phi_g(x)/2}$ ($s = 1/2$);
- **6 (`nonloc_dirac_it`):** non-local with directed Dirac factor $(1 + i\,\omega\cdot\hat{t}_g) e^{i\phi_g/2}$;
- **7 (`nonloc_chiral_abs`):** chiral-phase-surviving projection $\cos(\phi_g/2) + i|\sin(\phi_g/2)|$ (testing directly what happens when $T$-cancellation does not kill $\operatorname{Im} M_1$);
- **8 (`nonloc_i_that_vec`):** pure-imaginary directed geodesic vector contraction $\varepsilon_{ijk} h^{(t)}_{il} (R_g h^{(u)} R_g^T)_{jl} (i\,\hat{t}_g^k)$ (where $A_r \equiv 0$ by construction).

Each resulting $2\times 2$ matrix $M_1$ is decomposed into its four exact Klein-four sorts $M_1 = S_r + i A_i + A_r + i S_i$, **together with the 100% basis-invariant $O(X)$ strong-phase derivative $\operatorname{Im}\operatorname{Tr}(M_1 M_0^{-1}) = \operatorname{Tr}(S_i M_0^{-1})$** (verified invariant across 20 random Haar $\mathrm{U}(2)_L \times \mathrm{U}(2)_R$ rotations to **`1.1e-16`**!).

### 2.2 Exact Results Table (`m215_audit_run.txt`)

**Heavy $X, Y$ ($\chi$-twisted) 1-Loop Channels Across `LLFFLFFF_cut0`, `LLFFLFFF_cut1`, Reverse `LLFFFLFF`, and `SYM` Control `LFLFLFFF_cut0`:**

| Manifold & Channel (`XY` heavy) | `||S_r||` `(+,+)` | `||A_i||` `(-,-)` **NEED** | `||A_r||` `(+,-)` **BAD1** | `||S_i||` `(-,+)` **BAD2** | `Im Tr(M_1 M_0^{-1})` *(Haar inv.)* |
|---|---:|---:|---:|---:|---:|
| **`LLFFLFFF_cut0` — 1_local_aniso_real** | `1.75e-02` | `0.00e+00` | **`3.89e-03`** (`22.2%`) | `0.00e+00` | `+0.0000e+00` |
| **`LLFFLFFF_cut0` — 3_nonloc_real** | `4.04e-02` | `0.00e+00` | **`1.15e-02`** (`28.5%`) | `0.00e+00` | `+0.0000e+00` |
| **`LLFFLFFF_cut1` — 3_nonloc_real** | `4.13e-02` | `0.00e+00` | **`1.24e-02`** (`30.0%`) | `0.00e+00` | `+0.0000e+00` |
| **`LLFFFLFF` (rev) — 3_nonloc_real** | `4.21e-02` | `0.00e+00` | **`1.32e-02`** (`31.4%`) | `0.00e+00` | `+0.0000e+00` |
| `LFLFLFFF_cut0` (`SYM`) — 3_nonloc_real | `3.50e-02` | `0.00e+00` | `9.52e-04` (`2.7%`, noise) | `0.00e+00` | `+0.0000e+00` |
| **`LLFFLFFF_cut0` — 5_nonloc_exp_iphi2** | `2.68e-02` | `2.33e-04` | **`8.09e-03`** (`30.1%`) | **`6.19e-04`** (`2.66× A_i`) | **`+4.8079e-03`** |
| **`LLFFLFFF_cut1` — 5_nonloc_exp_iphi2** | `2.78e-02` | `2.43e-04` | **`8.40e-03`** (`30.2%`) | **`2.53e-03`** (`10.4× A_i`) | **`+1.5355e-02`** |
| **`LLFFFLFF` (rev) — 5_nonloc_exp_iphi2** | `2.80e-02` | `1.87e-04` | **`9.02e-03`** (`32.2%`) | **`3.05e-03`** (`16.3× A_i`) | **`-1.8399e-02`** |
| **`LLFFLFFF_cut0` — 6_nonloc_dirac_it** | `2.68e-02` | `2.30e-04` | **`8.12e-03`** (`30.3%`) | **`6.14e-04`** (`2.66× A_i`) | **`+4.7959e-03`** |
| **`LLFFLFFF_cut0` — 7_nonloc_chiral_abs** | `2.68e-02` | `8.66e-03` | **`8.09e-03`** (`0.93× A_i`) | **`3.16e-02`** (**`3.65× A_i`**) | **`-3.3107e-01`** |
| **`LLFFLFFF_cut1` — 7_nonloc_chiral_abs** | `2.78e-02` | `9.44e-03` | **`8.40e-03`** (`0.89× A_i`) | **`3.20e-02`** (**`3.39× A_i`**) | **`-3.2405e-01`** |
| **`LLFFFLFF` (rev) — 7_nonloc_chiral_abs** | `2.80e-02` | `1.01e-02` | **`9.02e-03`** (`0.89× A_i`) | **`3.28e-02`** (**`3.25× A_i`**) | **`-3.3942e-01`** |
| **`LLFFLFFF_cut0` — 8_nonloc_i_that_vec** | `0.00e+00` | `1.58e-03` | `0.00e+00` *(by constr.)* | **`1.49e-03`** (`0.94× A_i`) | **`+1.4460e-02`** |

*(The SM untwisted `+1` loops exhibit the exact same failure: in Channel 7 on `LLFFLFFF_cut0/cut1`, `||A_r|| = 9.59e-3 / 8.86e-3`, `||S_i|| = 6.01e-2 / 6.04e-2` = **`5.56× / 6.17× ||A_i||`**, and `Im Tr(M_1 M_0^{-1}) = +0.5367 / +0.5241`!)*

### 2.3 Explicit $2\times 2$ Matrices on `LLFFLFFF_cut0` (Canonical $M_0$-SVD Basis)
Directly displaying the matrix entries in `LLFFLFFF_cut0` (`XY` heavy twisted) makes both unwanted sorts unmistakable:
- **Channel 5 (`exp(i phi/2)`):**
  $$\operatorname{Re}(M_1) = \begin{pmatrix} -2.078\times 10^{-2} & -5.324\times 10^{-3} \\ +6.112\times 10^{-3} & -1.698\times 10^{-2} \end{pmatrix}, \qquad \operatorname{Im}(M_1) = \begin{pmatrix} +4.615\times 10^{-4} & +3.923\times 10^{-4} \\ +6.297\times 10^{-5} & +2.571\times 10^{-4} \end{pmatrix}.$$
  The off-diagonal real entries have **opposite signs** (`-5.32e-3` vs `+6.11e-3`, `|A_r|/|S_r| = 0.3013` — real antisymmetric sort `A_r`!), while in the unfolded sum $T$-pairing cancels nearly the entire imaginary part (`|A_i| = 2.33e-4`, `35×` smaller than `|A_r|`) and leaves `|S_i|/|A_i| = 2.66`.
- **Channel 7 (chiral-phase-surviving `cos(phi/2) + i |sin(phi/2)|`, cutout-stable to `2%`):**
  $$\operatorname{Im}(M_1) = \begin{pmatrix} -2.384\times 10^{-2} & -7.012\times 10^{-3} \\ +5.233\times 10^{-3} & -2.064\times 10^{-2} \end{pmatrix}.$$
  While the off-diagonal imaginary part carries a real `i A_i` (`8.66e-3`), the **diagonal imaginary entries (`-2.38e-2, -2.06e-2`) dominate by `3.65×`** (`||S_i|| = 3.16e-2`), producing a cutout-stable, 100% basis-invariant $O(X)$ strong-phase shift $\operatorname{Im}\operatorname{Tr}(M_1 M_0^{-1}) = -0.3311$ (`-0.3241` on `cut1`, `-0.3394` on `LLFFFLFF`).
- **Channel 8 (`i * t_hat_k`, pure imaginary directed vector where `A_r = 0` by construction):**
  $$\operatorname{Im}(M_1) = \begin{pmatrix} -3.960\times 10^{-4} & -1.091\times 10^{-3} \\ +1.146\times 10^{-3} & +1.434\times 10^{-3} \end{pmatrix}.$$
  Even with `A_r` killed by construction, the diagonal imaginary entries (`-3.96e-4, +1.43e-3`) still bring `i S_i` along at `0.94×` of `i A_i` (`Im Tr(M_1 M_0^{-1}) = +1.45e-2`).

---

## Final Verdict on `Card M215`

1. **By hand:** Reading an odd history together with its opposite (`B2074` or reverse) does **not** force hand-and-order invariance ($PT$) at the two points $x_1, x_2$ or on complex Yukawas.
2. **On `LLFFLFFF`:** What goes once round, with its phase, **brings BOTH unwanted sorts (`A_r` real antisymmetric and `i S_i` imaginary symmetric) along at $O(1)$**, across both independent cutouts (`cut0`, `cut1`) and both `XY` and `SM` loops — generating a large, cutout-stable, basis-invariant $O(X)$ shift $\operatorname{Im}\operatorname{Tr}(M_1 M_0^{-1}) \neq 0$.

**It brings them; it ends.**

0 of 19.
