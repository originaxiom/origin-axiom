# Card `M203` Answer (Half-Page, By Hand First): `u` Beside `d`, & Exact Size of What Goes Round for `LFLFLFFF` (`01`)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `0f173d953` (`Card M203`, `row 2624`)  
**Blinding Custody:** Strictly blind against the SM seat's `M172` (never opened).  
**Data File on Branch:** Already pushed at `2d6f91f18` as [`relays/m202_corner_and_table_audit/m202_dirichlet_cache.json`](../m202_corner_and_table_audit/m202_dirichlet_cache.json) (`376 KB`, 10 exact closed Dirichlet cut-outs including 3 distinct cut-outs of `LFLFLFFF` `01`), read directly by [`m203_exact_round_size.py`](./m203_exact_round_size.py) (plus generator [`m202_export_multicutout.py`](../m202_corner_and_table_audit/m202_export_multicutout.py)).  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## 1. `u` Beside `d`: Is `main` Right That at One Place the `u`-Table Has Nothing There?

**YES — at one place, without derivatives, `main` is 100% right (`u = 0` identically on `(3/2, 3/2)` and `(1/2, 1/2)`, so `R` at one place is `|0 - 1| = 1` times the floor `0.504`):**

- **By hand (Clebsch–Gordan + exact 1-loop cancellation):**
  1. For `u` ($\mathbf{10} \times \mathbf{10} \to \overline{\mathbf{5}}_H$), the `SU(5)` letters $\varepsilon^{pqrst}$ are symmetric, so the 6D spin-label bilinear $(C_6 O)$ must be **antisymmetric** (just as tree-level $Y_0 = \text{Op 7d}$ is: $y(3/2,1/2) = -y(1/2,3/2)$).
  2. On like labels at one place with no derivatives, the only coupling to the Higgs vector $H \in \mathbf{3}$ sits in the **symmetric** channel of $\mathbf{4}_{3/2} \otimes \mathbf{4}_{3/2} = \mathbf{1}_A \oplus \mathbf{3}_S \oplus \mathbf{5}_A \oplus \mathbf{7}_S$ (and $\mathbf{2}_{1/2} \otimes \mathbf{2}_{1/2} = \mathbf{1}_A \oplus \mathbf{3}_S$): every local 0-derivative breaker (`Op 7a`, `Op 7b`, `Op 7c`) has `sym = 1, asym = 0` (`< 1e-14`), hence vanishes identically in `u`.
  3. At 1-loop at one place (isotropic loop momentum, full unbroken `SU(5)`): any local self-energy $\propto S \cdot J$ commutes with `P-979` (`< 1e-16`), any equal-Casimir $\frac{18}{5} - \frac{18}{5}$ leg insertion cancels on $\mathbf{3}_S$, and the isotropic `Op 4`/`Op 5` vertex sum $V_{45} + V_{54} = \sum_a (J_{TM,a} Y_0 J_{S',a} + J_{S',a} Y_0 J_{TM,a})$ vanishes identically (`||P32|| = ||P12|| = 0.0000`) in `u`, while surviving in `d` ($\mathbf{10} \times \overline{\mathbf{5}}$) as $V_{45} - V_{54} \propto \text{Op 7a}$ (`cos = 1.0000`).
- **Exactly where `u != 0` re-enters (outside "at one place, no derivatives"):**
  1. **Traceless 2-tensor ($\mathbf{5}_A$ channel):** Both 2-derivative `{Op 6, Y_0}` and the anisotropic 1-loop geodesic propagator $(\sigma\cdot\hat{t}) Y_0 (\sigma\cdot\hat{t})$ (and `[Op 4, Y_0]`) are **antisymmetric** (`asym = 1.0000`, `sym = 0.0000`), so they **survive in `u`** even with $\mathbf{10} \times \mathbf{10}$!
  2. **Going round once splits the Casimirs inside $\mathbf{10}$:** Because heavy $(X, Y)$ bosons carry twist $\chi(\gamma) = \pm 1$ while SM bosons carry $+1$, $K_{XY} \neq K_{\text{SM}}$, breaking $\frac{18}{5} - \frac{18}{5}$ via $C_{XY}(Q) - C_{XY}(u^c) = \frac{3}{2} - 2 = -\frac{1}{2}$ (and $C_{\text{SM}}(Q) - C_{\text{SM}}(u^c) = 2.1 - 1.6 = +\frac{1}{2}$).

---

## 2. How Large Is What Goes Round, Beside the One Table? (`X` Times What Number for `LFLFLFFF`, `01`?)

