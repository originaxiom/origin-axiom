# M158 Follow-Up — Pre-Registered Expectations: Global Uniqueness of the Crowd Rest State & Dynamics Independence of Core Memory (`P-980b`)

- **Seat:** `agy-exp` (`fam3-v1-high-02`), branch `agy/self-consistent-loop-2026-11-11`
- **Target questions:** The two open questions raised by `main` in `M158` (`7dcd88982`, `S312y`, `docs/seats/agy-exp.md`) on our harvested `P-980` (`row 2556`):
  1. **Global uniqueness:** *"that there is one rest for all histories is seen from twenty starts on some hundreds of them; what tells you that it is firm at the rest says nothing of a second rest far away. Is there a proof?"*
  2. **Dynamics independence:** *"And the way of coming to rest is put in; does the order that lasts longest in the middle hang on it?"*
- **Scope & Guardrails:** Pure mathematics of nonnegative symmetric crossing matrices, antitone operators (Knaster–Tarski enclosures), Brouwer topological degree / Poincaré–Hopf index sums, Gram decompositions $I = 2K - L$, and energy-dissipating gradient/mobility flows. Zero measured numbers; `0 of 19`.
- **Timestamp:** Pre-registered, committed, and pushed BEFORE writing or running any Phase 1 code.

---

## 1. Question 1 — Global Uniqueness: Can There Be a Second Rest State Far Away?

Let $\mathcal{C}$ be any finite catalogue of closed continued-fraction histories with positive weights $z_c > 0$, symmetric nonnegative crossing matrix $I_{cd} = I(c, d) \ge 0$, and variational energy
$$E(x) = \sum_{c \in \mathcal{C}} x_c\bigl(\log(x_c / z_c) - 1\bigr) + \frac{k}{2} x^T I x, \qquad x \in (0, \infty)^{|\mathcal{C}|}.$$
Stationary points are fixed points of the entrywise **antitone** map $\Phi(x)_c := z_c \exp(-k (Ix)_c)$, equivalently zeros of $F(x) := x - \Phi(x)$.

### Pre-Registered Analytical Framework & Predictions (Test 1A)
1. **No Stationary Point "Far Away" (Exact A Priori Compact Box & Degree $+1$):**
   - For every $k > 0$, because $I \ge 0$ entrywise and $x > 0$, every stationary point $x^*$ in $(0, \infty)^{|\mathcal{C}|}$ satisfies $0 < z_c e^{-k(Iz)_c} \le x^*_c \le z_c$ and also the tighter diagonal Lambert-$W$ bound $x^*_c \le W_0(k I_{cc} z_c)/(k I_{cc})$.
   - By homotopy $F_t(x) = x - z \odot \exp(-t k I x)$ ($t \in [0, 1]$) on $\mathcal{B} = \prod_c [\tfrac{1}{2} z_c e^{-k(Iz)_c}, z_c]$, the Brouwer degree is strictly $\deg(F_1, \mathcal{B}, 0) = +1$, giving the exact Index Sum identity
     $$\sum_{x^* : F(x^*) = 0} \operatorname{sgn}\det\bigl(1 + T(x^*)\bigr) = +1.$$
   - Therefore, proving $1 + T(x^*) \succ 0$ (or $\det(1 + T(x^*)) > 0$) at **every** stationary point $x^*$ rigorously proves global uniqueness across all of $(0, \infty)^{|\mathcal{C}|}$.
