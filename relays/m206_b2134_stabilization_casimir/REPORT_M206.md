# Card `M206` Report: Hostile Audit of `B2134` (Stabilization of the Folded History With $x_1, x_2$, Single-Power Scaling, & Exact 1-Loop Casimir Group Sums on `LFLFLFFF` `01`)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `5c1b65898` (`Card M206`, `row 2635`)  
**Strict Blinding Custody:** Cold pre-registration [`EXPECT_M206.md`](./EXPECT_M206.md) was committed at `6bc938ef9` **strictly before** fetching `5c1b65898`, reading `B2134/FINDINGS.md`, or running any `M206` code.  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Verdict (Direct Answers to Both Questions, in Letters)

1. **Question (1) — Is `B2134`'s 7D Einstein no-go right for the folded history with its two special points $x_1, x_2$ as well?**
   - **YES — `B2134` §1 stands 100% unbroken, and we close the non-smooth / singular loophole at $x_1, x_2$ with an elementary Tangential-Ray Lemma.**
   - Smooth ($C^2$) warp factor $f = e^{-A}$ on the double cover $M_w$: `B2134` §1 applies verbatim even if the global maximum of $f$ lands on $x_1$ or $x_2$.
   - Singular / conical / power-law $f$ at $x_p \in \{x_1, x_2\}$:
     - If $f$ dips to a minimum at $x_p$, its global maximum sits at a smooth interior point (killed immediately by `B2134` §1).
     - If $f$ peaks or blows up at $x_p$ ($f(r) \sim f_0 - c r^\beta$ or $c r^{-\alpha}$ with $c, \alpha, \beta > 0$), then $f'(r) < 0$ on a punctured ball around $x_p$, so along any smooth **tangential** null ray $k^M = (1,0,0,0; \hat{\theta})$ arbitrarily close to $x_p$,
       $$\mathrm{Hess}_3 f(\hat{\theta}, \hat{\theta}) = \frac{f'(r)}{r} \coth(r) < 0 \quad (\to -\infty \text{ as } r \to 0),$$
       violating the 7D Null Energy Condition $\mathrm{Ric}_3(\hat{\theta}, \hat{\theta}) + 5\,\mathrm{Hess}_3 f(\hat{\theta}, \hat{\theta})/f \ge 0$ at smooth interior points arbitrarily close to $x_p$ (equivalently, by $\nabla_3^2(1/r) = -4\pi \delta^{(3)}$, a $1/r$ pole of $e^{4A}$ IS a localized **negative-tension O3-plane** at $x_p$ — *"something there weighs less than nothing"*).
   - Pure 3D Gauss–Bonnet $\mathcal{G}_3 \equiv 0$ identically on $\mathbb{R}^{1,3}\times M^3$, so even Lovelock $R^2$ gravity does **not** break `B2134`.

2. **Question (2) — With light (`SM`), heavy (`XY`), graviton, Higgs, and matter fermions on `LFLFLFFF` (`01`), is what goes round one power at all? Is there a size $L$ at which what goes round alone gives a valley, with no new thing in it?**
   - **YES, it IS strictly ONE power ($L^{-4}$ in 7D Jordan frame $\to L^{-10}$ in 4D Einstein frame)** for every massless 7D field on `docs/THE_ARGUMENT.md` (folding $T$ bans bulk fermion masses, gauge symmetry bans bulk gauge masses, and heavy $X, Y$ masses are topological, $M_{XY} \propto 1/L$). Light `SM`, heavy `XY`, graviton, Higgs, and matter all collapse into **one single coefficient** $C_{\text{tot}}(M_w, \chi)\, L_0^6 / L^{10}$.
   - **NO — there is NO size $L > 0$ at which what goes round alone gives a 4D Minkowski valley ($V = 0, V' = 0, V'' > 0$), even WITH a fitted $\Lambda_7$ (counted as 1 number) and even WITH a massive bulk Higgs $m_H^2 |H|^2$ (the only symmetry-allowed bulk mass on `THE_ARGUMENT.md`)!**
     - **Exact algebraic no-valley identity ($u = 1/L$, $b > 0$):** For $V(u) = a u^3 + b u^5 + \sum_k c_k u^{p_k}$, at any Minkowski extremum $V(u_*) = V'(u_*) = 0$:
       $$u_*^2 V''(u_*) = \sum_k (p_k - 3)(p_k - 5)\, c_k u_*^{p_k}.$$
       For a single power $p = 10$, $2 b u_*^5 + 7 c u_*^{10} = 0$ forces $c < 0$ and
       $$u_*^2 V''(u_*) = -10\, b\, u_*^5 < 0 \qquad (\textbf{ALWAYS A TOP!}).$$
     - **Exact holonomy sign surprise on `LFLFLFFF` (`01`) (cross-checked by TWO independent methods — Exact Harish-Chandra / Selberg Trace Formula over all `51` primitive geodesics up to $L \le 3.2$ AND 3-Cutout 3D Dirichlet Group Sums over `3,148–3,319` elements):**
       - Without holonomy, `360` fermion d.o.f. beat `144` bosonic d.o.f., giving $C_{\text{tot}}(\text{plain}) = +119.05 > 0$ (pushing — zero Minkowski extrema at all!).
       - **With the actual canonical $S \otimes S' \otimes TM^3$ holonomy** ($\operatorname{tr}_{S\otimes S'\otimes TM^3}(R_\gamma) = (2\cos(\theta/2))^2(1+2\cos\theta) = 4 + 6\cos\theta + 2\cos(2\theta)$, zero spin-structure sign ambiguity!), `LFLFLFFF` (`01`)'s 4 shortest primitive geodesics ($\ell_0 = 0.7050, \chi = +1$) have twist **`|\theta_0| = 105.8°`**, which suppresses the fermion trace by **`18.1x`** (from `+12` down to **`+0.663`**), while the `88` bosonic scalar polarizations carry trivial holonomy `1`!
       - Consequently, **bosons beat fermions decisively**, giving **NEGATIVE (pulling) Casimir energy** on `LFLFLFFF` (`01`):
         - Exact Selberg (`L <= 3.2`): $C_{\text{SM}} = -12.652$, $C_{XY} = -9.006$, $C_{\text{grav}} = -1.070$, $C_{H5} = -3.938$, $C_{F15}(\text{HC}) = +8.191$ (`HS`: $+4.294$) $\implies$ **`C_tot(15) = -18.476` (`HS`: `-22.373`; with 16th $\nu^c$: `-17.902`)**.
         - 3-Cutout Group Sums (`cut0/1/2`, `d <= 3.5`): `C_tot(15) = -16.69 / -20.17 / -22.60` (mean `-19.82`, matching Exact Selberg within `~7%`, and `C_SM, C_XY, C_H5` means within `0.3%–2.9%`!).
         - **All 6 histories/signs tested** (`LFLFLFFF:z0`, `LFFFFF:z0`, `LFLFFFF:z0/z2`, `LLFLLFLF:z0`, `LLFFLFFF:z0`) give **`C_tot(15) < 0` (NEGATIVE / PULLING)**!
     - **Massive Higgs $m_H^2 |H|^2$ scale-breaking check:** Scanning `80` values of $x = m_H L \in [0.05, 15.0]$ on `LFLFLFFF` (`01`), $C_{H5}(x)$ decays monotonically from `-3.938` to `-0.084`, making $u_*^2 V''(u_*)$ **strictly MORE negative** (`[-10.303, -10.000]` in `HC`, `[-10.244, -10.000]` in `HS`, `[-10.315, -10.000]` in `16`) — **ZERO valley at any $m_H L > 0$!** (And 2-loop running $\alpha_5(1/L)$ shifts $-10 \to -10 + O(\beta_0 X) < 0$ for all perturbative $X$.)

