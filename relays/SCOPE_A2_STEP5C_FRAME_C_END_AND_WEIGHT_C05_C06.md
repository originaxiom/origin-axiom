# Pre-Registration Scope Card — Locked Roadmap Step 5C: Frame C Horocycle End (`C05`) and Channel-Weight (`C06`) Irreducibility and Non-Mergeability Audit (`P-887`, `0 of 19`)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Roadmap bearing (M82 Rule 4):** Locked Roadmap `docs/THE_ROADMAP_2026-12-01.md` (`P-887`), **Step 5** (joint audit on Frame C-on-the-whole), bearing directly on the final two unaudited Frame C scoreboard joints **`C05`** (the length-2 horocycle end, `B1667`/`B1927`, `P-845`) and **`C06`** (the channel weights at that end, `B1656`/`B1838`/`B1932`, `A09`, `P-421`), and testing Roadmap Rule 5 (*"two items are merged only after a dependency proof"*). Together with `Q0158` (`C01`, `C09`, `B1945`) and Step 5B (`C02`, `C03`, `C04`, `C07`, `C08`), this completes the full Frame C joint audit `C01`–`C09`.
- **Status:** Pre-registered before sealing and running `relays/a2_step5c_frame_c_end_and_weight_audit/a2_step5c_frame_c_end_and_weight_audit_decisive.py`. **Strictly `0 of 19`, zero physical identifications, zero comparisons with experimental data.**

## 1. Exact Mathematical Questions Decided

1. **`U1` (`C05` — Analyticity vs Continuous Horocycle Family $L_\ell(\tau)$, `B1667`/`B1927`):**
   - Implement a pure-`mpmath` 3-stage 6th-order Gauss–Legendre implicit Runge–Kutta (`GL3`) Lamé uniformization solver with logarithmic puncture grading $z(s) = z_0 (z_s / z_0)^s$ (zero scipy, zero numpy) and independently verify:
     - Exact symmetric cusp geometries at $\tau = i$ ($c_* = 0$: $A_{\text{cusp}}(i) = 4\sqrt{2}$, $L_{\max} \approx 0.688386$, $L_2 \approx 2.719258$) and $\tau = \omega = e^{i\pi/3}$ ($c_* = 0$: $A_{\text{cusp}}(\omega) = 6$, $L_{\max} \approx 0.692080$, $L_2 \approx 2.786475$), plus exact identity $L_2 - L_{\max} = \pi(1 - 2 / A_{\text{cusp}})$.
     - Exact modular covariance $L_\ell(-1/\tau) = L_\ell(\tau) + \ln|\tau|$ and mirror invariance $L_\ell(-\bar\tau) = L_\ell(\tau)$ at generic $\tau_a = \frac{1}{4} + \frac{3}{2} i$ (via Newton continuation for $c_*$) for all $\ell \in \{1, 2, 3\}$.
     - Exact bottom-arc behavior across $|\tau| = 1$ at $\theta = 80^\circ$ ($r \in \{1, 1.01, 1.02, 1.04\}$): $L_{\max}$ has a non-analytic corner ($\tilde L_{\max}(r) - \tilde L_{\max}(1) \sim |r - 1|$, ratios `d2/d1` and `d4/d2` near `2`), whereas **every** constant-length horocycle $L_\ell(\tau) = L_2(\tau) + 2\pi(\frac{1}{\ell} - \frac{1}{2})$ shares the exact same smooth quadratic behavior ($\sim (r - 1)^2$, ratios near `4`).
   - **Pre-stated test:** Evaluate live 25-digit Frame C across $\ell \in \{1/2, 1, 2, 3\}$. If all four $\ell$ values preserve exact $\mathrm{SL}(2,\mathbb{Z})$ invariance (`< 1e-20`) while shifting Frame C's 7-vector continuously (`sep(ell=2, ell=1) > 0.08`, `sep(ell=2, ell=3) > 0.05`), then analyticity eliminates $L_{\max}$'s corner **without** selecting $\ell = 2$ uniquely, proving **`C05` IRREDUCIBLE** inside the continuous analytic covariant interval $\ell \in (0, 4)$.

