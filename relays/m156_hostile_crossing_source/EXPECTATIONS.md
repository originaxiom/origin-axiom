# Card M156 — Pre-Registered Hostile Audit Expectations (Shared Crossings, Row 2482)

- **Seat:** `agy-exp` (`fam3-v1-high-02`), branch `agy/self-consistent-loop-2026-11-11`
- **Target:** `relays/claims/physical_crossing_source/PROOF.md` (and `verify.py`, `SEAL.md`, `EXPECT.md`) on `origin/audit/physical-bridge-2026-09-05`
- **Base `origin/main`:** `79740bb91` (`M156`, row 2482; row 2512 dated note in `B2111` already verified on `main` and NOT recomputed as an end in itself)
- **Scope & Guardrails:** Pure mathematics of finite and infinite crossing-weighted integer Gibbs ensembles and geodesic currents on closed hyperbolic surfaces. Zero measured numbers; `0 of 19`; strict independent zero-trust reconstruction from scratch (never calling the producer script `verify.py`).
- **Timestamp:** Pre-registered, committed, and pushed BEFORE writing or executing any audit code.

---

## 1. Summary of Target Claims Under Hostile Audit

`PROOF.md` analyzes a finite-catalogue integer Gibbs law with symmetric nonnegative crossing matrix $I$ (diagonal $d_i = I_{ii}$), coupling $k > 0$, and scale $N > 0$:
$$\pi_N(n) = Z_N^{-1} \frac{N^{\sum_i n_i}}{\prod_i n_i!} \exp\!\left[-\frac{k}{2N}(n^T I n - d \cdot n)\right],$$
with probe cost $X_a = \frac{k}{N} a \cdot n$, Laplace factor $W_N(a) = \mathbb{E}_{\pi_N}[e^{-X_a}]$, cumulant excess $R_N(a) = \log W_N(a) + \mathbb{E}_{\pi_N}[X_a]$, and mean density $m = \mathbb{E}_{\pi_N}[n/N]$ satisfying $\log m_i + k(Im)_i = R_N(a_i)$.

The card specifically directs hostile inspection to:
1. **Section 5:** The fixed-$k$, large-$N$ first fluctuation coefficient
   $$N R_N(a) \longrightarrow r(a) = \frac{k^2}{2} a H^{-1} a^T, \qquad N(m - x) \longrightarrow H^{-1}(r(a_i))_i,$$
   where $x$ minimizes $E(x) = \sum_i x_i(\log x_i - 1) + \frac{k}{2} x^T I x$ with Hessian $H = \operatorname{diag}(1/x) + k I$.
2. **Section 6:** The primitive geodesic approximation $t_j c_j \to c$ ($t_j \downarrow 0$, $c_j$ primitive) on a closed hyperbolic surface, and its two period-representation obstructions (the **Exact Test** and the **First-Order Test**), plus the order-of-limits condition and singular counterexample.

We also audit Sections 2–4 and 7 for algebraic edge cases, hidden convention assumptions, and exact boundaries of validity.

---

## 2. Pre-Registered Hostile Tests & Predictions

### A. Section 5 — Fixed-$k$, Large-$N$ First Coefficient (`N R_N(a)` and `N(m - x)`)

1. **Test 5.1 (Direct Exact Summation on the 3-Curve Witness $I_3$, Inside and Outside the Displayed Bound):**
   - For $I_3 = \begin{pmatrix}0&1&2\\1&0&1\\2&1&0\end{pmatrix}$, `PROOF.md`'s displayed sufficient convexity bound $k \max_i \sum_j I_{ij} < 1$ is $k < 1/3$, while the sharp global-convexity bound on $(0,1]^3$ is $k < 1/(-\lambda_{\min}(I_3)) = 1/2$.
   - We will compute exact finite-$N$ expectations $m_N$, $R_N(a)$, $N R_N(a)$, and $N(m_N - x)$ by direct lattice summation (truncated with certified tail $< 10^{-14}$) across $k \in \{0.2, 0.4, 1.0\}$ and increasing $N$, for both internal rows $a_1, a_2, a_3$ and external probe rows (e.g., $(1,1,1)$, $(3,0,1)$, $(1,4,2)$).
   - **Prediction:** Both $N R_N(a) \to r(a)$ and $N(m_N - x) \to H^{-1}(r(a_i))_i$ HOLD at all three couplings (including $k = 0.4$ and $k = 1.0$, beyond the displayed bound), with remainder $O(1/N)$ (i.e., $N(N R_N(a) - r(a))$ and $N(N(m_N - x) - H^{-1} r)$ stabilize to finite constants).