3. **Consequence for the Cheapest Door (`B2134` §3 Price Check, in Letters):**
   - **Algebraic observation:** If existing Casimir energy on `LFLFLFFF` (`01`) had pushed ($c_2 > 0$ at $p_2 = 10$), then adding ONLY **negative tension at $x_1, x_2$** ($c_1 < 0$ at $p_1 = 6$) plus fitted $\Lambda_7$ ($a$ at $p_0 = 3$) would give a 4D Minkowski valley with $u_*^2 V''(u_*) = (-2 + 28 c_2) b u_*^5 > 0$ for every $c_2 > 1/14$ — **1 new line, 2 numbers** ($\tau_p$ and fitted $\Lambda_7$)!
   - **HOWEVER**, because exact $S \otimes S' \otimes TM^3$ holonomy makes **`C_tot(15) = -18.48 < 0` (PULLING, NOT PUSHING)** on `LFLFLFFF` (`01`), what goes round **cannot** supply the $c_2 > 0$ pushing wall (not even for a 4D AdS valley, since $c < 0$ collapses to $L \to 0$!).
   - **Verdict on cheapest door:** **`B2134` §3's price stands CONFIRMED on `LFLFLFFF` (`01`): 2 new lines, 3 numbers** (counting fitted $\Lambda_7$ as a number): e.g. negative tension $\tau_p < 0$ at $x_1, x_2$ ($u^6$) + one pushing field such as quantized 3-form flux $F_3 = n\, d\mathrm{vol}_3$ ($u^9$, giving $u_*^2 V''(u_*) = (-2 + 18 c_2) b u_*^5 > 0$ for $c_2 > 1/9$) + fitted $\Lambda_7$ ($u^3$). The only cheaper 4D-Minkowski door (1 new line, 2 numbers) would require either dropping staticity / flat 4D, or a modified matter/spinor bundle whose Casimir pushes ($C_{\text{tot}} > 0$).