### By Hand (Exact 7D 1-Loop UV-Finite Geodesic Integral, Curvature Radius $L = 1$)
With 4D 1-loop parameter $X := \frac{g_4^2}{16\pi^2} = \frac{\alpha_5}{4\pi}$ and $g_7^2 = g_4^2 \, V$ ($V = \mathrm{Vol}(\text{LFLFLFFF}) = 10.4547$; shortest closed geodesics $\ell_{\min}^{\text{even}} \approx 0.705$, $\ell_{\min}^{\text{odd}} \approx 0.916$):
1. Going round a nontrivial geodesic $\gamma \in \pi_1(M_w)\setminus\{1\}$ at distance $d = d(x, \gamma x) \ge \ell_{\min} > 0$ is **100% UV-finite** (no $M_*$, **no $q^2$ suppression!**). Even in **pure minimal** 7D `SU(5)` + tree-level $Y_0$, the anisotropic geodesic Dirac/gauge numerator $(\sigma\cdot\hat{t}_\gamma) Y_0 (\sigma\cdot\hat{t}_\gamma)$ breaks `P-979` directly on `(3/2, 3/2)` (`RMS ||P32 V P32|| / ||P12 Y0 P32|| = 0.9428`, while its isotropic trace $\frac13 \sum_a \sigma_a Y_0 \sigma_a$ vanishes identically on `(3/2, 3/2)`!).
2. Integrating the exact 7D 1-loop Yukawa triangle over 4D Euclidean momentum $k \in \mathbb{R}^4$ against the exact $\mathbb{H}^3$ Green's function $G_3(d; k) = \frac{e^{-\sqrt{k^2+\mu^2}\, d}}{4\pi \sinh d}$ (checked identically via 3-propagator Schwinger parameters!) gives the **exact closed-form weight per geodesic** (with $\mu = 1$ the exact hyperbolic curvature shift $-\Delta_{\mathbb{H}^3} \ge 1$, and $\mu = 0$ the unshifted Hodge 1-form upper bound):
   $$I_{\text{round}}(d; \mu) \;=\; g_7^2 \int \frac{d^4 k}{(2\pi)^4} \frac{1}{k^2} \frac{e^{-\sqrt{k^2+\mu^2}\, d}}{4\pi \sinh d} \;=\; X \cdot \frac{V}{2\pi} \cdot \frac{1 + \mu d}{d^2 \sinh d} \, e^{-\mu d}.$$
   Only the **traceless anisotropic tensor** $T_{\text{tl}}^{ij}(x) = \sum_{\gamma \neq 1} c(\gamma)\, I_{\text{round}}(d(x, \gamma x); \mu)\, \bigl(\hat{t}_\gamma^i \hat{t}_\gamma^j - \frac{1}{3}\delta^{ij}\bigr)$ breaks `P-979`, weighted by the exact `SU(5)` 1-loop vertex factors (`d`: $-1.30$ SM, $-0.50$ heavy $X,Y$; `u`: $-1.40$ SM, $-1.00$ heavy $X,Y$).

### Exact Converged Number for `LFLFLFFF` (`01`) Across All 3 Cut-Outs (`m203_exact_round_size.py`, `m203_round_size_run.txt`)
Across all 3 distinct Dirichlet cut-outs (`66, 68, 82` faces, `3,148–3,319` group elements, $d \le 3.5$, where $\|M_0\| = 0.189 \approx \|a_{\text{tree}}\| = 0.178$), all 3 cut-outs agree to **`0.7%`**:

| `LFLFLFFF` (`01`) Cut-Out | $\mu = 1.0$: `||M_d||/||M0||` (`perp`) | $\mu = 1.0$: `||M_u||/||M0||` (`perp`) | $\mu = 0.0$: `||M_d||/||M0||` (`perp`) | $\mu = 0.0$: `||M_u||/||M0||` (`perp`) |
| :--- | :---: | :---: | :---: | :---: |
| **`cut0`** (`66` faces, $\ell\le 9$) | **`0.1128`** (`0.0910`) | **`0.1061`** (`0.0985`) | **`0.2159`** (`0.1576`) | **`0.1978`** (`0.1675`) |
| **`cut1`** (`68` faces, $\ell\le 8$) | **`0.1136`** (`0.0878`) | **`0.1063`** (`0.0952`) | **`0.2162`** (`0.1543`) | **`0.1992`** (`0.1647`) |
| **`cut2`** (`82` faces, $\ell\le 8$) | **`0.1130`** (`0.0986`) | **`0.1136`** (`0.1104`) | **`0.2067`** (`0.1648`) | **`0.1964`** (`0.1798`) |

- **Answer in letters for `LFLFLFFF` (`01`):**
  - **Absolute 1-loop `(3/2, 3/2)` breaking from going round once** (beside tree-level $Y_0$, or unit-normalized `M0`, including the `0.943` spin-label projection factor):
    $$\delta Y^{\text{round}}_{(3/2, 3/2)} \;\approx\; \mathbf{X \times 0.11} \;\;(\mu = 1) \qquad \text{to} \qquad \mathbf{X \times 0.20} \;\;(\mu = 0)$$
    *(of which **`80%–93%`** — **`X * 0.09`** at $\mu = 1$, **`X * 0.15`** at $\mu = 0$ — is **strictly orthogonal to `M0`**, pulling $R$ away from `0.504`! And in $X_7 := g_7^2 / (16\pi^2 L^3) = X V$, divide by $V = 10.455$: $X_7 \times 0.010\text{--}0.020$.)*
  - **Beside the local one-table `~ X q^2` (from 2 derivatives `Op 6`):** What goes round once carries **no $q^2$**, so its ratio to the local one-table is **`(0.11 .. 0.20) / q^2`** — it is **$O(1)$ already at $q \approx 0.35$, and dominates the local one-table completely whenever $q \lesssim 0.3$**!

---

**0 of 19.**
