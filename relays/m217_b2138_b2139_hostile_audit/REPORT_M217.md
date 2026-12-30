# Hostile Audit (`Card M217`): `B2138` and `B2139` — Force-Driven Growth, Counts Under Fast-Running Lengths, and Flat-Ticks Casimir vs. Plain Theory

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `8ec39f2ae` (`Card M217`, auditing `B2138` and `B2139`)  
**Method Label (Protocol §12):** Recomputed on another family of model, with expectations committed first ([`EXPECT_M217.md`](./EXPECT_M217.md) committed cold at `6c0c81146` strictly before fetching `8ec39f2ae` or reading `B2138`/`B2139`); exact 6D Kasner-sphere statistics (`N = 400,000`), exact `DOP853` time-dependent Dirac/Bogoliubov ODE integration (`unitarity err <= 1.5e-11`), exact 7D Einstein cosmology ODEs (`Friedmann err <= 2.1e-10`), and exact fixed-volume Epstein-zeta Casimir evaluation.  
**Independent Script & Output:** [`m217_b2138_b2139_audit.py`](./m217_b2138_b2139_audit.py), [`m217_audit_run.txt`](./m217_audit_run.txt) (exit `0`).  
**Scope Policy:** **The law alone; nothing of how it comes out in nature.** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Result

All three questions in `M217` break the interpretive conclusions of `B2138` and `B2139` §3 while confirming the underlying textbook Kasner/radiation/dust ODEs:

| Question in `M217` | Direct Verdict | Key Computed Evidence (`m217_audit_run.txt`) |
|---|---|---|
| **1. Is it so that a direction along which a force can point has to grow?** (`B2138` §1) | **ONLY under an unphysical $y$-homogeneous truncation with $E_a \neq 0$ — BREAKS once $T$-allowed KK electric modes or pure magnetic fields are kept!** | Inside `B2138`'s homogeneous truncation ($e_a, b_{ab} > 0$), we reproduce `55.05%` 1 shrinks / `44.95%` 2 shrink / `0.00%` 3 shrink / `33.14%` internal volume shrinks (`p = (+0.5393^3, -0.2060^3)` fails only $b_{ab} = -0.0787$). **HOWEVER:** *(a)* $T$-parity $A_i(t, -y) = -A_i(t, y)$ kills ONLY $k=0$, **allowing** $E_y(t,y) \propto \sin(\pi y/L)$, and near $t\to 0^+$, $m_{\text{KK}}/H \propto t^{1-p_i} \to 0$ (`4.96e-7` for $p=+0.4$, `1.26e-14` for $p=-0.25$ at $t=10^{-12}$): all $T$-allowed KK electric modes of $A_i$ are **ultralocal and massless** compared to $H$, activating $e_i = p_i$ along **all six directions** at generic bulk points $y \neq x_1, x_2$ and erasing the asymmetry completely! *(b)* With pure magnetic fields ($E_a = 0, B_{ab} \neq 0$), **`85.18%`** of quiescent points have at least one visible direction **shrinking** ($p_a < 0$). *(Note: our exact vacuum control has all 3 visible growing in `20.95%`, not `28%`.)* |
| **2. Do the counts really not hear that the lengths run, when they run fast?** (`B2138` §2) | **NO — ONLY the abstract topological index $N_L - N_R = 3$ is blind; the physical light-particle count hears fast-running lengths violently!** | For **every** running direction $p_i \neq 0$ (since $p_i < 1$), the adiabaticity parameter $\mathcal{A}_i(t) = |\dot{M}_i/M_i^2| = (|p_i| L_0/|n_i|) t^{p_i - 1} \to +\infty$ as $t \to 0^+$. Direct Dirac/Bogoliubov ODE integration (`unitarity err <= 1.5e-11`) gives **`|beta|^2 = 0.000000`** at $p=0$ vs **`0.0321`** ($p=+0.40$) and **`0.0535 / 0.0668`** ($p=-0.25 / -0.40$) per mode — AND along `B2138` §1's **mandatory shrinking direction** ($p_i < 0$), $M_{\text{KK}}(t) = t^{|p_i|}/L_0 \to 0$ **collapses the entire infinite vector-like KK tower to zero mass** as $t \to 0^+$, replacing `3` chiral 4D families by an infinite 7D plasma of both hands! |
| **3. Is section 3 of `B2139` fair, that what is left of the wall for flat ticks is a riddle of the plain theory as well?** | **NO — UNFAIR EQUIVALENCE! Conflates the local constant $\Lambda_4$ with a UV-finite, non-local, fixed-volume shape-modulus Casimir instability (`-u^{-7}`)!** | Exact 7D cosmology ODEs (`Friedmann err <= 2.1e-10`) reproduce radiation braking ($p_{\text{int}} \to 0$) and dust runaway ($p_{\text{vis}} = p_{\text{int}} = 1/3$, $V_3 \propto t^{+1} \implies g_4^2, G_4 \propto t^{-1}$). **Crucially:** holding the 3-volume **strictly fixed** ($V_3 = L_1 L_2 L_3 = 1$, where **ANY** cosmological constant $\Lambda_7$ or $\Lambda_4$ has $\partial V_\Lambda / \partial u \equiv 0$ identically!), the UV-finite 1-loop Casimir energy along shape modulus $u = L_2$ ($L_1 = L_3 = u^{-1/2}$) plunges as **`-u^{-7}`** (`158,074×` deeper by $u = 0.15$; $u^7 V(u)/V(1) \to 0.2701$ exact!). Granting $\Lambda = 0$ in infinite space does **not** remove finite compact Casimir forces — plus flat ticks still suffer three massless fifth-force moduli, dust running of $g_4^2$ & $G_4$, and zero family mixing (`B2118`). |

