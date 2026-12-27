# Card M156 — Hostile Audit Findings: Shared Crossings (Row 2482)

- **Seat:** `agy-exp` (`fam3-v1-high-02`), branch `agy/self-consistent-loop-2026-11-11`
- **Target audited:** `relays/claims/physical_crossing_source/PROOF.md` (and companion `EXPECT.md`, `SEAL.md`, `verify.py`) on `origin/audit/physical-bridge-2026-09-05`
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed & pushed at `3f1069a1d` before any code was written; unmodified)
- **Independent script & data:** [m156_hostile_crossing_source.py](m156_hostile_crossing_source.py), [results_m156.json](results_m156.json)
- **Plate data (`plate-data/1`, validated `seat_data_problems == []`):**
  - [plate_m156_sec5_convergence.json](plate_m156_sec5_convergence.json)
  - [plate_m156_sec5_bifurcation.json](plate_m156_sec5_bifurcation.json)
  - [plate_m156_sec6_crossover.json](plate_m156_sec6_crossover.json)
- **Scope:** Pure mathematics of crossing-weighted integer Gibbs ensembles and geodesic currents on closed hyperbolic surfaces. Zero measured numbers; `0 of 19`. Row 2512's $O(1)$ $\log Z_N$ formula in `B2111` is already verified on `main` and is not recomputed here.

---

## Executive Verdict

**`PROOF.md` STANDS on both named pressure points — Section 5 (fixed-$k$, large-$N$ $1/N$ coefficient) and Section 6 (primitive geodesic approximation and both period-representation obstructions) — as well as Sections 2–4 and Section 7.** Every core identity and theorem survived independent, zero-trust reconstruction from scratch without importing `verify.py`.

Our hostile audit also pins down **five sharp quantitative boundaries and qualifications** that were either uncomputed in `verify.py` or only sketched qualitatively in `PROOF.md`:

1. **Section 5 holds cleanly well beyond the displayed bound $k \max_i \sum_j I_{ij} < 1$,** and we prove an exact algebraic identity uniting the insertion derivation with the 3-term direct saddle expansion (cubic $-E'''$, Stirling $-\frac{1}{2}\log y_i$, and self-removal $+\frac{k}{2} d_i y_i$), while verifying the exact $-\frac{k}{2} H^{-1} d$ shift in $N(m - x)$ under the self-energy convention (`self_term = True`).
2. **Section 5 breaks down sharply outside its unique-minimum $H \succ 0$ hypothesis in two distinct ways:**
   - On the 2-simple-curve matrix $I_2 = \begin{pmatrix}0&1\\1&0\end{pmatrix}$, a pitchfork bifurcation occurs at $k_c = e$: right at $k = e$ ($\det H = 0$), $N R_N(a)$ diverges as $\Theta(N^{1/2})$; for $k > e$ (two equal global minima), $m_N$ converges to their symmetric midpoint (not a critical point of $E$) and $N R_N(a)$ diverges linearly as $\Theta(N)$.
   - On Section 4's 3-curve witness $I_3 = \begin{pmatrix}0&1&2\\1&0&1\\2&1&0\end{pmatrix}$, the symmetric branch $(x_1, x_2, x_1)$ stays locally stable ($H \succ 0$) and globally minimal for all $k > 0$, yet two asymmetric metastable local minima emerge by $k = 4$ with exponentially small energy gap $\Delta E \approx e^{-k}$ above the global minimum — causing finite-$N$ fluctuations to overshoot $r(a_1)$ by $35.4\times$ at $k = 5, N = 320$ until $N \Delta E \gg 1$.
3. **Section 6's primitive approximation $t_j c_j \to c$ holds constructively** on an explicit closed genus-2 hyperbolic surface $S_2$ (built by doubling an explicit Schottky one-holed torus $\Gamma_0 = \langle A, B \rangle \subset \mathrm{SL}_2(\mathbb{R})$), verified in 120-digit hyperbolic geometry for **both** a simple target $c = A$ (via simple primitives $c_j = A^j B$) and a non-simple primitive target $w = A B^2 A^{-1} B^{-1}$ ($i(w, w) = 2$, via primitives $w_j = w^j A$), including convergence of exact smooth $\Gamma_0$-invariant scalar periods $t_j \int_{c_j} p \, ds \to \int_c p \, ds$.
4. **Section 6's order-of-limits clause ("take the $1/N$ coefficient at each fixed probe before letting $j \to \infty$") is strictly essential:** the limits $N \to \infty$ and $j \to \infty$ do **not** commute. Along $c_j = A^j B$ on $I_3$ ($k = 0.4$), exact finite-$N$ ratios $N R_N(c_j)/r(c_j)$ for $N = 10, 20, 40, 80$ collapse onto one universal saddle-shift curve $\mathcal{G}(\alpha)$ of $\alpha = j/N$: $\mathcal{G}(\alpha) \to 1$ for $j \ll N$ (quadratic Section 5 regime), dropping across $j \sim N$, and decaying as $\Theta(N/j)$ for $j \gg N$ where $F_N(c_j)$ saturates at its exact finite ceiling $\log Z_N - N e^{-k/N}$ and $R_N(c_j)$ turns affine-linear.
5. **Minor convention note on `verify.py` and Section 2:** `verify.py` uses integer division `mat[i][i] // 2` for `self_term = True`, which is exact under Bonahon's geodesic-current normalization ($I_{ii} = 2 \times \text{self-crossings}$, always even) but would corrupt an algebraic odd-diagonal matrix unless exact half-integers $d_i/2$ are used. Also, the Exact Test's strict ceiling $F_N(c_j) \le \log Z_N - N e^{-k/N}$ (or $\le \log Z_N$) rules out even an additive constant $\beta$ per primitive orbit ($R_N(c) = \int_c p + \beta$), because that would force $F_N(c) = -\beta$ constant across all primitive $c$, which is directly refuted ($F_N(c_1) = 0.6718 \ne F_N(c_2) = 0.4078$ at $N = 80, k = 0.4$).

---

## 1. Section 5 Audit: Fixed-$k$, Large-$N$ First Coefficient (`N R_N(a)` and `N(m - x)`)

### 1.1 Exact Finite-$N$ Verification on $I_3$ (Inside and Outside the Displayed Bound)

For $I_3 = \begin{pmatrix}0&1&2\\1&0&1\\2&1&0\end{pmatrix}$, the eigenvalues are $\{-2, 1 - \sqrt{3}, 1 + \sqrt{3}\}$. `PROOF.md`'s displayed sufficient bound $k \max_i \sum_j I_{ij} < 1$ gives $k < 1/3$, while the sharp global-convexity bound on $(0, 1]^3$ is $k < 1/(-\lambda_{\min}(I_3)) = 1/2$.

Because $(I_3)_{22} = 0$, the sum over $n_2 \in \mathbb{Z}_{\ge 0}$ evaluates in closed form ($\sum_{n_2 \ge 0} \frac{N^{n_2}}{n_2!} e^{-k n_2 (n_1 + n_3 + a_2)/N} = \exp[N e^{-k(n_1 + n_3 + a_2)/N}]$), reducing the exact 3D sum to an exact 2D sum with zero $n_2$-truncation and certified relative tail bound $< 10^{-13}$ (independently cross-checked against brute-force 3D summation at $N = 10, k = 0.4$: $|\Delta \log Z| = 3.55 \times 10^{-15}$, $|\Delta m|_\infty = 3.33 \times 10^{-16}$, $|\Delta R|_\infty = 3.33 \times 10^{-15}$).

We tested all 3 internal rows $a_1, a_2, a_3$ and 3 external probe rows $(1,1,1), (3,0,1), (1,4,2)$ across $k \in \{0.2, 0.4, 1.0\}$ and $N \in \{20, 40, 80, 160, 320\}$:

| Coupling $k$ (regime) | $r(a_1)$ | $N = 20$ max rel err $N R_N$ | $N = 320$ max rel err $N R_N$ | $N \cdot (N R_N(a_1) - r(a_1))$ at $N=40 \to 320$ | $N = 320$ max abs err $N(m - x)$ | Saddle identity err |
|---|---:|---:|---:|---:|---:|---:|
| $0.2$ (inside $k < 1/3$) | $0.066588$ | $9.84 \times 10^{-3}$ | $6.21 \times 10^{-4}$ | $-0.00592 \to -0.00594$ | $8.00 \times 10^{-6}$ | $8.33 \times 10^{-17}$ |
| $0.4$ (between $1/3$ and $1/2$) | $0.224745$ | $2.19 \times 10^{-2}$ | $1.41 \times 10^{-3}$ | $-0.04325 \to -0.04344$ | $5.20 \times 10^{-5}$ | $1.67 \times 10^{-16}$ |
| $1.0$ (beyond $k < 1/2$, $H \succ 0$) | $1.158130$ | $9.01 \times 10^{-2}$ | $6.28 \times 10^{-3}$ | $-0.36817 \to -0.31084$ | $1.09 \times 10^{-3}$ | $5.55 \times 10^{-17}$ |

Every halving of $1/N$ halves the error cleanly, and $N \cdot (N R_N - r)$ stabilizes to an $O(1/N^2)$ constant.

### 1.2 Direct Saddle-Point Identity & Non-Simple Diagonal Shift (`self_term = False` vs. `True`)

Computing $N(m_i - x_i)$ directly from the Gaussian saddle expansion around $x$ (without using Section 2's insertion identity) combines three $O(1/\sqrt{N})$ log-weight perturbations in $v = \sqrt{N}(y - x)$: the cubic term $+\frac{1}{6\sqrt{N}} \sum_j v_j^3 / x_j^2$, the Stirling prefactor $-\frac{1}{2\sqrt{N}} \sum_j v_j / x_j$, and the self-removal prefactor $+\frac{k}{2\sqrt{N}} \sum_j d_j v_j$. Writing $C = H^{-1} = (X^{-1} + k I)^{-1}$ and using $k I = H - X^{-1}$ yields the exact matrix identity:
$$(k I) C (k I) = (H - X^{-1}) H^{-1} (H - X^{-1}) = k I - X^{-1} + X^{-1} C X^{-1},$$
whose diagonal divided by 2 is identically
$$\frac{k^2}{2} a_i H^{-1} a_i^T = \frac{1}{2}\!\left(\frac{C_{ii}}{x_i^2} - \frac{1}{x_i} + k d_i\right).$$
Hence the direct saddle expansion reproduces $H^{-1}(r(a_i))_i$ identically (verified to $\le 3.33 \times 10^{-16}$ across all 6 test matrices), and immediately proves that switching to `self_term = True` (removing $+\frac{k}{2} d \cdot y$) leaves $N R_N(a) \to r(a)$ **unchanged** at $O(1/N)$ while shifting $N(m - x)$ to $H^{-1}(r - \frac{k}{2} d)$.

Direct exact 2D summation up to $N = 400$ confirms both conventions on three non-simple catalogues (even geometric diagonal, asymmetric diagonal, and odd algebraic diagonal):

| Matrix $I$, $k$ | `self_term = False` $N(m - x)$ pred | $N = 400$ err ($N R_N$ rel / $N(m-x)$ abs) | `self_term = True` $N(m - x)$ pred | $N = 400$ err ($N R_N$ rel / $N(m-x)$ abs) |
|---|---|---|---|---|
| $\begin{pmatrix}2&2\\2&0\end{pmatrix}$, $0.5$ | $(0.080605,\; 0.054643)$ | $8.01 \times 10^{-4}$ / $5.65 \times 10^{-5}$ | $(-0.077422,\; 0.166175)$ | $1.41 \times 10^{-3}$ / $1.53 \times 10^{-4}$ |
| $\begin{pmatrix}2&1\\1&4\end{pmatrix}$, $0.6$ | $(0.051173,\; 0.097312)$ | $4.04 \times 10^{-4}$ / $3.91 \times 10^{-5}$ | $(-0.091056,\; -0.110290)$ | $6.10 \times 10^{-4}$ / $3.68 \times 10^{-5}$ |
| $\begin{pmatrix}1&1\\1&0\end{pmatrix}$, $0.7$ | $(0.058876,\; 0.038572)$ | $1.02 \times 10^{-3}$ / $1.75 \times 10^{-5}$ | $(-0.074948,\; 0.107443)$ | $8.77 \times 10^{-4}$ / $5.35 \times 10^{-5}$ |

### 1.3 Sharp Breakdown Map of Section 5 (Bifurcation on $I_2$ and Metastability on $I_3$)

Section 5 explicitly requires a unique global minimum $x$ with $H \succ 0$. Direct exact summation exhibits the exact failure modes outside that hypothesis:

1. **Pitchfork bifurcation on $I_2 = \begin{pmatrix}0&1\\1&0\end{pmatrix}$ at $k_c = e \approx 2.718282$** (see [plate_m156_sec5_bifurcation.json](plate_m156_sec5_bifurcation.json)):
   - **Subcritical ($k = 1.5$):** $H_{\min} = 0.5665 > 0$, $r(a_1) = 1.15064$; $N R_N(a_1)$ converges cleanly ($1.0345 \to 1.1434$ from $N = 20$ to $400$).
   - **Critical zero mode ($k = e$):** $H_{\min} = 0$, $H^{-1}$ does not exist; $N R_N(a_1)$ diverges as $\Theta(N^{1/2})$, with $N R_N / \sqrt{N} = 1.3117, 1.3255, 1.3361, 1.3441, 1.3499, 1.3515$ across $N = 20, 40, 80, 160, 320, 400$.
   - **Supercritical ($k = 3.5$ and $4.5$):** Two equal global minima $(0.8200, 0.0567)$ and $(0.0567, 0.8200)$ at $k = 3.5$ (and $(0.9353, 0.0149)$ at $k = 4.5$). By symmetry, $m_N$ converges to their midpoint $(0.4384, 0.4384)$ (not a critical point of $E$), $R_N(a_1) = \Theta(1)$ ($0.6965$ at $k = 3.5, N = 400$; $1.3883$ at $k = 4.5, N = 400$), and $N R_N(a_1)$ diverges linearly as $\Theta(N)$ ($278.6$ and $555.3$ at $N = 400$).
2. **Metastable asymmetric wells on $I_3$ at large $k$:**
   - The symmetric branch $(x_1, x_2, x_1)$ satisfies $H_{\min} > 0$ and remains the **unique global minimum** for all $k > 0$ (no pitchfork).
   - However, between $k = 3$ and $k = 4$, two strictly locally stable asymmetric minima appear near $(1, e^{-k}, e^{-2k})$ and $(e^{-2k}, e^{-k}, 1)$ with exponentially tiny energy gap above the symmetric global minimum: $\Delta E = 0.027981$ ($k = 4$), $0.008462$ ($k = 5$), $0.002781$ ($k = 6$), $0.000345$ ($k = 8$, matching $e^{-8} = 0.000335$).
   - Consequently, even though Section 5's asymptotic $N \to \infty$ limit still holds on $I_3$ at $k = 5$, finite-$N$ convergence is delayed until $N \Delta E \gg 1$: at $k = 5$, the ratio $N R_N(a_1) / r(a_1)$ rises across $3.93, 8.02, 15.65, 27.50, 35.44$ for $N = 20, 40, 80, 160, 320$ before the metastable weight $e^{-N \Delta E}$ turns over.

---

## 2. Section 6 Audit: Primitive Geodesic Approximation, Period Obstructions, and Order-of-Limits Non-Commutativity

### 2.1 Logical Audit & Constructive Hyperbolic Surface Witness for $t_j c_j \to c$

Every step of Section 6's abstract approximation proof holds: on a closed hyperbolic surface $S_g$, normalized geodesic currents $\mathcal{PC}(S_g)$ are compact, metrizable, and convex; $\hat{c}$ is non-isolated; Bonahon's theorem yields density of normalized primitive closed geodesics $\{\hat{\gamma}\}$ (powers absorb into normalization $\widehat{c_0^m} = \hat{c}_0$); distinctness $\hat{c}_j \ne \hat{c}$ automatically excludes both $c$ and its reversal $c^{-1}$ (geodesic currents are flip-invariant); proper discontinuity on a compact fundamental set yields finitely many primitive geodesics below any length bound, forcing $\ell(c_j) \to \infty$ and $t_j = \ell(c)/\ell(c_j) \downarrow 0$ with $t_j c_j \to c$.

To stress-test this constructively without relying solely on abstract density, we built an explicit hyperbolic one-holed torus $\Gamma_0 = \langle A, B \rangle \subset \mathrm{SL}_2(\mathbb{R})$ with orthogonal axes of lengths $\ell_A = 2.4$, $\ell_B = 2.8$, strictly disjoint Schottky isometric circles, and hyperbolic boundary cuff $\operatorname{tr}([A, B]) = -31.0518 < -2$ ($\ell_\partial = 6.8669$), which doubles across its boundary cuff to a **closed genus-2 hyperbolic surface $S_2$**. Pure 120-digit $\mathbb{H}^2$ endpoint-linking verified the exact catalogue intersection matrix $I_{\text{geom}} = \begin{pmatrix}0&1&2\\1&0&1\\2&1&0\end{pmatrix}$ for $(A, B, A B^2)$. Along each geodesic we integrated the explicit smooth non-constant $\Gamma_0$-invariant Poincaré-series scalar $p(z) = \sum_{\gamma \in \Gamma_0} \exp[-2 \cosh d_{\mathbb{H}^2}(z, \gamma z_0)]$ ($z_0 = 0.3 + 1.4 i$).

1. **Simple primitive target $c = A$** ($\ell_c = 2.4$, row $(0, 1, 2)$, period $\int_c p \, ds = 0.21545821$), approximated by **simple primitive** curves $c_j = A^j B$ (homology $(j, 1)$, $\gcd = 1$, verified $i(c_j, c_j) = 0$ and row $(1, j, 2j - 1)$ geometrically):
   - $j = 1$: $\ell_1 = 3.8548$, $t_1 = 0.62260$, $t_1 a(c_1) = (0.6226, 0.6226, 0.6226)$, $|t_1 \int_{c_1} p - \int_c p| = 1.07 \times 10^{-1}$.
   - $j = 8$: $\ell_8 = 20.7318$, $t_8 = 0.11576$, $t_8 a(c_8) = (0.1158, 0.9261, 1.7365)$, $|t_8 \int_{c_8} p - \int_c p| = 1.94 \times 10^{-2}$.
   - $j = 32$: $\ell_{32} = 78.3318$, $t_{32} = 0.03064$, $t_{32} a(c_{32}) = (0.0306, 0.9805, 1.9303)$, $|t_{32} \int_{c_{32}} p - \int_c p| = 5.13 \times 10^{-3}$.
2. **Non-simple primitive target $w = A B^2 A^{-1} B^{-1}$** (homology $(0, 1) \implies$ primitive; verified Bonahon self-intersection $i(w, w) = 2$, $\ell_w = 9.8526$, row $(1, 0, 1)$, period $\int_w p \, ds = 0.37468725$), approximated by **primitive** curves $w_j = w^j A$ (homology $(1, j) \implies \gcd = 1$):
   - $j = 1$: $\ell_1 = 12.4573$, $t_1 = 0.79091$, $t_1 a(w_1) = (0.7909, 0.7909, 2.3727)$, $|t_1 \int_{w_1} p - \int_w p| = 1.44 \times 10^{-1}$.
   - $j = 4$: $\ell_4 = 42.0150$, $t_4 = 0.23450$, $t_4 a(w_4) = (0.9380, 0.2345, 1.4070)$, $|t_4 \int_{w_4} p - \int_w p| = 4.26 \times 10^{-2}$.
   - $j = 12$: $\ell_{12} = 120.8356$, $t_{12} = 0.08154$, $t_{12} a(w_{12}) = (0.9784, 0.0815, 1.1415)$, $|t_{12} \int_{w_{12}} p - \int_w p| = 1.48 \times 10^{-2}$.

Both sequences converge cleanly as $O(1/j)$ in both intersection coordinates and smooth scalar periods.

### 2.2 Exact Test, Additive-Constant Robustness, First-Order Test, and Non-Commutativity Crossover

Evaluating the exact $I_3$ Gibbs ensemble ($k = 0.4$) along $c_j = A^j B$ across $N \in \{10, 20, 40, 80\}$ and $j = 1 \dots 4000$:

- **Exact Test (and saturation ceiling):** Because $a(c_j) = (1, j, 2j - 1)$ drives $n_2 = n_3 = 0$ as $j \to \infty$ while leaving species 1 tilted by $e^{-k n_1/N}$, $F_N(c_j) = -\log W_N(c_j)$ is strictly bounded above by its exact finite ceiling $F_{\text{ceil}}(N) = \log Z_N - N e^{-k/N} < \log Z_N$ (at $j = 4000$, $F_N(c_j)$ matches $F_{\text{ceil}}$ to $\le 1.1 \times 10^{-7}$ across all four $N$: e.g., at $N = 80$, $\log Z_{80} = 173.22772$, $F_{\text{ceil}} = 93.62672$, $F_{80}(c_{4000}) = 93.62672$). Therefore $t_j F_N(c_j) \to 0 = \operatorname{ess\,inf} X_c < F_N(c)$, producing the exact degree-1 rescaling discontinuity
  $$\lim_{j \to \infty} t_j R_N(c_j) - R_N(c) = F_N(c) > 0$$
  (at $N = 10, j = 4000$: $t_j R_j - R_c = 0.6551$ vs. $F_c = 0.6582$; at $N = 80, j = 4000$: $0.6483$ vs. $F_c = 0.6718$, with finite-$j$ residual $t_j F_{\text{ceil}} \approx 93.6/4000 = 0.0234$). Moreover, even allowing a constant additive offset $\beta$ per primitive orbit ($R_N(c) = \int_c p + \beta$) would force $F_N(c) = -\beta$ constant across all primitive $c$, which is directly refuted ($F_{80}(c_1) = 0.671847 \ne F_{80}(c_2) = 0.407825$).
- **First-Order Test (with geometry shift & finite-cutoff $L^\infty$ lower bound):** At $N \to \infty$ first, $t_j^2 r(c_j) \to r(c) = 0.224745 > 0$, and including the linear geometry correction $\delta_1(c_j) = r(c_j) - k a(c_j) \cdot H^{-1} r$ gives the identical limit $t_j^2 \delta_1(c_j) \to 0.224745$ ($0.22387$ and $0.22377$ at $j = 640$). Any continuous scalar $p$ reproducing $r(c_j)$ even on a finite cutoff $1 \le j \le J$ must satisfy $\|p\|_\infty \ge r(c_j)/\ell(c_j)$ (reaching $59.76$ by $j = 640$ and diverging linearly in $J$).
- **Non-Commutativity Crossover ($j/N$ collapse; see [plate_m156_sec6_crossover.json](plate_m156_sec6_crossover.json)):** Taking $j = \alpha N$ shifts the saddle point to $y(\alpha) = \arg\min_{y \ge 0}[E(y) + k \alpha a_1 \cdot y]$, defining the universal scaling function $\mathcal{G}(\alpha) = \bigl[k \alpha (a_1 \cdot x) - (E(y(\alpha)) + k \alpha a_1 \cdot y(\alpha) - E(x))\bigr] / (\alpha^2 r(a_1))$. Exact finite-$N$ lattice sums match $\mathcal{G}(\alpha)$ to 3 significant figures across two decades of $\alpha = j/N$:

| $\alpha = j/N$ | Universal saddle-shift $\mathcal{G}(\alpha)$ | Exact $N = 80$ ratio $N R_{80}(c_j)/r(c_j)$ | Large-$\alpha$ asymptote $\frac{k(a_1 \cdot x)}{r(a_1) \alpha}$ |
|---:|---:|---:|---:|
| $0.10$ | $0.97489$ | $0.97779$ | $29.98$ |
| $0.50$ | $0.88475$ | $0.88708$ | $6.00$ |
| $1.00$ | $0.79095$ | $0.79294$ | $3.00$ |
| $2.00$ | $0.64812$ | $0.64967$ | $1.50$ |
| $3.00$ | $0.54553$ | $0.54678$ | $1.00$ |
| $8.00$ | $0.29583$ | $0.29639$ | $0.375$ |

This proves quantitatively why Section 6's fixed-probe-before-$j$ limit order is indispensable: the $1/N$ quadratic expansion is **not** uniform in probe length once $j \gtrsim N$.

### 2.3 Section 6 Singular Counterexample

For $\mu = 0$ (prob $1 - \varepsilon^2$) and $\mu = \mathcal{L}/\varepsilon$ (prob $\varepsilon^2$), direct evaluation confirms $R_\varepsilon(c) = \varepsilon \ell(c) + \log[1 - \varepsilon^2(1 - e^{-\ell(c)/\varepsilon})]$: at $\varepsilon = 10^{-3}$, $R_\varepsilon(c)/\varepsilon$ matches $\ell(c) = 2.4$ to $1.00 \times 10^{-3}$ (linear $O(\varepsilon)$ scalar first coefficient $p \equiv 1$), while at every fixed $\varepsilon > 0$ the exact correction is non-additive with $F_\varepsilon(c) > 0$ and $\lim_{j\to\infty} t_j R_\varepsilon(c_j) - R_\varepsilon(c) = F_\varepsilon(c)$ (verified to $5.00 \times 10^{-9}$ at $\varepsilon = 10^{-3}$).

---

## 3. Completeness Checks: Sections 2–4 and Section 7

- **Section 2 (Exact rational insertion identities & `verify.py` even-diagonal note):** Exact `Fraction` summation through degree 7 on `I3_simple`, `I3_even_diag`, and `I3_odd_diag` yields `0` mismatches for both single and double insertions under both `self_term = False` and `self_term = True` when exact half-integers $d_i/2$ are used (whereas `verify.py` uses `mat[i][i] // 2`, valid only for Bonahon's even geodesic-current diagonal $I_{ii} = 2 \times \text{self-crossings}$). At small $k = 10^{-3}$ on $\begin{pmatrix}2&2\\2&0\end{pmatrix}$ ($N = 20$), `self_term = True` shifts the leading order of $m_0 - x_0$ from $O(k^2/N)$ down to $-k d_0/(2N) = -5 \times 10^{-5}$ (observed ratio $0.9901$).
- **Section 3 (Tilted cumulants & negative mixed entry):** On $I_3$ ($k = 0.6, N = 10$, $a_0 = (0, 1, 2)$), Gauss–Legendre quadrature matches $R(a_0) = \int_0^1 (1-t) \operatorname{Var}_{\pi_{ta_0}}(X_{a_0}) \, dt$ to $1.83 \times 10^{-15}$, double-lap excess matches $\log(W(2a_0)/W(a_0)^2)$ to machine precision, and the mixed entry $D_{e_1} D_{e_3} R(a_0) = \operatorname{Cov}_{\pi_{a_0}}(X_{e_1}, X_{e_3}) = -0.00851609$ (finite-difference agreement $3.29 \times 10^{-8}$) is explicitly **negative**, confirming Section 3's remark.
- **Section 7 (Infinite-list no-go vs. length-damped boundary):** The no-go proof for equal unit bare activity $z_c \equiv 1$ on all primitive geodesics of a closed surface is watertight: finite crossings against any finite filling curve family (e.g. a pants decomposition with seam transversals, or any filling pair) forces $\sum_c n_c < \infty$ almost surely on the countable space $\Omega_{\text{fin}}$, where the insertion ratio forces $\pi(0) > 0$ and $\pi(e_c) = N \pi(0) > 0$ for all infinitely many $c \in \mathcal{P}$, contradicting $\sum \pi = 1$. Contrasting with bare length-damped activity $z_c = e^{-\beta \ell(c)}$, by the Prime Geodesic Theorem ($\pi(L) \sim e^L / L$, topological entropy $h_{\text{top}} = 1$), $\beta > 1$ makes $\sum_{c \in \mathcal{P}} z_c < \infty$ and yields a well-defined infinite-list Gibbs measure with $Z_N \le \exp(N \sum_{c \in \mathcal{P}} z_c) < \infty$ (illustrated explicitly on the 660 enumerated unoriented primitive words of length $\le 8$ in $\Gamma_0$, where $\beta = 0$ grows without bound while $\beta = 1.2, 1.5$ converge rapidly to $0.10823$ and $0.04706$).
