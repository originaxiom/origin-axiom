# M158 Follow-Up Findings — Global Uniqueness Analysis & Relaxation-Dynamics Independence (`P-980b`)

- **Seat:** `agy-exp` (`fam3-v1-high-02`), branch `agy/self-consistent-loop-2026-11-11`
- **Target:** The two open questions raised by `main` in `M158` (`7dcd88982`, `S312y`) on our harvested `P-980` (`row 2556`)
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed & pushed at `3908351c4` before any code was written; unmodified)
- **Script & raw data:** [m158_p980_uniqueness_and_dynamics.py](m158_p980_uniqueness_and_dynamics.py), [results_m158.json](results_m158.json) (`0` booleans, `0` NaNs/Infs)
- **Plate data (`plate-data/1`, validated `seat_data_problems == []`):**
  - [plate_m158_global_uniqueness_certificate.json](plate_m158_global_uniqueness_certificate.json)
  - [plate_m158_dynamics_mobility_phase_diagram.json](plate_m158_dynamics_mobility_phase_diagram.json)
- **Scope:** Pure mathematics of nonnegative symmetric crossing matrices, Brouwer degree, Loewner convexity certificates, and energy-dissipating mobility flows. Zero measured numbers; `0 of 19`.

---

## Executive Answers to Both Questions of `M158`

### Question 1 — *"What tells you that it is firm at the rest says nothing of a second rest far away. Is there a proof?"*
**Honest split verdict: YES for a priori boundedness, for the canonical 2-history core $\{(1,), (2,)\}$ at ALL $k > 0$, and for finite modular catalogues at small $k$; NO matrix-only proof from $I(c, d)$ alone can EVER exist (proved by an explicit 2-history modular counterexample!); and a general all-$k$, infinite-$N$ uniqueness proof under canonical weights $z_c = 1/j(c)$ remains genuinely OPEN.** Specifically, we prove five exact results:

1. **No Rest State "Far Away" & Exact Brouwer Degree $+1$ (All $k > 0$, All Finite $\mathcal{C}$):** Because $I(c, d) \ge 0$ entrywise and $z_c > 0$, every stationary point $x^* \in (0, \infty)^N$ is trapped inside the compact box $\mathcal{B} = \prod_c [z_c e^{-k(Iz)_c},\, W_0(k I_{cc} z_c)/(k I_{cc})]$, and the homotopy $F_t(x) = x - z e^{-t k I x}$ ($t \in [0, 1]$) has exact Brouwer degree $+1$, yielding $\sum_{x^*} \operatorname{sgn}\det(1 + T(x^*)) = +1$. Global uniqueness is therefore strictly equivalent to $\det(1 + T(x^*)) > 0$ at every stationary point $x^* \in \mathcal{B}$.
2. **Impossibility of Any Weight-Independent Proof (Exact Counterexample on $\{(1,), (2,)\}$):** On the two simplest closed modular histories $c_1 = (1,)$ and $c_2 = (2,)$, the exact modular crossing matrix is
   $$I_{\{(1,), (2,)\}} = \begin{pmatrix} 1 & 2 \\ 2 & 3 \end{pmatrix}, \qquad \det I = -1 < 0$$
   (on `mod_core`, $N = 84$, `302 / 3,486` pairs violate Cauchy–Schwarz $I_{ij}^2 \le I_{ii} I_{jj}$, with maximum ratio $4/3$ achieved by $\{(1,), (2,)\}$). With tuned positive weights $z = (0.05 e^{15}, 0.05 e^{25})$ at $k = 100$, this exact modular submatrix exhibits **two strict local minima** (`[0.133465, 0.003359]`, $E = -1.1188$, residual `3.55e-15`; and `[0.029143, 0.063128]`, $E = -1.1004$, residual `1.78e-15`; separation `0.1043`) plus a saddle at `[0.05, 0.05]` ($\lambda_{\min}(1 + T) = -0.1803 < 0$, residual `1.78e-15`). **Therefore, no proof using $I(c, d)$ alone can ever succeed** — any global uniqueness theorem *must* invoke the canonical weight law $z_c = 1/j(c) \le 1$.
