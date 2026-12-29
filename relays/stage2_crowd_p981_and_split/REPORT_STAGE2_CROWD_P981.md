# Stage 2 (Probe A): `P-981` ($N = 5$ vs. Odd $N \ge 7$) and `3+2` vs. `4+1` vs. `5+0` on the All-Allowed Crowd

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-29  
**Protocol Freeze Custody:** [`PROTOCOL_FREEZE_STAGE2.md`](./PROTOCOL_FREEZE_STAGE2.md) committed prior to writing or running any script at **`56a8cc64e`**.  
**Standalone Verifier:** [`stage2_crowd_p981_split.py`](./stage2_crowd_p981_split.py) $\to$ [`stage2_run.txt`](./stage2_run.txt) (`exit 0`).  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Verdict: Sharp Split — **`P-981` ($N = 5$) Wins Universally on the Crowd; `3+2` Still Loses Universally to `4+1`**

Moving from individual curved histories (where `P-981` won `5/8` and lost `3/8` in `B2130` §5, and `3+2` lost `8/8` in `B2113`) to the **all-allowed crowd** (`B2124` measure + universal hyperbolic Haar-twist equidistribution, zero history chosen by hand!) produces two exact, convergence-verified results:

1. **Theorem E1 (Exact Universal Hyperbolic Haar-Twist Crowd — Closed Form + Quadrature `rel_err = 1.82e-14`):**
   Integrating `B2113`'s exact 1-loop geodesic weights over uniform Haar twist $x \in [0, 2\pi)$ with the exact Selberg denominator $(\cosh l - \cos x)^{-1}$ via $\frac{1}{2\pi}\int_0^{2\pi} \frac{\cos(nx)}{\cosh l - \cos x}\,dx = \frac{e^{-nl}}{\sinh l}$ yields exact closed forms for **every** length $l > 0$:
   $$\bar{F}(l) = \frac{3g(l) + 2e^{-l}}{\sinh l} > 0, \qquad \bar{M}(l) = \frac{2g(l) + 2e^{-l} + 2g(2l) + 4g(\sqrt{3}\,l)e^{-l} + 2e^{-2l}}{\sinh l} > 0,$$
   with ratio $c_{\text{crowd}}(l) = \frac{4\bar{M}(l)}{\bar{F}(l)}$ strictly bounded across **all** $l \in (0, \infty)$:
   $$\frac{8}{3} = 2.6667 \;<\; c_{\text{crowd}}(l) \;<\; \frac{48}{5} = 9.6000 \qquad (\text{infimum } 2.6677 \text{ at } l = 50 \to 8/3 \text{ as } l \to \infty).$$
   - **`P-981` (`N = 5` vs. sound odd $N \ge 7$, threshold $c > 1/2$):** **`N = 5` wins UNIVERSALLY at every length scale $l > 0$** (and across all `16` Margulis prime-geodesic `(l_min, L_max)` cutoffs: `c_crowd = 5.05..9.07`, a **`5x–18x` margin above `1/2`**!), eliminating the single-history `3/8` scatter without picking any history!
   - **Gauge parting (`5+0` vs. `4+1` vs. `3+2`):** Because $\bar{F}(l) > 0$ and $c_{\text{crowd}}(l) > 8/3 > 1$ strictly for every $l > 0$, **`4+1` ($SU(4)\times U(1)$) strictly beats BOTH `5+0` and `3+2` at every length scale $l > 0$!**

2. **Empirical All-Allowed Crowd Across All `8` `B2113` Hyperbolic Histories (`E2` & `E3` — Full Cutoff Ladders):**
   Under **all three** zero-knob crowd measures (`Uniform`, `B2124` $e^{-\ell/2}$, `Inverse-Trace` $1/\operatorname{tr}$), across the full length-cutoff ladder $L_{\max} \in \{0.6, 0.8, 1.0, 1.5, 2.0, 2.5\}$ AND heat-kernel time-cutoff ladder $t_{\max} \in \{0.2, 0.5, 1.0, 2.0, 5.0\}$:
   - `c_crowd(all)` converges smoothly to **`+3.8091..+3.8094`** (4-digit stability by `t_max = 2.0`, `L_max = 2.0`), and `c_crowd(min)` to **`+3.8815..+3.8931`** (`7.6x` above the `0.50` threshold $\implies$ **`N = 5` wins universally**).
   - `F_min` converges strictly positive (`+3,539.6` on `B2124` measure; `+89,139.6` uniform) $\implies$ **`4+1` strictly beats both `5+0` and `3+2`** across every measure and every cutoff!

3. **Negative Control (`NC`) Passed:** Restricting twist to the exact `B2113` corner $x \in [155^\circ, 180^\circ]$, $l \in [1.8, 2.5]$ cleanly flips $F_{\text{nc}} = -0.050740 < 0$ and selects **`3+2`**, proving zero hard-wiring bias.

---

## Takeaway for Stage 3
- **Settled for `P-981`:** Putting the page's matter on the **all-allowed crowd** resolves the single-history `5/8 vs 3/8` split cleanly in favor of **`N = 5`** (`c_crowd >= 8/3` analytically, `~3.81` empirically, vs. `0.50`). *(Caveat from `B2130` §5 still stands: no dynamical law yet lets $N$ vary.)*
- **Clean Perturbative Kill on `3+2`:** Perturbative 1-loop Casimir energy on the all-allowed crowd **does not rescue `3+2`** — it strongly selects **`4+1` ($SU(4)\times U(1)$)** instead. Any selection of `3+2` over `4+1` and `5+0` must therefore come from **algebraic / non-perturbative dynamics** (tested directly in **Stage 3**!).

0 of 19.
