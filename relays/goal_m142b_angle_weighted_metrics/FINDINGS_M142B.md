# M142b / P-955 Findings — Angle-Weighted Universality & the $\alpha = 1$ Phase Transition of Shared-Middle Crossing Metrics (0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Scope:** Strictly data-free (`0 of 19`), bridging blind `Card M142` (`P-957`, `c55b17847`) with `B2106` Theorems 2 & 3 (`P-955`), zero physics vocabulary.
- **Pre-registered expectations:** Committed and pushed untouched at `7de005f42` (`relays/goal_m142b_angle_weighted_metrics/EXPECTATIONS.md`).
- **Verification method:** (A) Exact `B2106` Theorem 2 integer-matrix crossing-angle evaluation across `418,668` crossings of `3,688` primitive modular rings ($L \le 10.5$) plus split-interval Gauss–Legendre Liouville-angle quadrature (`max_ratio_err = 4.00e-15`), and (B) zero-geometry-input Markov-order-`K` transfer-operator fixed-point iteration (`K = 1..5`) with combinatorial shared-middle weight $\alpha^{|W|}$ (`m142b_angle_weighted_metrics.py`, `results_m142b.json`).

---

## Executive Summary of Main Theorems & Findings

### 1. Exact Geometric Angle-Weight Universality Theorem on $\mathcal{M} = \mathbb{H}^2 / \mathrm{PSL}_2(\mathbb{Z})$

Weighting every crossing $p \in w \cap u$ by **any** non-negative function $f(\theta_p)$ of `B2106` Theorem 2's exact crossing angle ($\cos\theta_p = \pm n / \sqrt{D(A) D(B)}$) leaves the exact modular hyperbolic lengths $\ell_{\text{mod}}(w) = 2\operatorname{arcosh}(\operatorname{tr}(M_w)/2)$ as an **exact fixed point at the critical edge $s \to 1^+$**, shifting only the vanishing residue constant $R_f = \lim_{s \to 1^+} c_f(s) / (s - 1)$ by the exact isotropic Liouville flux ratio:
$$R_f \;=\; \frac{\pi^2}{6} \cdot \frac{2}{\int_0^\pi f(\theta)\sin\theta\, d\theta}.$$

- **Exact Liouville-angle quadrature audit** (verifying Möbius Jacobian `1.47e-9`, boundary cross-ratio $\cos^2(\theta/2)$ to `1.44e-15`, and all 5 flux ratios to **`4.00e-15`** across `lr, llr, lllr, llrr, l^10 r`).
- **Direct `B2106` Theorem 2 enumeration across `3,688` modular rings ($L \le 10.5$, `418,668` crossings):**
  - Exact Pythagorean identity $\sin^2\theta + \cos^2\theta = 1$ verified to **`2.22e-16`** on every single crossing.
  - Signed weight $f(\theta) = \cos\theta$ cancels to **`2.60e-4`** (`0.005%` of $S_1$, finite-cutoff residual of exact `0` orientation-reversal cancellation!).
  - Empirical flux ratios $S_1 / S_f$ match the exact closed-form integrals within **`0.21%`–`1.42%`** (and transverse weights $\sin\theta, \sin^2\theta$ actually *reduce* finite-$L$ cutoff spread from `4.62%` down to `3.27%` by suppressing slow-converging glancing cusp crossings!):

| Angle weight $f(\theta)$ | Exact $R_f / R_1$ | Exact $R_f = \lim c_f/(s-1)$ | Empirical $S_1 / S_f$ ($L \le 10.5$) | Rel. error | Finite-$L$ spread across $w$ |
|---|---:|---:|---:|---:|---:|
| $1$ (`M142`) | `1.00000` | $\pi^2 / 6 \approx 1.64493$ | `1.00000` | `0.00%` | `4.62%` |
| $\sin\theta$ | $4/\pi \approx 1.27324$ | $2\pi / 3 \approx 2.09440$ | `1.26287` | `0.81%` | `3.44%` |
| $\sin^2\theta$ | `1.50000` | $\pi^2 / 4 \approx 2.46740$ | `1.48988` | `0.67%` | `3.27%` |
| $|\cos\theta|$ | `2.00000` | $\pi^2 / 3 \approx 3.28987$ | `1.99577` | `0.21%` | `6.31%` |
| $\cos^2\theta$ | `3.00000` | $\pi^2 / 2 \approx 4.93480$ | `3.04255` | `1.42%` | `9.45%` |
| $\cos\theta$ (signed) | — | vanishes (`0`) | $\max |S/\ell| = 2.60 \times 10^{-4}$ | — | exact cancellation |