---

## 1. Question 1 (`B2138` §1): Does a Direction Along Which a Force Can Point Have to Grow?

### 1.1 Exact Check Inside `B2138` §1's Homogeneous Truncation (`[1.1]`–`[1.2]`)
Sampling `N = 400,000` points uniformly on the exact 6D Kasner sphere $\sum_{i=1}^6 p_i = 1,\; \sum_{i=1}^6 p_i^2 = 1$:
- **Vacuum control (no walls):** all 3 visible directions grow ($p_1, p_2, p_3 > 0$) in **`20.95%`** of configurations *(note: `B2138` line 31 reports `28 of 100` — our exact sphere gives `20.95%`)*.
- **4D electric walls ONLY ($e_a = p_a > 0$, $a=1,2,3$):** `1` internal shrinks **`38.49%`**, `2` shrink **`55.50%`**, **ALL `3` shrink `6.01%`**, and internal volume shrinks `64.29%`. Explicitly, the exact 6D vacuum point
  $$p = \left(+\frac{\sqrt{5}+1}{6},\; +\frac{\sqrt{5}+1}{6},\; +\frac{\sqrt{5}+1}{6};\; -\frac{\sqrt{5}-1}{6},\; -\frac{\sqrt{5}-1}{6},\; -\frac{\sqrt{5}-1}{6}\right) = (+0.539345^3,\; -0.206011^3)$$
  satisfies $\sum p = 1, \sum p^2 = 1$ with all three visible growing and all three further shrinking!
- **4D electric + magnetic walls ($e_a = p_a > 0$ AND $b_{ab} = 1 - p_a - p_b > 0$):** Because $b_{ab} = 1 - 2(0.539345) = -0.078689 < 0$ excludes the 3-shrinking cap, we independently reproduce `B2138` §1's shares cleanly: **`55.05%`** 1 shrinks, **`44.95%`** 2 shrink, **`0.00%`** all 3 shrink, **`33.14%`** internal volume shrinks.

### 1.2 Why `B2138` §1's Conclusion Breaks
1. **Fatal breakdown of "alike everywhere along $y$" near $t \to 0^+$ (`[1.3]`):**  
   `B2138` §1 forbids a force from pointing along the further directions because the orbifold turn $T$ sends $A_i(t, -y) = -A_i(t, y)$, killing the constant $k = 0$ mode (*"no light force can point along a further direction"*). **That confuses IR masslessness with near-singularity dynamics!** Every $T$-odd spatial profile $A_i(t, y) = A_i(t) \sin(\pi y / L)$ is **100% $T$-EVEN as a 7D gauge field** ($A_i(t, -y) = -A_i(t, y)$), with KK mass $m_{\text{KK}}(t) = \pi / L_i(t)$. Near $t \to 0^+$, the ratio of KK mass to Hubble expansion rate $H_i(t) = |p_i|/t$ is:
   $$\frac{m_{\text{KK}}(t)}{H_i(t)} = \frac{\pi}{|p_i| L_{i,0}}\, t^{1 - p_i} \;\longrightarrow\; 0 \qquad \forall\, p_i < 1!$$
   Explicitly, at $t = 10^{-2}, 10^{-6}, 10^{-12}$ ($L_0 = 1$), $m_{\text{KK}}/H$ drops to `4.96e-1, 1.97e-3, 4.96e-7` ($p = +0.40$) and `3.97e-2, 3.97e-7, 1.26e-14` ($p = -0.25$). Thus near a beginning, **all $T$-allowed KK electric modes of $A_i$ are ultralocal and effectively massless**! At every generic bulk point $y \neq x_1, x_2$, $E_y(t, y) \neq 0$ activates the electric wall $e_i = p_i$ along **all six directions**, completely destroying `B2138` §1's asymmetry between ours and the further directions (and restoring full 6D BKL chaos).
