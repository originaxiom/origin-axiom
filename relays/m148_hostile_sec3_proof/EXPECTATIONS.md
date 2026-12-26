# Pre-Registered Expectations — Card M148 (Hostile Audit of `B2111` Section 3 Proof, `P-963`, `0 of 19`)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M148` (hostile audit of the new proof in `origin/main:frontier/B2111.../FINDINGS.md`, Section 3, *Why the rest of E may be left out*; strictly data-free, **0 of 19**; zero banned vocabulary).
- **Target step singled out by `main`:**
  > *"At rest each shape stands at its own distance $x$ from the edge, $1/x = 1/(a K) + 1 - p/g$, and there the sum of $n$ times the length is $g/(a K) + g$, the same for all. ... The step on which it hangs is that the crowd meets itself $a g / (x x) + 2 a p / x$ times, with the $p$ of the other sum. If you find it wrong, the end of section 3 falls with it."*
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M148`.

---

## Pre-Registered Analysis & Predictions (`E1`–`E5`, Before Code)

### `E1` — Exact Verdict on the Key Step $Q(x) = \frac{a g}{x^2} + \frac{2 a\, p(X)}{x} + O(1)$
- **Analytical derivation (before any run):**
  Let $\mu_x = \sum_\gamma e^{-(1+x)\ell_\gamma} \delta_\gamma$ be the crowd current on a fixed finite-area hyperbolic surface $X$ of area $A = -2\pi\chi(X)$, let $\mathcal{L}_X$ be the Liouville current ($i(\mathcal{L}_X, \gamma) = \ell_\gamma$ for every closed geodesic $\gamma$), let $\hat{\mathcal{L}}_X = \mathcal{L}_X / i(\mathcal{L}_X, \mathcal{L}_X)$, and let $a_0 \equiv i(\hat{\mathcal{L}}_X, \hat{\mathcal{L}}_X) = 1 / i(\mathcal{L}_X, \mathcal{L}_X)$ (topological, identical for all shapes of fixed area).
  Decompose $\mu_x = L(x)\,\hat{\mathcal{L}}_X + \rho_x$ where $L(x) = i(\mu_x, \mathcal{L}_X) = \sum_\gamma \ell_\gamma e^{-(1+x)\ell_\gamma} = \frac{g}{x} + p(X) + O(x)$ and $i(\rho_x, \mathcal{L}_X) = 0$ by construction.
  By exact bilinearity of Bonahon's intersection form $i(\cdot, \cdot)$:
  $$i(\mu_x, \mu_x) = a_0\, L(x)^2 \;+\; \underbrace{2 L(x)\, i(\hat{\mathcal{L}}_X, \rho_x)}_{=\, 0 \text{ identically}} \;+\; i(\rho_x, \rho_x).$$
  With $a \equiv a_0 g$ (so the leading crowd meets a ring $\frac{a}{x}\ell_\gamma$ times), the first term is **identically**
  $$a_0 L(x)^2 = \frac{a g}{x^2} + \frac{2 a\, p(X)}{x} + \left[\frac{a}{g} p(X)^2 + 2 a q(X)\right] + O(x),$$
  with **literally the exact same $p(X)$** as in $L(x)$.
  On any fixed hyperbolic surface $X$, the transfer/geodesic-flow resolvent has a simple isolated pole at $x = 0$ with residue $g\hat{\mathcal{L}}_X$ and a strictly positive spectral gap $\operatorname{Re}(x) \le -(1 - s_1) < 0$, so $\rho_x = \rho_0(X) + O(x)$ is finite at $x = 0$, $i(\rho_x, \rho_x) = R_Q(X) + O(x) = O(1)$, and diagonal self-intersection convention differences $\sum_\gamma O(\ell_\gamma^2) e^{-2(1+x)\ell_\gamma} = O(1)$ converge exponentially at $x = 0$.
- **Prediction (`E1`):** **`main`'s key step IS RIGHT** for every fixed hyperbolic surface $X$ as $x \to 0^+$.
  - On our zero-cutoff infinite-ring Markov transfer operator (`Cut 3`, $m = 2, 3, 4$, down to $x = 10^{-5}$), we predict $|p_Q - p_L| < 10^{-9}$ at the critical fixed point (where $\mathcal{I} v_{-1} = a \ell$ holds exactly), and that $Q(x) - \frac{a}{g} L(x)^2$ approaches a finite $O(1)$ constant $R_Q$ with zero $1/x$ slope.
  - Conversely, on a **non-hyperbolic** deformation of lengths (where $\mathcal{I} v_{-1} \neq a \ell$), we predict $p_Q \neq p_L$ with an $O(1/x)$ mismatch — proving that `main`'s cancellation depends **specifically** on `B2107`'s hyperbolic Liouville identity $\mathcal{I} v_{-1} = a \ell$.
  - On exact hyperbolic $\Sigma_{1,1}$ rings (`hex`, `square`, `(1,-0.5,-0.5)`, `(2,-2,0)`, and pinched $\Sigma_{0,3}$), we predict $Q(x) - a_0 L(x)^2$ has no $1/x$ divergence and tracks the exact crossing-sum balance cleanly.
- **Explicit falsification condition:** If either the zero-cutoff infinite-ring transfer operator at its fixed point OR the exact $\Sigma_{1,1}$ hyperbolic crossing sum exhibits a persistent nonzero $1/x$ term in $Q(x) - \frac{a}{g} L(x)^2$ (i.e. $p_Q \neq p_L$), then `main`'s Section 3 proof **FAILS**.

### `E2` — End-to-End Verification of the $x_*(X)$ Shift & Equivalence of $c_{\text{Lap}}(X)$ vs. $C_{\text{cut}}(X)$
- **Prediction (`E2`):**
  1. Expanding $E(x) = -(1+x)L(x) - N(x) + \frac{K}{2} Q(x)$ through $O(K)$ around $1/x_* = 1/(a K) + 1 - p(X)/g + O(K)$ cancels $p(X)$ completely at $O(1)$ (leaving $E(x_*) = -\frac{g}{2 a K} - g + g\ln(a K) - c_{\text{Lap}}(X) + K[a p(X) - \frac{a g}{2} + \frac{1}{2} R_Q(X)] + O(K^2)$).
  2. On $\Sigma_{1,1}$ (`109,880+` modular rings up to trace `1500`), evaluating each shape at its own shifted $1/x_*(X) = 1/(a K) + 1 - p(X)/g$ will **erase** our `M147` fixed-cutoff sign flip (`+0.0698`) and reproduce $\Delta E(X - \text{hex}) \to -\Delta C(X)$ (`-0.0054` for `square`, `-0.0218` for `(1,-0.5,-0.5)`, `-1.02` for pinched) to within finite-trace cutoff accuracy.
  3. The Laplace finite part $c_{\text{Lap}}(X) = \lim_{x\to 0^+}(N(x) + g\ln x)$ and `which_shape.py`'s soft-cutoff finite part $C_{\text{cut}}(X)$ differ by a **shape-independent** constant across all tested shapes (`hex`, `square`, `(1,-0.5,-0.5)`, pinched $\Sigma_{0,3}$).

### `E3` — Relaxation Error $\Delta E_{\text{relax}} = E_{\text{true}}(K) - E_{\text{trial}}(K)$ & Exact Small-$K$ Slope Link
- **Prediction (`E3`):**
  1. Because the residual of the 1-parameter ansatz $s_\gamma^{(0)} = (1+x_*)\ell_\gamma$ is $r_\gamma = K\,i(\rho_{x_*}, \gamma)$, its norm satisfies $\langle r, r \rangle_n = K^2 \sum_\gamma e^{-(1+x_*)\ell_\gamma} [i(\rho_{x_*}, \gamma)]^2 \sim K^2 L(x_*) = O(K)$. At any critical shape (`hex`, `square`) where non-bending modes have an $O(1)$ spectral gap in $I - DF$, relaxing all other rings shifts $E$ by only $\Delta E_{\text{relax}} = O(K) \to 0$ as $K \to 0^+$, so the $O(1)$ difference $-c(X)$ survives full relaxation!
  2. Along a bending $X_t$ through `hex`, Rayleigh–Ritz on the trial path $s_\gamma(t) = (1+x_*(t))\ell_\gamma(X_t)$ connects Section 3 directly to `M147`'s Cut-3 small-$K$ positive slope:
     $$\left.\frac{d\Lambda_{\text{bend}}}{dK}\right|_{K=0^+} = \frac{a\, c''(0)}{\sigma_{\text{bend}}^2} > 0 \iff c''(0) > 0.$$

### `E4` — Exact Failure Boundaries (Non-Uniformity in $(X, K)$ at the Pinched End & Separating Pinches!)
- **Prediction (`E4`):** Even though `main`'s proof is **valid** at fixed $X$ as $K \to 0^+$ (and extends smoothly to the pinched end of $\Sigma_{1,1}$ for **primitive rings only**, where $p(X)$ stays finite with $\Delta p_{\text{pinch - hex}} \approx -2.2$), we predict **two sharp non-uniformity breakdowns** at any fixed small $K > 0$:
  1. **Multi-covers near the pinched end ($\ell_1 \to 0$):** If powers $\gamma_1^m$ ($m \ge 1$) are included with weight $1$ (Section 1's literal crowd), $\sum_{m\ge 1} m\ell_1 e^{-m\ell_1} \sim 1/\ell_1$, so $p(X) \sim +2/\ell_1 \to +\infty$ (and with weight $1/m$, $\sum e^{-m\ell_1} \sim 1/\ell_1$ still makes $c(X)$ diverge!). At any fixed $K > 0$, once $\ell_1 \lesssim 2 a K / g$, $p(X)/g$ overtakes $1/(a K)$ and drives `main`'s $1/x_* = 1/(a K) + 1 - p/g$ **negative** — breaking the fixed-$X$ expansion before the pinched end is reached.
  2. **Separating pinch on closed genus $g \ge 2$:** As a separating geodesic shrinks ($\ell_1 \to 0$), the first nonzero Laplace eigenvalue $\lambda_1(X) \sim c\,\ell_1 \to 0$ collapses the spectral gap $1 - s_1 \sim c\,\ell_1 \to 0$, causing the quadratic remainder $i(\rho_x, \rho_x) \sim C_1 / (x + c\ell_1)^2$ to grow to $O(1/x^2)$ whenever $\ell_1 \lesssim K$ — breaking `main`'s $Q(x) = \frac{a g}{x^2} + \frac{2 a p}{x} + O(1)$ uniformly in the collar $\ell_1 \lesssim K$!

### `E5` — Overall Hostile Verdict
- If `E1`–`E3` hold and no hidden $1/x$ term appears in $i(\rho_x, \rho_x)$ on $\Sigma_{1,1}$ or the zero-cutoff Markov world, our verdict will be **honest and crisp**: `main`'s Section 3 proof **stands** (for fixed hyperbolic surfaces as $K \to 0^+$, and smoothly to the pinched end of $\Sigma_{1,1}$ for primitive rings only), backed by the exact Bonahon orthogonality proof $i(\hat{\mathcal{L}}_X, \rho_x) = 0$ — with the explicit boundaries of `E4` (non-uniformity for $\ell_1 \lesssim K$ under multi-covers or separating genus-$g \ge 2$ pinches, and dependence on $\mathcal{I} v_{-1} = a\ell$). If `E1` fails anywhere, we will report the exact failure and show Section 3 falls with it.
