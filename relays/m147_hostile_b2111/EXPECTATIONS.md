# Pre-Registered Expectations — Card M147 (Hostile Reading of B2111, P-963, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M147` (hostile reading of `B2111`, `P-963`, strictly data-free, **0 of 19**; zero physics vocabulary; goal: try to break `B2111` and make a bend hold!).
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M147`.

---

## Pre-Registered Analysis & Predictions for Questions 1–6 (Before Code)

### Q1 — Section 1: Is it so? What is in `B2107` that is not in Section 1's crowd?
- **What holds:** Stationarity of $E(n) = \sum_c n_c(\ln n_c - 1) + \frac{K}{2}\sum_{c,c'} I(c, c')\, n_c\, n_{c'}$ indeed yields $s_c = K \sum_{c'} I(c, c') e^{-s_{c'}}$, its Hessian in $s$-coordinates is exact $\delta^2 E = \langle \delta s, (I - DF)\,\delta s \rangle_n$ (so $\Lambda_{\text{bend}} > 1 \iff \delta^2 E < 0$, local maximum/saddle along bendings), and small steps $\Delta s = d(F(s) - s)$ strictly decrease $E$ ($\Delta E = -d\sum_c n_c (F(s)_c - s_c)^2 \le 0$).
- **What is in `B2107` that is NOT in Section 1's crowd (4 structural gaps):**
  1. **The critical-edge limit $K \to 0^+$ ($\delta = 1$):** At any finite $K > 0$, Section 1's rest sizes are strictly sub-critical ($\delta < 1$) and are **not** hyperbolic lengths of any constant-curvature surface (deforming all length ratios away from `B2107`); conversely, as $K \to 0^+$, $E_{\text{stat}} \to -\infty$ diverges and requires an external subtraction.
  2. **Primitive rings vs. multi-cover multiplicities:** Treating every power $c^m$ as an unweighted independent species in $E$ differs from the $1/m$-weighted trace-formula / walk-sum measure used in `bent.py`'s $(I - W)^{-1}$ — a distinction that is harmless at $s \gg 1$ but becomes **divergent** when a simple ring shrinks to $s \to 0$ ($\sum_{m\ge 1} e^{-ms} \sim 1/s$ vs. $e^{-s} \sim 1$).
  3. **The crossing matrix $I(c, c')$ itself** (encoding the surface topology and cyclic letter crossings).
  4. **The bare-count weight $\alpha = 1$** (no shared-middle weighting, row `2398`), since the identical free energy $E$ works for any symmetric matrix $I_\alpha(c, c')$, yet only $\alpha = 1$ produces a surface metric.

### Q2 — Small prices: Comparing all three cuts (`bent.py` dead runs, `sm2` finite ring list, and our third cut: NO dead runs + exact Markov tail)
- **Setup:** On the 3-edge bendable cover of `bent.py`, compare all three cuts across $K \in \{0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 3.0, 5.0, 10.0, 30.0\}$ and $m \in \{2, 3, 4, 5\}$:
  - **Cut 1 (`bent.py`):** kills pure runs `l^{m+1}, r^{m+1}` (`w[:, dead] = 0`) and truncates crossing middle length at $m - 1$.
  - **Cut 2 (`sm2`-style ring list):** exact primitive rings on the 3-edge cover up to word length $L_{\max} \in \{6, 7, 8, 9\}$ (exact $I(c, c')$, no middle-length cut).
  - **Cut 3 (Ours — zero dead runs + exact infinite shared-middle tail `(I - A)^{-1} B`):** keeps **all** pure runs `l^\infty, r^\infty` alive (which is automatically sub-critical $\rho(W) < 1$ at every finite $K > 0$!), testing **both** un-frozen $DF_m$ and true ring-level frozen-$P_+$ $DF_m^{\text{ring}}$ (eliminating the `M143` $P_+$ projection artifact!).
- **Pre-registered prediction (`E2`):**
  - Cut 2 (finite ring list) holds the bend ($\Lambda_{\text{bend}} < 1$) at small $K$ (`K <= 2`) solely as a **truncation artifact** because a finite ring list has $\lim_{K\to 0^+} \Lambda_{\text{bend}}(K) < 1$ (it misses the $\delta \to 1$ critical divergence), with the crossover $K_c(L_{\max}) \to 0$ as $L_{\max}$ grows.
  - Cut 1 (`bent.py`) pulls $\Lambda_{\text{bend}}$ **upward** (overshooting the true $m \to \infty$ limit: `1.96 -> 1.94`, `1.63 -> 1.59`, `1.35 -> 1.34` as $m$ grows).
  - **Decisive test on Cut 3 (our no-dead-run exact-tail cut, especially with frozen $P_+$):** Track $\Lambda_{\text{bend}}^{(m)}(K)$ down to $K = 0.05$ across $m = 2..5$. We predict that as $m$ grows, $\Lambda_{\text{bend}}(K)$ stays **strictly $> 1$** for moderate and large $K$ (`K >= 1`), and approaches $1^+$ from **above** as $K \to 0^+$ — **explicit falsification condition:** if Cut 3 with frozen $P_+$ converges to $\Lambda_{\text{bend}}(K) < 1$ at small $K$ (e.g. $K \in [0.05, 1.0]$) as $m$ increases from `3` to `5`, then `B2111` is **REFUTED** at small prices and the bend DOES hold!

### Q3 — Section 3 omits $-\frac{1}{2}\sum s_c e^{-s_c}$ AND "what the other rings do in answer": Does that matter to the order?
- **Exact identity at rest:** $E_{\text{stat}} = -\sum_c e^{-s_c} - \frac{1}{2}\sum_c s_c e^{-s_c}$.
- **Pre-registered finding (`E3`):** `B2111` Section 3's claim that $E_{\text{stat}} = \text{const} - C$ up to shape-independent terms omits **three** $O(1)$ shape-dependent contributions of the **same $O(1)$ order** as $-C$:
  1. the $-\frac{1}{2}\sum s_c e^{-s_c}$ term (whose shape-dependent $O(1)$ part is $+\frac{1}{2} c_1(t)$),
  2. the finite intersection remainder $+\frac{K}{2}\sum_c R_t(c) e^{-\sigma\ell_t(c)}$ ($O(\varepsilon)\cdot O(1/\varepsilon) = O(1)$),
  3. the quadratic relaxation energy $-\frac{1}{2}\langle \delta s_t, (I - DF)\,\delta s_t \rangle_n$ from *"what the other rings do in answer"* ($O(\varepsilon^2)\cdot O(1/\varepsilon^2) = O(1)$).
- **Sharp numerical test:** Compare $-C$ vs. full $-\sum(1 + s/2)e^{-s}$ on $\Sigma_{1,1}$ across shapes `(0,0,0)` to `(4,-4,0)` and the pinched end, AND compute the **exact** stationary $E_{\text{stat}}(K)$ on the 3-edge cover WITH all rings answering (`bent.py` & Cut 3) along the bending trajectory from the symmetric point to the pinched end! We predict that the omitted $O(1)$ terms **change the numerical gap substantially**, while **keeping the qualitative ordering** (symmetric shape highest, pinched end lowest) — and we will report honestly if the ordering reverses anywhere!

### Q4 — Is there a surface, a price, or an even shape at which a bend stays?
- **Pre-registered prediction (`E4`):**
  - Across all positive prices $K > 0$ on the uncut bare-crossing rule, we predict **no** interior hyperbolic shape on $\Sigma_{1,1}$ (hexagonal is an index-2 maximum of $E$, square is an index-1 saddle), on the 3-edge cover, or on closed genus $g = 2$ (Bolza maximizes the systole, so it is likewise a local minimum of $C$ / local maximum of $E$) can stably hold a bend — **unless** Cut 3 uncovers a genuine small-$K$ window $\Lambda_{\text{bend}}(K) < 1$!
  - We also explicitly test whether **any** bare single-ring cost $c_0 > 0$ (chemical potential, $s_c = c_0 + K\sum I n$, which is *outside* Section 1's "nothing else costs anything") can stabilize a bend, pinning down the exact boundary of where a bend fails vs. holds.

### Q5 — Jostling (whole-number ring counts $N_c \in \mathbb{Z}_{\ge 0}$): Does the end still win?
- **Pre-registered prediction (`E5`):** **SPLIT VERDICT BY REGIME AND MULTIPLICITY!**
  1. **Large $K$ ($K \gtrsim 3$, exact discrete Gibbs sum $Z = \sum_{N_c \in \mathbb{Z}_{\ge 0}} (\prod \frac{1}{N_c!}) e^{-\frac{K}{2}\sum I N N'}$):** **YES, pinched configurations win overwhelmingly** (every crossing pair is suppressed by $e^{-K I} \ll 1$, concentrating $> 95\%$ of the Gibbs weight onto non-crossing single-sector multicurves — though jumping symmetrically between the 3 equivalent ends in finite volume).
  2. **Small $K \to 0^+$ (`B2111` Section 3 regime):**
     - **With primitive rings only (as in `which_shape.py`):** **NO — the pinched end does NOT win under jostling!** Because $\Delta E \approx -1.02$ is only finite $O(1)$ (`e^{1.02} \approx 2.77x` weight boost) while the Weil–Petersson measure near the pinched collar vanishes as $\ell_1 d\ell_1 \to 0$, the integral $\int_0^\varepsilon e^{1.02} \ell_1 d\ell_1 \to 0$ is negligible: the jostling crowd stays overwhelmingly in the **bulk** of moduli space!
     - **With both orientations of all multi-covers $\gamma_1^m$ ($m \ge 1$) included:** $\Delta E \sim -2\ln(1/\ell_1) \implies e^{-\Delta E} \sim 1/\ell_1^2$, whose Weil–Petersson integral $\int_0^\varepsilon \frac{1}{\ell_1^2} \cdot \ell_1 d\ell_1 = \int_0^\varepsilon \frac{d\ell_1}{\ell_1} = +\infty$ **diverges logarithmically**, so the pinched end **DOES** win even under jostling!

### Q6 — One-sentence verdict
Will be written strictly from the computed outcomes of E1–E5.
