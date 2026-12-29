# Protocol Freeze & Pre-Registration: Stage 2 (Probe A) — `P-981` ($N = 5$ vs. Odd $N \ge 7$) and `3+2` vs. `4+1` vs. `5+0` on the All-Allowed Crowd

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-29  
**Custody:** Committed **before** writing or running any script in `relays/stage2_crowd_p981_and_split/`.  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**, Guardrails 1–11 (sound Rule-5 competitors only, explicit cutoff convergence ladders, explicit negative control, disjoint Cold-Room Zero-Trust Referee).

---

## 1. Frozen Question & Sound Rule-5 Competitor Sets

1. **Rank Competition (`P-981`):** Restrict strictly to **sound, chiral, anomaly-free 4D ranks** for $\Lambda^{\text{even}}(\mathbb{C}^N)$: odd $N \in \{5, 7, 9, 11, \dots\}$ (excluding empty/anomalous $N = 2, 3, 4, 6, 8$ per Rule 5 & `B2130` §5). In $F(N) = c_{\text{crowd}} \cdot 2^{N-1} - (N^2 - 1)$, $N = 5$ is the unique global minimum iff $c_{\text{crowd}} > \frac{1}{2}$.
2. **Gauge-Parting Competition (`Lines 13–14`):** Compare the three anomaly-free $\mathbb{Z}_2$ Wilson-sign partings of $SU(5)$: unbroken `5+0` ($SU(5)$), `4+1` ($SU(4)\times U(1)$), and `3+2` ($SU(3)\times SU(2)\times U(1)$) using `B2113`'s exact 1-loop geodesic weights:
   - $f(l, x) = 3 g(l) + 2\cos x$,
   - $m(l, x) = 2 g(l) + 2\cos x + 2 g(2l) + 4 g(\sqrt{3}\,l)\cos x + 2\cos(2x)$,
   - $g(y) = e^{-y}(y^2 + 3y + 3)/3$,
   - $\Omega_{\text{whole}} - \Omega_{3+2} = \frac{1}{2}(24 F - 64 M)$, $\Omega_{4+1} - \Omega_{3+2} = 4 F$ (cheaper = higher $\Omega$).

## 2. Three Frozen Zero-Knob Crowd Ensembles & Convergence Ladders

1. **Ensemble E1 (Exact Universal Hyperbolic Haar-Twist Crowd — Analytic + Numerical Quadrature):**
   - Exact Poisson-kernel twist average over $x \in [0, 2\pi)$ with the exact Selberg denominator $(\cosh l - \cos x)^{-1}$ at every length $l \in (0, \infty)$, PLUS exact Margulis prime-geodesic length-weighted integral over $l \in [l_{\min}, L_{\max}]$ (testing UV cutoffs $l_{\min} \in \{0.1, 0.2, 0.5, 1.0\}$ and IR cutoffs $L_{\max} \in \{1.5, 2.0, 2.5, 4.0, 8.0\}$).
2. **Ensemble E2 (Empirical All-Allowed Crowd Over All `8` `B2113` Hyperbolic Histories):**
   - Sum the exact integrated `(F, M)` across all `8` hyperbolic histories in `aa82bfd0c:B2113/verification/ways_up_to_2_5.txt` under three zero-knob crowd measures: (a) uniform sum, (b) `B2124` 2D length weight $e^{-\ell_w/2}$, and (c) inverse-trace weight $1/\operatorname{tr}(M_w)$ — across cutoff ladder $L_{\max} \in \{0.6, 0.8, 1.0, 1.5, 2.0, 2.5\}$ (both all-geodesics and minus-geodesics).
3. **Ensemble E3 (Exact Heat-Kernel $t$-Integral Over Closed Geodesics, Varying Upper Time Cutoff $t_{\max} \in \{0.2, 0.5, 1.0, 2.0, 5.0\}$):**
   - Verify whether the `B2113` finite-time cutoff $t_{\max} = 1.0$ introduces any cutoff artifact on either `c_crowd` (`P-981`) or the sign of `F_crowd` (`3+2` vs `4+1` vs `5+0`).

## 3. Pre-Registered Expectations & Negative Control

- **Expectation S2-E1 (`P-981` on the Crowd):** By exact Poisson-kernel integration, $\bar{F}(l) = (3g(l) + 2e^{-l})/\sinh l > 0$ and $4\bar{M}(l) = 4(2g(l)+2e^{-l}+2g(2l)+4g(\sqrt{3}\,l)e^{-l}+2e^{-2l})/\sinh l > 0$ strictly for all $l > 0$, with $c_{\text{crowd}}(l) = 4\bar{M}(l)/\bar{F}(l)$ strictly bounded below by $\mathbf{8/3 = 2.6667 > 1/2}$ for EVERY $l > 0$! We expect **both** E1 (universal crowd) and E2 (empirical 8-history crowd under all 3 measures and all $L_{\max}$) to yield $c_{\text{crowd}} \gg 1/2$, **universally selecting $N = 5$ among sound 4D worlds without choosing any single history!**
- **Expectation S2-E2 (`3+2` vs `4+1` vs `5+0` on the Crowd — Honest Negative Expected):** Because $\bar{F}(l) > 0$ strictly for every $l > 0$ and $c_{\text{crowd}}(l) > 8/3 > 1$, we expect **`4+1` ($SU(4)\times U(1)$) to strictly beat BOTH `5+0` and `3+2`** on the universal crowd E1 AND on the empirical crowd E2 — showing cleanly that moving to the all-allowed crowd **rescues `P-981` ($N = 5$)** while **still killing 1-loop perturbative Casimir selection of `3+2`** (focusing Stage 3 onto non-perturbative / algebraic mechanisms!).
- **Negative Control (`NC`):** Restricting twist to the exact `B2113` corner $x \in [155^\circ, 180^\circ]$ at $l \in [1.8, 2.5]$ MUST flip $\bar{F} < 0$ (selecting `3+2`!) and break `c > 1/2` (confirming our code is not hard-wired to favor `4+1` or `N = 5`).

0 of 19.
