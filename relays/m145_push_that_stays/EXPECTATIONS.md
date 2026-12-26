# Pre-Registered Expectations — Card M145: A Push That Stays (Blind, P-958 / P-960, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M145` (blind, `P-958 / P-960`, strictly data-free, **0 of 19**; zero physics vocabulary; `B2109` opened as explicitly authorized; main's sealed answer SHA-256 `4bd2d861f8f5efef0f61c744c6223fa073d8b06ce40ab97ce4998c77f4368b82` was **never opened**).
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M145`. Every equation and geometric conclusion below is derived strictly **by hand** from `B2109` and 2D conformal geometry.

---

## By-Hand Derivation for Questions 1–5

Let $(S, g_0)$ be a closed hyperbolic surface of constant curvature $K_0 = -1$ and area $A$, with negative-definite Laplace–Beltrami operator $\Delta_{\text{LB}}$ (and positive Laplacian $\Delta_+ = -\Delta_{\text{LB}} \ge 0$, eigenvalues $\lambda > 0$ on mean-zero functions). Add a permanent small push $\varepsilon P(x)$ (a function of place $x \in S$ alone, with $\int_S P\, dA_0 = 0$) to every ring:
$$\ell(\gamma) \;=\; F(\ell)(\gamma) + \varepsilon \int_\gamma P(x)\, ds_0.$$

### 1. Question 1 — Which sizes agree with themselves now, to first order?
Write $\ell(\gamma) = \ell_0(\gamma) + \varepsilon \int_\gamma u(x)\, ds_0 + O(\varepsilon^2)$ with $\int_S u\, dA_0 = 0$. By `B2109` Theorem 1, $DF(u) = w$ satisfies $\Delta_{\text{LB}} w = 2u$ (equivalently $\Delta_+ w = -2u$, eigenvalue $\Lambda(\lambda) = -2/\lambda < 0$ on every mode $\Delta_+ \varphi = \lambda \varphi$). The fixed-point condition $u = DF(u) + P$ becomes:
$$(I - DF)\, u \;=\; P \quad \Longleftrightarrow \quad \bigl(\Delta_+ + 2\bigr)\, u \;=\; \Delta_+ P \quad \Longleftrightarrow \quad \bigl(\Delta_{\text{LB}} - 2\bigr)\, u \;=\; \Delta_{\text{LB}} P.$$
Because $1 - \Lambda(\lambda) = 1 + \frac{2}{\lambda} > 1$ for every $\lambda > 0$, $(I - DF)$ is strictly invertible on all mean-zero functions of place. The **unique** first-order self-consistent sizes are $\ell(\gamma) = \ell_0(\gamma) + \varepsilon \int_\gamma u(x)\, ds_0 + O(\varepsilon^2)$, where on each Laplacian eigenmode $\Delta_+ \varphi = \lambda \varphi$:
$$u_\lambda \;=\; \frac{\lambda}{\lambda + 2}\, P_\lambda \qquad \Longleftrightarrow \qquad u \;=\; \Delta_+ (\Delta_+ + 2)^{-1} P \;=\; P - 2(\Delta_+ + 2)^{-1} P.$$
*(Short-wavelength pushes $\lambda \gg 2$ are kept almost whole, $u_\lambda \approx P_\lambda$; long-wavelength pushes $\lambda \ll 2$ are strongly damped by $\frac{\lambda}{2}$, down to $\frac{1}{9} P$ at $\lambda = \frac{1}{4}$.)*

### 2. Question 2 — On which surface are they the lengths? How is it curved, and *where*?
Because $u(x)$ depends only on place $x$ (independent of direction), the first variation of geodesic length $\delta\ell(\gamma) = \varepsilon \int_\gamma u(x)\, ds_0$ is realized to first order by the **conformal metric**
$$g_\varepsilon \;=\; e^{2\varepsilon u(x)}\, g_0.$$
Its Gaussian curvature is given to first order by the exact 2D conformal curvature formula:
$$K(g_\varepsilon) \;=\; e^{-2\varepsilon u}\bigl(K_0 + \varepsilon\,\Delta_+ u\bigr) \;=\; -1 + \varepsilon\bigl(\Delta_+ u + 2 u\bigr) + O(\varepsilon^2) \;=\; -1 + \varepsilon\bigl(\Delta_+ + 2\bigr) u + O(\varepsilon^2).$$
Substituting Question 1's identity $(\Delta_+ + 2)\, u = \Delta_+ P$ cancels the non-local inverse $(\Delta_+ + 2)^{-1}$ **identically**:
$$K(x) \;=\; -1 \;+\; \varepsilon\,\Delta_+ P(x) \;+\; O(\varepsilon^2) \;=\; -1 \;-\; \varepsilon\,\Delta_{\text{LB}} P(x) \;+\; O(\varepsilon^2).$$
Thus the surface is $(S, e^{2\varepsilon u} g_0)$, whose curvature changes **purely locally by $\delta K(x) = \Delta_+ P(x) = -\Delta_{\text{LB}} P(x)$**: it becomes less negative (more positive) where $P$ curves downward ($\Delta_{\text{LB}} P < 0$, e.g. at a positive peak of $P$), more negative where $P$ curves upward ($\Delta_{\text{LB}} P > 0$), and stays **exactly $K = -1$** everywhere $P$ is harmonic (or constant). Area is preserved to first order ($\delta A = 2\varepsilon \int u\, dA_0 = 0$) and total curvature is preserved ($\int \delta K\, dA_0 = \int \Delta_+ P\, dA_0 = 0$).

### 3. Question 3 — Localized $P$, and $P$ as the potential of a lump at one place
- **Case A ($P$ supported only in a small region $U$):**
  - The conformal factor $u = P - 2(\Delta_+ + 2)^{-1} P$ and the ring lengths change **everywhere** on $S$ (the nonlocal tail $-2(\Delta_+ + 2)^{-1} P$ spreads outside $U$ with exact hyperbolic decay $e^{-2r}$ via the Legendre $Q_1$ Green's function).
  - **Yet the curvature change $\delta K(x) = \Delta_+ P(x)$ vanishes identically outside $U$!** Every point of $S \setminus U$ stays at exact constant curvature $K = -1$; curvature changes **only inside $U$** where $P \neq 0$.
- **Case B ($P$ is the Laplacian potential of a lump at one place $x_0$):**
  - Let $\rho(x)$ be a localized lump of total strength $M$ at $x_0$ (point lump $\rho = M\delta_{x_0}$) with mean-zero potential satisfying $\Delta_+ P = -\Delta_{\text{LB}} P = \rho - \frac{M}{A}$ (positive logarithmic spike $P \sim -\frac{M}{2\pi}\ln r$ at $x_0$; for the opposite-sign well $\Delta_{\text{LB}} P = +(\rho - \frac{M}{A})$, flip the sign of $\delta K$ below):
    $$\delta K(x) \;=\; \Delta_+ P(x) \;=\; M\left(\delta_{x_0}(x) - \frac{1}{A}\right).$$
  - Even though the potential $P(x)$ is non-zero **everywhere** on $S$, its curvature change collapses **entirely onto the lump $x_0$ itself**: away from $x_0$, the surface has **uniform constant curvature** $K = -1 - \frac{\varepsilon M}{A}$ (the tiny Gauss–Bonnet offset), and right at $x_0$ it develops a **single conical point of deficit angle $+\varepsilon M$** (total cone angle $2\pi - \varepsilon M$; or excess angle $+\varepsilon M$, total angle $2\pi + \varepsilon M$, for the opposite-sign potential well).
  - On $\mathbb{H}^2$, the exact Green's function of $(\Delta_+ + 2)$ is elementary:
    $$G_{\Delta_+ + 2}(r) \;=\; \frac{1}{2\pi}\, Q_1(\cosh r) \;=\; \frac{1}{2\pi}\left(\cosh r\,\ln\coth\frac{r}{2} - 1\right) \;\sim\; \frac{2}{3\pi}\, e^{-2r} \quad (r \to \infty),$$
    and its radial integral is $\int_0^r G_{\Delta_+ + 2}(t)\, dt = \frac{1}{2\pi}\sinh r\,\ln\coth\frac{r}{2}$, yielding the exact hyperbolic cone-point circumference law at every geodesic radius $R > 0$:
    $$L_\varepsilon(R) \;=\; (2\pi - \varepsilon M)\,\sinh R + O(\varepsilon^2).$$

### 4. Question 4 — A bendable surface with a push having a part along a bending
- On a closed hyperbolic surface of genus $g \ge 2$, the $(6g - 6)$-dimensional space of bendings (infinitesimal Teichmüller deformations, real parts of holomorphic quadratic differentials $D_4^\pm$, $k = 2$, Casimir $\lambda = -2$) satisfies $DF(q) = +1 \cdot q$, i.e., **lies in $\ker(I - DF)$**.
- *(Note: a purely place-only push $P(x)$ has $m = 0$ and is automatically orthogonal to all bendings $|m| \ge 4$; a bending component $P_{\text{bend}} \neq 0$ requires a direction-dependent push with a quadratic-differential component.)*
- Whenever $P_{\text{bend}} \neq 0$:
  1. **No first-order solution exists around the starting surface $(S, g_0)$** (Fredholm obstruction: $(I - DF) f = P$ is unsolvable because $P \not\perp \ker(I - DF)$).
  2. Under repeated application of the rule, the bending component grows **secularly (linearly per step: $+n\,\varepsilon\, P_{\text{bend}}$)**, producing a **finite ($O(1)$, not $O(\varepsilon)$) bending** across Teichmüller space $\mathcal{T}(S)$!
  3. The deformed surface can only come to rest at a hyperbolic surface $g_* \in \mathcal{T}(S)$ where the bending projection of the push vanishes ($P_{\text{bend}}(g_*) = 0$); if $P_{\text{bend}}$ never vanishes along the flow, it drives the surface all the way to the boundary of Teichmüller space (pinching a closed geodesic).
  4. Conversely, on a rigid surface that cannot be bent (such as the modular surface $\mathcal{M}$ on `{l, r}`, where $S_4 = \{0\}$), $(I - DF)$ is invertible on *every* disturbance (even direction-dependent ones), so a unique first-order solution always exists.

### 5. Question 5 — What strikes you about the answer to Question 2?
The rule is **purely global and place-free**: it speaks only of whole closed rings and sums over all other rings across the entire surface, never mentioning a point, a metric, or a derivative — and even the resulting length/conformal shift $u = (\Delta_+ + 2)^{-1}\Delta_+ P$ is **non-local**, spreading exponentially ($e^{-2r}$) over the whole surface. **Yet the curvature $\delta K(x) = -\Delta_{\text{LB}} P(x)$ is strictly local!** The non-local inverse $(\Delta_+ + 2)^{-1}$ created by the global ring-to-ring equilibrium response cancels the conformal curvature operator $(\Delta_+ + 2)$ **identically**, so a local push curves the surface **only where the push sits**, and a global potential of a lump curves the surface **only where the lump sits**.

---

## Pre-Registered Numerical Verification Targets (Before Code)

- **E1 (Direct Crossing-Chance Quadrature of Q1 & Q2 on $\mathbb{H}^2$):** For both a smooth compactly supported radial bump $P(r) = (1 - (r/R)^2)^4 \mathbf{1}_{r < R}$ ($R = 1.5$) and a smooth decaying bump $P(r) = \operatorname{sech}^4(r)$, solve $(\Delta_+ + 2) u = \Delta_+ P$ independently, compute $\int_\gamma DF(u)\, ds$ directly via 2D quadrature of `B2109`'s exact crossing chance $N(d) = \frac{2}{\pi}\arctan(1/\sinh d)$ across impact parameters $b \in \{0, 0.3, 0.7, 1.2, 1.8, 2.5\}$, and verify $\int_\gamma u\, ds == \int_\gamma DF(u)\, ds + \int_\gamma P\, ds$ to `< 1e-8` (and finite-$\varepsilon$ curvature $\delta K(r) == \Delta_+ P(r)$ to `< 1e-10`, with **exact $\delta K(r) = 0$ to `< 1e-12` for all $r > R$ even while $u(r) \neq 0$**!).
- **E2 (Exact Hyperbolic Cone-Point Law for a Lump Potential — Q3):** Verify $G_{\Delta_+ + 2}(r) = \frac{1}{2\pi}(\cosh r\,\ln\coth(r/2) - 1)$ solves $(\Delta_+ + 2) G = 0$ ($r > 0$) to `< 1e-13`, verify exact perimeter deficit $L_\varepsilon(R) = (2\pi - \varepsilon)\sinh R + O(\varepsilon^2)$ across $R \in [0.2, 3.0]$ to `< 1e-12`, and verify for a narrow smooth lump $\rho_\sigma$ that $\delta K_\sigma(r) \to 0$ outside the lump while $\int_{r < R} \delta K_\sigma\, dA \to +1$.
- **E3 (Resonance / Secular Drift on Bendings — Q4):** Verify linear secular growth $f_n = n\, c_b\, q$ on the $\Lambda = +1$ bending mode ($D_4^\pm$), plus unique invertibility of $(I - DF_K^{\text{ring}})$ on the rigid modular surface `{l, r}` (`K = 3, 4, 5`, verifying `min_sv(I - DF_K^{ring}) > 0.9` and strong cusp-mode damping $\frac{1}{1 - \Lambda_{\min}} < 0.45$).
- **E4 (Strict Blindness & `0 of 19`):** Zero physics vocabulary, sealed file `4bd2d861...` never opened.
