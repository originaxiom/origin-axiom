# Proactive P-980 — Pre-Registered Expectations: Does the Crowd of All Histories Remember Being Touched?

- **Seat:** `agy-exp` (`fam3-v1-high-02`), branch `agy/self-consistent-loop-2026-11-11`
- **Target question:** `P-980` (`docs/THE_PLAN.md`, `docs/POINT_REGISTER.md` on `origin/main` at `aa82bfd0c`), building directly on our verified Phase 1 hostile audit of `row 2524` (`relays/m157_hostile_row2524_full_probe/` @ `c097ef36e`)
- **Scope & Guardrails:** Pure mathematics of variational equilibria, Hessian spectra, nonlinear susceptibilities, reversible birth-death dynamics, and conditional fluctuation responses on the modular crossing matrix $I(c, d)$ of all closed continued-fraction histories. Zero measured numbers; `0 of 19`; explicit positive-memory control included (`I_2` at $k = 4.0 > e$).
- **Timestamp:** Pre-registered, committed, and pushed BEFORE writing or executing any Phase 2 code.

---

## 1. Precise Mathematical Formulation of `P-980`

`P-980` asks: *given the crowd of all closed histories at rest ($E(x) = \sum_c x_c(\log(x_c/z_c) - 1) + \frac{k}{2} x^T I x$), when touched twice — with probes $b^{(1)}$ and $b^{(2)}$ — does it answer the second touch otherwise than it would have answered it alone? Or does it simply come back to rest like water?*

To avoid any ambiguity between static equilibrium, nonlinear back-reaction, and finite-time dynamics, we decompose "remembering a touch" into **four sharp, falsifiable mathematical regimes**:

1. **Regime A (Static Released-Touch Memory / Hysteresis):** Apply touch 1, relax to equilibrium, **release** touch 1, relax again, then apply touch 2. Permanent retained memory exists iff $E(x)$ has multiple distinct basins/local minima (or a zero mode) so the post-release state differs from the untouched rest state $x^*$.
2. **Regime B (Static Held-Touch Memory / Two-Probe Propagator & 3-Point Back-Reaction):** Hold touch 1 ($\varepsilon_1 b^{(1)}$) while applying touch 2 ($\varepsilon_2 b^{(2)}$). Measure both the linear screened cusp propagator $G_{12}(\Delta r) = \langle \sqrt{x} b^{(2)}, M \sqrt{x} b^{(1)} \rangle$ and the exact nonlinear 3-point back-reaction vertex $\Gamma_{122} = \left.\frac{\partial}{\partial \varepsilon_1}\right|_0 G_{22}(\varepsilon_1)$ quantifying how holding touch 1 renormalizes the effective screening operator $\mathcal{M}_{\text{eff}} = (1 + T + \delta_1 T)^{-1}$ seen by touch 2, while testing whether static cross-response is strictly symmetric (zero order memory).
3. **Regime C (Finite-Time Dynamical Memory & Order Non-Commutativity):** Under the reversible birth-death mean-field flow $\dot{x}_c = z_c e^{b_c(t) - k(Ix)_c} - x_c$ (whose linearized relaxation generator around $x^*$ in $v_c = \delta x_c / \sqrt{x_c^*}$ is $\dot{v} = -(1 + T) v$), apply two sequential pulses separated by delay $\Delta t$ in both orders (`1 -> 2` vs. `2 -> 1`). Measure the exact memory contrast (response to pulse 2 after pulse 1 minus response to pulse 2 alone) and the exact order commutator $\|x_{1\to 2} - x_{2\to 1}\|_2$ as a function of $\Delta t$.
4. **Regime D (Two-Touch Sensitivity of the Fluctuation Channel $J_H$):** On the extended high-cusp remainder box (Box C from Phase 1), hold a first cusp touch $\varepsilon_1 b^{(1)}$ and measure how it shifts the asymptotic remainder distribution $\nu_\infty(t; \varepsilon_1)$, the opposite-sign limits $u_\infty^H(t; \varepsilon_1)$, and the conditionally convergent fluctuation response $J_H$ to a second cusp touch.

---

## 2. Pre-Registered Predictions & Mandatory Positive Control

1. **Test 2A (Released-Touch Hysteresis on Modular $I(c, d)$ vs. $I_2$ Positive Control):**
   - Run 20 adversarial multi-start initializations (single-history corners, random Dirichlet draws, and strong push-then-release cycles) on the modular crossing matrix $I(c, d)$ (Box A, 239 cyclic lists) across $k \in \{0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0\}$.
   - **Prediction:** On the modular crowd of all closed histories, because every history has positive self-crossing $I(c, c) \ge K(c, c) > 0$, the equilibrium self-regulates ($x_c \propto 1/k$) and keeps $\lambda_{\min}(1 + T) \approx 0.88 > 0$ even up to $k = 32.0$. All 20 multi-start runs and all push-release cycles converge to a **unique** global minimum ($\max \|x_{\text{end}} - x^*\|_\infty < 10^{-11}$): **zero permanent released-touch memory (snaps back like water).**
   - **Positive control (`I_2 = [[0,1],[1,0]]` at $k = 4.0 > e$):** Under the exact same push-then-release detector, pushing species 1 vs. species 2 leaves two permanently distinct states separated by $\|x^{(1)} - x^{(2)}\|_\infty > 0.85$, proving the detector cleanly detects multi-well memory whenever it exists.

