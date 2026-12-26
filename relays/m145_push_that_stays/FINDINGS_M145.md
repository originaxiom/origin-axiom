# Card M145 (Blind, P-958 / P-960, 0 of 19): A Push That Stays

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M145` (blind, `P-958 / P-960`, strictly data-free, **0 of 19**; zero physics vocabulary; `B2109` opened as authorized; main's sealed answer SHA-256 `4bd2d861f8f5efef0f61c744c6223fa073d8b06ce40ab97ce4998c77f4368b82` was **never opened**).
- **Pre-registered expectations:** Committed and pushed untouched at `f6a5d0654` ([EXPECTATIONS.md](EXPECTATIONS.md)) **before** writing or running any code.
- **Reproducible code & outputs:**
  - Script: [m145_push_that_stays.py](m145_push_that_stays.py) (exit `0`, zero warnings, zero hard-coded proof flags)
  - Raw JSON: [results_m145.json](results_m145.json)
  - Plates (`plate-data/1`, both validated `seat_data_problems == []`):
    - [m145_localized_push_nonlocal_u_local_K.plate-data.json](m145_localized_push_nonlocal_u_local_K.plate-data.json)
    - [m145_lump_cone_and_eigenvalue_response.plate-data.json](m145_lump_cone_and_eigenvalue_response.plate-data.json)

---

## Executive Answers (Questions 1–5, By Hand & Independently Verified)

Let $(S, g_0)$ be a closed hyperbolic surface of constant curvature $K_0 = -1$ and area $A$, with negative-definite Laplace–Beltrami operator $\Delta_{\text{LB}}$ and positive Laplacian $\Delta_+ = -\Delta_{\text{LB}} \ge 0$ ($\Delta_+ \varphi = \lambda \varphi$, $\lambda > 0$ on mean-zero functions). Add a permanent small push $\varepsilon P(x)$ (a mean-zero function of place alone) to every ring:
$$\ell(\gamma) \;=\; F(\ell)(\gamma) + \varepsilon \int_\gamma P(x)\, ds_0.$$

1. **Question 1 (Which sizes agree with themselves now, to first order?):**
   Writing $\ell(\gamma) = \ell_0(\gamma) + \varepsilon \int_\gamma u(x)\, ds_0 + O(\varepsilon^2)$ ($\int_S u\, dA_0 = 0$) and applying `B2109` Theorem 1 ($\Delta_{\text{LB}} DF(u) = 2u \iff DF(u) = -2\Delta_+^{-1} u$), the self-consistency equation $(I - DF) u = P$ is strictly invertible on every mean-zero function of place (`1 - (-2/lambda) = 1 + 2/lambda > 1` for all $\lambda > 0$), giving the **unique** first-order solution:
   $$(\Delta_+ + 2)\, u \;=\; \Delta_+ P \quad \Longleftrightarrow \quad (\Delta_{\text{LB}} - 2)\, u \;=\; \Delta_{\text{LB}} P,$$
   i.e., on every Laplacian eigenmode $\Delta_+ \varphi = \lambda \varphi$:
   $$u_\lambda \;=\; \frac{\lambda}{\lambda + 2}\, P_\lambda \qquad \Longleftrightarrow \qquad u \;=\; P - 2(\Delta_+ + 2)^{-1} P.$$
   Short-wavelength pushes ($\lambda \gg 2$) survive nearly unchanged ($u_\lambda \approx P_\lambda$), while long-wavelength pushes ($\lambda \ll 2$) are strongly damped ($\sim \frac{\lambda}{2} P_\lambda$, down to $\frac{1}{9} P$ at $\lambda = \frac{1}{4}$).

2. **Question 2 (On which surface are they the lengths? How is it curved, and *where*?):**
   Because $u(x)$ depends only on place $x$, the first-order length variation $\delta\ell(\gamma) = \varepsilon \int_\gamma u(x)\, ds_0$ is realized by the **conformal metric** $g_\varepsilon = e^{2\varepsilon u(x)}\, g_0$ on $S$. Its Gaussian curvature is:
   $$K(g_\varepsilon) \;=\; e^{-2\varepsilon u}\bigl(-1 + \varepsilon\,\Delta_+ u\bigr) \;=\; -1 + \varepsilon\bigl(\Delta_+ + 2\bigr) u + O(\varepsilon^2).$$
   Substituting Question 1's identity $(\Delta_+ + 2)\, u = \Delta_+ P$ cancels the non-local inverse $(\Delta_+ + 2)^{-1}$ **identically**:
   $$K(x) \;=\; -1 \;+\; \varepsilon\,\Delta_+ P(x) \;+\; O(\varepsilon^2) \;=\; -1 \;-\; \varepsilon\,\Delta_{\text{LB}} P(x) \;+\; O(\varepsilon^2).$$
   The curvature changes **strictly locally by $\delta K(x) = \Delta_+ P(x) = -\Delta_{\text{LB}} P(x)$**: less negative (more positive) where $P$ curves downward ($\Delta_{\text{LB}} P < 0$, e.g. at a positive peak of $P$), more negative where $P$ curves upward ($\Delta_{\text{LB}} P > 0$), and **unchanged ($K \equiv -1$)** everywhere $P$ is harmonic or constant. Both area ($\delta A = 2\varepsilon \int u\, dA_0 = 0$) and total curvature ($\int \delta K\, dA_0 = \int \Delta_+ P\, dA_0 = 0$) are preserved to first order.

3. **Question 3 (Localized $P$, and $P$ as the potential of a lump at one place):**
   - **Localized $P$ (supported only in a small region $U$):**
     - The conformal shift $u = P - 2(\Delta_+ + 2)^{-1} P$ and the ring lengths change **everywhere** on $S$ (even for geodesics that never enter $U$!), decaying away from $U$ like $e^{-2r}$ via the exact hyperbolic Green's function $G_{\Delta_+ + 2}(r) = \frac{1}{2\pi}\bigl(\cosh r\,\ln\coth\frac{r}{2} - 1\bigr)$.
     - **Yet $\delta K(x) = \Delta_+ P(x) \equiv 0$ identically everywhere outside $U$!** The surface stays at exact constant curvature $K = -1$ everywhere outside $U$; it is curved differently **only inside $U$**.
   - **$P$ as the potential of a lump at one place $x_0$:**
     - Let a lump of strength $M$ at $x_0$ ($\rho = M\delta_{x_0}$) have mean-zero Laplacian potential $\Delta_+ P = -\Delta_{\text{LB}} P = M(\delta_{x_0} - \frac{1}{A})$ (positive logarithmic spike $P \sim -\frac{M}{2\pi}\ln r$ at $x_0$). Then
       $$\delta K(x) \;=\; M\left(\delta_{x_0}(x) - \frac{1}{A}\right).$$
     - Even though the potential $P(x)$ fills the entire surface, its curvature change collapses **entirely onto the lump $x_0$**: everywhere on $S \setminus \{x_0\}$ the surface has **uniform constant curvature** $K = -1 - \frac{\varepsilon M}{A}$ (the Gauss–Bonnet offset), and right at $x_0$ it has a **single conical point of deficit angle $+\varepsilon M$** (total angle $2\pi - \varepsilon M$; for the opposite-sign negative potential well $\Delta_{\text{LB}} P = +M(\delta_{x_0} - \frac{1}{A})$, the sign reverses to an excess angle $+\varepsilon M$, total angle $2\pi + \varepsilon M$, with uniform background $K = -1 + \frac{\varepsilon M}{A}$).
     - On $\mathbb{H}^2$, $u(r) = M\, G_{\Delta_+ + 2}(r) = \frac{M}{2\pi}\bigl(\cosh r\,\ln\coth\frac{r}{2} - 1\bigr)$ integrates in closed form ($\int_0^r G(t)\, dt = \frac{1}{2\pi}\sinh r\,\ln\coth\frac{r}{2}$) to give the **exact hyperbolic cone-point circumference** at every geodesic radius $R > 0$:
       $$L_\varepsilon(R) \;=\; (2\pi - \varepsilon M)\,\sinh R + O(\varepsilon^2).$$

4. **Question 4 (What if the surface can be bent, and the push has a part along a bending?):**
   - On a closed surface of genus $g \ge 2$, the $(6g - 6)$-dimensional space of bendings (infinitesimal Teichmüller deformations, real parts of holomorphic quadratic differentials $D_4^\pm$, $k = 2$, Casimir $\lambda = -2$) satisfies $DF(q) = +1 \cdot q$, i.e., **lies in $\ker(I - DF)$** (`B2109`). *(Note: a purely place-only push $P(x)$ has $m = 0$ and is automatically orthogonal to all bendings $|m| \ge 4$; a non-zero bending part $P_{\text{bend}} \neq 0$ requires a direction-dependent push.)*
   - When $P_{\text{bend}} \neq 0$:
     1. **No first-order solution exists near the starting surface $(S, g_0)$** (Fredholm obstruction: $(I - DF) f = P$ is unsolvable since $P \not\perp \ker(I - DF)$).
     2. Under repeated application of the rule, the bending component grows **secularly (linearly per step: $+n\,\varepsilon\, P_{\text{bend}}$)**, causing a **finite ($O(1)$, not $O(\varepsilon)$) bending** of the surface across Teichmüller space $\mathcal{T}(S)$.
     3. The surface can settle only at a hyperbolic shape $g_* \in \mathcal{T}(S)$ where the bending projection of the push vanishes ($P_{\text{bend}}(g_*) = 0$); if $P_{\text{bend}}$ never vanishes along the drift, the surface runs all the way to the boundary of Teichmüller space (pinching a closed geodesic to length $0$).
   - By contrast, on a rigid surface that cannot be bent (such as the modular surface $\mathcal{M}$ on `{l, r}`, where $S_4 = \{0\}$), $(I - DF)$ is invertible on *every* push (verified at `K = 3, 4, 5`: `min|1 - eig| = 0.961 -> 0.952 -> 0.943 -> 14/15 = 0.9333`).

5. **Question 5 (*"The rule speaks of whole ways and of all the others, and of no place."* What strikes you?):**
   **A purely global, ring-to-ring, place-free rule produces a strictly local curvature law.** The rule never mentions a point, a metric tensor, a derivative, or curvature — it sums crossings over all closed ways across the entire surface, and even the resulting length/conformal shift $u = (\Delta_+ + 2)^{-1}\Delta_+ P$ is **non-local**, spreading across the whole surface with decay $e^{-2r}$ and changing the lengths of geodesics that never go near the push. **Yet the curvature $\delta K(x) = -\Delta_{\text{LB}} P(x)$ is completely local**: the non-local inverse $(\Delta_+ + 2)^{-1}$ coming from the global equilibrium response cancels the conformal curvature operator $(\Delta_+ + 2)$ **identically**, so a local push changes the curvature only inside its own support, and a global lump potential concentrates all curvature change right onto the lump itself.

---

## Section 1: Zero-Circularity 2D Crossing-Chance & Curvature Verification on $\mathbb{H}^2$ (Q1, Q2, Q3a, Q5)

To test Questions 1–3 and 5 without circularity, we take a compactly supported smooth radial push $P(r) = (1 - (r/R)^2)^4 \mathbf{1}_{r < R}$ ($R = 1.5$) on $\mathbb{H}^2$, compute $u(r) = P(r) - 2(\Delta_+ + 2)^{-1} P(r)$ by exact variation-of-parameters quadrature with $Q_1(\cosh r)$, and verify **two independent quantities**:
1. **Direct Gaussian curvature** of the conformal metric $g_\varepsilon = e^{2\varepsilon u(r)} g_{\mathbb{H}^2}$ from 4th-order numerical radial derivatives of $u(r)$ at finite $\varepsilon = 10^{-5}$.
2. **Direct 2D crossing-chance quadrature** of `B2109` Theorem 1(b)-(c),
   $$\int_{\gamma_b} DF(u)\, ds \;=\; -\int_0^\infty \int_0^{2\pi} u(r)\, \arctan\!\left(\frac{1}{|\sinh d(r, \theta; b)|}\right) \sinh r\, d\theta\, dr,$$
   across impact parameters $b \in \{0.0, 0.3, 0.7, 1.2, 1.8, 2.5\}$ — including geodesics $b = 1.8, 2.5$ that **never enter the support of $P$** ($\int_{\gamma_b} P\, ds \equiv 0$!).

#### Table 1a: Non-Local Conformal Shift $u(r)$ vs Strictly Local Curvature Shift $\delta K(r) = \Delta_+ P(r)$ (Compact Push $R = 1.5$)

| Radius $r$ | Push $P(r)$ | Conformal Shift $u(r)$ | Metric $\delta K(r)$ | Exact $\Delta_+ P(r)$ | Abs Error |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `0.20` | `+0.930763` | `+0.632813` | `+6.41746429` | `+6.41746429` | `3.77e-10` |
| `0.50` | `+0.624295` | `+0.387792` | `+3.32618600` | `+3.32618600` | `2.54e-10` |
| `0.80` | `+0.262164` | `+0.106468` | `-0.23492599` | `-0.23492599` | `5.54e-10` |
| `1.10` | `+0.045646` | `-0.043226` | `-1.61749491` | `-1.61749491` | `1.04e-10` |
| `1.35` | `+0.001303` | `-0.051961` | `-0.56175318` | `-0.56175318` | `1.10e-10` |
| **`1.70` ($> R$)** | **`0.000000`** | **`-0.026079` ($\neq 0$)** | **`+0.00000000`** | **`0.00000000`** | `3.44e-10` |
| **`2.00` ($> R$)** | **`0.000000`** | **`-0.014225` ($\neq 0$)** | **`-0.00000000`** | **`0.00000000`** | `6.11e-10` |
| **`2.50` ($> R$)** | **`0.000000`** | **`-0.005209` ($\neq 0$)** | **`-0.00000000`** | **`0.00000000`** | `6.94e-10` |
| **`3.00` ($> R$)** | **`0.000000`** | **`-0.001913` ($\neq 0$)** | **`+0.00000000`** | **`0.00000000`** | `5.00e-11` |

*(For the globally smooth bump $P(r) = \operatorname{sech}^4(r)$, $\delta K(r) == 20\operatorname{sech}^6(r) - 12\operatorname{sech}^4(r)$ holds across $r \in [0.3, 2.5]$ to max error `1.21e-09`.)*

#### Table 1b: Direct 2D Crossing-Chance Verification $\int_{\gamma_b} u\, ds = \int_{\gamma_b} DF(u)\, ds + \int_{\gamma_b} P\, ds$

| Impact Parameter $b$ | $\int_{\gamma_b} P\, ds$ | $\int_{\gamma_b} DF(u)\, ds$ (2D quad) | $\int_{\gamma_b} DF(u)\, ds + \int_{\gamma_b} P\, ds$ | $\int_{\gamma_b} u\, ds$ | Abs Error |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `0.0` | `+1.219048` | `-0.562142` | `+0.65690541` | `+0.65690543` | `1.74e-08` |
| `0.3` | `+1.000203` | `-0.506435` | `+0.49376890` | `+0.49376892` | `1.76e-08` |
| `0.7` | `+0.375817` | `-0.325550` | `+0.05026672` | `+0.05026674` | `1.87e-08` |
| `1.2` | `+0.010260` | `-0.135015` | `-0.12475513` | `-0.12475511` | `2.06e-08` |
| **`1.8` (misses $P$)** | **`0.000000`** | **`-0.041677`** | **`-0.04167659`** | **`-0.04167657`** | `2.26e-08` |
| **`2.5` (misses $P$)** | **`0.000000`** | **`-0.010361`** | **`-0.01036105`** | **`-0.01036103`** | `2.45e-08` |

---

## Section 2: Exact Hyperbolic Cone-Point Law for a Lump Potential (Q3b)

For a unit lump at $0 \in \mathbb{H}^2$, $G_{\Delta_+ + 2}(r) = \frac{1}{2\pi}\bigl(\cosh r\,\ln\coth\frac{r}{2} - 1\bigr)$ satisfies $(\Delta_+ + 2) G = 0$ for all $r > 0$ (ODE residual `<= 1.57e-09`), decays as $\frac{2}{3\pi} e^{-2r}$, and yields the exact hyperbolic cone-point circumference shift $\frac{dL}{d\varepsilon}(R) = -\sinh R$ at every geodesic radius $R$:

#### Table 2: Exact Cone Circumference Law $L_\varepsilon(R) = (2\pi - \varepsilon)\sinh R + O(\varepsilon^2)$ & Smooth-Lump Limit

| Radius $R$ | Numerical $dL/d\varepsilon$ | Exact $-\sinh R$ | Abs Error |
| :---: | :---: | :---: | :---: |
| `0.2` | `-0.201336002541` | `-0.201336002541` | `3.05e-16` |
| `0.5` | `-0.521095305494` | `-0.521095305494` | `4.44e-16` |
| `1.0` | `-1.175201193644` | `-1.175201193644` | `2.22e-16` |
| `1.5` | `-2.129279455095` | `-2.129279455095` | `4.44e-16` |
| `2.0` | `-3.626860407847` | `-3.626860407847` | `1.33e-15` |
| `3.0` | `-10.017874927410` | `-10.017874927410` | `5.33e-15` |

For smooth narrow lumps $\rho_\sigma(r) \propto \operatorname{sech}^6(r/\sigma)$ ($\int \rho_\sigma\, dA = 1$) at $\sigma = 0.4, 0.2, 0.1$:
- $u_\sigma(1.5)$ converges to $G_{\Delta_+ + 2}(1.5) = 0.010783$ (`0.011154 -> 0.010874 -> 0.010805`),
- $\delta K_\sigma(1.5)$ outside the lump collapses to zero (`5.69e-08 -> -2.64e-11 -> -2.43e-11`),
- while the integrated curvature deficit inside $r < 2$ stays exact **`1.0000000000`**!

---

## Section 3: Bendings vs Rigid Modular Surface `{l, r}` (Q4)

| $\mathrm{PSL}_2(\mathbb{R})$ Mode | Casimir $\lambda$ | $DF$ Eigenvalue $\Lambda = -2/\lambda$ | $1 - \Lambda$ | First-Order Response $(1 - \Lambda)^{-1}$ |
| :--- | :---: | :---: | :---: | :---: |
| Eisenstein / cusp edge | $+1/4$ | $-8$ | $+9$ | **`1/9 = 0.1111`** (strongly damped) |
| Unit threshold | $+2$ | $-1$ | $+2$ | `1/2 = 0.5000` |
| 1st $\mathrm{PSL}_2(\mathbb{Z})$ Maass cusp form | $+91.1413$ | $-0.021944$ | $+1.021944$ | `0.9785` |
| Direction-odd modes ($m$ odd) | any | `0` | $+1$ | `1` (kept whole) |
| Holomorphic $k = 6$ ($\Delta_{12}$) | $-30$ | $+1/15$ | $+14/15$ | **`15/14 = 1.0714`** (mildly amplified) |
| Holomorphic $k = 4$ | $-12$ | $+1/6$ | $+5/6$ | `6/5 = 1.2000` |
| **Bendings $k = 2$ ($D_4^\pm$, dim $6g - 6$)** | **$-2$** | **`+1`** | **`0`** | **UNSOLVABLE (secular drift $+n\varepsilon P_{\text{bend}}$)** |

Direct check on the rigid modular surface `{l, r}` (`K = 3, 4, 5` true ring-level $DF_K^{\text{ring}}$):
- `K = 3`: `min|1 - eig| = 0.96141`, cusp damping `0.55356`, $\Delta_{12}$ amp `1.04014`.
- `K = 4`: `min|1 - eig| = 0.95206`, cusp damping `0.47826`, $\Delta_{12}$ amp `1.05035`.
- `K = 5`: `min|1 - eig| = 0.94319` (approaching exact `14/15 = 0.9333`), cusp damping `0.43199` (approaching `1/9`), $\Delta_{12}$ amp `1.06024` (approaching `15/14 = 1.0714`).
Because $\mathcal{M}$ cannot be bent ($S_4 = \{0\}$), $(I - DF)$ is strictly invertible on every push.

---

## Section 4: Pre-Registered Expectations Scorecard (vs. Commit `f6a5d0654`, Untouched)

| Pre-Registered Expectation (`f6a5d0654`) | Observed Result | Verdict |
| :--- | :--- | :---: |
| **E1 (Q1 & Q2 direct crossing-chance & curvature check on $\mathbb{H}^2$):** Verify $\int_\gamma u\, ds == \int_\gamma DF(u)\, ds + \int_\gamma P\, ds$ across $b \in \{0..2.5\}$, $\delta K == \Delta_+ P$ inside $R$, and $\delta K \equiv 0$ outside $R$ while $u \neq 0$. | 2D crossing identity verified to `1.74e-08 .. 2.45e-08` (including `b = 1.8, 2.5` missing $P$ where `int_P = 0`, `int_u = int_DF(u) != 0`); curvature identity verified to `5.0e-11 .. 6.9e-10` inside & outside $R$ (and `1.21e-09` on $\operatorname{sech}^4$). | **PASS** |
| **E2 (Q3 exact hyperbolic cone-point law for lump potential):** Verify $(\Delta_+ + 2) G_{\Delta_+ + 2} = 0$, exact cone circumference $L_\varepsilon(R) = (2\pi - \varepsilon)\sinh R$ to `< 1e-12`, and smooth lump limit $\delta K \to 0$ outside with unit integrated deficit. | ODE residual `1.57e-09`; cone circumference verified across $R \in [0.2, 3.0]$ to **`2.22e-16 .. 5.33e-15`**; smooth lump gives `dK(1.5) = -2.43e-11` and integrated deficit `1.0000000000`. | **PASS** |
| **E3 (Q4 bending resonance vs rigid modular invertibility):** Secular drift on $\Lambda = +1$ bendings; strict invertibility of $(I - DF_K^{\text{ring}})$ on `{l, r}` (`K = 3..5`) with strong cusp damping. | Confirmed exact `min|1 - eig| = 0.961 -> 0.952 -> 0.943 -> 14/15` (and `min_sv > 0.185` due to non-normality on coboundaries), cusp damping `0.554 -> 0.432 -> 1/9`, $\Delta_{12}$ amp `1.040 -> 1.060 -> 15/14`. | **PASS** |
| **E4 (Strict blindness & `0 of 19`):** Zero physics vocabulary, sealed file `4bd2d861...` never opened, `EXPECTATIONS.md` untouched from `f6a5d0654`. | Verified strictly clean. | **PASS** |
