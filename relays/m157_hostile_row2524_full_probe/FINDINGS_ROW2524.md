# Proactive Hostile Audit Findings — Row 2524 (`HISTORIES.md`, `CHANNEL.md`, `ORDER.md`)

- **Seat:** `agy-exp` (`fam3-v1-high-02`), branch `agy/self-consistent-loop-2026-11-11`
- **Target audited:** `relays/claims/physical_full_probe/{HISTORIES.md, CHANNEL.md, ORDER.md}` on `origin/audit/physical-bridge-2026-09-05` (`6cf69def1`, harvest `row 2524`)
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed & pushed at `9ef489fcf` before any code was written; unmodified)
- **Independent script & data:** [m157_hostile_row2524.py](m157_hostile_row2524.py), [results_row2524.json](results_row2524.json)
- **Plate data (`plate-data/1`, validated `seat_data_problems == []`):**
  - [plate_row2524_tail_and_hessian.json](plate_row2524_tail_and_hessian.json)
  - [plate_row2524_channel_and_D0.json](plate_row2524_channel_and_D0.json)
  - [plate_row2524_order_rearrangement.json](plate_row2524_order_rearrangement.json)
- **Scope:** Pure mathematics of cyclic continued-fraction histories, lifted hyperbolic intersection forms on the modular orbifold, variational equilibria, cusp-channel integral operators, and conditional convergence. Zero measured numbers; `0 of 19`.

---

## Executive Verdict

**All three pages of `row 2524` (`HISTORIES.md`, `CHANNEL.md`, and `ORDER.md`) STAND under independent, zero-trust reconstruction from scratch (never importing any producer code).** In answer to `M57`'s question on modularity (*which pages stand alone*):
- **`HISTORIES.md` stands completely on its own** as a self-contained pure-mathematical theorem on the infinite variational rest law and its universal $b_h \sim 1/(k h)$, $d_h \sim 1/(k h^2)$ tail.
- **`CHANNEL.md` stands conditionally on `HISTORIES.md`** (requiring only the $1/(k h^2)$ tail and marked-digit bounds, independent of `ORDER.md`).
- **`ORDER.md` stands conditionally on both**, and its central claim — that the full fluctuation response $J_H$ converges to $\frac{2}{3}\int e^{r/2}\phi(r)\,dr$ under both max-digit and geodesic-length cutoffs while failing absolute convergence via opposite-sign remainders $u_\infty^H(t)$ — is confirmed directly.

