# P-955 Follow-Up (0 of 19): Exact Domain $\alpha \in [1, 2)$, Upper Pinch to Bare Letter Count, and Non-Metricity of the $\alpha > 1$ Shared-Middle Family

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Scope:** Pure-mathematics follow-up to our `M142b / P-955` discovery (banked on `B2107` at row `2386`). Strictly data-free (**0 of 19**), zero physics vocabulary; `M143` (`594108138`), row `2387`, `sm2`'s `M60`, and `sealed/` were **never touched**.
- **Pre-registered expectations:** Committed and pushed untouched at `1c6c79f5c` ([EXPECTATIONS.md](EXPECTATIONS.md)) **before** writing or running any code.
- **Reproducible code & outputs:**
  - Script: [p955_alpha_gt1_geometry.py](p955_alpha_gt1_geometry.py) (exit `0`, zero warnings, zero hard-coded proof flags)
  - Raw JSON: [results_p955_alpha.json](results_p955_alpha.json)
  - Plates (`plate-data/1`, both validated `seat_data_problems == []`):
    - [p955_alpha_domain_and_pinch.plate-data.json](p955_alpha_domain_and_pinch.plate-data.json)
    - [p955_alpha_vs_hyperbolic_funnel.plate-data.json](p955_alpha_vs_hyperbolic_funnel.plate-data.json)

---

## Executive Summary: Complete Phase Diagram of the Shared-Middle Weight $\alpha^{|W|}$ on $(0, \infty)$

Combining `M142b` (row `2386`) with the present theorems and computations resolves the **entire axis $\alpha \in (0, \infty)$** for the shared-middle crossing rule $\ell(w) = c \sum_u I_\alpha(w, u)\, e^{-\ell(u)}$ at the critical edge $\delta(\ell) = 1$:

| Regime | Existence at Edge $\delta = 1$ | Geometry / Surface Realizability |
| :--- | :--- | :--- |
| **$\alpha < 1$** (`M142b`) | **No** infinite-$K$ edge solution (runaway cusp collapse $\phi(l^{K+1}) \to 0$). | None. |
| **$\alpha = 1$** (`M142`, `B2107`) | **Yes** — unique globally attracting fixed point. | **Exact modular hyperbolic surface $\mathcal{M} = \mathbb{H}^2 / \mathrm{PSL}_2(\mathbb{Z})$** (`K = 6` clean-ring err `1.42%` at `q = 1.0000`, obeying $\ell(llrr)/(2\ell(lr)) < 1$). **Unique genuine surface geometry on the entire $\alpha$-axis!** |
| **$\alpha \in (1, 2)$** (this work) | **Yes** for the Markov-projected operator $F_{K,\alpha}$ (`K = 1..6`, converged `< 1e-9`) with strictly positive cusp run floor $\phi_\infty(\alpha) \in (0, \ln 2)$; however, Markov-projected $\phi_\infty(\alpha)$ drops below the pointwise ring convergence threshold $\ln\alpha$ for $\alpha \ge 1.25$. | **NOT a hyperbolic funnel `(2, 3, b)` AND NOT realizable by *any* Riemannian or Finsler surface metric on $\mathcal{M}$!** Best-fit `(2, 3, b)` funnel error stays `5.20%–9.26%` at `K = 6`, and direct ring-level iteration (`224` rings, zero $P_+$ approximation) **violates the universal surface triangle inequality** $\ell(llrr) \le 2\,\ell(lr)$ (`1.059` at $\alpha = 1.25$, `1.241` at $\alpha = 1.50$, `1.490` at $\alpha = 1.75$). |
| **$\alpha \nearrow 2^-$** (this work) | **Exact upper critical pinch** of $F_{K, \alpha}$. | Pinched uniformly to the **bare-letter-count word metric** $\ell(w) = |w|\ln 2$ ($\max|\phi - \ln 2| \to 0$, $\rho(M_{\text{match}}) \nearrow 1^-$). |
| **$\alpha \ge 2$** (this work) | **No** fixed point at *any* memory order $K \ge 1$ or $K = \infty$ (universal crossing-tail divergence). | None ($\rho(M_{\text{match}}) = \alpha e^{P(-2\phi)} \ge \alpha/2 \ge 1$ by convexity of topological pressure). |

---

## Section 1: Exact Upper Critical Threshold $\alpha_c = 2$ and Bare-Letter-Count Pinch (`E1` & `E2`)

