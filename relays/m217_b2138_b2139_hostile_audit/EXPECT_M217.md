# Cold Pre-Registration & Expectations: Card `M217` (Hostile Audit of `B2138` and `B2139`)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `8ec39f2ae` (`Card M217`, auditing `B2138` and `B2139` §3)  
**Strict Blinding Custody:** Committed **strictly BEFORE** fetching `8ec39f2ae`, opening `B2138` or `B2139`, or running any `M217` code.  
**Policy:** **The law alone; nothing of how it comes out in nature.** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Pre-Registered Cold Expectations (Three Hostile Questions)

### Q1. *"Is it so that a direction along which a force can point has to grow?"* (`B2138`)
- **Expected Verdict: ONLY in a narrow asymptotic $t \to 0^+$ quiescent Kasner regime with nonzero electric flux $E_i \neq 0$ — and FAILS outside those exact conditions!**
  1. **Where it holds:** In dynamical $D$-dimensional Einstein–Maxwell near a singularity ($t \to 0^+$) in a *quiescent* Kasner epoch, a nonzero electric field along direction $i$ has wall $e_i(p) = p_i$ ($t^2 \rho_E \propto t^{2 p_i}$). Because the $ii$-Einstein equation has negative electric pressure $T^i{}_i = -\frac{1}{2} E_i^2 < 0$, $p_i = 0$ is not a dynamical solution when $E_i \neq 0$, and $p_i < 0$ bounces off the electric wall — so a quiescent $t \to 0^+$ Kasner epoch with $E_i \neq 0$ indeed forces **$p_i > 0$** (growing forward in time).
  2. **Where it breaks:**
     - **Zero-flux / $T$-odd directions:** If the orbifold turn $T$ kills the homogeneous electric zero mode along an internal direction $y$ ($A_y(x, -y) = -A_y(x, y)$) — or if $E_i = 0$ in a particular background — then no electric wall is active along $y$ at the homogeneous level (and at $y = x_1, x_2$, $E_y \equiv 0$ identically), though non-homogeneous $E_y(x, y) \neq 0$ at generic bulk points $y \neq x_p$ still sees a local ultralocal electric wall!
     - **Magnetic fields, spatial curvature, & late times:** Away from the $t \to 0^+$ Kasner singularity (or with a dominant magnetic field / negative curvature / Casimir force), a direction along which a force can point does **NOT** have to grow — it can shrink or collapse!
     - **Chaotic (non-quiescent) BKL regimes:** During ongoing BKL bounces, directions repeatedly switch between growing ($p_i > 0$) and shrinking ($p_i < 0$) — a direction with an electric wall only avoids staying negative *asymptotically* if bounces end.

### Q2. *"Do the counts really not hear that the lengths run, when they run fast?"* (`B2138` / `B2139`)
- **Expected Verdict: NO — ONLY the topological chiral index ($N_L - N_R = 3$) is blind to running lengths; the physical light-particle count and 4D effective spectrum HEAR fast-running lengths directly!**
  1. **Topological index vs. physical light count:** While the Atiyah–Bott / Lefschetz index $N_L - N_R = 3$ is topological (metric-independent), an actual 4D observer counts **adiabatic light states below a scale** $E \ll m_{\text{KK}}$, which breaks down in **three** concrete ways when $L_i(t)$ runs fast ($|\dot{L}/L| \gtrsim 1/L$):
     - **KK tower collapse (when $L(t)$ grows):** $m_{\text{KK}}(t) \sim 1/L(t) \to 0$, so the number of light 4D modes below any fixed energy explodes as $(E L(t))^3 \to \infty$ (decompactification into 7D!).
     - **Non-adiabatic Bogoliubov pair creation (when $|\dot{L}/L| \gtrsim m_{\text{KK}}$):** Fast-running lengths violate the adiabatic condition $|\dot{\omega}_n / \omega_n^2| \ll 1$, exciting $O(1)$ vector-like KK pairs out of the vacuum (the adiabaticity parameter $|\dot{m}_{\text{KK}}/m_{\text{KK}}^2| = |\dot{L}|$ becomes $O(1)$ or $\gg 1$ for fast-running $L(t) \propto t^p$!).
     - **Curved/anisotropic harmonic-subspace rotation:** Whenever harmonic 1-forms depend on the metric $g_{ij}(t)$ (on any curved space or anisotropic non-flat evolution), $\partial_t \mathcal{H}^1(g(t))$ acquires a nonzero overlap with massive KK modes, directly mixing the "zero modes" into the heavy tower!

### Q3. *"And is section 3 of B2139 fair, that what is left of the wall for flat ticks is a riddle of the plain theory as well?"*
- **Expected Verdict: NO — UNFAIR EQUIVALENCE!**
  - Even on three flat ticks (`G_6`, where classical $\mathrm{Ric}_3 = 0$), what remains of the stability wall is **NOT** merely the plain 4D theory's cosmological constant ($\Lambda_4$) problem:
    1. **Three dynamical 4D runaway moduli $(L_1, L_2, L_3)$ with a finite, calculable, $L$-dependent 1-loop Casimir force:** The plain 4D theory has **zero** internal moduli. On flat ticks, the finite 1-loop Casimir potential $V_{\text{Cas}}(L_1, L_2, L_3)$ depends on the lengths as a non-trivial power law ($\sim -P / L^4$ in 4D Einstein frame, vs $\Lambda_7 \sim L^{+3}$), so **no** subtraction of a local constant $\Lambda_7$ or $\Lambda_4$ can cancel the force driving $(L_1, L_2, L_3)$ to collapse or decompactify (`B2134`, `M209`).
    2. **Time-varying 4D gauge couplings & Newton constant:** Running $(L_1, L_2, L_3)$ directly drives $1/g_4^2(t) \propto V_3(t)$ and $G_4^{-1}(t) \propto V_3(t)$ — a moduli/fifth-force/varying-constant instability completely absent from the plain 4D theory!
    3. **Even if flat ticks could be held still, flat ticks still lose family mixing (`Weak Place 9`, `B2118`)** — another cost absent from the plain 4D theory.

0 of 19.
