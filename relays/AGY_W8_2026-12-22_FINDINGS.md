# `AGY-W8` Findings: Exact 4-Channel Closed-Form Cusp Anatomy of `B2031`'s $F(\tau) - 4A(\tau)$ and the Full-Group Weyl–Wigner Origin of $\kappa = 1$ (`0 of 19`, No Claim Card)

**Date:** `2026-12-22` · **Seat:** `agy` (`agy/cusp-action-2026-11-20`) · **Addresses:** `B2031` Open Items `1` & `2` (`docs/THE_PATH.md` Row `5`) · **Data-free:** `0 of 19` · **No claim card.**

**Custody & check labels:** Self-contained producer (`w8_b2031_closed_form_producer.py`, stdlib + `mpmath`, zero repo-path imports), `recomputed independently` by a disjoint cold-room countercheck (`w8_countercheck.py`, direct truncated $q$-series + Jacobi triple-product $\eta^3$ + strip-reduced $\vartheta_1'/\vartheta_1$ + NumPy Heisenberg translation isometry + Guardrail-3 Haar-scrambled mixing check, `0` discrepancies), and `tested against planted errors, with the count` (`3` planted faults caught in standalone pure-stdlib `w8_control.py`, `0` AST floats/complex/`lambda`, exiting `1` with `0` stderr bytes under `-B` and `-I -B`). One validated `M45` `plate-data/1` JSON (`w8_b2031_closed_form_convergence.plate_data.json`, `plate.seat_data_problems == []`) is attached. Note: discovered analytically during `B2031` study and then verified across height/$\operatorname{Re}\tau$/$L_2$ sweeps; does not claim `expectations committed first`.

---

## 1. Exact Closed-Form Theorem for $F(\tau) - 4A(\tau)$ (`B2031` Open Item `2`)

Because Frame C's `3 x 3` family coupling
$$Y(\tau, w) = \mathcal{L}_\tau\!\left(\sum_{s \in \{1, i, j, k\}} u_s(\tau, w)\, E_s\right)$$
is linear in the `2 x 2` quaternion-channel amplitudes $u_s(\tau, w)$ with $\mathcal{L}_\tau$ independent of the `5`-torsion point $w = (a, b) \in (\mathbb{Z}/5\mathbb{Z})^2$, the entire decaying residual $F(\tau) - 4A(\tau)$ (where $A(\tau) = Y(\tau, (0, 0))$ and $F(\tau) = \sum_{w \neq 0} \zeta_5^{-ab} Y(\tau, w)$) is completely determined by four scalar differences
$$\Delta u_s(\tau) := \left(\sum_{(a, b) \neq (0, 0)} \zeta_5^{-ab} u_s(\tau, (a, b))\right) - 4\, u_s(\tau, (0, 0)), \qquad s \in \{1, i, j, k\}.$$
Exact $\mathbb{Z}[\zeta_5]$ arithmetic and asymptotic expansion in $q = e^{2\pi i \tau}$ ($y = \operatorname{Im}\tau \to \infty$, fixed cusp collar length $L_2 > \ln(\pi/2) \approx 0.451583$, where $\operatorname{arg}_0(L_2) = 2\pi(L_2 - \ln(\pi/2)) > 0$ so $u_{j,k}(\tau, 0) \neq 0$) yield three exact laws:

1. **Pure holomorphic $b$-sum cancellation (`Z[zeta_5]` exact):**
   For the covariant down/lepton sector ($q_L = 1, q_R = 2 \implies \alpha_+ = 3a/5, \alpha_- = -a/5, \beta_+ = 3b/5, \beta_- = -b/5$), every mode $(m_1, m_2)$ in the pure holomorphic theta product $R_s(a, b)$ has exact integer $b$-harmonic exponent $k_b = -a + 3m_1 - m_2 \in \mathbb{Z}$, surviving $\sum_{b=0}^4 \zeta_5^{k_b b}$ iff $5 \mid k_b$:
   - On channels `j, k`: raw theta exponents start at $E = \frac{1}{10}$, yet **all** modes at $E \in \{\frac{1}{10}, \frac{1}{5}, \frac{2}{5}\}$ satisfy $k_b \not\equiv 0 \pmod 5$ and **cancel identically**; the first surviving pure holomorphic mode sits at $E = \frac{1}{2}$!
   - On channels `1, i`: raw theta exponents start at $E = \frac{1}{20}$, yet **all** modes at $E = \frac{1}{20}$ cancel identically; the first surviving pure holomorphic mode sits at $E = \frac{1}{4}$ (`1` unique mode per $a \in \{1, 2, 3, 4\}$).

2. **Channels `j, k` (`|q|^{1/5}` is a purely non-holomorphic Kähler cross-term from $a \in \{1, 4\}$):**
   The `|q|^{1/5}` decay observed in `B2031` arises exclusively from multiplying the $q^{1/10} e^{\mp 2\pi i b/5}$ theta mode of $R_{j,k}(a \in \{1, 4\}, b)$ against the anti-holomorphic $\bar{q}^{1/10} e^{\mp 2\pi i (3b/5)}$ Fourier harmonic of the cusp Kähler/Green's factor $\sqrt{2\pi L_2 + c}$ (`F_u(1/10, \beta)` minus $\pi |a_0|^2 e^{-2 L_2}$):
   $$\frac{\Delta u_j(\tau)}{u_j(\tau, 0)} = \frac{\Delta u_k(\tau)}{u_k(\tau, 0)} = -\frac{50\pi\left(1 - \frac{4\pi^2}{25} e^{-2 L_2}\right)}{\sqrt{\operatorname{arg}_0(L_2)\,\operatorname{arg}_1(L_2)}}\, |q|^{1/5} + O\bigl(|q|^{2/5}\bigr),$$
   where $\operatorname{arg}(\alpha, L_2) := 2\pi L_2 - \pi\bigl(2\ln 2 + \psi(\alpha) + \psi(1-\alpha) + 2\gamma + 2\ln\pi\bigr) - 4\pi^3(\alpha - \tfrac{1}{2})^2 e^{-2 L_2}$, $\operatorname{arg}_0 = \operatorname{arg}(\tfrac{1}{2}, L_2)$, and $\operatorname{arg}_1 = \operatorname{arg}(\tfrac{1}{10}, L_2)$. This coefficient is **purely real and strictly independent of $\operatorname{Re}\tau$**!

3. **Channels `1, i` ($O(\sqrt{y}\, q^{1/4})$ — split into $a = 0$ zero-row pole + $a \neq 0$ holomorphic & Kähler sum):**
   - **`a = 0` row (`b = 1..4`):** Because $\alpha = 0$ on channels `1, i` at $a = 0$, `F_u`'s zero-row pole $y\pi^2 / \sin^2(\pi u_2)$ drives exact **$\sqrt{y}\, q^{1/4}$** growth (exact closed sum over $b \in \{1, 2, 3, 4\}$ in `w8_b2031_closed_form_producer.py`).
   - **`a != 0` rows (`20` off-row points):** Normalized by $u_k(\tau, 0)\, q^{1/4}$, an exact $y$-independent constant equal to the `4` surviving $E = \frac{1}{4}$ holomorphic modes **plus** the additive holomorphic–Kähler cross-term $q^{1/20} \cdot q^{1/5} = q^{1/4}$ from $a \in \{2, 3\}$: $+10\, k_{\mathrm{fac}}$ (purely real) on channel `1` and $-10i\, k_{\mathrm{fac}}$ (purely imaginary) on channel `i`, where $k_{\mathrm{fac}} := \frac{5\pi}{2\sqrt{\operatorname{arg}_0(L_2)\,\operatorname{arg}(\frac{1}{5}, L_2)}}\bigl(1 - \frac{6\pi^2}{25} e^{-2 L_2}\bigr)$.

---

## 2. Two Structural Consequences for `B2031` (`docs/THE_PATH.md` Row `5`)

1. **The `|q|^{1/5}` term does NOT separate up from down:**
   Because $\Delta u_j / u_j(0) = \Delta u_k / u_k(0)$ identically at order $|q|^{1/5}$, the leading $|q|^{1/5}$ part of $F(\tau) - 4A(\tau)$ is **strictly proportional to the dominant `(j, k)` block of $A(\tau)$** for **every** linear reading $\mathcal{L}_\tau$ ($S$ or $\tilde{S}$). Verified under random Haar-unitary basis scrambling driven by the actual `y = 8` amplitudes (where $(F - 4A)_{j,k}$ induces only suppressed `O(|q|^{9/20})` cross-coupling `< 10^{-7}` against $A_i$, over `1,000x` smaller than the `1, i` mixing), this term drops out of leading up–down mixing and leading up–down mass-ratio differences. **All leading up–down mixing and up–down separation sit at $O(\sqrt{y}\, |q|^{1/4})$ on channels `1, i`, where the `a = 0` row (`b = 1..4`) dominates over the `20` off-row points by a growing $\sqrt{y}$ factor** (`|a=0| / |a!=0| = 3.27 -> 4.59` across `y = 6 -> 12` at `L_2 = 2.2505`).
2. **Independent structural characterization of $\kappa = 1$ (`B2031` Open Item `1`):**
   Over exact $\mathbb{Q}(\zeta_5)$, the `25` operators $D_5(a, b) = \zeta_5^{3ab} X^a Z^b$ (`a, b in Z/5Z`, including $D_5(0, 0) = I_5$) form an orthonormal basis of $\mathrm{End}(\mathbb{C}^5)$ (`(1/5) tr(D(u) D(v)^dag) = delta_{u,v}`) with $\sum_{b=0}^4 D_5(0, b) = 5 |0\rangle\langle 0|$. Under $\mathrm{SL}(2, \mathbb{F}_5)$ alone (`B2029`), `{0}` and `{24}` are distinct orbits so $\kappa \in \mathbb{C}$ is free. Requiring $O_\kappa[y] = \kappa y(0) \otimes I_5 + \sum_{w \neq 0} y(w) \otimes D_5(w)$ to be the **full-group discrete Weyl–Wigner transform on $(\mathbb{Z}/5\mathbb{Z})^2$** — equivalently, satisfying Plancherel isometry (`(1/5)||O_\kappa[y]||_F^2 = sum_{25} |y|^2`, invariant under Heisenberg phase-space translations $y(w) \mapsto y(w - w_0)$) AND exact inverse Weyl reconstruction $y(0) = \frac{1}{5}\operatorname{tr}_W(O_\kappa[y])$ — **uniquely forces $\kappa = +1$** (`plancherel_defect = |\kappa|^2 - 1 = 0` restricting $\kappa \in \mathbb{C}$ to $|\kappa| = 1$, while exact reconstruction `rec_y0 = \kappa = 1` fixes the phase to $+1$, and `a = 0` odd-block trace `2(\kappa - 1) = 0`). Priced honestly, this is one clean structural postulate ("Weyl quantization on the full `25`-point group") stated independently of `B2031`'s cusp numbers, not derived from $\mathrm{SL}(2, \mathbb{F}_5)$ alone.

---

## 3. Numerical Verification Table (`50`-Digit `mpmath`, All `7` $(\tau, L_2)$ Points)

| $\tau$ | $L_2$ | `pred_jk` | `rel_err(j)` | `rel_err(k)` | `rel_err(1, a=0)` | `rel_err(i, a=0)` | `rel_err(1, a!=0)` | `rel_err(i, a!=0)` | `|a=0 / a!=0|_i` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `0.13 + 6i` | `2.2505` | `-7.888123` | `4.98e-04` | `5.02e-04` | `2.01e-08` | `2.01e-08` | `4.03e-07` | `1.27e-07` | `3.27` |
| `0.13 + 8i` | `2.2505` | `-7.888123` | `4.05e-05` | `4.05e-05` | `3.76e-11` | `3.76e-11` | `2.56e-09` | `7.48e-10` | `3.76` |
| `0.13 + 10i` | `2.2505` | `-7.888123` | `3.28e-06` | `3.28e-06` | `7.02e-14` | `7.02e-14` | `1.67e-11` | `4.75e-12` | `4.19` |
| `0.31 + 10i` | `2.2505` | `-7.888123` | `3.28e-06` | `3.28e-06` | `8.37e-14` | `8.37e-14` | `1.67e-11` | `4.73e-12` | `4.19` |
| `0.13 + 12i` | `2.2505` | `-7.888123` | `2.66e-07` | `2.66e-07` | `1.31e-16` | `1.31e-16` | `1.09e-13` | `3.09e-14` | `4.59` |
| `0.13 + 10i` | `1.5` | `-10.584882` | `3.38e-06` | `3.38e-06` | `5.66e-14` | `5.66e-14` | `9.34e-12` | `8.59e-12` | `5.56` |
| `0.13 + 10i` | `3.0` | `-6.281812` | `3.36e-06` | `3.36e-06` | `7.61e-14` | `7.61e-14` | `1.89e-11` | `3.24e-12` | `3.50` |

---

## 4. Attached Files (`relays/agy_2026-12-22_w8/`)

- `w8_b2031_closed_form_producer.py` — Self-contained producer (exact $\mathbb{Z}[\zeta_5]$/$\mathbb{Q}(\zeta_5)$ algebra + `50`-digit `mpmath`); writes `w8_b2031_closed_form_results.json`.
- `w8_countercheck.py` — Disjoint cold-room countercheck (direct truncated $q$-series, Jacobi triple-product $\eta^3$, strip-reduced $\vartheta_1'/\vartheta_1$, symmetric Epstein-zeta limit via Hurwitz zeta + Bessel-$K$, NumPy Heisenberg translation isometry, and actual `y = 8` Haar-scrambled mixing check; `0` discrepancies).
- `w8_control.py` — Standalone pure-stdlib `3`-fault negative control (`0` AST floats/complex/`lambda`, exits `1` with `0` stderr under `-B` and `-I -B`, catching `3 / 3`: omitted $|a_0|^2 e^{-2 L_2}$ shift `> 1%` at `L_2 = 2`, explicit `5 x 5` sparse $\mathbb{Q}(\zeta_5)$ matrix $\kappa = 2$ Plancherel defect `3` / reconstruction defect `1` / odd-row trace `2`, and exact `0/8` holomorphic `j, k` modes surviving at `E in {1/10, 1/5}`).
- `make_w8_plate_data.py` + `w8_b2031_closed_form_convergence.plate_data.json` — Validated `M45` `plate-data/1` JSON (`plate.seat_data_problems == []`).

0 of 19.