2. **`U2` (`C06` Layer 1 — Exact 2D Dirichlet-Cell-Minus-Horoball Quadrature vs Theorem-90 vs Truncated Weight, `B1656`/`B1838`/`B1932`):**
   - Directly verify the twisted Szegő kernel identity $|P_s(z)/R_s - K_s(z)| < 10^{-18}$ for channels $s \in \{i, j, k\}$ at $\tau = i, (a, b) = (1/5, 2/5)$ against `B1656`'s bilinear `bil(x, y, z, t)`.
   - Compute the exact 2D polar Gauss–Legendre Dirichlet-cell-minus-horoball integral $N_{\text{exact},s}(\ell) = \iint_{[-1/2, 1/2]^2 \setminus H_\ell} |K_s(z)|^2\, dA(z)$ at both $\ell = 2$ ($L_2$) and $\ell = 1$ ($L_1 = L_2 + \pi$) using exact Frobenius horocycle radii $r_h(\theta)$ solved by bisection.
   - **Pre-stated test:** Verify at $\ell = 2$ that Theorem-90 $N_{\text{T90}}$ matches $N_{\text{exact}}$ to `< 1e-5` (at least `100x` sharper than truncated $N_{\text{trunc}} = 2\pi L + c_s$), and at $\ell = 1$ that the truncation gap shrinks exponentially as $\sim e^{-2\pi} \approx 1.87 \times 10^{-3}$, demonstrating that the truncation choice vanishes asymptotically while the live Frame C 7-vector shifts cleanly between `trunc` and `T90` at $\ell = 2$.

3. **`U3` (`C06` Layer 2 & Roadmap Rule 5 Non-Mergeability Proof — Exact Rank-2 Independence of `C05` and `C06`):**
   - Prove on live 25-digit Frame C that the channel-norm weight power family $w_s^{(\gamma)} = N_s(\tau, a, b; L_\ell)^\gamma$ ($\gamma \in \{0, 1/2, 1\}$) preserves exact $\mathrm{SL}(2,\mathbb{Z})$ invariance (`< 1e-20`) at fixed $\ell = 2$ while shifting Frame C's 7-vector by `> 0.12` (`gamma = 1/2 -> 1`) and `> 0.19` (`gamma = 1/2 -> 0`).
   - **Pre-stated Roadmap Rule 5 dependency test:**
     - Compute the exact $2 \times 7$ Jacobian $J = [\partial_L \bar{F},\, \partial_\gamma \bar{F}]$ at $(L = 5/2, \gamma = 1/2)$ via central differences: verify the leading-order $O(c_s / L)$ near-degeneracy (`|cos| > 0.99`) **AND** exact rank-2 non-collinearity (angle `> 2.0 deg`, singular-value ratio $\sigma_2 / \sigma_1 > 0.015$).
     - Evaluate the exact finite iso-slope pair $(L = 5/2, \gamma = 1/2)$ vs $(L = 5, \gamma = 1)$ (identical first-order ratio $\gamma / L = 1/5$, cancelling $O(c_s / L)$ identically!): verify BOTH are strictly $\mathrm{SL}(2,\mathbb{Z})$-invariant (`< 1e-20`) while separated by exact second-order $O((c_s/L)^2)$ residual `> 0.005`, proving **`C05` and `C06` CANNOT be merged under Roadmap Rule 5 and BOTH are IRREDUCIBLE (`joints_removed = 0`)**.

## 2. Guardrails & Falsification Criteria

- Pure stdlib + `mpmath` only (zero numpy, zero scipy, zero sympy, zero RNG, zero external files, zero AST float literals).
- Planted-fault failing control (`--control`) asserts that $L_{\max}$ is smooth (`d2/d1 > 7/2`) across $|\tau| = 1$ at $\theta = 80^\circ$; must fail cleanly and exit `1` with zero stderr under `python3 -I`.
- Independent cold-room zero-trust referee written from scratch without importing the producer.
