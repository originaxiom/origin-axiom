# Cold Pre-Registration & Expectations: Card `M216` (Hostile Audit of `B2137` §2 — BKL Billiards, Scalars, Gauge Components Along Further Directions, and Gauge–Higgs Unification)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `678464f04` (`Card M216`, auditing `B2137` §2)  
**Strict Blinding Custody:** Committed **strictly BEFORE** fetching `678464f04`, opening `B2137`, or running any `M216` code.  
**Policy:** **The law alone; nothing of how it comes out in nature.** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Pre-Registered Cold Expectations (Five Hostile Questions)

The sentence under hostile audit:
> *"what gives weight is no plain scalar, but a part of a force, or of gravity, along a further direction. It rests on this: near a beginning a plain scalar ends gravity's turns for any number of directions, and a part of a force does not; if histories are to go on without end, it has to be the second."*

### 1. Is the "if" (*"if histories are to go on without end"*) Worth Anything, or Put In for the Sentence's Sake?
- **Expected Verdict: PUT IN FOR THE SENTENCE'S SAKE (unearned classical-singularity postulate).**
- BKL chaotic turns occur strictly in **classical General Relativity as $t \to 0^+$** (curvature $R \sim t^{-2} \to \infty$, arbitrarily far beyond the UV cutoff where non-renormalizable 7D Einstein–Yang–Mills fails).
- Nothing on `docs/THE_ARGUMENT.md` asks for infinite classical BKL bounces as $t \to 0^+$ (indeed `docs/THE_ARGUMENT.md` uses a *finite* closed word $w$ with lengths at rest, Line 7). Requiring classical $t \to 0^+$ BKL chaos to persist forever solely to rule out a 4D scalar is an unmotivated extra postulate inserted after the fact.

### 2. Does a Scalar That Hears the Force (a Charged / Gauged Scalar $H$) End the Turns as Well?
- **Expected Verdict: YES — a gauged scalar ends BKL turns in the exact same way as a plain neutral scalar!**
- In $D = d + 1$ dimensions ($D = 4$ and $D = 7$), a gauged scalar $H$ coupled via $|D_M H|^2 = |\partial_M H - i g A_M H|^2$ still contributes kinetic energy $\frac{1}{2}|\dot{H}|^2 = q^2 / (2 t^2)$ to the Kasner constraint $\sum_{i=1}^d p_i^2 = 1 - q^2$, opening the all-positive quiescent region $p_i > 0$ ($\forall i$).
- At any all-positive Kasner point (e.g. $p_i = 1/d$, $q^2 = 1 - 1/d$), **every single wall vanishes as $t \to 0^+$**:
  - Gravitational curvature wall: $\alpha_{ijk} = 1 + p_i - p_j - p_k = 1 - 1/d > 0$;
  - Electric gauge wall: $e_i = p_i = 1/d > 0$;
  - Magnetic gauge wall: $b_{ij} = 1 - p_i - p_j = 1 - 2/d > 0$ ($d \ge 3$);
  - Covariant gradient / gauge-scalar wall $t^2 g^{ii}|D_i H|^2 \sim t^{2(1-p_i)}(\ln t)^2$: exponent $2(1 - 1/d) > 0$;
  - Charge-conserving angular kinetic energy $\rho^2 \dot{\theta}^2 \sim t^{-2}/(\ln t)^2 \ll \dot{\rho}^2 \sim t^{-2}$ is logarithmically subdominant.
- Thus even a **charged Higgs scalar coupled to the full gauge force** ends BKL turns (to be verified by direct coupled BKL ODE integration).