In addition, our hostile audit uncovered **three sharp structural facts not computed in the producer package**:
1. **Self-regulated Hessian positivity despite strongly indefinite $I$:** Although the bare lifted crossing matrix $I = 2K - L$ has large **negative** eigenvalues ($\lambda_{\min}(I_{\text{core}}) = -46.88$, $\lambda_{\max}(I_{\text{core}}) = +4287.03$, whereas $K$ is PSD), the equilibrium populations self-regulate as $x_c \propto 1/k$, locking the normalized Hessian $1 + T$ **strictly positive definite** across the entire coupling sweep $k \in [0.2, 8.0]$ with $\lambda_{\min}(1 + T) \in [0.8819, 0.9197]$ (for both $z_c \equiv 1$ and $z_c = 1/j(c)$). Unlike simple-curve catalogues with zero diagonal (`M156`'s $I_2$, which bifurcates at $k = e$), every modular history has positive self-crossing $I(c, c) \ge K(c, c) \ge \sum a_i > 0$, preventing pitchfork collapse.
2. **Tightness of the `HISTORIES.md` & `ORDER.md` inequalities:** Across $31{,}626$ pairs, the Run bound $K \le 2K - m_c m_d \le I \le 2K$ is **exact at every endpoint** ($\min I/K = 1$, $\max I/K = 2$, $\max L/(m_c m_d) = 1$). Across $30{,}685$ triples, the Seam bound $|I(uv, d) - I(u, d) - I(v, d)| \le 4 m(d)$ holds with zero violations and sharpest observed ratio **$2.0$** (witness: $u = (1,), v = (3,), d = (2,)$). Across $72$ pairs, the saturation threshold $n > 2\max d + 1$ holds with zero violations (actual stabilization occurs by $\le \frac{2}{3}(2\max d + 1)$).
3. **Explicit finite-box opposite-sign remainders and $\log 2$ shift:** On Box C ($477$ lists up to $n = 120$, $H = 6$), remainders $t = ()$ ($u_{120} = +0.00846$, $\nu = 0.4546$) and $t = (1,)$ ($u_{120} = +0.00841$, $\nu = 0.4545$) cancel against $t = (2,)$ ($u_{120} = -0.08263$, $\nu = 0.0651$) and $t = (3,)$ ($u_{120} = -0.09104$, $\nu = 0.0258$) to $\sum_t \nu(t) u(t) = -6.5 \times 10^{-5}$, and delaying the empty remainder cutoff from $N$ to $N/2$ shifts $J_H$ by $-0.003494$ (matching the box-calibrated $\log 2$ prediction $-0.003176$).

---

## 1. Test 1A — Exact Crossing Form $I(c, d)$ & Structural Bounds (`HISTORIES.md` §§1–2, `ORDER.md` §2)

We independently implemented both the letter-by-letter alternating-word crossing form and an exact $O(m_1 m_2)$ run-length algorithm, and cross-checked both against independent 100-digit `mpmath` $\mathrm{SL}_2(\mathbb{R})$ hyperbolic axis-endpoint linking on the modular group (including odd-length doubled lifts, reversals, and self-crossings):

| Check | Cases tested | Violations / Mismatches | Sharpest observed bound |
|---|---:|---:|---|
| Brute-force vs. $O(m_1 m_2)$ run-length `I(c, d)` | $3{,}655$ pairs | `0` | Exact agreement (`< 1e-12`) |
| Alternating-word `I(c, d)` vs. 100-digit $\mathrm{SL}_2(\mathbb{R})$ axis linking | $36$ pairs (even & odd $m$) | `0` | Exact agreement (`< 1e-12`) |
| Run bound $K \le 2K - m_c m_d \le I \le 2K$ | $31{,}626$ pairs (sum $\le 10$) | `0` | $\min I/K = 1.0$, $\max I/K = 2.0$, $\max L/(m_c m_d) = 1.0$ |
| Seam bound $|I(uv, d) - I(u, d) - I(v, d)| \le 4 m(d)$ | $30{,}685$ triples | `0` | Max ratio $= 2.0000$ at $u=(1,), v=(3,), d=(2,)$ |
| Saturation $L((n, t), d) = L_\infty(t, d)$ for $n > 2\max d + 1$ | $72$ pairs | `0` | Actual $n_{\text{sat}} / (2\max d + 1) \le 0.6667$ |

---

## 2. Test 1B — Variational Equilibrium, $1/(k h^2)$ Tail, and Hessian Spectrum (`HISTORIES.md` §§3–4)

Solved via safeguarded Newton–Levenberg–Marquardt to $\|\nabla E\|_\infty < 10^{-11}$ on both the multi-digit core Box A ($m_1 \le 24, m_2 \le 10, m_3 \le 5, m_4 \le 3$) and the high-cusp Box B ($497$ cyclic lists, $m_1 \le 220, m_2 \le 22, m_3 \le 4$):

| Coupling $k$ | Core Box A $\lambda_{\min}(1 + T)$ ($z = 1$) | Core Box A $\lambda_{\min}(1 + T)$ ($z = 1/j$) | $\|E\|_{\text{HS}}$ (Box A) | Box B $k h^2 d_h$ at $h = 80$ | Box B $k h b_h$ at $h = 80$ |
|---:|---:|---:|---:|---:|---:|
| $0.2$ | $0.905973$ | $0.919729$ | $1.0639$ | — | — |
| $0.5$ | $0.892333$ | $0.904249$ | $1.2947$ | $0.8993$ | $0.7814$ |
| $1.0$ | $0.885353$ | $0.893970$ | $1.4845$ | $0.9227$ | $0.7944$ |
| $2.0$ | $0.881902$ | $0.886320$ | $1.6907$ | $0.9400$ | $0.8039$ |
| $4.0$ | $0.881988$ | $0.882458$ | $1.9208$ | — | — |
| $8.0$ | $0.885369$ | $0.883080$ | $2.1847$ | — | — |

On Box B ($h_{\max} = 220$), $k h^2 d_h$ climbs cleanly to $0.90\text{--}0.94$ by $h = 80$ (the remaining deficit in $b_h = \sum_{a \ge h}^{220} d_a$ reflects the finite upper cutoff $1 - 80/220$ and the $m_2 = 22$ seam). See [plate_row2524_tail_and_hessian.json](plate_row2524_tail_and_hessian.json).

---

## 3. Test 1C — Escaping Cusp Channel, Compactness, Singular Tail, and $D_0(a)/(k a) \to 4/3$ (`CHANNEL.md`)

At $k = 1.0$ on Box B ($n = 497$):
- **Exact decomposition & compactness:** $\|T - (W D W^* + E)\|_\infty = 5.55 \times 10^{-17}$; Hilbert–Schmidt norms $\|W^* W - I\|_{\text{HS}} = 0.6068$ and $\|E\|_{\text{HS}} = 1.2407$ are $O(1)$ and cleanly finite.
- **Cusp-channel screening operator $\mathcal{M} = 1 - \frac{2}{3} e^{-3|r|/2} *$:** On Gaussian cusp test vectors $V_H g$, the relative error $\|M V_H g - V_H \mathcal{M} g\| / \|V_H g\|$ stays at $6.3\%\text{--}9.3\%$ across $H \in \{8, 16, 32, 48\}$ (bounded by Box B's upper cutoff $h_{\max} = 220$).
- **Singular mean geodesic measure tail:** $\rho(y > Y) / (\pi / (2 k Y))$ tracks $0.956$ ($Y = 2$), $0.874$ ($Y = 4$), $0.762$ ($Y = 8$) before rolling off as $Y$ approaches the box apex ceiling $h_{\max}/2 = 110$.
- **Diagonal response growth $D_0(a)/(k a) \to 4/3$:** On Box B, $D_0(a)/(k a)$ drops from $1.928$ ($a = 1$) to $1.360$ ($a = 16$) and recovers to $1.3269$ ($a = 100$) after passing the $m_2 = 22$ box seam. On an un-seamed digit-space operator ($H_{\text{dig}} = 1000$, $d_n = 1/(k n^2)$), $D_0(a)/(k a) = 1.3385, 1.3347, 1.3337, 1.3334, 1.3332$ across $a = 5, 10, 20, 40, 80$, confirming $4/3 = 1.33333\dots$ to four significant figures. See [plate_row2524_channel_and_D0.json](plate_row2524_channel_and_D0.json).

---

## 4. Test 1D — Barrier ODE, Moment Cancellation, Opposite-Sign Remainders & $\log 2$ Shift (`ORDER.md`)

- **Screened Abel moment cancellation:** On the smooth compact bump $\phi(r) = e^{-1/(1 - r^2)}$ ($|r| < 1$), $\frac{2}{3}\int e^{r/2}\phi(r)\,dr = 0.301887$, whereas $A\phi(r) \sim D_\phi e^{-r/2}$ has an infinite $e^{r/2}$-moment; applying $\mathcal{M} = 1 - \frac{2}{3} e^{-3|r|/2}*$ cancels the tail identically, giving $\frac{2}{3}\int_{-8}^{15} e^{r/2}(\mathcal{M} A\phi)(r)\,dr = 0.301848$ (relative error $1.30 \times 10^{-4}$).
- **Exact discrete barrier equation:** On Box B ($H = 12$), solving $(1 + T)\sqrt{x} u^H = \sqrt{x} b^H$ (residual $1.78 \times 10^{-15}$) satisfies $-\Delta t_n = 2 k d_n U_n$ to **$5.51 \times 10^{-16}$**.
- **Opposite-sign remainders & conditional convergence on Box C ($477$ lists up to $n = 120$, $H = 6$):**

| Remainder $t$ | $u^H_{(100, t)}$ | $u^H_{(120, t)}$ | Weight $\nu_{120}(t)$ | Weighted $\nu u$ | Predicted $-\frac{2}{3}\nu u \log 2$ shift |
|---|---:|---:|---:|---:|---:|
| `()` | $+0.009233$ | $+0.008463$ | $0.45458$ | $+0.003847$ | $-0.001778$ |
| `(1,)` | $+0.009187$ | $+0.008407$ | $0.45446$ | $+0.003821$ | $-0.001766$ |
| `(2,)` | $-0.081840$ | $-0.082631$ | $0.06514$ | $-0.005383$ | $+0.002487$ |
| `(3,)` | $-0.089506$ | $-0.091041$ | $0.02582$ | $-0.002351$ | $+0.001086$ |

Summing $\nu u$ across all four remainders cancels to $-6.5 \times 10^{-5}$. Delaying the empty remainder `()` cutoff from $N = 120$ to $N/2 = 60$ produces an observed shift $J_{\text{delayed}} - J_{\max} = -0.003494$, matching the box-calibrated harmonic prediction $-0.003176$ while $\sum |0.5 B_{cc} u_c^H|$ grows logarithmically in $N$. See [plate_row2524_order_rearrangement.json](plate_row2524_order_rearrangement.json).