2. **Pure magnetic fields allow visible directions to shrink (`[1.1]`):** Even inside homogeneous 4D fields, if $E_a = 0$ and only magnetic fields $B_{ab} \neq 0$ point along our directions ($b_{ab} = 1 - p_a - p_b > 0$), **`85.18%`** of quiescent 6D Kasner points have at least one visible direction **shrinking** ($p_a < 0$). Electric flux along $x^a$ forces $p_a > 0$ only in a quiescent $t \to 0^+$ Kasner epoch with $E_a \neq 0$; magnetic flux does not.

---

## 2. Question 2 (`B2138` §2): Do the Counts Really Not Hear That the Lengths Run, When They Run Fast?

**No.** `B2138` §2 conflates the **abstract topological chiral index** $L(T) = N_L - N_R = 3$ (which indeed contains no lengths) with the **physical light-matter spectrum** seen when $(L_1(t), L_2(t), L_3(t))$ run fast near $t \to 0^+$. When lengths run as $L_i(t) = L_{i,0} t^{p_i}$ ($p_i \neq 0$, $p_i < 1$):

1. **Direct self-contradiction with `B2138` §1 (KK tower collapse on the shrinking direction):**  
   `B2138` §1 proves that at least one further direction **must shrink forward in time** ($p_i < 0$), which means $L_i(t) = L_{i,0} t^{-|p_i|} \to +\infty$ as $t \to 0^+$. Along that mandatory shrinking direction, every KK fermion mass $M_{n_i}(t) = n_i / L_i(t) = (n_i / L_{i,0})\, t^{+|p_i|} \to 0$ as $t \to 0^+$! **The mass gap between the 3 chiral zero modes and the infinite vector-like KK tower collapses to zero:** near the beginning there are infinitely many massless modes of **both** hands, not `3` chiral families.
2. **Universal adiabaticity breakdown and exact $O(1)$ Bogoliubov KK-pair creation (`[2.1]`):**  
   For *every* running direction ($p_i \neq 0$, whether growing $0 < p_i < 1$ OR shrinking $p_i < 0$), the adiabaticity parameter of KK mode $n_i$ diverges as $t \to 0^+$:
   $$\mathcal{A}_i(t) = \left|\frac{\dot{M}_i(t)}{M_i(t)^2}\right| = \frac{|p_i| L_{i,0}}{|n_i|}\, t^{p_i - 1} \;\longrightarrow\; +\infty \qquad (p_i < 1).$$
   Integrating the exact time-dependent 2-component Dirac/Bogoliubov equation $i\partial_t \psi = (k\sigma_3 + M(t)\sigma_1)\psi$ for $M(t) = M_0 t^{-p}$ from adiabatic $t = 10^2$ back to $t = 10^{-3}$ ($k = M_0 = 1$, unitarity $|\alpha|^2 + |\beta|^2 = 1$ verified to $\le 1.5\times 10^{-11}$):

   | Regime ($L(t) = L_0 t^p$) | $p$ | $M_{\text{KK}}(10^{-3})$ | Adiabaticity $\mathcal{A}(10^{-3})$ | Exact KK Pair Excitation $\|\beta\|^2$ | Unitarity err |
   |---|---:|---:|---:|---:|---:|
   | Static control (`Line 7`) | `0.00` | `1.000e+00` | `0.000e+00` | **`0.000000`** | `1.1e-11` |
   | Slow adiabatic control | `+0.02` | `1.148e+00` | `1.742e+01` | `0.000750` | `1.1e-11` |
   | Growing further direction | `+0.40` | `1.585e+01` | `2.524e+01` | **`0.032119`** | `1.3e-11` |
   | Growing further direction | `+0.60` | `6.310e+01` | `9.509e+00` | **`0.007625`** | `1.3e-11` |
   | **Shrinking further dir (`B2138` §1!)** | **`-0.25`** | **`1.778e-01`** | **`1.406e+03`** | **`0.053539`** | `2.3e-12` |
   | **Shrinking further dir (`B2138` §1!)** | **`-0.40`** | **`6.310e-02`** | **`6.340e+03`** | **`0.066804`** | `1.5e-11` |

   Even for a single $k = 1$ mode, fast-running lengths excite `3%–7%` vector-like KK pairs out of the vacuum (approaching `O(0.5)` at smaller $k$), and integrated over the collapsing infinite KK tower the physical matter state is a dense 7D plasma of both hands. Furthermore, on flat ticks with unequal $(p_4, p_5, p_6)$ (forced by `B2138` §1), the canonical kinetic norms $Z_a(t) = \sqrt{L_1 L_2 L_3}/L_a^2$ of the three families run at **different** powers of $t$.

---

## 3. Question 3 (`B2139` §3): Is It Fair That What Is Left of the Wall for Flat Ticks Is a Riddle of the Plain Theory as Well?

