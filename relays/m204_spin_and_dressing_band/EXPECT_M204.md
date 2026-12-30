# Blind Pre-Registration & Expectations: Card `M204` (Which Spin the Force Acts On, & Exact 1-Loop Dressing Shift of `R` in `X` for `LFLFLFFF` `01`)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `271b3dd23` (`Card M204`, `row 2628`)  
**Strict Blinding Custody:** Committed **strictly cold before** fetching `271b3dd23`, opening `which_spin.py`, or running any `M204` code. **We will NOT open the SM seat's `M172`, `row 2629`, or the head of `B2132` at `271b3dd23` until our `M204` numbers and report are committed and pushed.**  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## 1. Pre-Registered Answer to Part 1 (*"On which spin does the force act?"*)

- **`main` is 100% right — we concede our `M203` Q2 slip cleanly and in full:**
  - By `docs/THE_ARGUMENT.md` Line 9 (*"Matter carries the history's own spin beside its spin in all directions"*), a matter field lives in $S \otimes S' \otimes TM^3$, where $S$ is the 7D Lorentz spin (`Cl(1,6)`), $S'$ is the extra internal spin, and `P-979`'s `1/2 + 3/2` split lives on $S' \otimes TM^3$.
  - Both the minimal 7D kinetic operator $\Gamma^M D_M$ and the minimal gauge vertex $g_7 \Gamma^M A_M$ have their $\Gamma^M$ acting on **$S$**, NOT on $S'$; hence they act as **$I_6$ on $S' \otimes TM^3$** (just as we ourselves stated in `M197` and `M199`), while the Levi-Civita spin connection acts via $J_{S'} + J_{TM}$ which commutes with `P-979`.
  - Therefore, minimal 1-loop gauge exchange going round the history once does **NOT** break `P-979` by itself! Turning $S'$ by the motion or force requires a **non-minimal** higher-dimension operator (`Op 5`: $F_{ab} J_{S'}$, or a 7D-Lorentz-violating kinetic term mixing $D_a$ with $\sigma_{S'}$).

## 2. Pre-Registered Expectations for Part 2 (*"By how much of itself, in `X`, does the force move the one entry less the other on `LFLFLFFF` `01`?"*)

- On self-reverse `LFLFLFFF` (`01`), in the reversal eigenbasis `(+, -)`, the one local table is diagonal $M_0 = \mathrm{diag}(m_{++}, m_{--})$ with $R_0 = |m_{++} / m_{--}| \approx 0.504$.
- When the 7D `SU(5)` gauge force (with $\Gamma^M$ on $S$, i.e. $I_6$ on $S' \otimes TM^3$) goes round the history once and **dresses** $\varepsilon M_0$, there are **two** exact UV-finite 1-loop contributions to $\frac{\delta R}{R} = \frac{\delta m_{++}}{m_{++}} - \frac{\delta m_{--}}{m_{--}}$:
  1. **1-loop Vertex Dressing** (weighted by exact `SU(5)` $d$-sector vertex factors $w_{\text{SM}}^{(d)} = -1.30$, $w_{XY}^{(d)} = -0.50$): integrates the **spatial variation** $K(x) - \bar{K}$ of the geodesic loop kernel against the normalized density difference $\frac{\rho_{++}(x)}{m_{++}} - \frac{\rho_{--}(x)}{m_{--}}$.
  2. **1-loop External-Leg Wavefunction Renormalization** (weighted by exact `SU(5)` $Q$ and $d^c$ leg Casimirs: $Q: 2.10\,\text{SM} + 1.50\,XY$; $d^c: 1.40\,\text{SM} + 1.00\,XY$): $-\frac{1}{2}(\delta Z_{Q,+} - \delta Z_{Q,-}) - \frac{1}{2}(\delta Z_{d^c,+} - \delta Z_{d^c,-})$, where each $\delta Z$ integrates $K(x) - \bar{K}$ against $|h_+(x)|^2 - |h_-(x)|^2$ (plus any anisotropic kinetic contribution). *(Higgs wavefunction renormalization $\delta Z_H$ cancels identically in $m_{++}/m_{--}$!)*
- **Quantitative pre-run expectation (before running any `M204` code):**
  - Because the constant spatial average $\bar{K}$ cancels identically in `delta m_{++}/m_{++} - delta m_{--}/m_{--}`, leaving only the spatial variance $K(x) - \bar{K}$ on `LFLFLFFF` (`01`), we expect **significant cancellation** relative to $\langle K_{\text{SM}} \rangle \approx 2.8$:
    - Specifically, we expect the pure scalar vertex dressing shift $\left|\frac{\delta R}{R}\right|_{\text{vtx}} / X$ to be **$O(0.1\text{--}1.0)$** (small-to-moderate, well below the full $\langle K \rangle \sim 3$!) — **WAIT**: remember `M202` already showed `SM_sc = 0.473..0.485` vs `M0 = 0.502..0.514` (`~ -5%` shift!) and `XY_sc` shifting more, so we expect the **fractional shift $\frac{\delta R}{R}$ in units of $X = g_4^2 / (16\pi^2)$** to sit in the **$O(0.1\text{--}2.0) \cdot X$** range (i.e. a **few percent or less** once multiplied by $X \sim 10^{-2}$–$10^{-3}$!), and to be **100% cut-out-independent** across all 3 Dirichlet cut-outs of `LFLFLFFF` (`01`)!
  - We will compute **BOTH** the exact vertex dressing AND the exact external-leg wavefunction renormalization (separating SM vs. heavy $X, Y$, and testing $\mu = 1$ vs. $\mu = 0$ and 4D-gauge vs. 3D-gauge polarizations in `Cl(1,6)`!) across all 3 distinct Dirichlet cut-outs (`faces = 66, 68, 82`, plus $\ell \le 9$ on `cut0`).

0 of 19.