### 3. Does a Scalar With a Cost of Its Own (Potential $V(\phi)$) End the Turns as Well?
- **Expected Verdict: YES for every polynomial potential (including mass $m^2\phi^2$ and quartic Higgs $\lambda|\phi|^4$); NO ONLY for super-exponential (or steep double-exponential) potentials!**
- For any polynomial potential $V(\phi) \sim \phi^{2k}$, since $\phi \sim q \ln(1/t)$, $t^2 V(\phi) \sim t^2 (\ln t)^{2k} \to 0$ as $t \to 0^+$: completely negligible, so BKL turns STILL end!
- For a single exponential $V_0 e^{\kappa\phi}$, the $q < 0$ half-sphere still has $V \to 0$ (quiescent regime survives). For a steep double exponential $V_0 \cosh(\kappa\phi)$ with $\kappa > 2/\sqrt{1-1/d}$, the center of the quiescent cap bounces, while a small-$|q|$ sliver still survives. Only a **super-exponential** potential (such as $V_0 e^{\alpha \phi^2}$, where $t^2 V \sim t^2 e^{\alpha q^2 (\ln t)^2} \to \infty$ for every $q \neq 0$) restores BKL turns for a plain scalar.

### 4. Does What the Force Does Along a Further Direction ($A_y$) Still Go On Once That Direction Stands Still?
- **Expected Verdict: NO — THE CLEANEST KILL! The instant the further direction stands still ($g_{yy} = L^2 = \text{const}$, i.e., $p_y = 0$), $A_y$ BECOMES a plain 4D scalar and ENDS the turns!**
- In dynamical $D$-dimensional gravity ($p_y \neq 0$), $A_y$ avoids killing BKL turns ONLY because its electric energy scales as $t^2 \rho_E(A_y) \propto t^{2 p_y}$ (vanishing when $p_y > 0$, acting as an electric wall when $p_y < 0$).
- Once the extra direction stands still (`Line 7`: $g_{yy} = L^2 = \text{const} \implies p_y = 0$), $t^{2 p_y} = t^0$ is identically marginal: $\Phi(t) \equiv L^{-1} A_y(t)$ obeys $\dot{\Phi} = q/t$, enters the 4D Kasner constraint as $p_1^2 + p_2^2 + p_3^2 = 1 - q^2$, opens $p_1, p_2, p_3 > 0$, and **terminates 4D BKL turns identically to a plain 4D scalar!**
- **Fatal Catch-22:** Either the further direction stands still ($p_y = 0$) and $A_y$ ends the turns, OR the further direction unfreezes near $t \to 0^+$ ($p_y \neq 0$) and violates `Line 7` (*"lengths that stand still"*).
- **Bonus representation-theory kill on `docs/THE_ARGUMENT.md` itself:** Even ignoring BKL, inside $\mathrm{SU}(5)$ (`Lines 3–4`), the adjoint decomposes under $\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)$ as $(\mathbf{8},\mathbf{1})_0 \oplus (\mathbf{1},\mathbf{3})_0 \oplus (\mathbf{1},\mathbf{1})_0 \oplus (\mathbf{3},\mathbf{2})_{-5/6} \oplus (\overline{\mathbf{3}},\mathbf{2})_{+5/6}$ — containing **NO color-singlet weak doublet $(\mathbf{1}, \mathbf{2})_{+1/2}$**! And metric components $g_{ij}$ of gravity are $\mathrm{SU}(5)$-neutral singlets. So **neither** a part of $\mathrm{SU}(5)$ **nor** a part of gravity along a further direction can give electroweak mass to quarks and leptons without enlarging the gauge group beyond 5 letters!

### 5. Is It Known Already, by Another Name?
- **Expected Verdict: YES — BOTH halves are classic, standard literature:**
  1. **Belinskii–Khalatnikov (1973)** (*Sov. Phys. JETP 36, 591*) proved that a massless scalar terminates BKL chaos while a vector gauge field does not; **Demaret–Henneaux–Spindel (1985)** and **Damour–Henneaux–Nicolai (2000–2003)** (*Cosmological Billiards*, `hep-th/0212256`) classified all $D$-dimensional billiard walls for gravity, $p$-forms, Yang–Mills fields, and scalars (including Kaluza–Klein reduction turning $A_y$ into a chaos-killing scalar!).
  2. **Gauge–Higgs Unification (GHU) / Hosotani mechanism** (Manton 1979, Fairlie 1979, Hosotani 1983) for *"a part of a force along a further direction"* giving mass, and **Kaluza–Klein moduli/radions** (Kaluza 1921, Klein 1926) for *"a part of gravity along a further direction"*.

0 of 19.