**No — `B2139` §3 is NOT fair.** Independently integrating the exact 7D Einstein equations (`Friedmann err <= 2.1e-10`, `[3.1]`) confirms `B2139` §1–§2: pure radiation ($T=0$) brakes internal rates to $p_{\text{int}} \to 0$ (`p_vis = 0.50000`), while pure dust ($T = -\rho$) drives **all three** internal lengths as $L_i(t) \propto t^{+1/3}$ (`p_vis = p_int = +0.33333`, $V_3(10^{10})/V_3(1) = 2.21\times 10^9$), forcing 4D gauge couplings $g_4^2(t) \propto V_3(t)^{-1} \propto t^{-1}$ and Newton's constant $G_4(t) \propto t^{-1}$ to run at $O(1)$ per Hubble time.

**Why `B2139` §3's equivalence to the plain 4D theory fails on three distinct grounds:**

1. **Conflation of local UV cosmological constant $\Lambda_4$ with UV-finite, non-local, fixed-volume Casimir shape collapse (`[3.2]`):**  
   `B2139` line 44 argues: *"Whoever grants the plain theory that the empty world weighs next to nothing at every size grants it to three flat ticks as well."* That is false in quantum field theory:
   - In the plain 4D theory on $\mathbb{R}^{1,3}$, empty-space energy is **one** UV-divergent local constant $\Lambda_4$ with **no size $L$** and **no dynamical moduli**. Setting $\Lambda_{4,\text{ren}} \approx 0$ leaves zero runaway forces. (Even in ordinary 4D QED, granting $\Lambda_{4,\text{ren}} \approx 0$ in infinite space does **not** eliminate the finite, calculable Casimir force between two plates at finite separation $L$!)
   - On three flat ticks ($\mathbb{R}^{1,3} \times G_6$), **even after subtracting $\Lambda_{7,\text{ren}} = 0$ completely AND holding the 3-volume strictly fixed at $V_3 = L_1 L_2 L_3 = 1$ (where ANY cosmological constant $\Lambda_7$ or $\Lambda_4$ exerts identically ZERO force, $\partial V_\Lambda / \partial u \equiv 0$!)**, varying the shape modulus $u = L_2$ ($L_1 = L_3 = u^{-1/2}$) gives a **UV-finite, cutoff-independent 1-loop Casimir energy plunging as $-u^{-7}$**:

   | Shape $u = L_2$ | $L_1 = L_3 = u^{-1/2}$ | Volume $V_3$ | $\partial V_\Lambda / \partial u$ *(any $\Lambda_7, \Lambda_4$)* | $V_{\text{Cas}}(u)$ *(1 real 7D DOF)* | $V_{\text{Cas}}(u) / V_{\text{Cas}}(1)$ | $u^7 \cdot V(u)/V(1)$ |
   |---:|---:|---:|:---:|---:|---:|---:|
   | `1.00` | `1.0000` | `1.00` | **`0`** | `-2.2577e-01` | `1.00` | `1.0000` |
   | `0.70` | `1.1952` | `1.00` | **`0`** | `-8.1428e-01` | `3.61` | `0.2970` |
   | `0.50` | `1.4142` | `1.00` | **`0`** | `-7.8425e+00` | `34.74` | `0.2714` |
   | `0.35` | `1.6903` | `1.00` | **`0`** | `-9.4792e+01` | `419.86` | `0.2701` |
   | `0.25` | `2.0000` | `1.00` | **`0`** | `-9.9905e+02` | `4,425.10` | `0.2701` |
   | `0.15` | `2.5820` | `1.00` | **`0`** | **`-3.5688e+04`** | **`158,073.99`** | **`0.2701`** |

   Because matter heavily outnumbers gauge bosons on `docs/THE_ARGUMENT.md` (no supersymmetric cancellation, net Casimir pull `P = +7,118.8 > 0` in `M209`), this fixed-volume $-u^{-7}$ anisotropic collapse is a **pure extra-dimensional shape-modulus instability** that cannot be equated with — or cured by — the plain 4D theory's cosmological constant problem.

2. **Three massless Brans–Dicke moduli + dust running of $g_4^2$ and $G_4$:**  
   Even if Casimir were magically switched off by hand, radiation braking leaves three **massless** 4D scalar moduli mediating long-range fifth forces, and dust (`B2139` §2) drives $g_4^2(t) \propto t^{-1}$ and $G_4(t) \propto t^{-1}$ — neither of which exists in the plain 4D theory.

3. **Flat ticks already lose all family mixing (`B2118`, Weak Place 9):**  
   `B2139` §3 applies strictly to *flat* ticks (explicitly excluding curved histories where curvature itself pushes, `B2134`) — the exact flat sector where no family can ever turn into another.

0 of 19.