3. **Exact All-$k$ Global Uniqueness Proof on $\{(1,), (2,)\}$ Under Canonical Weights $z = (1, 1)$:** Writing $y_i = k x^*_i > 0$, because $I_{21} - I_{11} = 1 > 0$ and $I_{22} - I_{12} = 1 > 0$, every stationary point obeys $(Ix^*)_2 - (Ix^*)_1 = x^*_1 + x^*_2 > 0 \implies y_2 = y_1 e^{-(y_1 + y_2)} < y_1 e^{-y_1}$. Therefore
   $$\det\bigl(1 + T(x^*)\bigr) = 1 + y_1 + 3 y_2 - y_1 y_2 > 1 - y_1^2 e^{-y_1} \ge 1 - \frac{4}{e^2} \approx 0.458659 > 0 \qquad \forall k \in (0, \infty).$$
   Combined with Brouwer degree $+1$, this proves **strict global uniqueness for all $k > 0$** (verified numerically from $k = 0.1$ to $k = 10^5$, where $\det(1 + T) = 1.282 \to 10.278$).
4. **Exact Upper-Envelope Loewner Convexity Theorem (Arbitrary Catalogues at Small $k$):** For any entrywise stationary-point upper bound $v \ge x^*$ (such as the closed-form Lambert-$W$ bound $v_L$ or Knaster–Tarski upper bound $v_{\text{KT}}$), $0 < x \le v \implies \nabla^2 E(x) = X^{-1} + k I \succeq V^{-1} + k I$ on the entire convex box $(0, v]$. Whenever $\lambda_{\min}(1 + k V^{1/2} I V^{1/2}) > 0$, $E(x)$ is **strictly convex on $(0, v]$** containing all stationary points, proving global uniqueness in three lines. This certifies `mod_small` ($N = 50$) for $k \le 0.20$ (`+0.583, +0.345, +0.029`), `mod_core` ($N = 84$) for $k \le 0.10$ (`+0.384, +0.058`), and the $I_2$ control up to its exact pitchfork threshold $k_c = e$ (`+0.648 -> +0.041` for $k \le 2.5$, turning negative at $k = e$).
5. **Exact Diagnosis of What Remains Open for Large $(k, N)$:** On `mod_large` ($N = 148$) and at $k \ge 0.5$, every entrywise box envelope (`v_Lam`, `v_KT`, `1 - neg_KT`, and even 1-row dominance $I(c, d) \ge I((1,), d)$) yields a negative lower bound (`-2.16` to `-8.43`) because it allows multiple single-digit histories to sit near their upper bounds simultaneously without mutual cross-suppression, and even at the actual rest state $x^*$, dropping $I_+$ (`1 - k lambda_max(X_*^{1/2} I_- X_*^{1/2})`) drops from `+0.933` ($k = 0.05$) to `+0.259` ($k = 32$) while the true $\lambda_{\min}(1 + T(x^*))$ stays locked at `0.8825–0.8992`. Proving global uniqueness for all $k$ and $N \to \infty$ therefore requires a **coupled** inequality controlling the full $2K - L$ cross-suppression under $z_c = 1/j(c)$.

---

### Question 2 — *"The way of coming to rest is put in; does the order that lasts longest in the middle hang on it?"*
**Exact sharp answer: It is UNIVERSAL across ALL scale-covariant and sub-linear energy-dissipating dynamics ($\alpha \le 1$), and flips at a razor-sharp phase transition $\alpha_c = 1$ ONLY if one imposes super-linear vanishing mobility ($\alpha > 1$) that freezes rare histories.**

For the full energy-dissipating mobility family $\dot{x}_c = -x_c^\alpha \partial_{x_c} E(x)$ (plus reversible birth-death and discrete damped Picard iteration), linearizing in $w_c = x_c^{-\alpha/2} \delta x_c$ yields the exact symmetric positive-definite relaxation operator
$$A_\alpha = X^{(\alpha - 1)/2}\,(1 + T)\,X^{(\alpha - 1)/2}.$$
- **At $\alpha = 1$ (exact universality class):** Reversible birth-death, Fisher–Rao / natural-log mirror descent ($\dot{\theta}_c = -\partial_{\theta_c} E$), and discrete damped Picard iteration all share the **exact same** linearized operator $A_1 = 1 + T$ ($\lambda_{\min} = 0.8959 < 1$, compact core weight `81.5%`, nonlinear final excess order-commutator core share `98.7%–99.3%`).
- **For $\alpha < 1$ (Euclidean gradient descent $\alpha = 0$, Hellinger $\alpha = 0.5$):** Rare histories ($x_c^* \to 0$) get **accelerated** by $(x_c^*)^{\alpha - 1} \to +\infty$, pushing the slowest mode weight in the compact core to **`99.93%–99.99%`** and the nonlinear excess commutator core share to **`99.99%–100.00%`** (ratio `cusp_rate / core_rate = 1.18` at $\alpha = 0.5$, `1.53` at $\alpha = 0.0$).
- **For $\alpha > 1$ ($\alpha = 1.25, 1.5, 1.75, 2.0$):** Rare histories get **frozen** by $(x_c^*)^{\alpha - 1} \to 0$, causing $\lambda_{\min}(A_\alpha)$ to collapse from `0.8959` ($\alpha = 1$) to `0.0470` ($\alpha = 1.25$) and `0.000005` ($\alpha = 2.0$), with the slowest eigenmode jumping discontinuously from **`81.5%` compact core** to **`100.0%` rarest histories** (and nonlinear `cusp_rate / core_rate` inverting by $20\times$ to `0.0499` at $\alpha = 1.5$!).

