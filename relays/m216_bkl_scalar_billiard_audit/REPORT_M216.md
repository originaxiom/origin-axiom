# Hostile Audit (`Card M216`): `B2137` Section 2 — BKL Turns, Scalars, Standing-Still Extra Directions, and Gauge–Higgs Unification

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `678464f04` (`Card M216`, auditing `B2137` §2)  
**Method Label (Protocol §12):** Recomputed on another family of model, with expectations committed first ([`EXPECT_M216.md`](./EXPECT_M216.md) committed cold at `5ede533b8` strictly before fetching `678464f04` or reading `B2137`); independent Kasner-billiard maximin optimization (`d = 3, 6, 9, 10`, reproducing Demaret–Henneaux–Spindel $D_c = 11$ and Damour–Henneaux gauge restoration) + exact `DOP853` Hamiltonian BKL ODE integrations (`H_err <= 3.0e-13`) + explicit 24-generator $\mathfrak{su}(5)$ decomposition.  
**Independent Script & Output:** [`m216_bkl_billiards_and_ghu_audit.py`](./m216_bkl_billiards_and_ghu_audit.py), [`m216_audit_run.txt`](./m216_audit_run.txt) (exit `0`).  
**Scope Policy:** **The law alone; nothing of how it comes out in nature.** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Result

The mathematical billiard fact in `B2137` §2's table (a free massless scalar ends classical BKL turns in any $D \ge 4$, whereas a dynamical $D$-dimensional 1-form gauge field does not) is **independently reproduced** — **and the headline sentence built on it BREAKS on four separate fronts:**

> **Sentence under audit (`B2137` §2):** *"what gives weight is no plain scalar, but a part of a force, or of gravity, along a further direction... if histories are to go on without end, it has to be the second."*

| Question in `M216` | Direct Verdict | Key Computed Evidence (`m216_audit_run.txt`) |
|---|---|---|
| **1. Is the "if" worth anything, or put in for the sentence's sake?** | **Put in for the sentence's sake — AND false dichotomy!** | Classical BKL chaos lives strictly at $t \to 0^+$ ($R \sim t^{-2} \to \infty$, beyond the UV cutoff where non-renormalizable 7D Einstein–YM fails). Even granting the "if", it does **not** force an extra-dimensional gauge/gravity scalar: both **(a)** a plain 4D scalar with a super-exponential potential (Q3) and **(b)** a 4D composite fermion-bilinear Higgs (spinors have $\rho \propto t^{-1} \ll t^{-2}$ and never end BKL turns, Belinskii–Khalatnikov 1976 / Damour–Spindel 2011) keep BKL turns going with **zero** further directions! |
| **2. Does a scalar that hears the force (charged/gauged scalar $H$) end the turns as well?** | **YES — ends turns identically to a plain neutral scalar!** | Maximin wall strictly positive in every $d$: `mu = +0.3333` ($d=3$), `+0.1667` ($d=6$), `+0.1000` ($d=10$). Exact `DOP853` ODE with nonzero gauge charge $Q = 0.5$ + electric + covariant-gradient $|D_i H|^2$ walls (`H_err = 3.9e-15`): **`0` bounces**, `p_min_end = +0.3333`, quiescent forever. |
| **3. Does one with a cost of its own (potential $V(\phi)$) end the turns?** | **YES for every polynomial potential (mass $m^2\phi^2$, quartic $\lambda\phi^4$); NO for super-exponential $V_0 e^{\alpha\phi^2}$!** | Exact `DOP853` ODEs (`H_err <= 3.0e-13`): mass & quartic Higgs both give **`0` bounces** (`t^2 V ~ t^2 (ln t)^{2k} -> 0`, ends!). Steep $\cosh(5\phi)$ kicks anisotropic `p_min` from `+0.15` to **`-0.0046 < 0`** (`3` bounces, re-igniting gravitational bounces, though a small-$|q|$ quiescent sliver survives at finite $\kappa$). **Super-exponential $V_0 e^{0.5\phi^2}$ bounces for every $q \neq 0$** (`4` bounces / `4` $\phi$-flips isotropic; `2` bounces shrinking `p_min` and `|q|` anisotropic) — refuting *"a plain scalar ends it, always"*. |
| **4. Does what the force does along a further direction ($A_y$) still go on once that direction stands still?** | **NO — FATAL CATCH-22!** | Exact $D = 5$ Einstein–Maxwell ODE (`H_err <= 8.9e-16`): with dynamical $y$, $A_y$ bounces `p_y = -0.499 -> +1.000` while **`Delta(ln L) = 25.93`** ($L(t)$ swings by $e^{25.9}$, violating Line 7!). **Once $y$ stands still ($g_{yy} = L^2 = \text{const} \iff p_y \equiv 0$, Line 7), $e_y = p_y = 0$ is identically marginal, $A_y$ IS a plain 4D scalar, and ALL 4D turns END (`0` bounces, `U_end = 8.1e-20`, `p_end = (1/3,1/3,1/3)`).** **Bonus $\mathrm{SU}(5)$ kill:** `0` color-singlet weak doublets $(\mathbf{1}, \mathbf{2})_{+1/2}$ exist inside either the 24 $\mathrm{SU}(5)$ gauge components $A_i$ or 7D gravity $g_{ij}$! |
| **5. Is it known already, by another name?** | **YES — both halves are classic textbook literature.** | **Belinskii–Khalatnikov (1973)** + **Demaret–Henneaux–Spindel (1985)** + **Damour–Henneaux–Nicolai (2000–2003, *Cosmological Billiards*, `hep-th/0212256`)** for the BKL scalar/gauge/KK-reduction theorems; **Gauge–Higgs Unification / Hosotani mechanism** (Manton 1979, Fairlie 1979, Hosotani 1983) and **Kaluza–Klein moduli** (Kaluza 1921, Klein 1926) for the extra-dimensional Higgs identification. |