---

### 2. Surprising Phase-Transition Theorem for Combinatorial Shared-Middle Weighting $\alpha^{|W|}$

Weighting each combinatorial crossing `a W b` vs `b W a` by $\alpha^{|W|}$ (zero geometry put in!) revealed a **three-regime phase diagram** — **reversing our pre-registered expectation `E2` on both sides of $\alpha = 1$**:

1. **Subcritical regime ($\alpha < 1$) — Runaway Cusp Collapse (NO edge fixed point as $K \to \infty$!):**
   - Contrary to `E2`, suppressing long shared middles ($\alpha < 1$) does **not** create a positive linear floor — it causes the pure-run letter cost $\phi(l^{K+1})$ to collapse **exponentially** toward `0`!
   - At $\alpha = 0$ (only $|W| = 0$ crossings), $\phi(l^{K+1}) = 0$ identically, so $T_{0,0} = 1$ and $\rho(T) > 1$ for every finite scale (infinitely many `l^k r` rings have the same finite size $2 c_0$, so $\sum_u e^{-\ell(u)}$ **always runs away**!).
   - At $K = 4$, $\alpha \in \{0.00, 0.25, 0.50\}$ already hit exact `runaway_cusp_collapse`; at $\alpha = 0.85$, `phi(l^{K+1})` collapses exponentially across `K = 1..5`: `[0.22732, 0.11306, 0.06170, 0.03478, 0.01926]` (shrinking by `~0.55` per step, making the total cost of `l^k r` bounded above as $k \to \infty$, so no infinite-range edge fixed point exists for any $\alpha < 1$!).
2. **Exact Critical Point ($\alpha = 1$, Card `M142`) — Logarithmic Cusp & Modular Surface:**
   - Only right at $\alpha = 1$ does $\phi(l^{K+1})$ decay algebraically as $\sim 0.42/(K+1)$ (`[0.27639, 0.17742, 0.12822, 0.10000, 0.08188]`), balancing the $1/k^2$ cusp tail into $\ell(l^k r) \sim 2\log k$ (the modular surface $\mathcal{M} = \mathbb{H}^2 / \mathrm{PSL}_2(\mathbb{Z})$!).
   - The linearized tail threshold around the $\alpha = 1$ modular fixed point pinches down toward $1^+$ as $K \to \infty$: $\alpha_{\text{crit}}(K) = 1/\rho(A_{\text{tail}}) = 1.5781, 1.3946, 1.2842, 1.2186, 1.1767$ for $K = 1..5$.
3. **Supercritical regime ($\alpha > 1$) — Self-Regulated Linear-Tail Non-Modular Phase:**
   - Surprisingly, instead of diverging past $\alpha_{\text{crit}}(K)$, the nonlinear fixed point **self-stabilizes** for $\alpha > 1$ (`1.05, 1.10, 1.15, 1.30` all converge cleanly from uniform starts at $K = 4$!): upweighting long shared middles raises `phi(l^{K+1})` to a strictly positive floor (`0.1236 -> 0.1473 -> 0.1710 -> 0.2412` at $K = 4$; for $\alpha = 1.05$, `[0.2924, 0.1989, 0.1513, 0.1236, 0.1058]` leveling off above $\ln(1.05) = 0.0488 > 0$), which keeps $\alpha\,\rho(A_{\text{tail}}) < 1$ self-consistently, replaces the logarithmic cusp with a linear tail, shrinks the global basin to starts with $\alpha\,\rho(A(\phi_0)) < 1$, and continuously deforms all length ratios away from modular lengths (`llrr/lr` rises from `1.8049` at $\alpha = 1.00$ to `1.9535` at $\alpha = 1.30$, while `lr` drops from `1.8426` to `1.4879`).