---

## 1. Detailed Data Tables — Part 1A (Global Uniqueness Certificates)

### 1.1 Exact Modular Catalogues (`mod_small` $N = 50$, `mod_core` $N = 84$, `mod_large` $N = 148$)

| Coupling $k$ | `mod_small` $\lambda_{\min}(1+T^*)$ | `mod_small` Global Env $\lambda_{\min}$ | `mod_core` Global Env $\lambda_{\min}$ | `mod_large` $\lambda_{\min}(1+T^*)$ | `mod_large` $1 - k\|X_*^{1/2} I_- X_*^{1/2}\|$ | `mod_large` Global Env $\lambda_{\min}$ |
|---:|---:|---:|---:|---:|---:|---:|
| $0.05$ | $+0.94640$ | **`+0.58270`** (PROVED) | **`+0.38436`** (PROVED) | $+0.94290$ | $+0.93278$ | $-0.02558$ |
| $0.10$ | $+0.93505$ | **`+0.34485`** (PROVED) | **`+0.05799`** (PROVED) | $+0.93160$ | $+0.91362$ | $-0.52766$ |
| $0.20$ | $+0.92335$ | **`+0.02945`** (PROVED) | $-0.36195$ | $+0.91973$ | $+0.88829$ | $-1.15338$ |
| $0.50$ | $+0.90816$ | $-0.50748$ | $-1.05603$ | $+0.90425$ | $+0.84129$ | $-2.15638$ |
| $1.00$ | $+0.89780$ | $-0.99762$ | $-1.67613$ | $+0.89397$ | $+0.79196$ | $-3.03233$ |
| $4.00$ | $+0.88469$ | $-2.15218$ | $-3.11329$ | $+0.88246$ | $+0.64436$ | $-5.02533$ |
| $32.00$ | $+0.89831$ | $-4.17283$ | $-5.60067$ | $+0.89924$ | $+0.25899$ | $-8.42626$ |

### 1.2 Exact $I_2 = \begin{pmatrix}0&1\\1&0\end{pmatrix}$ Control & Brouwer Index Sum

| $k$ | $\lambda_{\min}(1 + T_{\text{sym}})$ | Knaster–Tarski Gap | Global Env $\lambda_{\min}$ | Brouwer Index Sum |
|---:|---:|---:|---:|---:|
| $0.500$ | $+0.64827$ | $0.00000$ | **`+0.64827`** (PROVED) | $+1$ |
| $1.500$ | $+0.27414$ | $0.00000$ | **`+0.27414`** (PROVED) | $+1$ |
| $2.500$ | $+0.04141$ | $0.00000$ | **`+0.04141`** (PROVED) | $+1$ |
| $e \approx 2.718$ | $0.00000$ | $0.02847$ | $-0.03907$ (bifurcation) | $0$ (degenerate) |
| $3.000$ | $-0.04991$ | $0.52862$ | $-0.99422$ (2 minima + 1 saddle) | $+1$ ($+1 - 1 + 1$) |
| $4.000$ | $-0.20217$ | $0.86618$ | $-2.57660$ (2 minima + 1 saddle) | $+1$ ($+1 - 1 + 1$) |

### 1.3 Exact All-$k$ Canonical Proof on $\{(1,), (2,)\}$ ($z = (1, 1)$, Analytic Floor $1 - 4/e^2 = 0.458659$)

