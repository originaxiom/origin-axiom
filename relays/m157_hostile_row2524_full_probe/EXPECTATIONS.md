# Proactive Hostile Audit — Pre-Registered Expectations: Row 2524 (All Closed Histories at Rest, `HISTORIES.md`, `CHANNEL.md`, `ORDER.md`)

- **Seat:** `agy-exp` (`fam3-v1-high-02`), branch `agy/self-consistent-loop-2026-11-11`
- **Target audited:** `relays/claims/physical_full_probe/{HISTORIES.md, CHANNEL.md, ORDER.md}` on `origin/audit/physical-bridge-2026-09-05` (`6cf69def1`, harvest `row 2524`, currently unverified on `origin/main` at `aa82bfd0c`)
- **Scope & Guardrails:** Pure mathematics of cyclic continued-fraction histories, lifted hyperbolic intersection forms on the modular orbifold, variational rest equilibria on infinite catalogues, cusp-channel integral operators, and conditional convergence of fluctuation responses. Zero measured numbers; `0 of 19`; strict zero-trust reconstruction from scratch (never importing any producer script `verify.py`, `join.py`, `probe.py`, `order.py`).
- **Timestamp:** Pre-registered, committed, and pushed BEFORE writing or executing any Phase 1 code.

---

## 1. Summary of Target Claims Under Hostile Audit

`row 2524` makes three layered analytic claims on the full infinite catalogue $\mathcal{C}$ of nonempty cyclic lists $c = (c_1, \dots, c_m)$ of positive integers (identified up to cyclic rotation; keeping both even and odd $m$, powers, and all digit heights with no cutoff):

1. **`HISTORIES.md` (Infinite Rest Law & Cusp Tail):**
   - For the lifted alternating-word crossing form $I(c, d)$ (even $m$: half the sum of the two alternating $l,r$ words; odd $m$: weight $1/2$ on the doubled cyclic word; counting $d$ both forwards and backwards), $I$ satisfies:
     - **Run bound:** $K(c, d) \le 2 K(c, d) - m(c) m(d) \le I(c, d) \le 2 K(c, d)$, where $K(c, d) = \sum_{a \in c, b \in d} \min(a, b) = \sum_{h \ge 1} R_h(c) R_h(d)$.
     - **Seam bound:** $|I(uv, d) - I(u, d) - I(v, d)| \le 4 m(d)$ for any nonempty digit strings $u, v$.
     - **Saturation:** $L((n, t), d) := 2 K((n, t), d) - I((n, t), d)$ stabilizes to $L_\infty(t, d)$ for $n > 2 \max d + 1$.
   - Minimizing $E(x) = \sum_{c} x_c(\log(x_c/z_c) - 1) + \frac{k}{2} x^T I x$ ($1/j(c) \le z_c \le 1$, fixed $k > 0$) yields a global minimum $x_c = z_c e^{-k(Ix)_c} > 0$ on the entire infinite list, with universal tail asymptotics
     $$b_h := \sum_c x_c R_h(c) \sim \frac{1}{k h}, \qquad d_h := b_h - b_{h+1} \sim \frac{1}{k h^2}, \qquad k \sum_{i \le h} b_i = \log h + O(1).$$

2. **`CHANNEL.md` (Escaping Cusp Channel, Free Radial Operator, and $D_0(a)/a \to 4k/3$):**
   - With normalized Hessian $1 + T$ ($T_{cd} = k\sqrt{x_c x_d} I(c, d) = W D W^* + E$, $W_{cn} = \sqrt{x_c} N_n(c)/\sqrt{d_n}$, $D_{ab} = 2k\sqrt{d_a d_b}\min(a,b)$, $E_{cd} = -k\sqrt{x_c x_d} L(c, d)$):
     - $W^* W - I$ and $E$ are Hilbert–Schmidt (compact).
     - On cusp-localized cell vectors $V_H g = W U_H g$, $T V_H g \simeq V_H \mathcal{K} g$ and $M V_H g \simeq V_H \mathcal{M} g$ where $\mathcal{K} = 2 e^{-|r|/2} *$ and $\mathcal{M} = (1 + \mathcal{K})^{-1} = 1 - \frac{2}{3} e^{-3|r|/2} *$.
     - Smooth cusp probes $f_H(y) = \sqrt{2y} \phi(\log(2y/H))$ transport via Abel convolution $(A\phi)(r) = 2\int_0^\infty \frac{e^{-t/2}}{\sqrt{1 - e^{-2t}}}\phi(r - t)\,dt$.
     - The singular mean geodesic measure $\rho = \sum_c x_c \, ds_c$ has cusp tail $\rho(y > Y) \sim \pi/(2 k Y)$.
     - For $B = T M T$, $D_0(a) := \langle W v_a, M W v_a \rangle$ satisfies $D_0(a) / (k a) \to 4/3$ as $a \to \infty$.