---

## 1. Question (1): Hostile Audit of `B2134` §1 on the Folded Orbifold $M_w / T$ With $x_1, x_2$

`B2134` §1 considers a static warped product $ds_7^2 = f(y)^{-2} (\eta_{\mu\nu} dx^\mu dx^\nu + g_{ij}(y) dy^i dy^j)$ ($f = e^{-A} > 0$) on $\mathbb{R}^{1,3} \times M^3$. Contracting the 7D Einstein tensor with any 7D null vector $k^M = (1, 0, 0, 0; v^i)$ ($g_{ij} v^i v^j = 1$) gives:
$$G_{MN} k^M k^N = R_{MN} k^M k^N = \mathrm{Ric}_3(v, v) + 5\,\frac{\mathrm{Hess}_3 f(v, v)}{f} \ge 0 \qquad (\text{7D NEC}).$$
1. **Smooth ($C^2$) warp factor on the double cover $M_w$:** Since $M_w / T$ is the quotient of the closed manifold $M_w$ by the smooth isometric involution $T$ with isolated fixed points $x_1, x_2$, any smooth $T$-even $f$ on $M_w / T$ lifts to a smooth $C^2$ positive function on the compact manifold $M_w$. At a global maximum $p_* \in M_w$ (whether $p_*$ is an interior point OR $p_* \in \{x_1, x_2\}$), $\mathrm{Hess}_3 f|_{p_*} \le 0$, forcing $\mathrm{Ric}_3|_{p_*} \ge 0$ — contradicting $K = -1$ and, by Wylie (2017, `arXiv:1506.03800`, Thm. 1.5, since $1/5 < 1/2$), contradicting **every** smooth metric on the hyperbolic manifold $M_w$ (`B2134` §1 is 100% right!).
2. **Closing the Non-Smooth / Singular Loophole at $x_1, x_2$ (Tangential-Ray Lemma):** What if $f$ is allowed to be non-smooth (conical, cusp-like, or power-law singular) at the two orbifold points $x_1, x_2$?
   - **Case A ($f$ dips or vanishes at $x_1, x_2$):** Then $f$ attains its positive global maximum at a smooth interior point $p_* \notin \{x_1, x_2\}$, where `B2134` §1 kills it immediately.
   - **Case B ($f$ peaks or blows up at $x_p \in \{x_1, x_2\}$):** In geodesic polar coordinates $(r, \Omega)$ centered at $x_p$ on $K = -1$ ($ds_3^2 = dr^2 + \sinh^2 r\, d\Omega_2^2$), the radial derivative satisfies $f'(r) < 0$ on some punctured neighborhood $0 < r < r_0$ (for example, $f(r) = f_0 - c r^\beta$ or $c r^{-\alpha}$ with $c, \alpha, \beta > 0$). For ANY unit **tangential** vector $\hat{\theta} \perp \partial_r$ at a smooth interior point $(r, \Omega)$ ($0 < r < r_0$), the second fundamental form of the geodesic sphere of radius $r$ gives:
     $$\mathrm{Hess}_3 f(\hat{\theta}, \hat{\theta}) = \frac{f'(r)}{\tanh r} = \frac{f'(r)}{r}\left(1 + O(r^2)\right) < 0.$$
     In particular, for a conical cusp ($f \sim f_0 - c r$), $\mathrm{Hess}_3 f(\hat{\theta}, \hat{\theta})/f \sim -c/(f_0 r) \to -\infty$, and for a power-law pole ($f \sim c r^{-\alpha}$), $\mathrm{Hess}_3 f(\hat{\theta}, \hat{\theta})/f \sim -\alpha/r^2 \to -\infty$! Along smooth interior tangential null rays $k^M = (1,0,0,0;\hat{\theta})$ arbitrarily close to $x_p$, $\mathrm{Ric}_3(\hat{\theta}, \hat{\theta}) + 5\,\mathrm{Hess}_3 f(\hat{\theta}, \hat{\theta})/f$ is **strictly negative** (and diverges to $-\infty$ as $r \to 0$) — **violating 7D NEC in the smooth bulk**!
   - **Integrated 4D-trace equivalent (Maldacena–Nuñez / Gibbons):** Integrating the 4D trace of the 7D Einstein equation over $M_w \setminus (B_\epsilon(x_1) \cup B_\epsilon(x_2))$ gives
     $$-\int_{M_w \setminus \cup B_\epsilon} \nabla_3^2(e^{4A})\, d\mathrm{vol} = \sum_{p=1}^2 \int_{\partial B_\epsilon(x_p)} \partial_r(e^{4A})\, d\Sigma = \frac{\kappa_7^2}{5} \int e^{4A} (T^\mu_\mu - 4 T^i_i)\, d\mathrm{vol}.$$
     Since $e^{4A} = f^{-4}$, a finite-flux boundary term at $x_p$ requires $e^{4A} \sim c_p / r$ (i.e. $f \sim c_p^{-1/4} r^{1/4}$), which by $\nabla_3^2(1/r) = -4\pi \delta^{(3)}$ IS a localized 3-brane at $x_p$ with tension $\tau_p$. Positive-tension branes ($\tau_p > 0$) have $T^\mu_\mu - 4 T^i_i = -4\tau_p < 0$ and worsen the no-go; only **negative-tension O3-like planes ($\tau_p < 0$)** produce the positive boundary flux needed to cancel bulk stress-energy — confirming `B2134` verbatim (*"unless something there weighs less than nothing"*).
