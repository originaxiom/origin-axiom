# SCOPE CARD — Locked Roadmap Step 5 Scale Joint Audit: Does the Measure `C01` Play the Cusp Depth `B1945`'s Part on Frame C? (with `B1992` Type Constraint & `C09` Tree-Level Scale, 0 of 19)

- **Seat:** `agy-002` (`fam3-v1-high-03`, branch `agy-002/verify`)
- **Date:** 2026-12-01
- **Protocol boundary:** Strictly `0 of 19` (zero Standard Model targets, zero identifications, Rungs 1–3 only).
- **Locked Roadmap bearing (`M82`, `docs/THE_ROADMAP_2026-12-01.md`, `P-887`):** Directly executes **Step 5 ("The joint audit, the scale first")**:
  > *"for frame C at one point, the depth (`B1945`, under `B1992`'s type constraint); for frame C on the whole, the measure `C01`, which plays the depth's part there (a conjecture; `C09`, the tree-level scale, is another joint). For each joint, the candidate principle and what it would remove."*

## 1. Exact Mathematical Questions Tested (Zero RNG, Zero SM Values)
Using live, exact, 25-digit branch-free `mpmath` evaluations of Frame C's 24-point averaged singular-value ratios $\bar{r}_2(\tau), \bar{r}_1(\tau)$ (`up-S` and `down-S`) and 24-point Hermitian Gramians $\bar{G}(\tau) = \frac{1}{24} \sum_{(a,b)} Y(\tau; a, b)^\dagger Y(\tau; a, b)$ on $\mathcal{F} = \mathrm{SL}(2, \mathbb{Z}) \backslash \mathbb{H}$:

1. **Live Frame C `B1945` Calibration, `C09` Scale Orthogonality & `B1992` Type Constraint:**
   - Verify exact `(-a, -b) <-> (a, b)` 12-pair symmetry of Frame C's 24 order-5 points (`max_diff < 1e-20`).
   - Verify live 24-point averaged cusp decay slopes at $y = 12..16$: `up-S = (1/10, 1/2)` and `down-S = (1/5, 11/20)` to `< 5e-4`, strict compact-core positivity on $K = \{y \le 2\}$, and full-rank PSD Gramian interior floor $\lambda_{\min}(\bar{G}) > 0$.
   - Verify exact `C09` rescaling invariance $Y_f \mapsto \lambda Y_f$ (leaves all ratios invariant to `< 1e-22`), establishing that neither `B1945` depth nor `C01` measure selects a dimensionful UV/IR matching ratio or turns off RG running (`C09` stays a separate open joint).
   - Record `B1992`'s algebraic-vs-transcendental type constraint: any algebraic depth $y \neq 0$ yields transcendental $\varepsilon = e^{-\pi y}$.

2. **Exact Test of the Step 5 Conjecture ("Does `C01` Play `B1945` Depth's Part?") Across Five Deterministic Measure / Readout Regimes:**
   - **Regime A — Exhaustive Deterministic Length-10 `C01` Lyndon Geodesics (`106` classes, `1,022` words, zero RNG):** Evaluate uniform `C01` ($p = 1/2$) and biased `LR` Bernoulli weights ($p \in \{1/2, 1/4, 1/8\}$). Measure exact $\langle y \rangle$, interior mass $m(y \le 2)$, linear averages $\langle \bar{r}_i \rangle$, and geometric averages $\exp\langle \ln \bar{r}_i \rangle$.
   - **Regime B — Exact Periodic Cusp-Excursion Geodesics $w_n = L R^n$ ($n \in \{1, 2, 4, 8, 16, 32, 64, 128, 256\}$):** Verify the exact hyperbolic cusp-turnaround law $\Delta s(y \le Y_0; L R^n) \to 2 \ln Y_0$ (`2 ln 2 = 1.3863...` at $Y_0 = 2$), proving that while $\langle y \rangle_{L R^n} \sim \frac{\pi n}{4 \ln n} \to \infty$, the linear-average ratio $\langle \bar{r}_1 \rangle / \langle \bar{r}_2 \rangle$ **freezes at a strictly positive $O(1)$ constant** (disagreeing with `B1945` at $y = \langle y \rangle_{256}$ by $> 10^{35}\times$!), whereas the geometric (log) average ratio $\langle \ln \bar{r}_1 \rangle / \langle \ln \bar{r}_2 \rangle$ converges to `B1945`'s exact $k_1/k_2 \in \{5, 11/4\}$.
   - **Regime C — Hyperbolic Area Family $d\mu_\alpha = Z(\alpha)^{-1} y^{-\alpha} dx\,dy$ ($\alpha > 1$):**
     * Canonical Liouville ($\alpha = 2$): $Z(2) = \pi/3$, $m(y \le 2) = 1 - 3/(2\pi)$, linear average is $O(1)$, and $\langle y \rangle_{\mathrm{Liou}} = +\infty$ ($\int dy/y$ divergence), forcing geometric average $\exp\langle \ln \bar{r}_i \rangle_{\mathrm{Liou}} = 0$ identically.
     * Cusp-tilted limit ($\alpha \to 1^+$): both linear averages scale identically as $(\alpha - 1)^1$, freezing $\langle \bar{r}_1 \rangle_\alpha / \langle \bar{r}_2 \rangle_\alpha \to I_1 / I_2 = O(1)$ (universal scale-invariant $dy/y$ turnaround ratio!).
     * Finite-mean limit ($\alpha \to 2^+$): $\langle y \rangle_\alpha \sim \frac{3}{\pi(\alpha - 2)} \to \infty$, so geometric (log) average recovers `B1945`'s exact $k_1/k_2$ at **1-for-1 continuous joint conservation ($y \leftrightarrow \alpha$, `0` joints removed)**.
   - **Regime D — Cusp-Supported Horocycle Cutoff $d\mu_Y = Y\,\mathbf{1}_{y \ge Y}\,y^{-2}\,dx\,dy$ ($Y \in \{2, 4, 8, 12, 16\}$):** Evacuating the interior ($m_K = 0$) restores exact `B1945` exponential decay in the linear average — strictly because $Y$ re-introduces the cusp depth joint inside the measure (`0` joints removed).
   - **Regime E — PSD Gramian Matrix Averaging $\langle \bar{G} \rangle_\mu$:** Proves on live Frame C that averaging the Hermitian Gramian $\bar{G}(\tau)$ over $w_n = L R^n$ ($n \to \infty$) or $d\mu_\alpha$ ($\alpha \to 1^+$) freezes **both** singular-value ratios $r_2$ and $r_1$ at strictly positive $O(1)$ constants (Weyl PSD interior dominance).

## 2. Falsification Criteria
Any deviation from `B1945` slopes `(1/10, 1/2)` / `(1/5, 11/20)` beyond `1e-3`, any failure of `12`-pair inversion symmetry (`> 1e-20`) or `C09` scaling invariance (`> 1e-20`), any failure of $\Delta s(y \le 2; L R^{256})$ to match $2 \ln 2$ within `3%`, any failure of linear-average ratio freezing on `L R^n` or $\alpha \to 1^+$ or PSD Gramian freezing, any failure of geometric-average convergence to $k_1/k_2$ on `L R^n` / $\alpha \to 2^+$ or linear recovery on $y \ge Y$, any AST float literal, or failure of the `--control` interior-zeroing fault to exit `1` with zero stderr.