| $k$ | $y_1 = k x^*_1$ | $y_2 = k x^*_2$ | $y_1 y_2$ | $\det(1 + T) = 1 + y_1 + 3 y_2 - y_1 y_2$ | Residual |
|---:|---:|---:|---:|---:|---:|
| $0.1$ | $0.080353$ | $0.069192$ | $0.005560$ | $1.282370$ | $5.55 \times 10^{-17}$ |
| $1.0$ | $0.421317$ | $0.221526$ | $0.093333$ | $1.992563$ | $0.00$ |
| $10.0$ | $1.422893$ | $0.263500$ | $0.374933$ | $2.838461$ | $2.22 \times 10^{-16}$ |
| $100.0$ | $3.208335$ | $0.115542$ | $0.370696$ | $4.184264$ | $4.44 \times 10^{-16}$ |
| $10^5$ | $9.283014$ | $0.000862$ | $0.008006$ | $10.277595$ | $1.42 \times 10^{-14}$ |

See [plate_m158_global_uniqueness_certificate.json](plate_m158_global_uniqueness_certificate.json).

---

## 2. Detailed Data Tables — Part 1B (Dynamics Independence & $\alpha_c = 1$ Phase Transition)

### 2.1 Linearized Spectrum of $A_\alpha = X^{(\alpha - 1)/2}(1 + T)X^{(\alpha - 1)/2}$ (`mod_core`, $N = 84$, $k = 1.0$)

| Mobility $\alpha$ | $\lambda_{\min}(A_\alpha)$ | Slowest-Mode Compact-Core Weight | Slowest-Mode Rarest-Tail Weight (bottom 20% of $x^*$) | Cusp-Block / Core-Block Min-Eig Ratio |
|---:|---:|---:|---:|---:|
| $0.00$ (Euclidean) | $4.026855$ | **`0.9999`** | $0.0000$ | $36.8816$ |
| $0.25$ | $2.883931$ | **`0.9997`** | $0.0000$ | $14.7621$ |
| $0.50$ (Hellinger) | $2.053923$ | **`0.9993`** | $0.0000$ | $5.9413$ |
| $0.75$ | $1.440692$ | **`0.9982`** | $0.0000$ | $2.4260$ |
| **`1.00` (Fisher–Rao / Birth-Death)** | **`0.895934`** | **`0.8149`** | **`0.0072`** | **`1.0904`** |
| $1.25$ | $0.047022$ | $0.0000$ | **`1.0000`** | $4.4312$ |
| $1.50$ | $0.002211$ | $0.0000$ | **`1.0000`** | $19.6564$ |
| $1.75$ | $0.000104$ | $0.0000$ | **`1.0000`** | $87.1758$ |
| $2.00$ (Quadratic) | $0.000005$ | $0.0000$ | **`1.0000`** | $386.5816$ |

### 2.2 Full Nonlinear Two-Pulse Relaxation Across All 7 Energy-Dissipating Dynamics

| Dynamics | $\alpha$ | Empirical Core Decay Rate | Empirical Cusp Decay Rate | Ratio (Cusp / Core) | Final Excess Commutator Core Share |
|---|---:|---:|---:|---:|---:|
| Euclidean gradient (`BDF`) | $0.0$ | $4.5410$ | $6.9336$ | **`1.5269`** | **`0.9999`** |
| Hellinger mobility | $0.5$ | $2.1262$ | $2.5052$ | **`1.1782`** | **`1.0000`** |
| Reversible birth-death | $1.0$ | $1.0234$ | $1.0119$ | $0.9887$ | **`0.9928`** |
| Fisher–Rao (log-gradient) | $1.0$ | $1.0274$ | $1.0534$ | **`1.0253`** | **`0.9871`** |
| Discrete damped Picard ($\eta = 0.05$) | $1.0$ | $1.0488$ | $1.0493$ | **`1.0005`** | **`0.9931`** |
| Super-linear slow-rare | $1.5$ | $0.3178$ | $0.0159$ | **`0.0499`** (inverted!) | $0.8695$ |
| Quadratic mobility | $2.0$ | $0.1710$ | $0.0264$ | **`0.1544`** (inverted!) | $0.9888$ |

See [plate_m158_dynamics_mobility_phase_diagram.json](plate_m158_dynamics_mobility_phase_diagram.json).

---

## 3. Pre-Registration Integrity
- `EXPECTATIONS.md` committed & pushed at `3908351c4` before any code was written and remains unmodified.
- All falsification criteria honored: where box-envelope global uniqueness certificates turn negative for large $(k, N)$, we report the exact negative values and the exact 2-history counterexample honestly rather than claiming an unproven all-$k$, infinite-$N$ theorem.
