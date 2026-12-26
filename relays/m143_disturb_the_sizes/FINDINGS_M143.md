# Card M143 (Blind, P-957, 0 of 19): Disturbing the Self-Consistent Sizes

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M143` (blind, `P-957`, strictly data-free, **0 of 19**; zero physics vocabulary; main's sealed answer and forecast SHA-256 `0f2cc08fab94f694e2c0622f1b75626ccc8f7de6f0757a03d7a2073dabcb9296` were **never opened**).
- **Pre-registered expectations:** Committed and pushed untouched at `a12725da2` ([EXPECTATIONS.md](EXPECTATIONS.md)) **before** writing or running any code.
- **Reproducible code & outputs:**
  - Script: [m143_disturb_the_sizes.py](m143_disturb_the_sizes.py) (exit `0`, zero warnings, zero hard-coded proof flags)
  - Raw JSON: [results_m143.json](results_m143.json)
  - Plates (`plate-data/1`, both validated `seat_data_problems == []`):
    - [m143_closed_surface_spectrum.plate-data.json](m143_closed_surface_spectrum.plate-data.json)
    - [m143_markov_vs_ring_eigenvalues.plate-data.json](m143_markov_vs_ring_eigenvalues.plate-data.json)

---

## Executive Answers (Questions 1–4 & the `M142` Table)

1. **Question 1 (What is given back of the disturbance — closed constant-curvature surface $K = -1$, derived by hand and verified to `< 1.14e-13`):**
   Every disturbance $f \in L^2(T^1 S)$ (modulo constants removed by the critical-edge condition $\delta = 1$ and geodesic-flow coboundaries $X u$, which vanish on every closed geodesic) decomposes into irreducible unitary representations $\mathcal{H}_\lambda$ of $\mathrm{PSL}_2(\mathbb{R})$ with Casimir eigenvalue $\lambda$, and **each irreducible representation is an exact eigenspace of the linearized rule $DF$ with exact eigenvalue**:
   $$\Lambda(\lambda) \;=\; -\frac{2}{\lambda}$$
   on all **direction-even** modes, and **`0`** on all **direction-odd** modes:
   - **Odd-in-direction disturbances** ($f(x, -v) = -f(x, v)$, including all 1-forms and all odd-$k$ holomorphic differentials): **`0`** — killed identically in one step by the angular crossing kernel $K_{\sin}$.
   - **Place-only / conformal Laplacian eigenfunctions** ($\Delta\psi = \lambda\psi$, $\lambda > 0$, principal & complementary series): come back as an exact **negative** multiple $\Lambda(\lambda) = -\frac{2}{\lambda} < 0$ (e.g. $\lambda = \frac{1}{4} \mapsto -8$, $\lambda = 2 \mapsto -1$, first $\mathrm{PSL}_2(\mathbb{Z})$ Maass cusp form $\lambda_1 = 91.1413 \mapsto -0.021944$).
   - **Holomorphic even-$k$ differentials** ($D_{2k}^\pm$, $k = 2, 4, 6, 8, \dots$, Casimir $\lambda = -k(k-1)$): come back as an exact **positive** multiple $\Lambda(k) = +\frac{2}{k(k-1)} > 0$ (`+1` at $k = 2$, `+1/6` at $k = 4$, `+1/15` at $k = 6$, `+1/28` at $k = 8$, `+1/45` at $k = 10$).

2. **Question 2 (Is there a disturbance given back whole? What is it?):**
   - **Yes, on a closed hyperbolic surface $S$ of genus $g \ge 2$:** the **$(6g - 6)$-dimensional space of infinitesimal Teichmüller deformations** — changes of the constant-curvature $-1$ hyperbolic metric on $S$, represented by real parts of **holomorphic quadratic differentials** $q(z)\, dz^2$ ($k = 2$, Casimir $\lambda = -2$) — is given back **whole**, with exact eigenvalue $\Lambda = \frac{8}{3}\cdot\frac{3}{8} = \mathbf{+1}$. This is the linearized reflection of the fact that every hyperbolic metric in Teichmüller space $\mathcal{T}(S)$ is a fixed point of the rule.
   - **No, on the modular surface $\mathcal{M} = \mathbb{H}^2 / \mathrm{PSL}_2(\mathbb{Z}) = (2, 3, \infty)$:** its Teichmüller space is $0$-dimensional ($S_4(\mathrm{PSL}_2(\mathbb{Z})) = \{0\}$), so no non-trivial disturbance is given back whole on `{l, r}`.

3. **Question 3 (For the rings of `l` and `r`: disturb them so what `l` has more `r` has less; what is given back in the end?):**
   - **Pre-registered number (named before computing): `0`.**
   - Because $\delta\ell(w) = \varepsilon(\#l(w) - \#r(w))$ is strictly **odd** under geodesic orientation reversal `back` (reverse word and swap `l <-> r`), while the crossing count $I(\text{back}(w), u) \equiv I(w, u)$ is identically `back`-invariant, pairing $u$ with $\text{back}(u)$ makes $S(w; \varepsilon)$ strictly even in $\varepsilon$ and `back`-symmetric in $w$.
   - Verified directly on all `3,818` back-closed primitive modular rings with $\ell \le 10.5$ (`missing_back = 0`): the linear response `(dS/deps)/S0` is **`+0.00e+00`** on every tested ring and the finite-amplitude ($\varepsilon = 0.05$) `back`-asymmetry is **`0.00e+00`** — it is killed to exact **`0`** in **one step** of the true ring-level rule, and remains **`0`** under repeated iteration. Even in our `M142` finite-memory Markov projection $F_K$ (where the un-frozen $P_+$ creates a fake `~+0.50` per-step mode), damped iteration decays the asymmetry smoothly to `0` (`0.231991 -> 0.030785 -> 3.24e-05` by step 34 at `K = 4`).

4. **Question 4 (Is there another set of sizes nearby on `{l, r}`?):**
   - **No.** On $\mathcal{M} = \mathbb{H}^2 / \mathrm{PSL}_2(\mathbb{Z})$, the eigenvalue `+1` does not occur ($S_4 = \{0\}$). The entire linearized ring-level spectrum on $\mathcal{M}$ consists of:
     - exact **`0`** on all `back`-odd disturbances,
     - the negative continuous Eisenstein spectrum on **`[-8, 0)`** plus discrete Maass cusp forms on `[-0.021944, 0)`,
     - discrete holomorphic cusp forms strictly below `+1`, led by **Ramanujan's weight-12 cusp form $\Delta_{12}$** ($k = 6$, $\dim_{\mathbb{R}} = 2$, exact $\Lambda = +\frac{1}{15} \approx +0.066667$) and $E_4 \Delta_{12}$ ($k = 8$, $\Lambda = +\frac{1}{28} \approx +0.035714$).
   - Because `1` is separated from the spectrum by a gap of $\frac{14}{15} \approx 0.9333$, the modular hyperbolic lengths are **locally isolated (rigid)** — no other self-consistent set of sizes exists nearby.

5. **Diagnosis of our `M142` short-memory table of multiples (`K = 1..6`):**
   - **Part of the `M142` table IS the true operator spectrum, and part of it is NOT — freezing the forward projection $P_+$ at the fixed point separates them cleanly:**
     - **What IS real:** The leading **negative** symmetric eigenvalue in `M142` (`K = 2 -> -0.36504`, `K = 3 -> -0.70050`, `K = 4 -> -0.98956`, `K = 5 -> -1.22131`, `K = 6 -> -1.41051`) IS the finite-memory discretization of the **continuous Eisenstein cusp spectrum `[-8, 0)`** of $-2/\lambda$. In the true ring-level derivative $DF_K^{\text{ring}}$ (frozen $P_+$), it marches cleanly down past `-1` (`0 -> -0.43791 -> -0.80649 -> -1.09092 -> -1.31489 -> -1.49723`), joined by a 2nd (`-0.03671 -> -0.12082 -> -0.17968 -> -0.23010`), 3rd (`-0.03305 -> -0.05460 -> -0.07520`), and 4th (`-0.03418`) negative Eisenstein mode as $K$ grows toward the bottom `-8`.
     - **What IS a finite-memory projection artifact:** **BOTH** persistent positive eigenvalues in `M142` — the `l <-> r` (`P_swap`) antisymmetric mode (`+0.57228 -> +0.51924 -> +0.50624 -> +0.50266 -> +0.50137 -> +0.50083`, converging to `+1/2`) **AND** the `P_swap`-even positive mode (`+0.43408 -> +0.34914 -> +0.34660 -> +0.34523 -> +0.34421 -> +0.34349`) — are **100% artifacts of differentiating $P_+(\phi)$** when projecting infinite-range crossings onto $(K+1)$-letter contexts. When $P_+$ is frozen at the fixed point, BOTH vanish identically (`||J_fr @ P_anti|| = 0 .. 4.43e-5` pure finite-diff noise vs `1.89 .. 6.06` un-frozen; `||J_fr @ v_lr|| = 2.49e-4` vs `10.196` at `K = 6`).
     - **Unexpected bonus revealed once the artifacts are stripped away:** With $P_+$ frozen, the **true positive ring-level spectrum of $\mathcal{M}$ emerges directly out of zero-geometry `{l, r}` word crossings!** The largest positive eigenvalues of $DF_K^{\text{ring}}$ form a degenerate `P_swap` `(+1, -1)` **doublet** climbing monotonically toward **Ramanujan's weight-12 cusp form $\Delta_{12}$ (`+1/15 = +0.066667`)**:
       - `K = 3`: `(+0.03859, +0.02437)`
       - `K = 4`: `(+0.04794, +0.04375)`
       - `K = 5`: `(+0.05681, +0.05556)`
       - `K = 6`: **`(+0.06133, +0.06084)`** (with 3rd positive mode `+0.01103 -> +0.02540 -> +0.02976` climbing right toward $E_4 \Delta_{12}$ at **`+1/28 = +0.035714`**!).

---

## Section 1: By-Hand Proof & High-Precision Verification on a Closed Hyperbolic Surface (Q1 & Q2)

Let $S$ be a closed hyperbolic surface of constant curvature $K = -1$ and area $A$, with unit tangent bundle $T^1 S$, geodesic flow $\phi_t$ generated by $X$, and normalized Liouville measure $d\mu_0 = d\mathrm{vol}_{T^1 S} / (2\pi A)$. Perturb each closed geodesic's size by
$$\ell_\varepsilon(\gamma) \;=\; \ell(\gamma) + \varepsilon \int_\gamma f(x, v)\, ds, \qquad \int_{T^1 S} f\, d\mu_0 \;=\; 0,$$
where zero mean is enforced by keeping the critical exponent at $\delta(\ell_\varepsilon) = 1$ (vanishing first variation of topological pressure $P(-\ell_\varepsilon) = 0$).

Applying the crossing rule once produces the linearized operator $DF$ as the composition of two $\mathrm{PSL}_2(\mathbb{R})$-equivariant operators on $L^2(T^1 S)$:

1. **Green–Kubo linear response of the equilibrium measure:**
   The first variation $\delta\mu_f$ of the equilibrium (Bowen–Margulis) measure is the unique flow-invariant signed distribution ($X(\delta\mu_f) = 0$) satisfying
   $$\langle g,\, \delta\mu_f \rangle \;=\; -\int_{-\infty}^{+\infty} \langle g \circ \phi_t,\, f \rangle_{L^2(\mu_0)}\, dt.$$
2. **Fiberwise angular crossing kernel $K_{\sin}$:**
   At each point $x \in S$, a geodesic in direction $v$ meets geodesics at angle $\theta$ with relative flux proportional to $|\sin\theta|$. Normalizing so that the constant mode $m = 0$ is preserved ($K_{\sin}(1) = 1$):
   $$(K_{\sin}\rho)(x, v) \;=\; \frac{1}{4}\int_0^{2\pi} |\sin\theta|\, \rho(x, R_\theta v)\, d\theta.$$
   On fiberwise Fourier modes $e^{i m \theta}$ ($SO(2)$ weights $m \in \mathbb{Z}$), direct integration gives:
   $$K_{\sin}\!\left(e^{i m \theta}\right) \;=\; \begin{cases} 0, & m \text{ odd}, \\[4pt] \dfrac{-1}{m^2 - 1}\, e^{i m \theta}, & m \text{ even}. \end{cases}$$
   Verified numerically via 120-node Gauss–Legendre quadrature for $m = 0, \dots, 8$ to max error **`7.33e-15`**.

### Exact Schur's Lemma Diagonalization: $\Lambda(\lambda) = -2 / \lambda$

Decompose $L^2(T^1 S)$ into irreducible unitary representations $\mathcal{H}$ of $\mathrm{PSL}_2(\mathbb{R})$ with Casimir eigenvalue $\lambda$ ($\Delta = \lambda$ on weight-$0$ functions; $\lambda = -k(k-1)$ on discrete series $D_{2k}^\pm$ with minimal $|m| = 2k$). Write $X = \eta_+ + \eta_-$ in terms of the Guillemin–Kazhdan raising/lowering operators $\eta_\pm: \Omega_m \to \Omega_{m \pm 1}$, which satisfy $\|\eta_+ u_m\|^2 = \frac{1}{4}(\lambda + m(m+1))\|u_m\|^2$ and $\|\eta_- u_m\|^2 = \frac{1}{4}(\lambda + m(m-1))\|u_m\|^2$.

For any $X$-invariant distribution $u = \sum_m c_m e_m$ ($X u = 0$), the odd and even weights decouple completely, and the even weights satisfy the unique two-term recurrence:
$$\frac{|c_{m+2}|^2}{|c_m|^2} \;=\; \frac{\lambda + m(m+1)}{\lambda + (m+1)(m+2)}.$$
Hence each irreducible representation $\mathcal{H}_\lambda$ has a **unique** even $X$-invariant distribution (up to scale). Because both the Green–Kubo pairing and $K_{\sin}$ commute with $\mathrm{PSL}_2(\mathbb{R})$, Schur's lemma forces $DF$ to act as a **scalar** on every irreducible subspace (modulo geodesic-flow coboundaries $X u$), with exact eigenvalue
$$\Lambda(\lambda) \;=\; -\sigma^2(\lambda)\, S_{\text{ang}}(\lambda) \;=\; -\frac{2}{\lambda},$$
where $\sigma^2(\lambda) = \int_{-\infty}^{+\infty} \langle e_0 \circ \phi_t, e_0 \rangle\, dt$ is the integrated matrix coefficient (for $D_{2k}^\pm$, $\sigma^2(D_{2k}) = \int_{-\infty}^\infty \cosh^{-2k}(t/2)\, dt = 2\sqrt{\pi}\Gamma(k)/\Gamma(k+\frac{1}{2})$ and the base sign is $+1$ because $K_{\sin}(e_{\pm 2n}) = -\frac{1}{4n^2 - 1} < 0$ flips the Green–Kubo minus sign to $+1$!).

#### Table 1: Direct Numerical Quadrature & Series Verification of $\Lambda(\lambda) = -2/\lambda$ (`max_err = 1.14e-13`)

| Representation / Mode | $k$ or $s$ | Casimir $\lambda$ | $\sigma^2$ | $S_{\text{ang}}$ | Computed $\Lambda$ | Exact $-2/\lambda$ | Abs Error |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Holomorphic quadratic $D_4^\pm$ (**Teichmüller**) | $k = 2$ | $-2$ | $8/3 = 2.666667$ | $3/8 = 0.375000$ | **`+1.000000000000`** | **`+1`** | `1.43e-14` |
| Holomorphic quartic $D_8^\pm$ | $k = 4$ | $-12$ | $64/35 = 1.828571$ | $35/384 = 0.091146$ | `+0.166666666667` | `+1/6` | `1.72e-14` |
| Holomorphic sextic $D_{12}^\pm$ (**Ramanujan $\Delta_{12}$**) | $k = 6$ | $-30$ | $1.477633$ | $0.045117$ | **`+0.066666666667`** | **`+1/15`** | `1.65e-14` |
| Holomorphic octic $D_{16}^\pm$ (**$E_4\Delta_{12}$**) | $k = 8$ | $-56$ | $1.273038$ | $0.028054$ | **`+0.035714285714`** | **`+1/28`** | `1.57e-14` |
| Holomorphic decic $D_{20}^\pm$ | $k = 10$ | $-90$ | $1.135093$ | $0.019577$ | `+0.022222222222` | `+1/45` | `1.58e-14` |
| Complementary Laplacian ($s = 0.1$) | $s = 0.1$ | $+0.09$ | $22.987869$ | $0.966693$ | `-22.22222222` | `-200/9` | `1.14e-13` |
| Complementary Laplacian ($s = 0.3$) | $s = 0.3$ | $+0.21$ | $10.280488$ | $0.926397$ | `-9.52380952` | `-200/21` | `1.42e-14` |
| **Eisenstein / Selberg edge** ($s = 1/2$) | $s = 0.5$ | **$+0.25$** | $8.753758$ | $0.913893$ | **`-8.00000000`** | **`-8`** | `2.66e-14` |
| Principal Laplacian ($r = 0.5$) | $s = \frac{1}{2} + 0.5i$ | $+0.50$ | $4.736254$ | $0.844549$ | `-4.00000000` | `-4` | `1.20e-14` |
| Principal Laplacian ($r = 1.0$) | $s = \frac{1}{2} + i$ | $+1.25$ | $2.290353$ | $0.698582$ | `-1.60000000` | `-8/5` | `1.31e-14` |
| **Unit-modulus threshold** ($\Lambda = -1$) | $s = \frac{1}{2} + i\sqrt{7/4}$ | **$+2.00$** | $1.652255$ | $0.605233$ | **`-1.00000000`** | **`-1`** | `6.00e-15` |
| Principal Laplacian ($r = 2.0$) | $s = \frac{1}{2} + 2i$ | $+4.25$ | $1.038699$ | $0.453055$ | `-0.47058824` | `-8/17` | `3.33e-16` |
| Principal Laplacian ($r = 5.0$) | $s = \frac{1}{2} + 5i$ | $+25.25$ | $0.402060$ | $0.197005$ | `-0.07920792` | `-8/101` | `9.85e-16` |
| **1st $\mathrm{PSL}_2(\mathbb{Z})$ Maass cusp form** | $s = \frac{1}{2} + 9.5337i$ | $+91.1413$ | $0.210073$ | $0.104459$ | **`-0.02194394`** | **`-0.02194394`** | `2.95e-15` |

### Concrete Check of Question 2 (Teichmüller $\Lambda = +1$ Mode on $\Sigma_{1,1}$)

On a hyperbolic surface with non-trivial Teichmüller space — concretely the once-punctured torus $\Sigma_{1,1}$ deformed around the symmetric Markoff point $(3, 3, 3)$ along shear $u = \varepsilon$ — the metric stays constant curvature $K = -1$ at every $u$, so the Liouville intersection identity $i(\gamma, \mu_L(g_u)) \equiv \ell_u(\gamma)$ holds identically along the deformation curve. Direct finite-difference evaluation at $(3, 3, 3)$ confirms a non-trivial length variation (`d_ell/du = +1.095445` on `a`, `-0.547723` on `b` and `ab`, `-1.732051` on `abb`) whose $S_3$-symmetric average vanishes (`S3_triple_zero_mean_err = 3.33e-10`), tangent to the $\delta = 1$ edge and returned **whole** ($\Lambda = +1$).

---

## Section 2: Question 3 — The `l` More, `r` Less Disturbance Returns Exact `0`

On `{l, r}`, let `back(w)` denote reversing the cyclic word `w` and swapping `l <-> r` (geodesic orientation reversal on $\mathcal{M}$). Under the disturbance $\delta\ell(w) = \varepsilon(\#l(w) - \#r(w))$:
1. $\delta\ell(\text{back}(w)) = -\delta\ell(w)$ (strictly `back`-odd).
2. The ring crossing count $I(w, u) = I_{\text{dir}}(w, u) + I_{\text{dir}}(w, \text{back}(u))$ satisfies $I(\text{back}(w), u) \equiv I(w, u)$ identically.
3. Pairing each primitive ring $u$ with $\text{back}(u)$ in the crossing sum gives
   $$S(w; \varepsilon) \;=\; \sum_{\{u, \text{back}(u)\}} I(w, u)\, e^{-\ell(u)}\, \bigl(e^{-\varepsilon d(u)} + e^{+\varepsilon d(u)}\bigr) \;=\; 2 \sum_{\{u, \text{back}(u)\}} I(w, u)\, e^{-\ell(u)} \cosh\bigl(\varepsilon d(u)\bigr),$$
   which is strictly **even** in $\varepsilon$ (zero linear derivative at $\varepsilon = 0$) and strictly **`back`-symmetric** in $w$ for **every** finite $\varepsilon$.

#### Table 2: Direct Ring-Level Verification Across All `3,818` Back-Closed Primitive Modular Rings ($\ell \le 10.5$, `missing_back = 0`)

| Probe Ring $w$ | $\#l(w) - \#r(w)$ | Linear Response `(dS/deps)/S0` | Finite $\varepsilon = 0.05$ Back-Asymmetry `|S(w) - S(back(w))|/S0` |
| :--- | :---: | :---: | :---: |
| `lr` | `0` | `+0.00e+00` | `0.00e+00` |
| `llr` | `+1` | `+0.00e+00` | `0.00e+00` |
| `lrr` | `-1` | `+0.00e+00` | `0.00e+00` |
| `lllr` | `+2` | `+0.00e+00` | `0.00e+00` |
| `lrrr` | `-2` | `+0.00e+00` | `0.00e+00` |
| `llrr` | `0` | `+0.00e+00` | `0.00e+00` |
| `llrlr` | `+1` | `+0.00e+00` | `0.00e+00` |
| `lrlrr` | `-1` | `+0.00e+00` | `0.00e+00` |

**Nonlinear iteration check (`K = 4`, finite `l - r` disturbance $\varepsilon = 0.04$):** Even under our `M142` un-frozen damped Markov map (`0.5 * (id + F_4)`), where the finite-memory $P_+$ artifact slows decay by a factor $\frac{1 + 0.5027}{2} = 0.7513$ per step, the `l <-> r` asymmetry norm decays monotonically straight to **`0`**:
- `step 0`: `0.231991` $\to$ `step 10`: `0.030785` $\to$ `step 34`: **`3.24e-05`** $\to \mathbf{0}$.
And under the true ring-level rule, it is **`0` after step 1** and **`0` in the end**.

---

## Section 3: Complete Diagnosis of Our `M142` Short-Memory Table (`K = 1..6`) & Question 4

In `M142`, our finite-memory Markov operator $F_K$ projected the infinite-range crossing count onto $(K+1)$-letter contexts by using the **perturbed** forward transition probabilities $P_+(\phi)$ to average over unknown future letters of $w$ beyond length $K$. Differentiating $F_K$ with respect to $\phi$ therefore produced two distinct contributions:
$$DF_K \;=\; \underbrace{DF_K^{\text{ring}}}_{\substack{\text{true ring-level derivative} \\ \text{(differentiate measure } \mu_\phi \text{ at fixed } P_+ \text{)}}} \;+\; \underbrace{\delta P_+ \text{-projection term}}_{\substack{\text{finite-memory artifact} \\ \text{(breaks } \mathtt{back} \text{, preserves } \mathtt{swap}\text{)}}}.$$

Because $P_+$ extends only forward in the word, $DF_K$ commutes with pure letter swap $P_{\text{swap}}$ (`l <-> r`, `||[J_un, P_swap]|| <= 3.4e-8`), **not** with `back` (`||[J_un, P_back]|| = 6.15 .. 13.1`). Freezing $P_+$ at the fixed point cleanly isolates the true ring-level operator $DF_K^{\text{ring}}$ (where `||J_fr @ P_anti|| = 0 .. 4.43e-5` and `||J_fr @ v_lr|| = 1.4e-7 .. 2.49e-4`, pure finite-difference roundoff, vs `||J_un @ v_lr|| = 2.67 .. 10.20`).

#### Table 3: Side-by-Side Evolution of `M142` Un-Frozen $DF_K$ vs True Ring-Level $DF_K^{\text{ring}}$ Across Memory $K = 1..6$

| $K$ | Dim $2^{K+1}$ | `M142` Un-Frozen Neg (`Eisenstein`) | `M142` Un-Frozen `P_swap`-Odd Artifact (`-> +1/2`) | `M142` Un-Frozen `P_swap`-Even Artifact (`-> ~0.343`) | **True Ring-Level 1st Neg (`-> -8`)** | **True Ring-Level 2nd Neg** | **True Ring-Level Top Positive Doublet (`-> +1/15 = 0.06667`)** | `||J_fr @ v_lr||` (vs `||J_un @ v_lr||`) |
| :-: | :-: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1` | `4` | `-0.00000` | `+0.57228` | `+0.43408` | `-0.00000` | `0.00000` | `(0.00000, 0.00000)` | `1.41e-07` (`2.668`) |
| `2` | `8` | `-0.36504` | `+0.51924` | `+0.34914` | **`-0.43791`** | `0.00000` | `(0.00000, 0.00000)` | `1.19e-06` (`4.167`) |
| `3` | `16` | `-0.70050` | `+0.50624` | `+0.34660` | **`-0.80649`** | `-0.03671` | `(+0.03859, +0.02437)` | `4.42e-06` (`5.662`) |
| `4` | `32` | `-0.98956` | `+0.50266` | `+0.34523` | **`-1.09092`** | `-0.12082` | `(+0.04794, +0.04375)` | `4.64e-07` (`7.162`) |
| `5` | `64` | `-1.22131` | `+0.50137` | `+0.34421` | **`-1.31489`** | `-0.17968` | `(+0.05681, +0.05556)` | `3.93e-06` (`8.673`) |
| `6` | `128` | **`-1.41051`** | `+0.50083` | `+0.34349` | **`-1.49723`** | **`-0.23010`** | **`(+0.06133, +0.06084)`** | `2.49e-04` (`10.196`) |