---

## 1. Independent Verification of `B2137` §2's Billiard Table (`m216_audit_run.txt`, Module 1)

Maximizing the nearest BKL wall $\mu = \max_{(p, q)} \min_{w} w(p, q)$ over the exact $d$-dimensional Kasner sphere $\sum_{i=1}^d p_i = 1,\; \sum_{i=1}^d p_i^2 = 1 - q^2$ (seeding both random restarts and exact Demaret–Henneaux–Spindel 2-block symmetry points $p = (a^k, c^{d-k})$):

| Model | $d$ | Maximin wall $\mu$ | $q_{\text{opt}}$ | BKL Turns |
|---|---:|---:|---:|---|
| Pure gravity (vacuum) | `3` | `+0.000000` *(flat corner only)* | `0.0000` | Goes on |
| Gravity + 1-form gauge field | `3` | `+0.000000` *(flat corner only)* | `0.0000` | Goes on |
| Gravity + plain neutral scalar | `3` | **`+0.666667`** | `0.8165` | **Ends** |
| **Gravity + gauge + CHARGED scalar $H$** | **`3`** | **`+0.333333`** | **`0.8165`** | **Ends** |
| Pure gravity (vacuum) | `6` | `-0.000000` *(flat corner only)* | `0.0000` | Goes on |
| Gravity + 1-form gauge field | `6` | `-0.000000` *(flat corner only)* | `0.0000` | Goes on |
| Gravity + plain neutral scalar | `6` | **`+0.833333`** | `0.9129` | **Ends** |
| **Gravity + gauge + CHARGED scalar $H$** | **`6`** | **`+0.166667`** | **`0.9129`** | **Ends** |
| Pure gravity *(DHS 1985 control)* | `9` | `+0.000000` *(2-block $p = (-\frac{1}{3}^3, +\frac{1}{3}^6)$)* | `0.0000` | Goes on |
| Pure gravity *(DHS 1985 control)* | `10` | **`+0.048950`** *(2-block $p = (-0.3583^3, +0.2964^7)$)* | `0.0000` | **Ends** |
| Gravity + 1-form gauge *(DH 2000 control)* | `10` | **`-0.077722`** *(electric wall $e_i = p_i < 0$)* | `0.0000` | **Goes on** |
| **Gravity + gauge + CHARGED scalar $H$** | **`10`** | **`+0.100000`** | **`0.9487`** | **Ends** |