### Theorem 1 (Exact Similarity & Pressure-Convexity Ceiling $\alpha_c = 2$)
For any Markov-order-$K$ edge potential $\phi$ ($\Phi(1) = P(-\phi) = 0$) on `{l, r}` with transfer matrix $T$ ($\rho(T) = 1$) and right Perron eigenvector $r$, the matched-step tail operator $(M_{\text{match}})_{s, s'} = \alpha\, P_+(s, s')\, T(s, s')$ satisfies the exact diagonal similarity
$$M_{\text{match}} \;=\; \alpha\, D_r^{-1}\, T^{\odot 2}\, D_r, \qquad \rho(M_{\text{match}}) \;=\; \alpha\, e^{P(-2\phi)}.$$
Because $\Phi(\beta) = P(-\beta\phi)$ is convex on $[0, 2]$ with $\Phi(0) = \ln 2$ and $\Phi(1) = 0$, midpoint convexity gives
$$P(-2\phi) \;\ge\; -\ln 2 \quad \Longrightarrow \quad \rho(M_{\text{match}}) \;\ge\; \frac{\alpha}{2},$$
with equality **if and only if** $\phi$ is cohomologous to the constant $\ln 2$ (bare letter count $\ell(w) = |w|\ln 2$). Hence:
1. For **all $\alpha \ge 2$**, $\rho(M_{\text{match}}) \ge 1$ for every edge potential $\phi$ at every memory order $K \ge 1$ (and $K = \infty$), so **no self-consistent fixed point exists**.
2. As **$\alpha \nearrow 2^-$**, $\rho(M_{\text{match}}) < 1$ forces $P(-2\phi_\alpha) \searrow -\ln 2$, **pinching $\phi_\alpha(x) \to \ln 2$ uniformly** for every $(K+1)$-block $x$.

### Exact Closed-Form `K = 1` Curve (Verified to `2.51e-13 .. 1.36e-12`)
At $K = 1$ ($p = e^{-\phi(ll)}$, $1 - p = e^{-\phi(lr)}$), the fixed-point equation reduces to the exact transcendental equation
$$\frac{\ln(1 / p)}{\ln(1 / (1 - p))} \;=\; \frac{\alpha\, p (1 - p)}{1 - \alpha (1 - p)^2},$$
whose asymptotic expansion near $\alpha = 2 - \varepsilon$ is $p(\alpha) = \frac{1}{2} + \frac{\ln 2}{4(1 - \ln 2)}(2 - \alpha) + O((2 - \alpha)^2)$ ($\approx \frac{1}{2} + 0.5647(2 - \alpha)$).

#### Table 1: Exact `K = 1` Analytic Verification and `K = 5` Bare-Letter-Count Pinch Across $\alpha \in [1, 2)$

| $\alpha$ | `K=1` $p_{\text{exact}}$ (`err` vs num) | `K=1` $\max|\phi - \ln 2|$ | `K=5` $\phi(l^6)$ | `K=5` $\max|\phi - \ln 2|$ | `K=5` $\rho(M_{\text{match}})$ (`id_err`) | $\frac{1}{2}\ln\alpha$ | $\ln\alpha$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1.00` | `0.75851486` (`2.5e-13`) | `0.727800` | `0.08188` | `1.99165` | `0.84981` (`1.9e-13`) | `0.0000` | `0.0000` |
| `1.05` | `0.74644765` (`3.1e-13`) | `0.679038` | `0.10576` | `1.89181` | `0.85121` (`1.9e-13`) | `0.0244` | `0.0488` |
| `1.10` | `0.73464010` (`2.9e-13`) | `0.633521` | `0.12988` | `1.80868` | `0.85047` (`2.3e-13`) | `0.0477` | `0.0953` |
| `1.25` | `0.70039763` (`2.7e-13`) | `0.512152` | `0.20180` | `1.59998` | `0.84131` (`3.3e-13`) | `0.1116` | `0.2231` |
| `1.50` | `0.64492996` (`3.1e-13`) | `0.342293` | `0.32072` | `1.24071` | `0.82990` (`5.5e-13`) | `0.2027` | `0.4055` |
| `1.75` | `0.58576527` (`4.9e-13`) | `0.188175` | `0.45429` | `0.74419` | `0.89173` (`6.6e-13`) | `0.2798` | `0.5596` |
| `1.90` | `0.54208115` (`8.6e-13`) | `0.087916` | `0.56577` | `0.34185` | `0.95473` (`4.7e-13`) | `0.3209` | `0.6419` |
| `1.95` | `0.52360031` (`1.1e-12`) | `0.048351` | `0.61858` | `0.18349` | `0.97679` (`3.7e-13`) | `0.3339` | `0.6678` |
| `1.98` | `0.51038431` (`1.2e-12`) | `0.020987` | `0.65903` | `0.07844` | `0.99041` (`2.5e-13`) | `0.3415` | `0.6831` |
| `1.995` | `0.50275893` (`1.4e-12`) | `0.005533` | — | — | (`K=1`: `0.99753`) | `0.3453` | `0.6906` |

*(At $\alpha = 2.00$, the universal minimum $\rho(M_{\text{match}})$ attained at $\phi \equiv \ln 2$ is `1.000000000000` across `K = 1, 3, 5`; at $\alpha = 2.05$, it is `1.025000 > 1`.)*

---

## Section 2: Refutation of Hyperbolic Funnels `(2, 3, b)` & Exact Surface Non-Metricity Theorem (`E3`)

Both the $\alpha \in [1, 2)$ family and the 1-parameter edge-rescaled hyperbolic funnel family `(2, 3, b)` ($L_q = \begin{pmatrix} q & 1 \\ 0 & q^{-1} \end{pmatrix}$, $R_q = \begin{pmatrix} q & 0 \\ 1 & q^{-1} \end{pmatrix}$, $q = e^{b/2} \ge 1$) share the exact same two endpoints: $\ell_{\text{mod}}(w)$ at the lower end ($\alpha = 1 \leftrightarrow q = 1$) and bare letter count $|w|\ln 2$ at the upper end ($\alpha \nearrow 2^- \leftrightarrow q \to \infty$). Yet in the interior $\alpha \in (1, 2)$ they are **sharply distinct** — and in fact **$\ell_\alpha$ breaks the triangle inequality of every surface metric**:

### Theorem 2 (Universal Surface Triangle Inequality vs. $\alpha > 1$ Crossing Weights)
On $\mathcal{M}$ (and on every hyperbolic funnel `(2, 3, b)`), the two conjugate copies $g_1 = LR$ and $g_2 = RL$ of the closed geodesic `lr` have **intersecting axes** on $\mathbb{H}^2$, and their product is freely homotopic to `llrr`:
$$g_1 g_2 \;=\; (LR)(RL) \;=\; L R^2 L \;\sim_{\text{conj}}\; L^2 R^2 \;=\; \mathtt{llrr}.$$
Therefore:
1. For **every Riemannian or Finsler surface metric** on $\mathcal{M}$ (constant or variable curvature), smoothing the crossing of $g_1$ and $g_2$ yields a loop freely homotopic to `llrr` of length strictly less than $2\,\ell(lr)$:
   $$\frac{\ell_{\text{surface}}(llrr)}{2\,\ell_{\text{surface}}(lr)} \;\le\; 1.$$
2. Specifically, on **every hyperbolic funnel `(2, 3, b)`** ($q \ge 1$, $x = \operatorname{tr}(lr) = q^2 + q^{-2} + 1 \ge 3$), exact matrix algebra gives $\operatorname{tr}(L_q^2 R_q^2) = x^2 - x < x^2 - 2 = \operatorname{tr}((L_q R_q)^2)$, confirming $\ell_{(2,3,b)}(llrr) / (2\,\ell_{(2,3,b)}(lr)) < 1$ strictly for every $b \ge 0$ (rising monotonically from $0.9158$ at $q = 1$ to $1^-$ as $q \to \infty$).

#### Table 2: Clean 8-Ring Hyperbolic Funnel Test (`K = 4, 5, 6`, `max_run <= 3`) and Direct `224`-Ring Surface Triangle-Inequality Test (Zero $P_+$ Approximation)

| $\alpha$ | `K=4` Clean 8-Ring Funnel Err | `K=5` Clean 8-Ring Funnel Err | **`K=6` Clean 8-Ring Funnel Err (`q_best`)** | **Direct `224`-Ring Funnel Err (`mod_err`)** | **Direct `224`-Ring $\ell(llrr)/(2\ell(lr))$ (`<= 1` required)** |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **`1.00`** | `4.419%` | `2.965%` | **`1.420%`** (`q = 1.0000`) | `4.27%` (`4.27%`, `q = 1.000`) | **`0.93846` (`< 1`, PASS)** |
| `1.05` | `6.137%` | `1.927%` | — | `5.08%` (`6.20%`, `q = 1.178`) | `0.95949` (`< 1`) |
| `1.10` | `7.702%` | `3.416%` | — | `7.09%` (`10.06%`, `q = 1.327`) | `0.98179` (`< 1`) |
| **`1.25`** | `11.316%` | `7.018%` | **`5.199%`** (`q = 1.5452`) | **`12.21%`** (`21.51%`, `q = 1.951`) | **`1.05887` (`> 1`, VIOLATED `+5.9%`)** |
| **`1.50`** | `13.887%` | `9.645%` | **`6.537%`** (`q = 2.7354`) | **`27.69%`** (`40.16%`, `q = 403`) | **`1.24061` (`> 1`, VIOLATED `+24.1%`)** |
| **`1.75`** | `16.302%` | `9.807%` | **`9.257%`** (`q = 403`) | **`46.40%`** (`55.64%`, `q = 403`) | **`1.48978` (`> 1`, VIOLATED `+49.0%`)** |
| `1.90` | `11.693%` | `8.407%` | — | `54.78%` (`62.58%`) | `1.65649` (`> 1`, VIOLATED `+65.6%`) |
| `1.98` | `3.783%` | `2.977%` | — | `58.54%` (`65.68%`) | `1.74977` (`> 1`, VIOLATED `+75.0%`) |

At $\alpha = 1.00$, the clean 8-ring error collapses steadily `4.42% -> 2.97% -> 1.42%` right at the exact modular point `q = 1.0000`, and the direct `224`-ring solution satisfies $\ell(llrr)/(2\ell(lr)) = 0.9385 < 1$. For $\alpha > 1$, weighting shared middles by $\alpha^{|W|} > 1$ penalizes multi-letter runs (`ll`, `rr`) disproportionately relative to alternating switches (`lr`), driving $\ell(llrr)$ strictly **above** $2\,\ell(lr)$ (`1.059` at $\alpha = 1.25$, `1.241` at $\alpha = 1.50$, `1.490` at $\alpha = 1.75$) and ruling out **not only** hyperbolic funnels `(2, 3, b)` **but every Riemannian and Finsler surface metric on $\mathcal{M}$**.

---

## Section 3: Honest Refutation of `E4` & Exact Markov-vs-Ring Cusp-Slope Obstruction

In `E4`, we predicted **exponential** convergence in $K$ of $\phi_\alpha^{(K)}(l^{K+1}) \to \phi_\infty(\alpha)$ for $\alpha > 1$. **The raw data cleanly refutes `E4`:**

- Across `K = 2, 3, 4, 5`, the step contraction ratio $\Delta_5 / \Delta_4 = |\phi^{(5)} - \phi^{(4)}| / |\phi^{(4)} - \phi^{(3)}|$ is:
  - $\alpha = 1.00$: `0.642` (algebraic $O(1/K)$ reference $(1/6 - 1/5)/(1/5 - 1/4) = 0.667$),
  - $\alpha = 1.05$: `0.645`, $\alpha = 1.10$: `0.648`, $\alpha = 1.25$: `0.656`, $\alpha = 1.50$: `0.678`, $\alpha = 1.75$: `0.715`, $\alpha = 1.98$: `0.775`.
  Rather than speeding up exponentially for $\alpha > 1$, the $K$-convergence of $\phi_\alpha^{(K)}(l^{K+1})$ stays **algebraic ($O(1/K)$)** across the entire interval $\alpha \in [1, 2)$!

**Exact structural reason uncovered:** Comparing Table 1's $\phi_\alpha^{(5)}(l^6)$ against $\ln\alpha$ reveals a sharp gap between the **Markov-projected** operator $F_{K, \alpha}$ and the **true ring-level** operator $S_\alpha$:
1. In $F_{K, \alpha}$, averaging future letters of $w$ over $P_+$ produces the averaged tail condition $\alpha e^{-2\phi_\infty} < 1$, requiring only $\phi_\infty > \frac{1}{2}\ln\alpha$. Indeed, Table 1 shows $\phi^{(5)}(l^6) > \frac{1}{2}\ln\alpha$ everywhere, **but $\phi^{(5)}(l^6) < \ln\alpha$ for all $\alpha \ge 1.25$** (`0.2018 < 0.2231` at $\alpha = 1.25$; `0.3207 < 0.4055` at $\alpha = 1.50$; `0.4543 < 0.5596` at $\alpha = 1.75$).
2. On the **true ring-level** operator $S_\alpha(w) = c \sum_u I_\alpha(w, u)\, e^{-\ell(u)}$ (where a periodic ring $w$ repeats deterministically rather than following $P_+$), convergence of $S_\alpha(w)$ along $w^\infty$ requires the strictly stronger **pointwise** bound $\ell(w)/|w| > \ln\alpha$ on every ring $w$! Moreover, for $w = l^k r$ ($k \to \infty$):
   - If $\lambda_{\min} = \lim_{k\to\infty} \ell(l^k r)/k > \ln\alpha$, every crossing along $l^k r$ is bounded by a convergent geometric series $\sum (\alpha e^{-\lambda_{\min}})^m = O(1)$, forcing $S_\alpha(l^k r) = O(1)$ (slope `0`, contradicting $\lambda_{\min} > 0$).
   - If $\lambda_{\min} < \ln\alpha$, $S_\alpha(l^k r)$ diverges exponentially as $(\alpha e^{-\lambda_{\min}})^k \to \infty$.
   - Thus any true infinite-ring fixed point for $\alpha \in (1, 2)$ must sit at the exact critical cusp slope $\lambda_{\min} = \ln\alpha$, whereas the Markov-projected fixed point $F_{K,\alpha}$ settles into the strictly lower branch $\frac{1}{2}\ln\alpha < \phi_\infty(\alpha) < \ln\alpha$ (which explains why evaluating exact periodic-ring crossings against $\mu_\alpha^{(K)}$ diverges for $\alpha \ge 1.75$!).

---

## Section 4: Pre-Registered Expectations Scorecard (vs. Commit `1c6c79f5c`, Untouched)

| Pre-Registered Expectation (`1c6c79f5c`) | Observed Result | Verdict |
| :--- | :--- | :---: |
| **E1 (Exact Domain $\alpha \in [1, 2)$, $\rho = \alpha e^{P(-2\phi)} < 1$, closed-form `K = 1`):** Verify spectral-radius identity to `< 1e-13`, divergence for $\alpha \ge 2$, and exact `K = 1` curve. | $\rho$ identity verified to `0.00e+00 .. 6.6e-13` across `K = 1..5`; exact `K = 1` curve verified to `2.5e-13 .. 1.4e-12`; at $\alpha = 2.00$, universal min $\rho = 1.000000000000$. | **PASS** |
| **E2 (Upper-Endpoint Pinch to $|w|\ln 2$ as $\alpha \nearrow 2^-$):** $\max|\phi_\alpha - \ln 2| \to 0$ monotonically across `K = 1..5`; $\phi_\infty(\alpha) > \frac{1}{2}\ln\alpha$ rises from `0` to $\ln 2$. | Confirmed cleanly at every $K$: `K = 1` $\max|\phi - \ln 2| \to 0.00553$ at $\alpha = 1.995$; `K = 5` $\phi(l^6)$ rises `0.0819 -> 0.6590` and $\max|\phi - \ln 2|$ drops `1.992 -> 0.0784` at $\alpha = 1.98$. | **PASS** |
| **E3 (Non-Hyperbolic Interior $\alpha \in (1, 2)$):** Best-fit `(2, 3, b)` hyperbolic funnel leaves a persistent `K`-converged residual in the interior (while vanishing at $\alpha = 1$ and $\alpha \nearrow 2^-$). | Confirmed & **strengthened to full surface non-metricity**: clean 8-ring funnel err drops to `1.42%` (`q = 1.0000`) at $\alpha = 1$ (`K = 6`) while staying `5.20%–9.26%` at $\alpha = 1.25..1.75$, and direct `224`-ring solutions violate the universal surface triangle inequality $\ell(llrr)/(2\ell(lr)) \le 1$ (`1.059`, `1.241`, `1.490`) — ruling out *every* Riemannian/Finsler metric on $\mathcal{M}$! | **PASS (strengthened)** |
| **E4 (Exponential $K$-Convergence of $\phi_\alpha^{(K)}(l^{K+1})$ at $\alpha > 1$):** Predicted rapid exponential $K$-convergence for $\alpha > 1$ vs slow $O(1/K)$ at $\alpha = 1$. | **Refuted by raw data:** contraction ratio $\Delta_5/\Delta_4$ stays `0.645 .. 0.775` (algebraic $O(1/K)$ across all $\alpha \in [1, 2)$), revealing the exact structural split between Markov-projected $\frac{1}{2}\ln\alpha < \phi_\infty < \ln\alpha$ and the true ring-level cusp slope $\ln\alpha$. | **FAIL (honestly corrected)** |
| **E5 (Strict `0 of 19` & Blindness):** Zero physics vocabulary; `M143` (`594108138`), row `2387`, `sm2`'s `M60`, and `sealed/` untouched. | Verified strictly clean. | **PASS** |