2. **Test 2B (Two-Probe Screened Propagator & 3-Point Nonlinear Back-Reaction Vertex):**
   - On high-cusp Box B ($k = 1.0$, $497$ lists), compute $G_{12}(H_1, H_2)$ for cusp probes separated by $\Delta r = \log(H_2 / H_1) \in [-2, +2]$, and compute the exact 3-point back-reaction $\Gamma_{122} = \left.\frac{\partial}{\partial \varepsilon_1}\right|_0 G_{22}(\varepsilon_1)$ both by analytical differentiation of $x^{-1/2} M(\varepsilon_1) x^{1/2}$ and by direct nonlinear finite difference of the perturbed rest state $x(\varepsilon_1, \varepsilon_2)$.
   - **Prediction:**
     - $G_{12}(\Delta r)$ decays exponentially with cusp separation $\Delta r$ governed by the `CHANNEL.md` screening operator $\mathcal{M} = 1 - \frac{2}{3} e^{-3|r|/2} *$.
     - Holding touch 1 produces a **strictly nonzero** nonlinear back-reaction $\Gamma_{122} \ne 0$ (verified analytically vs. finite-difference to $< 10^{-6}$): touch 1 bends the equilibrium $x \to x + \delta_1 x$, which alters the effective Hessian $1 + T + \delta_1 T$ and screening response seen by touch 2.
     - Static cross-response satisfies exact Maxwell symmetry $|\partial_{\varepsilon_1} \langle b^{(2)}, x \rangle - \partial_{\varepsilon_2} \langle b^{(1)}, x \rangle| < 10^{-11}$ (symmetric cross-talk, **zero ordering memory** in static equilibrium).

3. **Test 2C (Finite-Time Birth-Death Relaxation & Dynamical Order Commutator):**
   - Integrate the exact nonlinear birth-death ODE $\dot{x}_c = z_c e^{b_c(t) - k(Ix)_c} - x_c$ (4th-order Runge–Kutta) for sequential pulses `1 -> 2` and `2 -> 1` across pulse delays $\Delta t \in [0, 8]$ on both the modular crowd (Box A, $k = 1.0$) and the $I_2$ ($k = 4.0$) positive-memory control.
   - **Prediction:**
     - On the modular crowd, **transient dynamical memory and order non-commutativity are strictly nonzero for finite $\Delta t$** ($\|x_{1\to 2} - x_{2\to 1}\|_2 > 0$, and pulse 2 sees a shifted state after pulse 1), but both decay **strictly exponentially** at rate governed by the compact-core ground eigenvalue $\lambda_{\min}(1 + T) \approx 0.885$ (strictly below the escaping cusp continuum threshold $\sigma_{\text{ess}}(1 + T) = [1, 9]$, so the longest-lived memory resides in the compact core, NOT in the escaping cusp!).
     - On the $I_2$ ($k = 4.0$) control, the order commutator does **not** decay to zero as $\Delta t \to \infty$: it locks onto a permanent nonzero basin difference (true persistent memory).

4. **Test 2D (Fluctuation-Channel $J_H$ Two-Touch Sensitivity):**
   - On Box C ($477$ lists up to $n = 120$, $k = 1.0$), apply a held first cusp touch $\varepsilon_1 b^{(1)}$ ($\varepsilon_1 = 0.2$) and recompute the exact perturbed rest state $x(\varepsilon_1)$, perturbed Hessian $1 + T(\varepsilon_1)$, perturbed fluctuation matrix $B(\varepsilon_1) = T M T$, and perturbed response $J_H(\varepsilon_1)$ to a second cusp touch $b^{(2)}$.
   - **Prediction:** Holding touch 1 produces a strictly nonzero nonlinear shift in $J_H$ and shifts the individual asymptotic remainder weights $\nu_\infty(t; \varepsilon_1)$, while preserving the exact opposite-sign cancellation $\sum_t \nu_\infty(t; \varepsilon_1) u_\infty^H(t; \varepsilon_1) \approx 0$ and logarithmic non-absolute convergence.

---

## 3. Falsification Criteria

1. If any multi-start run or push-release cycle on the modular crowd ($k \in [0.5, 32.0]$) lands in a second distinct local minimum (or if $\lambda_{\min}(1 + T)$ crosses $\le 0$), our "unique rest state / zero permanent hysteresis" prediction is **refuted** — which would be a major positive discovery of permanent static memory!
2. If analytical and nonlinear finite-difference computations of the 3-point back-reaction vertex $\Gamma_{122}$ disagree by $> 10^{-5}$, or Maxwell symmetry fails by $> 10^{-10}$, we report a bug/failure.
3. If the $I_2$ ($k = 4.0$) positive control fails to retain permanent released-touch memory, our hysteresis detector is rejected and fixed before concluding.