Every published literature benchmark (`d = 9` chaotic, `d = 10` pure gravity quiescent, `d = 10` + 1-form gauge restored to chaotic) is reproduced cleanly.

---

## 2. Detailed Break on All Five Questions

### Q1. Is the "if" (*"if histories are to go on without end"*) Worth Anything, or Put In for the Sentence's Sake?
**Put in for the sentence's sake — and logically non-exclusive even if granted:**
1. **Classical-singularity UV breakdown:** BKL oscillations occur strictly as $t \to 0^+$, where curvature $R \sim t^{-2} \to \infty$ exceeds the Planck/compactification scale by arbitrarily many orders of magnitude. Non-renormalizable 7D Einstein–Yang–Mills (which `P-954`/`M175` proved has no UV home in strings or spectral triples) is invalid in the exact regime where `B2137` §2 invokes it.
2. **Unmotivated postulate:** As `B2137` §2 itself concedes (line 48), *"With a plain scalar a history near a beginning has a first letter, and that is no fault."* Nothing in `docs/THE_ARGUMENT.md` (which uses a *finite* closed word $w$) or in gravitational physics demands infinite classical BKL bounces as $t \to 0^+$.
3. **False dichotomy even if the "if" is accepted:** Ruling out a free massless scalar does **not** force *"a part of a force, or of gravity, along a further direction"*. Two purely **4-dimensional** counterexamples (zero extra dimensions!) also let BKL turns go on without end:
   - A plain 4D scalar with a **super-exponential potential** $V_0 e^{\alpha\phi^2}$ (proved in Q3 below);
   - A **composite fermion-bilinear** Higgs (built purely from 4D Dirac spinors $\bar{\psi}\psi$, which carry energy density $\rho \sim t^{-1} \ll t^{-2}$ near a BKL singularity and therefore never open an all-positive Kasner cap — Belinskii–Khalatnikov 1976, Damour–Spindel 2011).

### Q2. Does a Scalar That Hears the Force (a Charged / Gauged Scalar $H$) End the Turns as Well?
**Yes.** Coupling a complex scalar $H = \rho e^{i\theta}$ to a gauge field via $|D_M H|^2 = |\partial_M H - i g A_M H|^2$ does **not** save BKL turns in any dimension $D \ge 4$:
- Its radial kinetic energy $\frac{1}{2}\dot{\rho}^2 = q^2/(2 t^2)$ still enters $\sum_{i=1}^d p_i^2 = 1 - q^2$, opening the all-positive Kasner cap $p_i = 1/d$.
- At $p_i = 1/d$, **every** wall has strictly positive exponent: gravitational curvature ($1 - 1/d > 0$), electric ($1/d > 0$), magnetic ($1 - 2/d > 0$), and covariant gradient $t^2 g^{ii}|D_i H|^2 \sim t^{2(1-1/d)}(\ln t)^2$ ($1 - 1/d > 0$). Meanwhile, any conserved gauge charge $Q = \rho^2 \dot{\theta} \sqrt{g} \neq 0$ adds centrifugal energy $\rho^2\dot{\theta}^2 \sim Q^2/(t^2 q^2 (\ln t)^2)$, which is logarithmically subdominant to $\dot{\rho}^2 \sim q^2/t^2$.
- **Exact `DOP853` ODE check (`m216_audit_run.txt`, Q2):** Integrating the full coupled $D = 4$ Hamiltonian system with $Q = 0.5$ plus curvature, electric, and $|D_i H|^2$ walls to $\tau = 50$ (`H_err = 3.9e-15`) gives **`0` bounces**, **`0` $\phi$-flips**, `p_min_end = +0.3333`, `q_end = +0.8164` — **turns end completely.**