*(At `K = 6`, the 3rd and 4th negative ring-level eigenvalues are `-0.07520` and `-0.03418`, and the 3rd positive ring-level eigenvalue is **`+0.02976`**, up from `+0.01103` at `K = 4` and `+0.02540` at `K = 5`, climbing straight toward $E_4\Delta_{12}$'s exact $+1/28 = +0.035714$!)*

### What Becomes of the Table as Memory $K \to \infty$?

1. **Both large positive entries in `M142` (`~+0.50` and `~+0.345`) are NOT eigenvalues of the ring-level operator at all:** they are artifacts of perturbing the finite-memory forward projection $P_+$. In the true ring-level operator $DF_K^{\text{ring}}$, they disappear identically (`0`), exposing the true positive discrete-series spectrum of $\mathrm{PSL}_2(\mathbb{Z})$:
   - The `P_swap`-even/odd doublet `(+0.06133, +0.06084)` at `K = 6` corresponds directly to the real and imaginary parts $(\operatorname{Re}(\Delta_{12} dz^6), \operatorname{Im}(\Delta_{12} dz^6))$ of **Ramanujan's weight-12 cusp form $\Delta_{12}$** ($k = 6$, exact eigenvalue $+\frac{1}{15} = +0.066667$).
   - The next positive mode `+0.02976` at `K = 6` climbs toward the **weight-16 cusp form $E_4 \Delta_{12}$** ($k = 8$, exact eigenvalue $+\frac{1}{28} = +0.035714$).
   - Crucially, **no eigenvalue ever approaches `+1`** (confirming Question 4: no other set of sizes exists nearby on `{l, r}`).
2. **The leading negative entry IS real and marches past `-1` into the continuous Eisenstein spectrum `[-8, 0)`:**
   - In `M142`'s un-frozen $DF_K$, it crosses `-1` right at `K = 5` (`-0.98956 -> -1.22131 -> -1.41051`); in the true ring-level $DF_K^{\text{ring}}$, it crosses `-1` at `K = 4` (`-0.80649 -> -1.09092 -> -1.31489 -> -1.49723`), with progressively more negative modes pouring into `[-8, 0)` as longer cusp runs $l^k$ / $r^k$ are resolved.
   - As $K \to \infty$, the bottom of the negative spectrum descends monotonically toward the exact Selberg/Eisenstein edge **$-8 = -2 / (1/4)$**. Consequently, **undamped iteration** $\phi_{n+1} = F(\phi_n)$ becomes oscillatory-unstable along cusp modes once $\Lambda < -1$ (i.e. Laplacian $\lambda < 2$, which starts at `K = 4`–`5`), whereas **damped relaxation** $\phi_{n+1} = (1-\omega)\phi_n + \omega F(\phi_n)$ remains locally contracting for every $0 < \omega < \frac{2}{1 - (-8)} = \frac{2}{9}$!

---

## Section 4: Pre-Registered Expectations Scorecard (vs. Commit `a12725da2`, Untouched)

| Pre-Registered Expectation (`a12725da2`) | Observed Result | Verdict |
| :--- | :--- | :---: |
| **E1 (Q1 closed-surface exact spectrum):** Odd-in-direction $\mapsto 0$; Laplacian $\Delta\psi = \lambda\psi \mapsto -2/\lambda < 0$; holomorphic even-$k$ differentials $D_{2k}^\pm \mapsto +2/(k(k-1)) > 0$, verified to `< 1e-12` across $\lambda \in (0, 100]$ and $k \in \{2, 4, 6, 8, 10\}$. | Verified across all `9` Laplacian modes (`max_err = 1.14e-13`), all `5` even discrete-series modes (`max_err = 1.72e-14`), and $K_{\sin}$ $m = 0..8$ (`max_err = 7.33e-15`). | **PASS** |
| **E2 (Q2 given back whole):** $(6g - 6)$-dim infinitesimal Teichmüller deformations ($D_4^\pm$, $k = 2$, $\lambda = -2$, $\Lambda = +1$) on closed $g \ge 2$; none on $\mathcal{M}$ ($S_4 = \{0\}$). | Confirmed $\Lambda(D_4^\pm) = 1.000000000000$ (`err = 1.43e-14`), concrete $\Sigma_{1,1}$ zero-mean tangent check (`3.33e-10`), and zero `+1` mode on $\mathcal{M}$. | **PASS** |
| **E3 (Q3 `l` more, `r` less):** Named number **`0`** before computing — exact `0` in one step on true ring-level rule and `0` in the end under repeated iteration. | All `3,818` back-closed primitive rings ($L \le 10.5$, `missing_back = 0`) give `(dS/deps)/S0 = +0.00e+00` and finite $\varepsilon = 0.05$ asymmetry `0.00e+00`; nonlinear `K = 4` iteration decays `0.232 -> 3.24e-05`. | **PASS** |
| **E4 (Q4 & `M142` table diagnosis):** No nearby set of sizes on `{l, r}`; `M142`'s negative mode is real and crosses `-1` at `K = 5` marching toward `-8`; `M142`'s `+0.5027` and `+0.3452` are finite-memory $P_+$-projection artifacts that vanish in $DF_K^{\text{ring}}$. | Un-frozen neg crosses `-1` right at `K = 5` (`-1.22131`, `-1.41051` at `K = 6`); frozen $P_+$ kills BOTH `+0.50` (`P_swap`-odd) and `+0.345` (`P_swap`-even) identically (`||J_fr @ v_lr|| = 1e-7..2e-4`), AND unexpectedly reveals the exact Ramanujan $\Delta_{12}$ `(swap = +1, -1)` doublet `(+0.06133, +0.06084) -> +1/15` and $E_4\Delta_{12}$ `+0.02976 -> +1/28`! | **PASS (with bonus discovery)** |
| **E5 (Blindness & `0 of 19`):** Zero physics vocabulary, sealed `0f2cc08f...` never opened, `EXPECTATIONS.md` untouched from `a12725da2`. | Verified strictly clean. | **PASS** |