3. **Higher-curvature check:** On $\mathbb{R}^{1,3} \times M^3$, the 3D Gauss–Bonnet invariant $\mathcal{G}_3 = R^2 - 4 R_{ij}^2 + R_{ijkl}^2 \equiv 0$ vanishes identically in dimension 3. Thus Lovelock $R^2$ gravity adds **zero** contribution to the radion potential; only non-Lovelock $R^2$ / cubic $R^3$ terms (introducing new parameters and ghosts/cutoff sensitivity) could alter `B2134` §1.

---

## 2. Question (2): Exact Single-Power Theorem & Exact 7D 1-Loop Casimir Sums on `LFLFLFFF` (`01`)

### 2.1 Is It One Power at All? Exact No-Valley Algebraic Theorem
On `docs/THE_ARGUMENT.md`, no 7D gauge boson (gauge symmetry), graviton (diffeomorphism invariance), or matter fermion (folding $T$ bans bulk Dirac masses) carries a dimensionful bulk mass $m_0$; the heavy $X, Y$ gauge boson masses are purely topological ($M_{XY} \propto 1/L$ from the flat $\mathbb{Z}_2$ Wilson line $\chi$). Consequently, **every** massless 7D field's 1-loop Casimir energy scales as a **single** power of the radius $L$:
$$V_{\text{Cas}}^{\text{Jordan}}(L) = \frac{C_{\text{tot}}(M_w, \chi)}{L^4} \quad\xrightarrow{\text{4D Einstein frame } (L_0/L)^6}\quad V_{\text{Cas}}^{\text{Einstein}}(L) = \frac{C_{\text{tot}}(M_w, \chi)\, L_0^6}{L^{10}} = c\, u^{10} \quad (u \equiv 1/L).$$
In terms of $u = 1/L > 0$, the 4D Einstein-frame radion potential with 7D cosmological constant $\Lambda_7$ ($a u^3$), negative 3D curvature $R_3 = -6/L^2$ ($b u^5$ with $b > 0$), and arbitrary additional power-law sources $\sum_k c_k u^{p_k}$ is:
$$V(u) = a u^3 + b u^5 + \sum_k c_k u^{p_k} \qquad (b > 0).$$
Eliminating $a$ and $b$ via the 4D Minkowski extremum conditions $V(u_*) = 0$ and $u_* V'(u_*) = 0$ gives the **exact algebraic identity**:
$$2 b u_*^5 + \sum_k (p_k - 3) c_k u_*^{p_k} = 0, \qquad u_*^2 V''(u_*) = \sum_k (p_k - 3)(p_k - 5)\, c_k u_*^{p_k}.$$
- **For ANY single power $c u^p$ ($p > 5$, here $p = 10$):**
  $$c u_*^p = -\frac{2 b u_*^5}{p - 3} < 0 \implies u_*^2 V''(u_*) = -2(p - 5)\, b\, u_*^5 = \mathbf{-10\, b\, u_*^5 < 0}.$$
  **ALWAYS A TOP** (if $c < 0$), or **NO Minkowski extremum at all** (if $c > 0$) — regardless of the fitted value of $\Lambda_7$!