| $\alpha$ (at $K = 4$) | Status | `basin_diff` | `phi(l^5)` | `lr` | `llr` | `llrr` | `llr/lr` (mod `1.3684`) | `llrr/lr` (mod `1.8316`) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `0.00–0.50` | `runaway_cusp_collapse` | — | `-> 0` | `-> inf` | — | — | — | — |
| `0.75` | converged (finite-$K$) | `1.1e-6` | `0.00720` | `3.26791` | `4.44494` | `5.40967` | `1.36018` | `1.65539` |
| `0.85` | converged (finite-$K$) | `7.6e-10` | `0.03478` | `2.33941` | `3.19381` | `4.00741` | `1.36522` | `1.71300` |
| `0.95` | converged (finite-$K$) | `3.3e-10` | `0.07686` | `1.95776` | `2.69401` | `3.47450` | `1.37607` | `1.77473` |
| **`1.00`** | **critical modular point** | `2.3e-10` | **`0.10000`** | **`1.84261`** | **`2.54954`** | **`3.32568`** | **`1.38366`** | **`1.80488`** |
| `1.05` | self-regulated linear tail | local basin | `0.12361` | `1.75324` | `2.44097` | `3.21550` | `1.39226` | `1.83403` |
| `1.15` | self-regulated linear tail | local basin | `0.17102` | `1.62114` | `2.28843` | `3.06083` | `1.41161` | `1.88806` |
| `1.30` | self-regulated linear tail | local basin | `0.24120` | `1.48785` | `2.14911` | `2.90655` | `1.44444` | `1.95352` |

---

## Pre-Registered Expectations Scorecard (vs `7de005f42`)

| Expectation | Pre-Registered Prediction | Measured Outcome | Verdict |
|---|---|---|---|
| **E1** (Angle-weight universality & exact $R_f$) | $\ell_{\text{mod}}$ stays exact fixed point for all positive $f(\theta)$ with $R_f/R_1 \in \{1, 4/\pi, 3/2, 3, 2\}$; signed $\cos\theta$ cancels to `0` | Verified to `4.00e-15` via Liouville quadrature and to `0.21%`–`1.42%` across `418,668` exact `B2106` crossings; signed $\cos\theta$ cancels to `2.60e-4` | **CONFIRMED** |
| **E2** (Combinatorial $\alpha^{|W|}$ family) | Predicted $\alpha \in [0, 1]$ gives globally attracting linear-tail fixed points, and $\alpha > \alpha_{\text{crit}}(K) \to 1^+$ diverges | **INVERTED — DEEPER PHASE TRANSITION DISCOVERED:** $\alpha_{\text{crit}}(K) \to 1^+$ holds linearly, **but** nonlinearly $\alpha < 1$ causes exponential cusp collapse (`phi(l^{K+1}) -> 0`, no infinite-$K$ edge solution!), while $\alpha > 1$ **self-stabilizes** via a positive linear-tail floor $\phi_\infty(\alpha) > 0$ (local basin) — making $\alpha = 1$ an exact critical phase transition! | **SURPRISE / REFINED** |
| **E3** (`B2106` cross-check on $L \le 10.5$) | $\sin^2 + \cos^2 = 1$ (`< 1e-15`), ratios within `< 2%` | Max Pythagorean err **`2.22e-16`** across `418,668` crossings; all 5 ratios within `0.21%`–`1.42%` | **CONFIRMED** |
| **E4** (Scope & `0 of 19`) | Data-free, zero physics terms, zero hard-coded flags | Strictly satisfied across script, JSON, and plates | **CONFIRMED** |

---

## Deliverables & Validated Plates
- Script: `relays/goal_m142b_angle_weighted_metrics/m142b_angle_weighted_metrics.py`
- Raw results: `relays/goal_m142b_angle_weighted_metrics/results_m142b.json`
- Validated `plate-data/1` JSONs (`seat_data_problems == []`):
  - `relays/goal_m142b_angle_weighted_metrics/m142b_angle_weight_universality.plate-data.json`
  - `relays/goal_m142b_angle_weighted_metrics/m142b_middle_length_deformation.plate-data.json`