2. **Exact Antitone Knaster–Tarski Enclosure $[u_n, v_n]$ & Interval-Hessian Certification:**
   - Because $\Phi$ is entrywise antitone ($x \le y \implies \Phi(y) \le \Phi(x)$), the sequence $u_0 = 0$, $v_0 = z$, $v_{n+1} = \Phi(u_n)$, $u_{n+1} = \Phi(v_n)$ is strictly monotone ($u_0 \le u_1 \le \cdots \le x^* \le \cdots \le v_1 \le v_0$) and encloses **every** stationary point $x^*$ of $E(x)$ simultaneously!
   - Using $I = 2K - L$ where $K_{cd} = \sum_{h \ge 1} m_h(c) m_h(d) \succeq 0$ is an exact Gram matrix and $L_{cd} \ge 0$ obeys the Run Bound $0 \le L_{cd} \le m(c) m(d)$:
     - For **every** $x \in [u, v]$, the normalized Hessian satisfies the exact operator lower bound
       $$1 + T(x) = 1 + 2 k X^{1/2} K X^{1/2} - k X^{1/2} L X^{1/2} \succeq 1 - k X^{1/2} L X^{1/2}.$$
     - Furthermore, since $L \ge 0$ entrywise and $0 \le x \le v$, by Perron–Frobenius $\rho(k X^{1/2} L X^{1/2}) \le \rho(k V^{1/2} L V^{1/2})$ uniformly over the ENTIRE box $[u, v]$!
   - **Pre-registered predictions:**
     - **Prediction 1A.1 (Unconditional operator bound vs. antitone bracket):** We test BOTH (a) whether $\Phi^2$ contracts $[u_n, v_n] \to \{x^*\}$ directly (which happens whenever $\rho(T) < 1$), AND (b) where $\rho(T) \ge 1$ (leaving a nontrivial antitone box $[u_\infty, v_\infty]$), whether the exact Gram-split lower bound $1 + 2 k U^{1/2} K U^{1/2} - k V^{1/2} L V^{1/2}$ or the exact stationary-point bound $1 - k X^{1/2} L X^{1/2}$ (via $\rho(k X^{1/2} L X^{1/2}) < 1$ certified over every stationary point $x^* \in [u_\infty, v_\infty]$) stays strictly positive definite across $k \in \{0.2, 0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0\}$!
     - **Prediction 1A.2 (Sharp analytical question — does $\rho(k X^{1/2} L X^{1/2}) < 1$ hold at EVERY stationary point, or can $k V^{1/2} L V^{1/2}$ exceed 1 inside $[u_\infty, v_\infty]$?):** We will measure $\rho(k X_*^{1/2} L X_*^{1/2})$ at the rest state, $\rho(k V_\infty^{1/2} L V_\infty^{1/2})$ over the Knaster–Tarski box, and the analytic a priori bound $k \sum_c v_{\infty, c} m(c)^2$ honestly — if the one-line Gram bound $\rho(k V_\infty^{1/2} L V_\infty^{1/2}) < 1$ certifies global uniqueness directly, we obtain an immediate airtight theorem; if it exceeds $1$ on the coarse box $[u_\infty, v_\infty]$ while staying $< 1$ on the actual stationary manifold, we will diagnose the exact obstruction and test branch-and-bound / tighter $2K - L$ bounds honestly rather than overclaiming!
     - **Prediction 1A.3 (Positive control $I_2 = \begin{pmatrix}0&1\\1&0\end{pmatrix}$):** On $I_2$, for $k < e$, $[u_n, v_n]$ collapses to the unique symmetric rest state ($\|v_n - u_n\|_\infty \to 0$); for $k > e$ ($k = 3, 4, 6$), $[u_\infty, v_\infty]$ strictly encloses the two asymmetric minima ($x_{\text{lo}}, x_{\text{hi}}$) AND $\det(1 + T(x_{\text{sym}})) < 0$ (index $-1$, matching $+1 - 1 + 1 = +1$ in the Index Sum Theorem!).

---

## 2. Question 2 — Dynamics Independence: Does *"Order Lasts Longest in the Middle"* Hang on the Relaxation Law?

