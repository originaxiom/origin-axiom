# Pre-Registered Expectations — Card M143: Disturbing the Self-Consistent Sizes (Blind, P-957, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M143` (blind, `P-957`, strictly data-free, **0 of 19**; zero physics vocabulary; main's sealed answer and forecast SHA-256 `0f2cc08fab94f694e2c0622f1b75626ccc8f7de6f0757a03d7a2073dabcb9296` were **never opened**).
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M143`. Every formula and number below is derived strictly **by hand** from the $\mathrm{PSL}_2(\mathbb{R})$ representation theory and integral geometry of $T^1 S$.

---

## By-Hand Derivation on a Closed Constant-Curvature Surface $S$ ($K = -1$)

Let $S$ be a closed hyperbolic surface of constant curvature $K = -1$ (genus $g \ge 2$, area $A$) with unit tangent bundle $T^1 S$ and normalized Liouville measure $d\mu_0 = d\mathrm{vol}_{T^1 S} / (2\pi A)$. Perturb every closed geodesic's size by
$$\ell_\varepsilon(\gamma) \;=\; \ell(\gamma) + \varepsilon \int_\gamma f(x, v)\, ds, \qquad \int_{T^1 S} f\, d\mu_0 = 0$$
(the zero-mean condition is enforced by holding $\sum_\gamma e^{-\ell_\varepsilon(\gamma)}$ at the critical edge $\delta(\ell_\varepsilon) = 1$, i.e. first variation of topological pressure $P(-\ell_\varepsilon) = 0$).

Applying the rule once sends $f$ to the linearized intersection functional $DF(f)$ in two exact $\mathrm{PSL}_2(\mathbb{R})$-equivariant steps:
1. **Linear response of the equilibrium measure (Green–Kubo):** $\delta\mu_f$ is the unique flow-invariant signed distribution ($X(\delta\mu_f) = 0$) with pairing $\langle g, \delta\mu_f \rangle = -\int_{-\infty}^{+\infty} \langle g \circ \phi_t, f \rangle\, dt$.
2. **Angular intersection kernel on the fiber circle:** The normalized crossing kernel $(K_{\sin}\rho)(x, v) = \frac{1}{4}\int_0^{2\pi} |\sin\theta|\, \rho(x, R_\theta v)\, d\theta$ acts diagonally on fiberwise Fourier modes $e^{i m \theta}$ with exact eigenvalues:
   - $0$ for all **odd** $m$ (any disturbance odd under direction reversal $v \mapsto -v$),
   - $\dfrac{-1}{m^2 - 1}$ for all **even** $m = 0, \pm 2, \pm 4, \dots$ (`+1` at $m = 0$, `-1/3` at $m = \pm 2$, `-1/15` at $m = \pm 4$, etc.).

Decomposing $L^2(T^1 S)$ into irreducible unitary representations $\mathcal{H}$ of $\mathrm{PSL}_2(\mathbb{R})$ with Casimir eigenvalue $\lambda$ ($\Delta = \lambda$ on $\Omega_0$, and $\lambda = -k(k-1)$ on the discrete series $D_{2k}^\pm$ of holomorphic $k$-differentials), the flow-invariance equation $X u = (\eta_+ + \eta_-) u = 0$ fixes the even $K$-type ratios $|c_{m+2}|^2 / |c_m|^2 = \frac{\lambda + m(m+1)}{\lambda + (m+1)(m+2)}$ uniquely, so by Schur's lemma **every irreducible representation is an exact eigen-subspace of $DF$**, with exact by-hand eigenvalue:
$$\Lambda(\lambda) \;=\; -\frac{2}{\lambda}$$
(verified by hand before code on:
- **Holomorphic quadratic differentials** $D_4^\pm$ ($k = 2$, $\lambda = -2$): $|c_{2n}|^2 = \frac{3n}{4n^2 - 1}$, $\sum_{n=1}^\infty \frac{|c_{2n}|^2}{4n^2 - 1} = \frac{3}{8}$, $\sigma^2(D_4) = \int_{-\infty}^\infty \frac{dt}{\cosh^4(t/2)} = \frac{8}{3} \implies \Lambda = \frac{8}{3} \cdot \frac{3}{8} = +1$!
- **Holomorphic quartic differentials** $D_8^\pm$ ($k = 4$, $\lambda = -12$): $\sigma^2(D_8) = \frac{64}{35}$, angular sum $= \frac{35}{384} \implies \Lambda = +\frac{1}{6} = -\frac{2}{-12}$!
- **Laplacian eigenfunction at $\lambda = \frac{1}{4}$** ($s = \frac{1}{2}$): $\sigma^2(1/2) = \frac{\Gamma(1/4)^4}{2\pi^2} \approx 8.7538$, $S_{\text{ang}}(1/4) \approx 0.9139 \implies \Lambda = -8.000 = -\frac{2}{1/4}$!).

---

## Pre-Registered Predictions for Questions 1–4 & the `M142` Table (Before Code)

- **E1 (Question 1 — What is given back of the disturbance on a closed constant-curvature surface?):**
  - Every disturbance decomposes into exact eigen-modes of $DF$ (modulo geodesic-flow coboundaries $X u$, which vanish on every closed geodesic, and constants, which are removed by the edge condition $\delta = 1$):
    1. **Odd-in-direction disturbances** ($f(x, -v) = -f(x, v)$, including all 1-forms and all odd-$k$ holomorphic differentials): eigenvalue **`0`** — killed identically in one step!
    2. **Place-only / conformal Laplacian eigenfunctions** ($\Delta \psi = \lambda \psi$, $\lambda > 0$, principal & complementary series): come back as an exact negative multiple of themselves:
       $$\Lambda(\lambda) \;=\; -\frac{2}{\lambda} \;<\; 0.$$
    3. **Holomorphic even-$k$ differentials** ($D_{2k}^\pm$, $k = 2, 4, 6, \dots$, Casimir $\lambda = -k(k-1)$): come back as an exact positive multiple of themselves:
       $$\Lambda(k) \;=\; +\frac{2}{k(k - 1)} \;>\; 0 \qquad \bigl(k=2 \mapsto +1,\; k=4 \mapsto +\tfrac{1}{6},\; k=6 \mapsto +\tfrac{1}{15},\; \dots\bigr).$$
  - **Pass / Fail:** Verify $-\sigma^2(\lambda) S_{\text{ang}}(\lambda) == -2/\lambda$ to `< 1e-12` across continuous $\lambda \in (0, 100]$ AND all even $k \in \{2, 4, 6, 8, 10\}$ directly from numerical quadrature + series summation!

- **E2 (Question 2 — Is there a disturbance given back whole? What is it?):**
  - **Yes, on a closed hyperbolic surface $S$ of genus $g \ge 2$:** the **$(6g - 6)$-dimensional space of infinitesimal Teichmüller deformations** (changes of shape of the surface at constant curvature $-1$, represented by real parts of **holomorphic quadratic differentials** $k = 2$, Casimir $\lambda = -2$) is given back **whole** ($\Lambda = +1$)! (Because every constant-curvature $-1$ metric in Teichmüller space $\mathcal{T}(S)$ is an exact fixed point of the rule.)
  - *(On the modular orbifold $\mathcal{M} = \mathbb{H}^2 / \mathrm{PSL}_2(\mathbb{Z}) = (2, 3, \infty)$, there are **ZERO** $L^2$ holomorphic quadratic differentials because its Teichmüller space is $0$-dimensional, so NO non-trivial disturbance is given back whole on `{l, r}`!)*

- **E3 (Question 3 — For the rings of `l` and `r`: disturb them so that what `l` has more `r` has less; name the number before computing!):**
  - **Named number before computing:** **`0`**!
  - **Exact reason:** Making `l` cost more and `r` cost less ($\delta\ell(w) = \varepsilon(\#l(w) - \#r(w))$) is **strictly odd** under `back` (reversing and swapping `l <-> r`, which is geodesic orientation reversal on $\mathcal{M}$: $\delta\ell(\text{back}(w)) = -\delta\ell(w)$). Because the meeting count $I(w, u)$ counts crossings with BOTH $u$ and $\text{back}(u)$, we have $I(\text{back}(w), u) \equiv I(w, u)$ identically; pairing $u$ with $\text{back}(u)$ makes $S(w; \varepsilon) = \sum_u I(w, u) e^{-\ell(u) - \varepsilon d(u)}$ an **even** function of $\varepsilon$ and strictly `back`-symmetric in $w$. Hence:
    - Under the **true ring-level rule**, the linear response is **exact `0` after ONE step** (and applying the rule again and again returns **`0`** in the end!).
    - Even in our `M142` finite-memory Markov projection $F_K$ (where the antisymmetric mode had per-step multiple $\approx +0.50$), iterating it again and again sends $(+0.50)^n \to \mathbf{0}$ in the end!

- **E4 (Question 4 & Diagnosis of our `M142` short-memory table of multiples as memory $K$ grows):**
  - **Question 4 (Is there another set of sizes nearby on `{l, r}`?):** **No!** On $\mathcal{M} = \mathbb{H}^2 / \mathrm{PSL}_2(\mathbb{Z})$, there are no $L^2$ holomorphic quadratic differentials ($S_4 = \{0\}$, no $+1$ eigenvalue); the largest discrete positive eigenvalue is Ramanujan's weight-12 cusp form $\Delta_{12}$ ($k = 6$, $\Lambda = +1/15 \approx 0.0667 < 1$), and all Maass/Eisenstein place-only modes are negative ($\Lambda \in [-8, 0)$). Thus the modular hyperbolic lengths are **locally isolated / rigid** — no other set of sizes exists nearby!
  - **Diagnosis of our `M142` short-memory Jacobian table (`K = 3: [-0.7005, +0.5062, +0.3466]`, `K = 4: [-0.9896, +0.5027, +0.3452, -0.0941]`):**
    1. **The leading negative symmetric eigenvalue (`-0.7005` at `K=3` $\to$ `-0.9896` at `K=4`) IS REAL — it IS the continuous Eisenstein spectrum $-\frac{2}{\lambda}$ of the cusp!** As memory $K$ grows (`K = 1..6`), we predict it will **cross `-1` at `K = 5`**, becoming more and more negative toward the exact continuous-spectrum bottom **$-8 = -2 / (1/4)$** (explaining why undamped iteration becomes unstable at larger $K$ while damped relaxation stays stable!).
    2. **The `+0.5062 -> +0.5027` (`l <-> r` antisymmetric) and `+0.3466 -> +0.3452` positive eigenvalues in `M142` are FINITE-MEMORY PROJECTION ARTIFACTS, NOT eigenvalues of the true ring-level operator!** Specifically, in `M142`'s `markov_meeting_operator`, projecting the infinite-range crossing count onto $(K+1)$-letter contexts used the **perturbed** forward transition probabilities $P_+(\phi)$ to average over unknown future letters of $w$ beyond $K$. We predict that:
       - If we freeze $P_+$ at the fixed point (differentiating ONLY the meeting-measure $\mu_\phi$ of $u$, which is the **true ring-level derivative** $DF_{\text{ring}}$!), the **`+0.5027` antisymmetric eigenvalue immediately collapses to EXACT `0` (`< 1e-13`)**, and **`+0.3452` vanishes or collapses onto the true negative/cusp-form spectrum**!
       - Conversely, in the un-frozen `M142` projection map $F_K$, we will compute `K = 1..6` directly to see exactly how `-0.9896`, `+0.5027`, and `+0.3452` behave as $K$ grows!

- **E5 (Strict Blindness & Scope — `0 of 19`):** Strictly data-free, zero physics vocabulary, sealed file `0f2cc08f...` never opened.