2. **Test 5.2 (Non-Simple Catalogues $d_i > 0$: Self-Energy Convention & Direct Saddle-Point Identity):**
   - Test 2-species catalogues with nonzero diagonal: even-diagonal geometric witness $I = \begin{pmatrix}2&2\\2&0\end{pmatrix}$ and asymmetric $I = \begin{pmatrix}2&1\\1&4\end{pmatrix}$, plus odd-diagonal algebraic matrix $I = \begin{pmatrix}1&1\\1&0\end{pmatrix}$, under BOTH `self_term = False` ($n^T I n - d \cdot n$) and `self_term = True` ($n^T I n$), up to $N = 400$.
   - **Prediction:**
     - Under `self_term = False`, $N R_N(a) \to r(a)$ and $N(m_N - x) \to H^{-1} r$ HOLD with $O(1/N)$ remainder.
     - Under `self_term = True`, $N R_N(a) \to r(a)$ is UNCHANGED at $O(1/N)$, whereas $N(m_N - x)$ SHIFTS to $H^{-1}(r - \frac{k}{2} d)$ (and at small $k$, shifts the leading order of $m_N - x$ from $O(k^2/N)$ down to $O(k/N)$).
     - The direct saddle-point expansion (combining cubic $-E'''(x)$, Stirling $-\frac{1}{2}\log y_j$, and self-removal $+\frac{k}{2} d_j y_j$) satisfies the exact matrix identity
       $$\frac{1}{2}\!\left(\frac{(H^{-1})_{ii}}{x_i^2} - \frac{1}{x_i} + k d_i\right) = \frac{k^2}{2}(I H^{-1} I)_{ii}$$
       to $< 10^{-13}$ on every positive-definite test matrix.
     - We also note that `verify.py` uses integer division `mat[i][i] // 2` for `self_term = True`, which is exact for Bonahon's geodesic-current normalization ($I_{ii} = 2 \times \text{self-crossings}$, always even) but silently corrupts odd-diagonal algebraic matrices unless exact half-integers $d_i/2$ are used.

3. **Test 5.3 (Exact Breakdown Map of Section 5: Bifurcation, Zero Mode, Competing Minima, and Metastability):**
   - Map the stationary points and Hessian spectra of $E(x)$ as a function of $k > 0$ on BOTH $I_2 = \begin{pmatrix}0&1\\1&0\end{pmatrix}$ and $I_3 = \begin{pmatrix}0&1&2\\1&0&1\\2&1&0\end{pmatrix}$.
   - **Prediction:**
     - On $I_2$: exact pitchfork bifurcation at $k_c = e$. For $k < e$, Section 5 holds ($r(a) \propto (e - k)^{-1}$ as $k \uparrow e$). Right at $k = e$ ($\det H = 0$), $N R_N(a)$ diverges as $\Theta(N^{1/2})$. For $k > e$ (two equal global minima $x^{(1)} \ne x^{(2)}$), $m_N$ converges to their symmetric midpoint (not a critical point of $E$) and $R_N(a) = \Theta(1)$, so $N R_N(a)$ diverges linearly as $\Theta(N)$.
     - On $I_3$: the symmetric branch $(x_1, x_2, x_1)$ remains locally stable ($H \succ 0$) and globally minimal for ALL $k > 0$, while at sufficiently large $k$ two asymmetric metastable local minima emerge near $(1, 0, 0)$ and $(0, 0, 1)$ with exponentially small energy gap $\Delta E \approx e^{-k}$ above the symmetric global minimum near $(0, 1, 0)$ — delaying asymptotic convergence of $N R_N$ until $N \gg e^k$.

---

### B. Section 6 — Primitive Geodesic Approximation, Period Obstructions, and Order-of-Limits Non-Commutativity

4. **Test 6.1 (Constructive Hyperbolic Surface Witness for $t_j c_j \to c$):**
   - Construct an explicit hyperbolic one-holed torus $\Gamma_0 = \langle A, B \rangle \subset \mathrm{PSL}_2(\mathbb{R})$ with geodesic boundary $\operatorname{tr}([A, B]) < -2$, which doubles across its boundary cuff to a closed genus-2 hyperbolic surface $S_2$.
   - Construct two explicit primitive sequences:
     1. Simple primitive sequence $c_j = A^j B$ approaching the simple target $c = A$.
     2. Non-simple primitive sequence $w_j = w^j A$ approaching a non-simple primitive target $w$ (with primitive homology class so $w$ and $w_j$ are guaranteed primitive in $\pi_1(S_2)$).
   - Compute exact hyperbolic lengths $\ell(c_j) = 2 \operatorname{arccosh}(|\operatorname{tr}(M_j)|/2)$, exact intersection numbers via endpoint linking on $\partial \mathbb{H}^2$ (and homology/word formulas), and exact geodesic period integrals $\int_{c_j} p \, ds$ of an explicit non-constant smooth $\Gamma_0$-invariant scalar function $p$ on the compact core of $S_2$.
   - **Prediction:** Section 6's approximation claim HOLDS constructively for both simple and non-simple primitive targets: $t_j = \ell(c)/\ell(c_j) \downarrow 0$ ($\sim 1/j$), $t_j i(c_j, \gamma_m) \to i(c, \gamma_m)$, and $t_j \int_{c_j} p \, ds \to \int_c p \, ds$ with error $O(1/j)$. Note also that geodesic currents are unoriented (flip-invariant), so distinctness of $\hat{c}_j$ automatically excludes both $c$ and $c^{-1}$.

5. **Test 6.2 (Exact Test, Additive-Constant Robustness, First-Order Test, and Non-Commutativity of $N \to \infty$ vs. $j \to \infty$):**
   - Evaluate $F_N(c_j) = -\log W_N(c_j)$, $\mathbb{E}[X_{c_j}]$, $R_N(c_j)$, and $r(c_j)$ along the explicit simple primitive sequence $c_j = A^j B$ (crossing row $a(c_j) = (1, j, 2j - 1)$ on $I_3$) at fixed $k = 0.4$ across $N \in \{10, 20, 40, 80\}$ and $j = 1, \dots, 200$.
   - **Prediction:**
     - **Exact Test holds quantitatively:** Because $\pi_N(0) = Z_N^{-1} > 0$, $F_N(c_j)$ increases monotonically and is strictly bounded above by $\log Z_N$, so $t_j F_N(c_j) \to 0 = \operatorname{ess\,inf} X_c < F_N(c)$ and $\lim_{j \to \infty} t_j R_N(c_j) - R_N(c) = F_N(c) > 0$. This also rules out a constant additive offset $\beta$ per primitive orbit ($R_N(c) = \int_c p + \beta$), which would force $F_N(c) = -\beta$ constant across all $c$.
     - **First-Order Test holds quantitatively:** $t_j^2 r(c_j) \to r(c) > 0$, and adding the linear geometry shift $-k a(c_j) \cdot H^{-1} r$ leaves $t_j^2 \delta_1(c_j) \to r(c) > 0$ unchanged. Any continuous scalar $p$ matching $r(c_j)$ even on a finite cutoff $1 \le j \le J$ must satisfy $\|p\|_\infty \ge r(c_j)/\ell(c_j) \sim \frac{r(c)}{\ell(c)} j \to \infty$.
     - **Non-commutativity crossover:** The two limits $N \to \infty$ and $j \to \infty$ do NOT commute. At fixed $N$, the ratio $N R_N(c_j) / r(c_j)$ stays close to $1$ only for $j \ll N$, drops smoothly across the saddle-shift window $j \sim N$, and decays as $\Theta(N / j)$ for $j \gg N$ where $R_N(c_j) \sim j \mathbb{E}[X_c] - \log Z_N$ turns affine-linear. Thus Section 6's stipulation to take the $1/N$ coefficient at each fixed probe BEFORE letting $j \to \infty$ is mathematically essential.

6. **Test 6.3 (Section 6 Singular Counterexample & Section 7 Infinite-List Boundary & Section 3 Negative Mixed Entry):**
   - **Singular counterexample:** Verify explicitly for $\mu = 0$ (prob $1 - \varepsilon^2$) and $\mu = \mathcal{L}/\varepsilon$ (prob $\varepsilon^2$) that $R_\varepsilon(c)/\varepsilon \to \ell(c)$ as $\varepsilon \downarrow 0$ while at every fixed $\varepsilon > 0$, $F_\varepsilon(c) > 0$ and $t_j R_\varepsilon(c_j) \to \varepsilon \ell(c) > R_\varepsilon(c)$.
   - **Negative mixed covariance (Section 3):** Exhibit an explicit negative off-diagonal entry $D_b D_c R_N(a) = \operatorname{Cov}_{\pi_a}(X_b, X_c) < 0$ on $I_3$ at $k > 0$.
   - **Infinite-list boundary (Section 7):** Confirm the no-go proof for equal bare activity $z_c \equiv 1$ on all primitive geodesics of a closed surface (divergent singleton sum once finite crossings against a finite filling family force support on $\Omega_{\text{fin}}$), and contrast explicitly with bare length damping $z_c = e^{-\beta \ell(c)}$, where $\beta > h_{\text{top}} = 1$ makes $\sum_{c \in \mathcal{P}} z_c < \infty$ and yields a well-defined infinite-list Gibbs measure with $Z_N \le \exp(N \sum_{c \in \mathcal{P}} z_c) < \infty$.

---

## 3. Falsification Criteria

Any of the following outcomes will be reported as a direct refutation / defect in `PROOF.md`:
1. Any discrepancy $> 10^{-11}$ in the exact insertion identities (Section 2), tilted cumulant identities (Section 3), or small-$k$ coefficients (Section 4).
2. Any failure of $N R_N(a) \to \frac{k^2}{2} a H^{-1} a^T$ or $N(m_N - x) \to H^{-1}(r(a_i))_i$ (with $O(1/N)$ remainder) inside the unique-minimum $H \succ 0$ regime of Section 5, or any mismatch in the direct saddle-point expansion identity.
3. Any logical gap, non-primitivity, or convergence failure in Section 6's primitive approximation $t_j c_j \to c$, Exact Test, First-Order Test, or singular counterexample.
4. Conversely, if all core derivations survive hostile verification, we will report exact certification together with the sharp quantitative boundaries (bifurcation / metastability thresholds of Section 5, $j \sim N$ order-of-limits crossover of Section 6, `self_term` $O(1/N)$ shift, even-diagonal normalization, and $\beta > 1$ infinite-list boundary of Section 7).