3. **`ORDER.md` (Order-Dependent Full Response $\frac{2}{3}\int e^{r/2}\phi\,dr$ & Non-Absolute Convergence):**
   - For $u^H = x^{-1/2} M \sqrt{x} b^H$ and $J_H(\mathcal{C}) = \frac{1}{2} \sum_{c \in \mathcal{C}} B_{cc} u_c^H$:
     - Both the maximum-digit cutoff ($\max c \le N$) and the geodesic-length cutoff ($\Lambda(c) \le N$) converge as $N \to \infty$ at fixed $H$, and approach $\frac{2}{3}\int_{\mathbb{R}} e^{r/2} \phi(r)\,dr$ as $H \to \infty$ (via exact cancellation of the unscreened infinite bump moment by $1 - \mathcal{M}$).
     - At fixed $H$, the individual-history series is **not** absolutely convergent: distinct finite remainders $t$ have opposite-sign limits $u_\infty^H(t)$ with $\sum_t \nu_\infty(t) u_\infty^H(t) = 0$, so delaying one remainder's cutoff from $N$ to $N/2$ shifts the finite-$H$ limit by $-\frac{2}{3}\nu_\infty(t) u_\infty^H(t)\log 2$.

---

## 2. Pre-Registered Hostile Tests & Predictions

### Test 1A — Exact Crossing Form $I(c, d)$ vs. $\mathrm{SL}_2(\mathbb{R})$ Hyperbolic Geometry & Adversarial Bounds
- Independently implement the alternating-word intersection counter $I(c, d)$ (both even and odd $m$, plus reversals and self-crossings) and cross-check it directly against 100-digit `mpmath` $\mathrm{SL}_2(\mathbb{R})$ hyperbolic axis-endpoint linking on the modular group $\mathrm{PGL}_2(\mathbb{Z})$ (counting transverse crossings modulo $\langle M_c \rangle$ on the folded modular triangle, including reversals).
- Run exhaustive adversarial bound tests over all cyclic lists up to total digit sum $\le 10$ plus long single-digit and mixed-parity pairs $(u, v, d)$ for:
  1. Run bound $K \le 2K - m_c m_d \le I(c, d) \le 2K$,
  2. Seam bound $|I(uv, d) - I(u, d) - I(v, d)| \le 4 m(d)$ (recording the sharpest observed ratio $|I(uv, d) - I(u, d) - I(v, d)| / m(d)$!),
  3. Saturation threshold $n_{\text{sat}}(t, d)$ vs. $2 \max d + 1$ (testing whether any $(t, d)$ fails to stabilize at $n = 2 \max d + 2$!).
- **Prediction:** Exact match between alternating-word $I(c, d)$ and $\mathrm{SL}_2(\mathbb{R})$ hyperbolic geometry (`0` mismatches); Run bound, Seam bound ($\le 4 m(d)$), and Saturation threshold ($n > 2\max d + 1$) all HOLD with zero violations. We also record how tight the constant $4$ in the seam bound actually is.

### Test 1B — Finite-Box Global Minimization, Universal $1/(kh^2)$ Tail, and Hessian Spectrum $\lambda_{\min}(1 + T)$
- Solve the finite-box variational problem $E_M(x)$ to machine precision ($\|\nabla E\|_\infty < 10^{-13}$) for both $z_c \equiv 1$ and $z_c = 1/j(c)$ across couplings $k \in \{0.2, 0.5, 1.0, 2.0, 4.0, 8.0\}$ and growing catalogues:
  - Full multi-digit boxes (all cyclic lists with $m \le 3, \max a \le 12$ and $m \le 4, \max a \le 8$), AND
  - High-cusp extended boxes (all cyclic lists with $m \le 2, \max a \le 80$ plus all 1-digit runs up to $h = 300$, and 3-digit core $a \le 6$) so $h$ spans two full decades!
- **Prediction:**
  - $k h b_h \to 1$, $k h^2 d_h \to 1$, and $k \sum_{i \le h} b_i - \log h$ plateaus cleanly as $h$ grows (away from the upper cutoff $h_{\max}$).
  - Crucially, we compute the **exact minimum eigenvalue $\lambda_{\min}(1 + T)$** of the normalized Hessian $1 + T$ across $k \in \{0.2, 0.5, 1.0, 2.0, 4.0, 8.0\}$ and check whether $I = 2K - L$ has negative eigenvalues that can drive $\lambda_{\min}(1 + T)$ toward or below $0$ at strong $k$ — directly testing whether the infinite-list minimum is unique ($1 + T \succ 0$) or can develop a kernel/bifurcation!

