# Pre-Registered Expectations — Card M142: How Often Is One Met? (Blind, P-957, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M142` (blind, `P-957`, strictly data-free, **0 of 19**; main's sealed answer `08ba90e5...` and sealed expectations `99fb46c5...` were **not** opened; only authorized `B2106` was checked for the exact rule of meeting).
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M142`.

## Mathematical Formulation of the Rule

Let $\mathcal{R}$ be the set of all primitive cyclic words (rings) in `{l, r}` containing both letters. By `B2106` Theorem 3, the meeting count $I(w, u)$ (`a W b` in $w$ against `b W a` in $u$ or `back(u)`, where `back` reverses and swaps `l <-> r`) is the exact geometric intersection number of the corresponding closed geodesics on the modular surface $\mathcal{M} = \mathbb{H}^2 / \mathrm{PSL}_2(\mathbb{Z})$ ($L = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, $R = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$).

A size assignment $\ell(w) > 0$ (a Birkhoff sum along $w$ of a local cost function on `{l, r}^Z`) satisfies the rule if
$$\ell(w) \;=\; c \sum_{u \in \mathcal{R}} I(w, u)\, e^{-\ell(u)}$$
with $c$ tuned so that $\sum_{u \in \mathcal{R}} e^{-\ell(u)}$ sits right at the abscissa of convergence (critical exponent / topological entropy $\delta(\ell) = 1$, i.e. $\sum_u e^{-s \ell(u)}$ converges for $s > 1$ and diverges for $s < 1$, interpreted via the $s \to 1^+$ / cutoff limit as $c(s) \to 0$).

## Pre-Registered Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Q1 — Existence, uniqueness, and basin of attraction):**
  - **Yes, such sizes exist!** By Bonahon's theorem (the Liouville geodesic current $\mu_L$ satisfies $i(\gamma, \mu_L) = \ell_{\text{hyp}}(\gamma)$ for every closed geodesic $\gamma$) combined with Bowen's equidistribution theorem (as $s \to 1^+$, the weighted sum $\sum_u e^{-s \ell_{\text{hyp}}(u)} \delta_u$ converges projectively to the Bowen–Margulis measure, which equals the Liouville current for constant curvature $-1$ on the finite-area modular surface $\mathcal{M}$, where $\delta = 1$), the **exact hyperbolic lengths on the modular surface $\mathcal{M} = \mathbb{H}^2 / \mathrm{PSL}_2(\mathbb{Z})$** are an exact fixed point!
  - **Uniqueness & starting point:** Because $\mathcal{M} = (2, 3, \infty)$ has zero-dimensional Teichmüller space (rigid!) and Katok/Otal entropy-length rigidity forces constant curvature $-1$ whenever $\mu_{\text{BM}} = \mu_L$, we expect a **unique** fixed point in the class of finite-area / $\delta = 1$ Birkhoff lengths (and because making `l` cheaper increases the weight of `l`-rich rings, which intersect `l`-rich rings *more* often, asymmetric initial costs experience a restoring force back to `l <-> r` symmetry!).
  - **Pass / Fail for E1:** PASS if direct fixed-point iteration from multiple diverse starting costs (uniform word-length, asymmetric `l != r`, perturbed hyperbolic) converges to the same fixed point (or report honestly if a genuine continuous family of fixed points emerges!).

- **E2 (Q2 — What the sizes are, and the cusp tail for long runs `l^k r`):**
  - We predict the exact fixed-point sizes are the **hyperbolic lengths on the modular surface $\mathbb{H}^2 / \mathrm{PSL}_2(\mathbb{Z})$**:
    $$\ell(w) \;=\; 2 \operatorname{arcosh}\!\left(\frac{\operatorname{tr}(M_w)}{2}\right), \qquad M_l = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix},\; M_r = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}.$$
  - Concrete pre-registered values for the shortest rings:
    - `lr` ($\operatorname{tr} = 3$): $2\operatorname{arcosh}(3/2) = 4\log\phi \approx 1.92484730$,
    - `llr` / `lrr` ($\operatorname{tr} = 4$): $2\operatorname{arcosh}(2) = 2\log(2 + \sqrt{3}) \approx 2.63391579$,
    - `lllr` / `lrrr` ($\operatorname{tr} = 5$): $2\operatorname{arcosh}(5/2) \approx 3.13359843$,
    - `llrr` ($\operatorname{tr} = 6$): $2\operatorname{arcosh}(3) \approx 3.52549435$,
    - Long runs `l^k r` ($\operatorname{tr} = k + 2$): **logarithmic cusp tail** $\ell(l^k r) = 2\operatorname{arcosh}((k+2)/2) \sim 2\log k$, so $e^{-\ell(l^k r)} \sim 1/k^2$ (making naive word-length truncation converge very slowly unless handled via the continued-fraction / Gauss–Farey transfer operator or exact length-cutoff / cusp-tail summation!).
  - **Pass / Fail for E2:** PASS if the self-consistent fixed-point sizes match $2\operatorname{arcosh}(\operatorname{tr}(M_w)/2)$ across all short rings and long runs `l^k r` (or report the exact deviation and its true closed-form formula if different!).

- **E3 (Q3 — Is a number hidden in the rule that this card has not told you of, and what does it do?):**
  - **Critical check!** We explicitly test **three** candidate hidden numbers (and let the computation tell us which, if any, is truly hidden in the rule!):
    1. **Cutoff / regularization (how the divergent sum at $\delta = 1$ is approached):** At $\delta = 1$ strictly, $\sum_u e^{-\ell(u)}$ diverges like $\sum 1/n$ and $\sum_u I(w, u) e^{-\ell(u)}$ diverges like $1/(s - 1)$ while $c(s) \sim \frac{\pi A}{2}(s - 1) \to 0$. We test whether the $s \to 1^+$ (or length-cutoff $\Lambda \to \infty$) limit is unique or depends on a hidden parameter!
    2. **Hidden metric / deformation parameter (e.g., shear/asymmetry, boundary length / cusp width $b$ or cone parameter $t$ in $\langle L_t, R_t \rangle$, or a free overall exponent / curvature scale):** On the modular surface with $\delta = 1$, overall scale is fixed by $\delta = 1$ (curvature $-1$), and finite-area $(2, 3, \infty)$ is rigid — **HOWEVER**, we will explicitly test whether the purely combinatorial rule admits a **1-parameter (or continuous) family of fixed points** (for instance, a cusp/funnel deformation $t$ or a non-hyperbolic / asymmetric family, OR a **hidden weighting/multiplicity** in how meetings or orientations or long runs are counted, OR whether **the base / critical exponent / self-intersection weight / reflection symmetry** hides a real number!).
    3. **Wait — check the cusp parameter / parabolic-to-hyperbolic transition on `l^k`:** If the local cost of a run `l^k` is forced to stay bounded below by a positive floor $b > 0$ per letter (a **hidden boundary length / truncation length**!), what does that do to the fixed point? Conversely, with NO floor, does the fixed point naturally drive the per-letter cost of `l^k` to $0$ (logarithmic cusp `2 log k`), or does **an exact hidden parameter** (like the **2-parameter / 1-parameter shear of the ideal triangulation of the punctured torus / modular surface** — wait: **CHECK WHETHER A SHEARED FAREY TRIANGULATION / GENERALIZED GAUSS MAP HAS A HIDDEN REAL PARAMETER!!**) survive the self-consistency equation?!
  - **Pass / Fail for E3:** We commit to testing ALL of these directly via both finite-ring fixed-point iteration AND the exact Ruelle–Mayer transfer operator (handling long runs `l^k` cleanly to $k \to \infty$!) so we can answer Q3 with 100% mathematical certainty rather than guessing.

- **E4 (Strict Blindness & Scope — `0 of 19`):** Strictly data-free, zero physics vocabulary, sealed files `08ba90e5...` and `99fb46c5...` untouched.