### Q3. Does a Scalar With a Cost of Its Own (Potential $V(\phi)$) End the Turns as Well?
**Yes for every polynomial potential (including mass $m^2\phi^2$ and quartic Higgs $\lambda(\phi^2 - v^2)^2$); NO for super-exponential potentials $V_0 e^{\alpha \phi^2}$:**

| Exact $D = 4$ `DOP853` ODE Case | `H_err` | Bounces | $\phi$-Flips | `p_min_end` | `q_end` | Verdict |
|---|---:|---:|---:|---:|---:|---|
| **Q3a:** Mass $V = \frac{1}{2} m^2 \phi^2$ ($p_0 = (0.15, 0.35, 0.50)$) | `9.8e-16` | `0` | `0` | `+0.1561` | `+0.7799` | **Ends** ($t^2 V \sim \tau^2 e^{-2\tau} \to 0$) |
| **Q3b:** Quartic Higgs $V = \lambda(\phi^2 - v^2)^2$ | `8.1e-16` | `0` | `0` | `+0.1561` | `+0.7799` | **Ends** ($t^2 V \sim \tau^4 e^{-2\tau} \to 0$) |
| **Q3c:** Subcritical $V_0 \cosh(\kappa\phi)$ ($\kappa = 1.5 < \sqrt{6}$) | `7.6e-16` | `0` | `0` | `+0.3333` | `+0.8165` | **Ends** |
| **Q3d:** Supercritical $V_0 \cosh(5.0\,\phi)$ (anisotropic) | `3.9e-15` | **`3`** | **`2`** | **`-0.0046`** | `+0.1992` | **Bounces on!** (kicks $p_{\min} < 0$, re-igniting gravity walls!) |
| **Q3e:** Supercritical $V_0 \cosh(3.5\,\phi)$ (edge $p = (0.05, 0.10, 0.85)$) | `5.1e-16` | `0` | `0` | `+0.0501` | `+0.5148` | **Ends** (small-$|q|$ quiescent sliver survives at finite $\kappa$) |
| **Q3f:** Super-exponential $V_0 e^{0.5 \phi^2}$ (isotropic) | `3.0e-13` | **`4`** | **`4`** | `+0.3333` | `+0.8165` | **Bounces on forever!** |
| **Q3g:** Super-exponential $V_0 e^{0.5 \phi^2}$ (anisotropic) | `2.9e-13` | **`2`** | **`2`** | `+0.1029` | `+0.7081` | **Bounces on!** (shrinks $p_{\min}$ and $|q|$ every bounce!) |

Thus polynomial potentials do not save BKL chaos — **but** a plain scalar with a super-exponential potential $V_0 e^{\alpha\phi^2}$ bounces for **every** $q \neq 0$, directly refuting `B2137` §2's unqualified claim *"So a plain scalar ends it, always."*