- **For TWO powers ($p_1 = 6$ O3-tension + $p_2 = 10$ Casimir, or $p_2 = 9$ 3-form flux):**
  - $(p_1, p_2) = (6, 10)$: $c_1 = -(2 + 7 c_2)/3 < 0$, $a = (-1 + 4 c_2)/3$, $u_*^2 V''(u_*) = (-2 + 28 c_2) b u_*^5 > 0 \iff \mathbf{c_2 > 1/14}$ (verified numerically to `< 1e-13` in both scripts!).
  - $(p_1, p_2) = (6, 9)$: $c_1 = -(2 + 6 c_2)/3 < 0$, $a = (-1 + 3 c_2)/3$, $u_*^2 V''(u_*) = (-2 + 18 c_2) b u_*^5 > 0 \iff \mathbf{c_2 > 1/9}$.

### 2.2 Exact Cut-Out-Free Harish-Chandra / Selberg & 3-Cutout Casimir Results on `LFLFLFFF` (`01`)
We evaluated the exact 7D 1-loop Casimir energy on `LFLFLFFF` (`01`) (`Vol = 10.4547`, unique `(1, 2)` $\mathbb{Z}_2$ character) and 5 comparison histories by **two completely independent methods**:
1. **Exact Cut-Out-Free Harish-Chandra / Selberg Trace Formula** ([`m206_selberg_exact_casimir.py`](./m206_selberg_exact_casimir.py), output [`m206_selberg_run.txt`](./m206_selberg_run.txt)): sums over all `51` primitive closed geodesics of `LFLFLFFF` up to $L \le 3.2$ (`unmatched = 0, ambig = 0`) using the exact Hodge–de Rham / $\mathrm{SL}(2,\mathbb{C})$ helicity decomposition:
   - Per bosonic mode ($m_{\text{eff}} = 1$ for $\Delta_0$, $0$ for $\Delta_1^\perp$): $b(\ell, L_k, \theta_k; m_{\text{eff}}) = -\frac{2}{16\pi^2} \frac{\ell}{\cosh L_k - \cos\theta_k} \frac{3 + 3x + x^2}{L_k^5} e^{-x}$ ($x = m_{\text{eff}} L_k$).
   - **7D SU(5) gauge bosons** (`5` physical = `3` $\Delta_0$ [$m_{\text{eff}}=1$] + `2` $\Delta_1^\perp$ [$m_{\text{eff}}=0$, weight $2\cos\theta_k$]): `12` untwisted `SM` (`+1`) + `12` twisted `XY` ($\chi$).
   - **7D graviton** (`14` physical = `6` $\Delta_0$ + `6` $\Delta_1^\perp$ + `2` $\Delta_2^{TT}$).
   - **7D Higgs $5_H$** (`10` real scalars = `4` twisted doublet $\chi$ + `6` untwisted triplet `+1`, $m_{\text{eff}} = \sqrt{m_H^2 + 1}$).
   - **7D Matter fermions on $S \otimes S' \otimes TM^3$** (`7` untwisted $u^c, d^c, e^c$ [+ `1` $\nu^c$] + `8` twisted $Q, L$, `24` real d.o.f. per state, opposite Fermi sign): by $\mathrm{SU}(2)$ Clebsch–Gordan, $S \otimes S' \otimes TM^3 = \mathbf{5} \oplus \mathbf{3} \oplus \mathbf{3} \oplus \mathbf{1}$ is a **single-valued integer-spin $\mathrm{SO}(3)$ bundle** (zero spin-structure sign ambiguity!) with exact character
     $$\operatorname{tr}_{S\otimes S'\otimes TM^3}(R_\gamma^k) = (2\cos(\theta_k/2))^2 (1 + 2\cos\theta_k) = 4 + 6\cos\theta_k + 2\cos(2\theta_k).$$
     Evaluated in all three conventions: `HC` ($m_{\text{eff}} = 0$), `HS` ($s=0$ at $m_{\text{eff}}=1$), and plain un-holonomized upper bound (`pln`, weight `+24`).
2. **Direct 3-Cutout 3D Dirichlet Volume-Integrated Group Sums** ([`m206_casimir_lflflfff.py`](./m206_casimir_lflflfff.py), output [`m206_casimir_run.txt`](./m206_casimir_run.txt)): sums `3,148–3,319` exact $\mathrm{SO}^+(3,1)$ group elements across all 3 distinct Dirichlet cut-outs of `LFLFLFFF` (`01`) (`faces = 66, 68, 82` from [`m202_dirichlet_cache.json`](../m202_corner_and_table_audit/m202_dirichlet_cache.json)) using exact $\mathbb{H}^3$ parallel-transport holonomy $\operatorname{tr}_{T_x \mathbb{H}^3}(R_g(x)) = \operatorname{tr}(M_g) - (\langle M_g^{-1} x, M_g x\rangle + c)/(1+c)$ (unit-tested to `< 1e-12` on pure boosts and loxodromics). *(Note: this cross-check also caught a `-1` offset in `M204`'s helper `compute_holonomy_trace_batch`; that offset touched only the subleading `7D` internal gauge-boson polarization weight by `< 0.03 X`, well inside `M204`'s `|delta R / R| <= 0.16 X`, and did not touch `4D` or `1x`.)*

#### Table 1: Shortest Primitive Closed Geodesics of `LFLFLFFF` (`01`) (`Vol = 10.4547`)

| $\ell$ | $|\theta|$ | $\chi$ | Mult. | $\operatorname{tr}(R_\gamma)$ | $\operatorname{tr}_{S\otimes S'\otimes TM^3}(R_\gamma)$ (vs. `+12` at $\theta=0$) |
|---:|---:|---:|---:|---:|---:|
| `0.7050` | `105.8°` | `+1` | `4` | `+0.455` | **`+0.663`** (`18.1x` twist suppression!) |
| `0.9161` | `113.0°` | `-1` | `2` | `+0.219` | `+0.266` |
| `1.2120` | `123.1°` | `-1` | `4` | `-0.092` | `-0.084` (sign flip!) |
| `1.5903` | `133.6°` | `-1` | `2` | `-0.379` | `-0.235` |
| `1.8015` | `140.5°` | `-1` | `4` | `-0.543` | `-0.248` |

#### Table 2: Exact Casimir Coefficients on `LFLFLFFF` (`01`) ($C < 0$ pulls, $C > 0$ pushes)

| Method / Cutoff | `C_SM(12)` | `C_XY(12)` | `C_grav` | `C_H5` | `C_F15(hol)` | **`C_tot(15)`** | **`C_tot(16)`** | `C_tot(pln)` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Exact Selberg (`HC`, $L \le 1.5$)** | `-12.557` | `-9.014` | `-1.066` | `-3.912` | `+7.925` | **`-18.624`** | `-18.067` | `+118.26` |
| **Exact Selberg (`HC`, $L \le 2.5$)** | `-12.641` | `-9.000` | `-1.069` | `-3.933` | `+8.113` | **`-18.532`** | `-17.962` | `+118.69` |
| **Exact Selberg (`HC`, $L \le 3.2$)** | **`-12.652`** | **`-9.006`** | **`-1.070`** | **`-3.938`** | **`+8.191`** | **`-18.476`** | **`-17.902`** | **`+119.05`** |
| **Exact Selberg (`HS`, $L \le 3.2$)** | `-12.652` | `-9.006` | `-1.070` | `-3.938` | `+4.294` | **`-22.373`** | `-22.075` | `+119.05` |
| 3-Cutout `cut0` (`66f`, $d \le 3.5$) | `-10.825` | `-7.076` | `-0.962` | `-3.324` | `+5.501` | `-16.685` | `-16.316` | `+114.54` |
| 3-Cutout `cut1` (`68f`, $d \le 3.5$) | `-12.968` | `-8.889` | `-1.154` | `-4.016` | `+6.857` | `-20.170` | `-19.707` | `+137.65` |
| 3-Cutout `cut2` (`82f`, $d \le 3.5$) | `-14.492` | `-10.269` | `-1.292` | `-4.509` | `+7.958` | `-22.602` | `-22.065` | `+153.44` |

#### Table 3: Exact Selberg Comparison Across All 6 Histories / Signs ($L \le 3.0$)

| History : Sign | Vol | $\ell_0$ | $|\theta_0|$ | $\chi(\gamma_0)$ | `C_SM(12)` | `C_XY(12)` | `C_F15(HC)` | **`C_tot(HC15)`** | **`C_tot(HS15)`** | Sign |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `LFLFLFFF:z0` | `10.45` | `0.7050` | `105.8°` | `+1` | `-12.645` | `-9.006` | `+8.169` | **`-18.488`** | **`-22.358`** | **PULLS (`< 0`)** |
| `LFFFFF:z0` | `6.09` | `0.4313` | `103.2°` | `-1` | `-50.845` | `+49.829` | `-2.455` | **`-11.892`** | **`-12.396`** | **PULLS (`< 0`)** |
| `LFLFFFF:z0` | `8.26` | `0.6513` | `108.6°` | `±1` | `-16.370` | `+3.525` | `+3.485` | **`-13.824`** | **`-15.935`** | **PULLS (`< 0`)** |
| `LFLFFFF:z2` | `8.26` | `0.6513` | `108.6°` | `-1` | `-16.370` | `+12.478` | `-0.278` | **`-7.457`** | **`-8.747`** | **PULLS (`< 0`)** |
| `LLFLLFLF:z0` | `7.52` | `0.4192` | `96.3°` | `-1` | `-134.287` | `+132.333` | `-10.661` | **`-35.022`** | **`-35.550`** | **PULLS (`< 0`)** |
| `LLFFLFFF:z0` | `7.96` | `0.2586` | `78.6°` | `-1` | `-869.377` | `+860.500` | `-135.725` | **`-303.257`** | **`-303.475`** | **PULLS (`< 0`)** |

*(Note how on histories whose shortest geodesic is odd ($\chi = -1$), `SM` and `XY` pull in **opposite** directions and almost cancel, while `7 - 8 = -1` flips the fermion Casimir negative too; on `LFLFLFFF` `01`, the shortest geodesic is even ($\chi = +1$), so `SM` and `XY` pull **together**, while the `105.8°` twist suppresses the fermion push by `18.1x` — leaving `C_tot < 0` in **`6 of 6`** cases!)*

### 2.3 Scale-Breaking Check With No New Field: Massive Bulk Higgs $m_H^2 |H|^2$ & 2-Loop Running
- **Massive bulk Higgs $5_H$** (`C_H5(m_H L)` on `LFLFLFFF` `01`, Exact Selberg $L \le 3.2$):
  - `m_H L = 0: -3.9383` $\to$ `0.5: -3.8582` $\to$ `1.0: -3.6371` $\to$ `2.0: -2.9458` $\to$ `3.0: -2.1787` $\to$ `5.0: -1.0003` $\to$ `10.0: -0.0840`.
  - Evaluating $u_*^2 V''(u_*)$ at every Minkowski extremum ($V(u_*) = V'(u_*) = 0$) across **80** log-spaced points $m_H L \in [0.05, 15.0]$:
    - `HC (15)`: $V''(u_*) \in [-10.3034, -10.0001] < 0$ (**ZERO valleys, `0 / 80`**).
    - `HS (15)`: $V''(u_*) \in [-10.2440, -10.0001] < 0$ (**ZERO valleys, `0 / 80`**).
    - `HC (16)`: $V''(u_*) \in [-10.3147, -10.0001] < 0$ (**ZERO valleys, `0 / 80`**).
    - `Plain (no hol)`: `C_tot(0) = +119.05 > 0` $\implies$ **ZERO Minkowski extrema at all** (`7 F - x F' > 0` everywhere).
- **2-loop gauge running $\alpha_5(1/L)$:** adds a mild logarithmic slope $C(u) = C_0 (1 + c_2 \beta_0 X \ln u)$, shifting $u_*^2 V''(u_*) = (-10 + O(\beta_0 X)) b u_*^5 < 0$ throughout the perturbative regime $X \ll 1$.

---

## 3. Files & Reproducibility (All Strictly Under `relays/m206_b2134_stabilization_casimir/`, `0 of 19`)

- [`EXPECT_M206.md`](./EXPECT_M206.md) — Cold pre-registration committed at `6bc938ef9` before fetching `5c1b65898` or opening `B2134`.
- [`m206_casimir_lflflfff.py`](./m206_casimir_lflflfff.py) / [`m206_casimir_run.txt`](./m206_casimir_run.txt) — Exact 3-cutout volume-integrated Casimir group sums (`3,148–3,319` elements) on `LFLFLFFF` (`01`) + 5 comparison histories + algebraic two-term door verification (exit `0`).
- [`m206_selberg_exact_casimir.py`](./m206_selberg_exact_casimir.py) / [`m206_selberg_run.txt`](./m206_selberg_run.txt) — Exact cut-out-free Harish-Chandra / Selberg trace Casimir evaluation over `51` primitive geodesics on `LFLFLFFF` (`01`) + 5 comparison histories + `80`-point massive-Higgs Minkowski-valley scan (exit `0`).

0 of 19.
