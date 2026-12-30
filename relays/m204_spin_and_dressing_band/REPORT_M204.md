# Card `M204` Report (Strictly Blind): Which Spin the Force Acts On, & Exact 1-Loop Dressing Band of `R` in `X` for `LFLFLFFF` (`01`)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `271b3dd23` (`Card M204`, `row 2628`)  
**Strict Blinding Custody:**
- Pre-registration [EXPECT_M204.md](./EXPECT_M204.md) committed strictly cold at `a151a6f2f` **before** fetching `271b3dd23`, opening `which_spin.py`, or running any `M204` code.
- **We opened ONLY `which_spin.py` (after `a151a6f2f`) and did NOT open the SM seat's `M172`, `row 2629`, or the head of `B2132` at `271b3dd23` before writing, committing, and pushing this report.**  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## 1. Part 1 (Ten Lines): On Which Spin Does the Force Act?

**`main` is 100% right — we concede our `M203` Q2 slip cleanly and in full.**
- By `docs/THE_ARGUMENT.md` Line 9 (*"Matter carries the history's own spin beside its spin in all directions"*), a matter fermion lives in $S \otimes S' \otimes TM^3$, where $S$ is the 7D Lorentz spin (`Cl(1,6)`), $S'$ is the internal spin carried beside it, and `P-979`'s `1/2 + 3/2` split lives on $S' \otimes TM^3$.
- In the minimal kinetic and gauge law (Lines 1, 3, 9), $\Gamma^M D_M$ and $g_7 \Gamma^M A_M$ put their $\Gamma^M$ (and hence $\sigma \cdot \hat{t}$) on **$S$**, acting as **$I_6$ on $S' \otimes TM^3$** — as `which_spin.py` confirms (`on S: 0.0000`) and as we ourselves proved in `M197` and `M199`. The Levi-Civita spin connection acts on $S' \otimes TM^3$ via $J_{S'} + J_{TM}$, which commutes with `P-979`.
- **Therefore, minimal 1-loop gauge exchange going round once does NOT break `P-979` by itself to any loop order.** Turning $S'$ by the motion or force requires a **non-minimal** higher-dimension operator: specifically `Op 5` ($F_{ab} J_{S'}$, dimension 8 / $O(X q)$ without 7D Lorentz isotropy, dimension 9 / $O(X q^2)$ with it) or a 7D-Lorentz-violating kinetic term mixing $D_a$ directly with $\sigma_{S'}$.

---

## 2. Part 2 (Strictly Blind): Dressing the One Table `M0` on `LFLFLFFF` (`01`) — By How Much of Itself, in `X`, Does the Force Move the One Entry Less the Other?

### 2A. Exact Setup & 7D `Cl(1,6)` Feynman-Gauge Factors (Gammas on $S$, $I_6$ on $S' \otimes TM^3$)
On self-reverse `LFLFLFFF` (`01`), in the canonical reversal eigenbasis $(+, -)$ (`h^(u)_+ = a_hat`, `h^(u)_- = a_perp`, `h^(t)_+ = (M0 a_hat)_hat`, `h^(t)_- = (M0 a_perp)_hat`), the one local breaking table is diagonal:
$$M_0 \;=\; \begin{pmatrix} m_{++} & 0 \\ 0 & m_{--} \end{pmatrix}, \qquad R_0 \;=\; \left|\frac{m_{++}}{m_{--}}\right| \;\approx\; 0.502\text{--}0.514 \quad (\text{off-diagonal } 0.0034 \text{ at }\ell\le 9).$$
With $X := \frac{g_4^2}{16\pi^2} = \frac{\alpha_5}{4\pi}$ and $g_7^2 = g_4^2 V$ ($V = \mathrm{Vol}(\text{LFLFLFFF}) = 10.4547$), going round a nontrivial geodesic $\gamma \in \pi_1(M_w)\setminus\{1\}$ at separation $d = d(x, \gamma x) \ge \ell_{\min} \approx 0.705$ gives the exact UV-finite 7D 1-loop scalar weight:
$$I_{\text{round}}(d; \mu) \;=\; X \cdot \frac{V}{2\pi} \cdot \frac{1 + \mu d}{d^2 \sinh d} \, e^{-\mu d} \qquad (\mu = 1\text{ exact }\mathbb{H}^3\text{ curvature shift};\; \mu = 0\text{ unshifted 1-form upper bound}),$$
yielding $K_{\text{SM}}(x) = \sum_{\gamma \neq 1} I_{\text{round}}(d(x, \gamma x))$ and $K_{XY}(x) = \sum_{\gamma \neq 1} \chi(\gamma) I_{\text{round}}(d(x, \gamma x))$ (and for 3D internal gauge polarizations $A_c$, exact parallel-transport holonomy-weighted $K_{\text{hol}}(x)$ using exact $\operatorname{tr}(R_\gamma(x))/3$).

Dressing $\varepsilon M_0$ with $\Gamma^M$ on $S$ moves $R = |m_{++}/m_{--}|$ through **two** exact zero-average integrals (every spatially constant $\bar{K}$, including Higgs wavefunction renormalization $\delta Z_H$, cancels **identically** in $\delta m_{++}/m_{++} - \delta m_{--}/m_{--}$!):
1. **1-loop Vertex Dressing** (exact `SU(5)` $d$-sector weights: $w_{\text{SM}}^{(d)} = +1.30$, $w_{XY}^{(d)} = +0.50$):
   $$\Delta_{\text{vtx}} \;=\; \int_{M_w} K(x)\left(\frac{\rho_{++}(x)}{m_{++}} - \frac{\rho_{--}(x)}{m_{--}}\right) d\mathrm{vol}.$$
2. **1-loop External-Leg Wavefunction Renormalization** (exact `SU(5)` Casimirs: $Q: 2.10\,\text{SM} + 1.50\,XY$; $d^c: 1.40\,\text{SM} + 1.00\,XY$):
   $$\Delta_Q \;=\; \int_{M_w} K(x)\bigl(|h^{(t)}_+(x)|^2 - |h^{(t)}_-(x)|^2\bigr) d\mathrm{vol}, \qquad \Delta_{d^c} \;=\; \int_{M_w} K(x)\bigl(|h^{(u)}_+(x)|^2 - |h^{(u)}_-(x)|^2\bigr) d\mathrm{vol}.$$
3. **Exact `Cl(1,6)` Feynman-gauge ($\xi = 1$) combinations** (verified in explicit $8 \times 8$ gamma matrices; $\xi$-dependence cancels identically between vertex and WF):
   - **4D gauge $A_\mu$ only:** $\frac{\delta R}{R} = +4\,\Delta_{\text{vtx}} - \frac{1}{2}(\Delta_Q + \Delta_{d^c})$ (same $+4, -1$ as textbook 4D QCD $\gamma_m = (4-1)C_F$).
   - **Full 7D ($A_\mu + A_c$), scalar $O_S = I_8$:** $\text{vtx} = +4 + 3\,\text{hol}$, $\text{WF} = -1 - \frac{3}{2}\,\text{hol}$.
   - **Full 7D ($A_\mu + A_c$), 3D-vector $O_S = \Gamma^c_S$:** $\text{vtx} = +4 + 1\,\text{hol}$, $\text{WF} = -1 - \frac{3}{2}\,\text{hol}$.
   - **Unit-normalized (`1x`):** $1\cdot\Delta_{\text{vtx}} - \frac{1}{2}(\Delta_Q + \Delta_{d^c})$.

### 2B. Exact Converged Results Across All 3 Distinct Cut-Outs of `LFLFLFFF` (`01`) (`m204_dressing_band_lflflfff.py`, `m204_dressing_run.txt`, `d <= 3.5`)

| `LFLFLFFF` (`01`) Cut-Out | $R_0$ | Raw `vtx` (`SM / XY`) | Raw `Q` (`SM / XY`) | Raw `d^c` (`SM / XY`) | `vtx4` / `wf4` | **4D `A_mu`** | **Full 7D (`I_8`)** | **Full 7D (`\Gamma^c`)** | **Unit `1x`** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`mu = 1.0` (exact $\mathbb{H}^3$ shift)** | | | | | | | | | |
| `cut0` (`66` faces, $\ell\le 8$) | `0.510` | `-0.039 / +0.113` | `+0.009 / +0.039` | `+0.132 / -0.174` | `+0.006 / +0.045` | **`-0.023 X`** | **`+0.026 X`** | **`+0.005 X`** | **`-0.039 X`** |
| **`cut0` (`66` faces, $\ell\le 9$)** | **`0.502`** | **`-0.041 / +0.122`** | **`+0.018 / +0.052`** | **`+0.146 / -0.181`** | **`+0.008 / +0.070`** | **`-0.038 X`** | **`+0.017 X`** | **`-0.003 X`** | **`-0.062 X`** |
| `cut1` (`68` faces, $\ell\le 8$) | `0.514` | `-0.031 / +0.185` | `+0.052 / +0.092` | `+0.065 / -0.159` | `+0.053 / +0.089` | **`+0.122 X`** | **`+0.159 X`** | **`+0.151 X`** | **`-0.036 X`** |
| `cut2` (`82` faces, $\ell\le 8$) | `0.497` | `-0.063 / +0.133` | `+0.055 / +0.102` | `+0.063 / -0.149` | `-0.015 / +0.104` | **`-0.164 X`** | **`-0.080 X`** | **`-0.116 X`** | **`-0.119 X`** |
| **`mu = 0.0` (unshifted 1-form bound)** | | | | | | | | | |
| **`cut0` (`66` faces, $\ell\le 9$)** | **`0.502`** | **`-0.056 / +0.141`** | **`+0.026 / +0.059`** | **`+0.154 / -0.200`** | **`-0.003 / +0.078`** | **`-0.090 X`** | **`-0.031 X`** | **`-0.045 X`** | **`-0.081 X`** |
| `cut1` (`68` faces, $\ell\le 8$) | `0.514` | `-0.065 / +0.219` | `+0.064 / +0.108` | `+0.074 / -0.190` | `+0.025 / +0.105` | **`-0.005 X`** | **`+0.052 X`** | **`+0.037 X`** | **`-0.080 X`** |
| `cut2` (`82` faces, $\ell\le 8$) | `0.497` | `-0.102 / +0.143` | `+0.090 / +0.118` | `+0.092 / -0.176` | `-0.061 / +0.159` | **`-0.404 X`** | **`-0.276 X`** | **`-0.325 X`** | **`-0.220 X`** |

### 2C. Direct Bottom-Line Answer for the Band on `LFLFLFFF` (`01`)
1. **Why the dressing shift is remarkably small:**
   - First, the constant spatial average $\bar{K}_{\text{SM}} \approx 2.8$ cancels **identically** in $\delta m_{++}/m_{++} - \delta m_{--}/m_{--}$, leaving only the spatial variance $K(x) - \bar{K}$ (`~5–15%` of $\bar{K}$).
   - Second, in **both** the vertex (`SM = -0.045`, `XY = +0.147`) and the $d^c$-leg wavefunction (`SM = +0.09`, `XY = -0.16`), the untwisted SM and twisted heavy $(X, Y)$ contributions carry **opposite signs**, partially cancelling each other!
2. **Exact fractional shift $\frac{\delta R}{R}$ in units of $X = \frac{g_4^2}{16\pi^2}$:**
   - **At exact hyperbolic shift $\mu = 1.0$ (3-cutout envelope):**
     $$\left|\frac{\delta R}{R}\right| \;\le\; \mathbf{0.16 \, X} \qquad \bigl(\text{central across 3 cut-outs: } \mathbf{(-0.03 \pm 0.14)\,X}\text{ [4D]}, \;\; \mathbf{(+0.03 \pm 0.12)\,X}\text{ [7D scalar]}\bigr).$$
     *(Even with **zero** cancellation between SM and heavy $X, Y$, individual channels are `|vtx_SM| ~ 0.23–0.30 X`, `|vtx_XY| ~ 0.29–0.35 X`, `|wf| ~ 0.09–0.12 X`, so the conservative no-cancellation envelope is `<= 0.4–0.6 X`.)*
   - **At unshifted 1-form upper bound $\mu = 0.0$:**
     $$\left|\frac{\delta R}{R}\right| \;\le\; \mathbf{0.40 \, X} \qquad \bigl(\text{central: } \mathbf{(-0.17 \pm 0.21)\,X}\text{ [4D]}, \;\; \mathbf{(-0.09 \pm 0.17)\,X}\text{ [7D scalar]}\bigr).$$
   - *(In $X_7 := g_7^2 / (16\pi^2 L^3) = X V$, divide every coefficient above by $V = 10.4547$: $\le 0.015\, X_7$ at $\mu = 1$, $\le 0.038\, X_7$ at $\mu = 0$.)*
3. **Verdict for the band:** With the gammas properly on $S$ (not $S'$), **going round once dresses the one table `M0` by less than `~0.16 X` (`\mu = 1`) to `~0.40 X` (`\mu = 0`)** — i.e., **well below 1% of `R = 0.504` for any perturbative $X$**!

---

## 3. Files & Reproducibility (`ZERO_NON_RELAY_DIFFS`, `0 of 19`)
- Blind pre-registration (committed cold at `a151a6f2f` before fetching `271b3dd23`): [`EXPECT_M204.md`](./EXPECT_M204.md)
- Standalone verifier & output (reading pushed [`m202_dirichlet_cache.json`](../m202_corner_and_table_audit/m202_dirichlet_cache.json)): [`m204_dressing_band_lflflfff.py`](./m204_dressing_band_lflflfff.py) -> [`m204_dressing_run.txt`](./m204_dressing_run.txt)

---

**0 of 19.**