### Test 1C — `CHANNEL.md` Cusp Operator, Compactness, Singular Tail, and $D_0(a)/(ka) \to 4/3$
- Directly construct $W$, $D$, $E$, $T = W D W^* + E$, and $M = (1 + T)^{-1}$ on our solved high-cusp equilibrium $x^{(M)}$:
  - Measure Hilbert–Schmidt norms $\|W^* W - I\|_{\text{HS}}$ and $\|E\|_{\text{HS}}$ as the catalogue grows (verifying convergence to finite constants, i.e. compactness!).
  - Test $M V_H g$ vs. $V_H \mathcal{M} g$ on smooth cusp-localized Gaussian test functions $g(r)$ at increasing $H$, verifying strong convergence to $\mathcal{M} = 1 - \frac{2}{3} e^{-3|r|/2} *$.
  - Directly compute the singular geodesic measure $\rho(y > Y) = \sum_c x_c \sum_{a \in c} 2 \operatorname{arccosh}(h_a / Y) \mathbf{1}_{h_a > Y}$ and verify $2 k Y \rho(y > Y) / \pi \to 1$.
  - Directly compute $D_0(a) = \langle W v_a, M W v_a \rangle$ across $a = 1 \dots 200$ and verify $D_0(a)/(k a) \to 4/3$ (comparing finite-box $D_0(a)/(ka)$ against the continuous integral $\int \frac{4 d\xi}{2\pi (\xi^2+1/4)(\xi^2+9/4)} = 4/3$).

### Test 1D — `ORDER.md` Barrier Equation, Moment Cancellation, Opposite-Sign Remainders, and $\log 2$ Rearrangement Shift
- Independently verify the continuous Abel + screening moment identity $\frac{2}{3}\int e^{r/2}(\mathcal{M} A\phi)(r)\,dr = \frac{2}{3}\int e^{r/2}\phi(r)\,dr$ by high-precision quadrature on smooth compact bumps $\phi$ (confirming the unscreened positive bump $A\phi$ has infinite $e^{r/2}$-moment, canceled identically by $1 - \mathcal{M}$!).
- Solve the exact finite-box linear response equation $(1 + T) \sqrt{x} u^H = \sqrt{x} b^H$ for an explicit cusp bump $\phi$ at $H = 10, 20, 40$, and check:
  1. The discrete barrier identity $(-\Delta + 2k d_n) t_n = 2k d_n (F_n - t_n)$ to $< 10^{-12}$.
  2. Existence of explicit finite remainders $t_+, t_-$ with **strictly opposite signs** $u_\infty^H(t_+) > 0$ and $u_\infty^H(t_-) < 0$ (and $\sum_t \nu_\infty(t) u_\infty^H(t) \approx 0$), directly witnessing non-absolute convergence!
  3. Direct numerical evaluation of $J_H$ under maximum-digit cutoff ($\max c \le N$), geodesic-length cutoff ($\Lambda(c) \le N$), and delayed-remainder exhaustion (delaying $t_+$ from $N$ to $N/2$), verifying the exact rearrangement shift $-\frac{2}{3}\nu_\infty(t_+) u_\infty^H(t_+)\log 2$.

---

## 3. Falsification Criteria

Any of the following findings will be reported as a refutation / defect in `row 2524`:
1. Any mismatch between alternating-word $I(c, d)$ and $\mathrm{SL}_2(\mathbb{R})$ hyperbolic intersection counts, or any counterexample violating the Run bound, Seam bound $\le 4 m(d)$, or Saturation threshold $n > 2\max d + 1$.
2. Any failure of $k h b_h \to 1$, $k h^2 d_h \to 1$, $2 k Y \rho(y > Y)/\pi \to 1$, or $D_0(a)/(k a) \to 4/3$ as the box cutoff grows.
3. Any failure of the screened moment identity, barrier ODE, opposite-sign remainders $u_\infty^H(t)$, or $-\frac{2}{3}\nu_\infty(t) u_\infty^H(t)\log 2$ shift.
4. Any unexpected negative eigenvalue or non-uniqueness in $1 + T$ will be flagged prominently as both a structural feature of `HISTORIES.md`/`CHANNEL.md` and the direct trigger for Phase 2 (`P-980`).