### Q4. Does What the Force Does Along a Further Direction ($A_y$) Still Go On Once That Direction Stands Still?
**NO — this is the cleanest, most fatal catch-22 against `B2137` §2:**
- In dynamical higher-dimensional gravity ($g_{yy}(t) = t^{2 p_y}$ free), the electric energy of the internal gauge component $A_y$ scales as $t^2 \rho_E(A_y) \propto t^{2 p_y}$. It avoids killing BKL turns **only** because $p_y \neq 0$ turns $A_y$ into an electric wall ($p_y < 0$) or a vanishing perturbation ($p_y > 0$).
- **The instant the further direction stands still (`Line 7`: $g_{yy} = L^2 = \text{const} \iff p_y \equiv 0$):** $t^{2 p_y} = t^0$ is identically marginal, $\Phi(t) \equiv L^{-1} A_y(t)$ carries canonical kinetic energy $\frac{1}{2}\dot{\Phi}^2 = q^2/(2 t^2)$, shifts the 4D Kasner constraint to $p_1^2 + p_2^2 + p_3^2 = 1 - q^2$, and **ends 4D BKL turns identically to a plain 4D scalar!**
- **Direct $D = 5$ Einstein–Maxwell ODE comparison (`m216_audit_run.txt`, Module 4, `H_err <= 8.9e-16`):**
  - **`[4A]` Dynamical $y$ ($p_y$ free):** $A_y$ bounces `p_y = -0.499 -> +1.000` and pushes `p_3` to `-0.001 < 0` (turns continue!), **while $\Delta(\ln L) = 25.93$** ($L(t)$ varies by $e^{25.9}$ — directly violating `Line 7`!).
  - **`[4B]` Standing-still $y$ ($p_y \equiv 0$, Line 7):** **`0` bounces**, `U_end = 8.1e-20`, `p_end = [0.3333, 0.3333, 0.3333]`, `q_end = 0.8165` — **turns end completely!**
- **And an immediate representation-theory kill against `docs/THE_ARGUMENT.md` itself (`Module 5`):**
  Explicit decomposition of all 24 generators of $\mathfrak{su}(5)$ under the $\mathbb{Z}_2$ parting $\chi = \mathrm{diag}(+1,+1,+1,-1,-1)$ (`Lines 13–14`) gives:
  $$(\mathbf{8}, \mathbf{1})_0 \oplus (\mathbf{1}, \mathbf{3})_0 \oplus (\mathbf{1}, \mathbf{1})_0 \quad [\chi = +1] \qquad \oplus \qquad (\mathbf{3}, \mathbf{2})_{-5/6} \oplus (\overline{\mathbf{3}}, \mathbf{2})_{+5/6} \quad [\chi = -1].$$
  - Color-singlet weak doublets $(\mathbf{1}, \mathbf{2})_{+1/2}$ inside $\mathrm{SU}(5)$ gauge components $A_i$: **`0`**.
  - Color-singlet weak doublets $(\mathbf{1}, \mathbf{2})_{+1/2}$ inside 7D gravity $g_{ij}$: **`0`** (all $\mathrm{SU}(5)$-neutral singlets).
  - (Moreover, `docs/THE_ARGUMENT.md` line 61 already states *"no scalar comes with the force"* under $T$.) Getting an electroweak Higgs doublet from $A_i$ requires enlarging the gauge group beyond five letters ($\mathrm{SU}(6)$, $\mathrm{SO}(11)$, $\mathrm{E}_6$, ...), breaking Lines 3–4.

### Q5. Is It Known Already, by Another Name?
**Yes — every ingredient is classic, named literature:**
1. **Cosmological Billiards / BKL chaos:**
   - **Belinskii & Khalatnikov (1973)** (*Sov. Phys. JETP 36, 591*): proved that a massless scalar terminates BKL oscillations in $D = 4$ while a vector gauge field does not.
   - **Demaret, Henneaux & Spindel (1985)** (*Phys. Lett. B 164, 27*): proved pure-gravity BKL chaos ceases at $D \ge 11$ ($d \ge 10$).
   - **Damour & Henneaux (2000, `hep-th/0003139`)** and **Damour, Henneaux & Nicolai (2003, *Cosmological Billiards*, `hep-th/0212256`)**: classified all $D$-dimensional gravitational, $p$-form, Yang–Mills, scalar, and steep-potential walls — including the exact fact that Kaluza–Klein reduction on a static internal circle turns $A_y$ into an ordinary scalar that destroys chaos.
2. **Extra-dimensional Higgs / scalars:**
   - **Gauge–Higgs Unification (GHU) / Hosotani mechanism** (Manton 1979; Fairlie 1979; Hosotani 1983): *"a part of a force along a further direction"* giving mass.
   - **Kaluza–Klein moduli / radions** (Kaluza 1921; Klein 1926): *"a part of gravity along a further direction"*.

0 of 19.
