# Pre-Registered Expectations — Card `M136` (`B2072`, `P-906`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Timestamp:** `2026-12-25` (committed **before** fetching/reading `B2072` on `origin/main @ 715692493`)
- **Embargo:** Strictly keeping silent on the blind `M107` premise (*"matter in one version"*).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

---

## Pre-Registered Expectations for All Three Questions of `M136`

1. **Section 1's proof & *"cannot be taken apart"*:**
   - Expect §1 to invoke Palais's theorem (1959) / natural differential operators on a smooth 3-manifold $N$ with no metric, connection, orientation, or spin structure: among irreducible $\mathrm{GL}(3, \mathbb{R})$ tensor bundles (1-jet natural bundles $F^1(N)$), the only $\mathrm{Diff}(N)$-natural linear first-order differential operator is the exterior derivative $d : \Omega^p \to \Omega^{p+1}$ (and its orientation-twisted twin $d : \Omega^p \otimes \mathrm{or}_N \to \Omega^{p+1} \otimes \mathrm{or}_N$, equivalently metric-free divergence on multivector densities $\Lambda^{3-p}(TN) \otimes \mathrm{Dens}(N)$).
   - **Expected potential gaps hidden by *"cannot be taken apart"* and the setup:**
     - (a) **Reducibility irony:** A single irreducible $\mathrm{GL}(3, \mathbb{R})$-bundle $\Omega^p$ has NO self-map $d : \Omega^p \to \Omega^p$; $d$ maps *between* distinct irreps $\Omega^p \to \Omega^{p+1}$, so any field carrying a self-contained law is necessarily **reducible** (e.g. $\Omega^* = \bigoplus_{p=0}^3 \Omega^p$, or even just $\Omega^0 \oplus \Omega^1$ — why all four degrees and not just a scalar $\Omega^0$ with $df = 0$?!).
     - (b) **Orientation-twisted pseudoforms / multivector densities** ($\Omega^p \otimes \mathrm{or}_N \cong \Lambda^{3-p}(TN) \otimes \mathrm{Dens}(N)$) are distinct irreps of $\mathrm{GL}(3, \mathbb{R})$ that also carry $d$ (giving `(0,0,0,1)` instead of `(1,0,0,0)`).
     - (c) **Non-semisimple / indecomposable $\mathrm{GL}(3, \mathbb{R})$ representations** (via the non-compact center $\ln|\det|$ Jordan blocks) and **higher-order jet bundles** ($F^k(N)$, $k \ge 2$, such as 1-jet bundles $J^1(E)$ with the natural first-order Spencer operator, or affine connections with curvature): *"cannot be taken apart"* (if read as *irreducible* of $\mathrm{GL}(3, \mathbb{R})$) restricts to 1st-order semisimple tensor bundles without ruling out $F^k(N)$ ($k \ge 2$) or nonlinear operators (like Lie brackets on $TN$). We will test the 2-jet obstruction map $\Phi_E$ directly in Python across all low-weight $\mathrm{GL}(3, \mathbb{R})$ Young diagrams, density weights, and indecomposable $\ln|\det|$ extensions.

2. **Section 3 — Putting *"nothing is given on the history's space"* in place of *"matter is the forms"*: is that 1-for-1?**
   - **Expectation: NO (or only with hidden extra clauses).**
   - *"Nothing is given on the history's space"* (no metric/orientation/spin) does **NOT** by itself give:
     - (i) a **linear first-order** law (as opposed to no law, nonlinear, or higher-order),
     - (ii) **all four degrees** $\Omega^0 \oplus \Omega^1 \oplus \Omega^2 \oplus \Omega^3$ (as opposed to just a scalar $\Omega^0$ with $df = 0$, or a single pair $\Omega^p \oplus \Omega^{p+1}$),
     - (iii) the operator **$d + d^*$** (since $d^*$ needs a metric!),
     - (iv) the asymmetry explaining why **4D spacetime** IS given a metric & spin structure while the **3D history's space** is given nothing (nor the chiral parity lock $\gamma_5 = (-1)^p$).

3. **Section 4, point 1 — *"an energy needs lengths"*: does that take the reading away, or limit it?**
   - **Expectation — SHARP DILEMMA THAT UNDERMINES THE SELECTION MECHANISM (NOT JUST A MILD LIMIT):**
     - **What survives:** For any chosen metric $g$, Hodge theory makes $\ker(d + d^*_g) \cong H^*_{\text{orb}}(N)$ metric-independent (topological), and unlike spinors (since $\widetilde{\mathrm{GL}}^+(3, \mathbb{R})$ has no faithful finite-dimensional linear representation), the *bundle* $\Omega^*(N)$ can be defined pre-metrically.
     - **Why it takes the *derivation* ("nothing is given $\implies$ forms") away:**
       1. With **truly no metric**, $d^*$ does not exist; the equation $d\omega = 0$ has an **infinite-dimensional** kernel (all exact forms $d\alpha$), yielding $H^*(N)$ only if exact forms are declared gauge redundancies (a topological $p$-form gauge field, NOT a matter fermion!).
       2. Conversely, once a **metric IS allowed** to enter the energy, inner product, gauge action $\int F \wedge *_g F$, and $d^*_g$ (and flat geometry `B2068`), Palais's metric-free rigidity **breaks**: *every* pre-metric $\mathrm{GL}(3, \mathbb{R})$ tensor bundle ($C^\infty$, $TN$, $S^2 T^*N$, etc.) now acquires natural metric-dependent laws and energies, so *"the bundle needs no metric"* no longer singles out forms (it only rules out spinors without a frame)!
