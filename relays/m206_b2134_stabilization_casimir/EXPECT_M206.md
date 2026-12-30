# Cold Pre-Registration & Expectations: Card `M206` (Hostile Audit of `B2134` — Stabilization of Closed Folded Hyperbolic Histories & Exact 1-Loop Casimir Group Sums on `LFLFLFFF` `01`)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `5c1b65898` (`Card M206`, `row 2635`)  
**Strict Blinding Custody:** Committed **strictly before** fetching `5c1b65898`, opening `B2134`, or running any `M206` code.  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Pre-Registered Expectations

### 1. Question (1): Is `B2134`'s 7D Einstein No-Go Right for the Folded History With Its Two Special Points $x_1, x_2$?
- **Expected Verdict: YES — the Maldacena–Nuñez / Gibbons 7D Einstein no-go STILL HOLDS on the folded orbifold $M_w / T$ with its two isolated fixed points $x_1, x_2$ (unless negative tension / negative energy sits there).**
- Specifically:
  - Integrating the 4D trace of the 7D Einstein equations on a warped product $ds^2 = e^{2A(y)}\eta_{\mu\nu} dx^\mu dx^\nu + g_{ij}(y) dy^i dy^j$ over $(M_w \setminus \{B_\epsilon(x_1), B_\epsilon(x_2)\})/T$ gives
    $$-\int \nabla^2_3(e^{4A})\, d\mathrm{vol} = \frac{\kappa_7^2}{5} \int e^{4A} (T^\mu_\mu - 4 T^i_i)\, d\mathrm{vol}.$$
  - In codimension 3, an isolated $\mathbb{Z}_2$ fixed point ($\mathbb{R}^3/\mathbb{Z}_2$, cone over $\mathbb{RP}^2$) has zero boundary flux unless $e^{4A}$ has a $1/r$ singularity — which by $\nabla^2_3(1/r) = -4\pi \delta^{(3)}$ is **identically** a localized 3-brane / O3-plane tension $\tau_p$ at $x_p$.
  - Positive-tension branes ($\tau_p > 0$) have $T^\mu_\mu - 4 T^i_i = -4\tau_p < 0$ and worsen the runaway; **only negative-tension O3-like planes ($\tau_p < 0$, *"weighs less than nothing"*)** evade the no-go.
  - Likewise, in pure 3D curvature on $\mathbb{R}^{1,3}\times M^3$, the Gauss–Bonnet term $\mathcal{G}_3 = R^2 - 4 R_{ij}^2 + R_{ijkl}^2 \equiv 0$ identically, so even Lovelock $R^2$ gravity does not rescue it — only **negative energy** ($\Lambda_7 < 0$, negative-tension O3-planes at $x_1, x_2$, or negative Casimir energy) or **non-Lovelock / cubic higher-curvature terms** ($R^2, R^3$) or **time-dependence** can break it.

### 2. Question (2): Is What Goes Round One Power at All? Can What Goes Round Alone Give a Valley on `LFLFLFFF` (`01`)?
- **Expected Verdict: YES, it IS strictly ONE power ($L^{-4}$ in Jordan frame, $L^{-10}$ in 4D Einstein frame) for all massless 7D fields on `docs/THE_ARGUMENT.md` — AND NO, what goes round alone CANNOT give a 4D Minkowski valley ($V = 0, V' = 0, V'' > 0$), even WITH a fitted 7D cosmological constant $\Lambda_7$!**
- **Exact algebraic proof (expected to hold identically):**
  - Because no 7D gauge boson, graviton, or $T$-protected fermion on `docs/THE_ARGUMENT.md` carries a dimensionful 7D bulk mass $m_0$ (the heavy $X, Y$ mass is topological, $M_{XY} \propto 1/L$), **every** field's 1-loop Casimir energy scales as $C_i / L^4$ (Jordan) $\to C_i L_0^6 / L^{10}$ (4D Einstein frame). Light SM (`+1`), heavy $X, Y$ (`\chi`), graviton (`+1`), and fermions (`-` Fermi sign) sum to **one single coefficient** $C_{\text{tot}}(M_w, \chi)$ times $L^{-10}$.
  - Writing $u = 1/L > 0$, $V_{\text{eff}}(u) = a u^3 + b u^5 + c u^p$ with hyperbolic curvature $b > 0$ and Casimir power $p = 10 > 5$:
    - Without $\Lambda_7$ ($a = 0$): $V$ has a **top** ($V'' < 0$) if $c < 0$, or runaway if $c > 0$.
    - Even **with** a fitted 7D cosmological constant $\Lambda_7$ ($a \in \mathbb{R}$): requiring $V(u_*) = V'(u_*) = 0$ forces $c < 0$ and $u_*^2 V''(u_*) = 2(5 - p) b u_*^2 = -10 b u_*^2 < 0$ — **ALWAYS A TOP, NEVER A MINKOWSKI VALLEY!** (A valley exists only in **4D AdS**, $V(u_*) < 0$, when $a < 0$ and $c > 0$!)
- **Only possible scale-breaking within the existing field content (expected to FAIL too, to be checked numerically on `LFLFLFFF` `01`):**
  - A 7D bulk scalar mass $m_H$ for the Higgs doublet (`10` real d.o.f.) breaks single-power scaling via $L^{-10} F(m_H L)$, **but** `10` Higgs d.o.f. is overwhelmed by `120` gauge + `14` graviton + `360–384` fermion d.o.f., so we expect `F(m_H L)` to be far too weak to flip the sign of $C_{\text{tot}}$ and create a valley.
  - Because `LFLFLFFF` (`01`)'s shortest closed geodesic is **even** ($\ell_{\text{even}} \approx 0.705 < \ell_{\text{odd}} \approx 0.916$), we expect untwisted SM and twisted $X, Y$ bosons to have the **same** (negative) Casimir sign on `LFLFLFFF`, and the `360–384` fermionic d.o.f. to outweigh the `134–144` bosonic d.o.f. (depending on spinor holonomy $\cos(\theta_\gamma/2)$!), which we will compute directly across all 3 cut-outs of `LFLFLFFF` (`01`) and comparison histories.

0 of 19.
