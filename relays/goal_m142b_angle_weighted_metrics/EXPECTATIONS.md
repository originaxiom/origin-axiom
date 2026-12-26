# Pre-Registered Expectations — M142b / P-955: Angle-Weighted & Shared-Middle-Weighted Self-Consistent Crossing Metrics (0 of 19)

- **Status:** Proactive pure-mathematical campaign (`M142b / P-955`, bridging blind `Card M142` (`c55b17847`) with `B2106` Theorem 2, strictly data-free, **0 of 19**, zero physics vocabulary).
- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`.
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M142b`.

## The Question

In `M142` (`P-957`), weighting every crossing between rings $w$ and $u$ equally ($f = 1$) at the critical edge $\delta(\ell) = 1$ uniquely selects the exact hyperbolic lengths $\ell_{\text{mod}}(w) = 2\operatorname{arcosh}(\operatorname{tr}(M_w)/2)$ on $\mathcal{M} = \mathbb{H}^2 / \mathrm{PSL}_2(\mathbb{Z})$, with vanishing multiplier $c(s) \sim \frac{\pi^2}{6}(s - 1)$.

In `B2106` Theorem 2, every crossing $p \in w \cap u$ carries an exact unit-free crossing angle $\theta_p \in (0, \pi)$ with $\cos\theta_p = n / \sqrt{D(A) D(B)}$ and $\sin\theta_p = \sqrt{1 - \cos^2\theta_p}$; and in `B2106` Theorem 3, every crossing is coded combinatorially by `a W b` against `b W a` with a shared middle word $W$ of length $|W| \ge 0$ (where large $|W|$ corresponds to small/glancing angle $\theta_p \sim e^{-|W|}$ and $|W| = 0$ to transverse crossings).

**Two sharp questions:**
1. **Geometric angle weighting $f(\theta_p)$:** If each crossing $p \in w \cap u$ is weighted by $f(\theta_p) \in \{1,\; \sin\theta,\; \sin^2\theta,\; \cos^2\theta,\; |\cos\theta|,\; \cos\theta\}$, does $\ell_{\text{mod}}(w)$ remain an exact fixed point at the edge, and what is the exact closed-form residue constant $R_f = \lim_{s \to 1^+} c_f(s) / (s - 1)$?
2. **Purely combinatorial shared-middle weighting $\alpha^{|W|}$ (zero geometry put in!):** If each `a W b` vs `b W a` crossing is weighted purely by $\alpha^{|W|}$ ($\alpha \in \{0.0, 0.25, 0.5, 0.75, 1.0, 1.15, 1.3\}$) in the infinite-shift Markov-order-`K` transfer-operator fixed-point equation (`K = 1..5`), does $\alpha \neq 1$ collapse back to $\ell_{\text{mod}}(w)$ or generate a **genuine continuous 1-parameter family of non-modular self-consistent metrics $\ell_\alpha(w)$** — and where is the cusp / convergence threshold $\alpha_{\text{crit}}$?

## Pre-Registered Expectations (Before Code)

- **E1 (Exact Angle-Weight Universality Theorem on $\mathcal{M} = \mathbb{H}^2 / \mathrm{PSL}_2(\mathbb{Z})$):**
  - Because the Liouville flux of geodesics crossing any closed geodesic $w$ is uniform in arclength and isotropic in angle with density $\frac{1}{2}\sin\theta\, d\theta$, **every** non-negative angle weight $f(\theta)$ keeps $\ell_{\text{mod}}(w)$ as an **exact fixed point** at the edge $s \to 1^+$, changing only the vanishing prefactor constant by the exact ratio $R_f / R_1 = 2 / \int_0^\pi f(\theta)\sin\theta\, d\theta$:
    - $f(\theta) = 1$: $R_1 = \frac{\pi^2}{6} \approx 1.64493$ (ratio `1.00000`),
    - $f(\theta) = \sin\theta$: $R_{\sin} = \frac{2\pi}{3} \approx 2.09440$ (ratio $4/\pi \approx 1.27324$),
    - $f(\theta) = \sin^2\theta$: $R_{\sin^2} = \frac{\pi^2}{4} \approx 2.46740$ (ratio $3/2 = 1.50000$),
    - $f(\theta) = \cos^2\theta$: $R_{\cos^2} = \frac{\pi^2}{2} \approx 4.93480$ (ratio $3.00000$),
    - $f(\theta) = |\cos\theta|$: $R_{|\cos|} = \frac{\pi^2}{3} \approx 3.28987$ (ratio $2.00000$).
  - For the **signed weight** $f(\theta) = \cos\theta$, reversing `u -> back(u)` flips $\theta \mapsto \pi - \theta$ ($\cos\theta \mapsto -\cos\theta$), so the total signed crossing sum **cancels identically to `0`** for every ring $w$ (`< 1e-13`).

- **E2 (Non-Modular Fixed-Point Family Under Combinatorial $|W|$-Weighting $\alpha^{|W|}$):**
  - Unlike geometric $f(\theta)$ (which preserves $\mathrm{PSL}_2(\mathbb{R})$ Möbius invariance), weighting by $\alpha^{|W|}$ breaks Möbius invariance of the Farey coding.
  - **Prediction:** For every $\alpha \in [0, 1]$, the zero-geometry-input Markov transfer-operator fixed point (`K = 1..5`) exists, is **unique and globally attracting** (uniform vs `100:1` asymmetric starts agree to `< 1e-9`), and **continuously deforms all size ratios away from modular hyperbolic lengths**!
  - At $\alpha = 0$ (counting ONLY $|W| = 0$ immediate `lr`/`rl` crossings — pure local neighbor transitions!), the fixed point becomes exact already at $K = 1$ (finite-range Markov!) with `phi(l^2) > 0` (the logarithmic cusp disappears into a linear tail!).
  - For $\alpha > 1$ (upweighting long shared middles $|W|$), we expect the operator to encounter a sharp **critical divergence threshold $\alpha_{\text{crit}} > 1$** where the tail series $\sum_{|W|} \alpha^{|W|} \mu(b W a)$ ceases to converge at finite $K$ (and as $K \to \infty$, because the modular cusp has $\mu(r l^k l) \sim 1/k^2$, we predict $\alpha_{\text{crit}}(K) \to 1^+$ as $K \to \infty$!).

- **E3 (Exact `B2106` Cross-Check on Modular Rings up to $L \le 10.5$):**
  - Across all `3,668` primitive modular rings with $\ell_{\text{mod}}(u) \le 10.5$, every single crossing satisfies $\sin^2\theta + \cos^2\theta = 1$ to `< 1e-15`, the signed $\cos\theta$ sum is identically `0` (`< 1e-14`), and the empirical ratios $S_1 / S_f$ match $\{1,\; 4/\pi,\; 3/2,\; 3,\; 2\}$ within finite-$L$ cutoff error (`< 2%`) while exact Liouville-angle integration matches to `< 1e-12`.

- **E4 (Strict Scope):** Strictly `0 of 19`, zero physics vocabulary, zero hard-coded literal proof flags.