Consider the natural family of strictly energy-dissipating continuous dynamics that all share the **exact same** energy $E(x)$ and unique equilibrium $x^*$ (so $\frac{d}{dt} E(x) = -\sum_c g_c(x) (\partial_{x_c} E)^2 \le 0$):
1. **Reversible birth-death (`P-980` baseline):** $\dot{x}_c = z_c e^{b_c(t) - k(Ix)_c} - x_c$.
2. **Mobility-exponent family** $\dot{x}_c = -x_c^\alpha \bigl(\log(x_c / z_c) + k (Ix)_c - b_c(t)\bigr)$ for $\alpha \in \{0.0, 0.5, 1.0, 1.5, 2.0\}$:
   - $\alpha = 0.0$: Euclidean $L^2$ gradient descent ($\dot{x} = -\nabla E$).
   - $\alpha = 0.5$: Square-root (Hellinger) mobility gradient flow.
   - $\alpha = 1.0$: Fisher–Rao / Shahshahani / natural-log mirror descent ($\dot{\theta}_c = -\partial_{\theta_c} E$ in $\theta_c = \log x_c$).
   - $\alpha = 1.5, 2.0$: Super-linear vanishing mobility for rare histories.
3. **Discrete-time damped Picard / fixed-point map:** $x^{(n+1)} = (1 - \eta) x^{(n)} + \eta z \odot e^{b^{(n)} - k I x^{(n)}}$ (with $\eta < 2/\lambda_{\max}(1+T)$).

### Pre-Registered Predictions (Test 1B)
1. **Exact Universality at $\alpha = 1$ (All Scale-Covariant Dynamics):**
   - Birth-death, Fisher–Rao natural-log gradient flow ($\alpha = 1$), and damped Picard iteration (in the small-$\eta$ limit) all have the **exact same** linearized relaxation operator $-(1 + T)$ in $v = \delta x / \sqrt{x^*}$! Therefore all three have the identical ground eigenvalue $\lambda_{\min}(1 + T) \approx 0.894 < 1.0$ (compact core strictly slower than the escaping cusp continuum $[1, 9]$).
2. **Sharp Phase Transition at $\alpha_c = 1$ Across Mobility Exponents:**
   - Linearizing $\dot{x}_c = -x_c^\alpha \partial_{x_c} E$ in $w_c = x_c^{-\alpha/2} \delta x_c$ yields the symmetric positive-definite relaxation operator
     $$A_\alpha = X^{(\alpha - 1)/2} (1 + T) X^{(\alpha - 1)/2}.$$
   - Because cusp histories have $x^*_h \sim 1/(k h^2) \to 0$:
     - For **all $\alpha < 1$** (including Euclidean gradient descent $\alpha = 0$ and Hellinger $\alpha = 0.5$), $x_h^{\alpha - 1} \sim (k h^2)^{1 - \alpha} \to +\infty$, so the escaping cusp relaxes **arbitrarily faster** than the compact core! Thus *"order lasts longest in the middle"* holds **even more strongly** for every $\alpha \le 1$.
     - For **all $\alpha > 1$** ($\alpha = 1.5, 2.0$), $x_h^{\alpha - 1} \sim (k h^2)^{-(\alpha - 1)} \to 0$, creating a continuum of arbitrarily slow modes in the escaping cusp! Thus for $\alpha > 1$, the escaping cusp **overtakes** the compact core as the slowest-forgetting sector!
3. **Nonlinear Two-Pulse Verification:** Integrating the exact nonlinear ODEs for all dynamics on the modular crowd (`k = 1.0`) with two sequential pulses will confirm that the ratio `(cusp decay rate) / (core decay rate)` is $> 1$ for birth-death, damped Picard, and $\alpha \in \{0.0, 0.5, 1.0\}$, and flips to $< 1$ for $\alpha \in \{1.5, 2.0\}$.

---

## 3. Falsification Criteria

1. If any candidate global uniqueness certificate fails to verify rigorously (e.g. an interval lower bound goes negative on $[u_\infty, v_\infty]$), we report the exact negative bound honestly and do not claim an unproven theorem.
2. If on $I_2$ ($k = 4 > e$) the Brouwer index sum fails to equal $+1$ or our interval certificate falsely claims uniqueness, the proof method is rejected as buggy.
3. If the linearized spectrum of $A_\alpha$ disagrees with the nonlinear two-pulse decay ordering across $\alpha \in \{0, 0.5, 1, 1.5, 2\}$, we report the discrepancy and revise our explanation.
