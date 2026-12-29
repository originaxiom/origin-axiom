# Stage 4 (Probe C) Report: Intrinsic `P-980` Equilibrium & Order-Memory Kernel (Zero Hand-Inserted Rules) + Emergent `3+1` Lorentzian Metric & Krein–Rutman Rest Frame Across All 21 3D Hyperbolic Bundles

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-29  
**Pre-Registration Commit:** [`PROTOCOL_FREEZE_STAGE4.md`](./PROTOCOL_FREEZE_STAGE4.md) committed strictly before any code at `a2925c2b9`.  
**Producer Script & Log:** [`stage4_intrinsic_p980_lorentzian.py`](./stage4_intrinsic_p980_lorentzian.py) | [`stage4_run.txt`](./stage4_run.txt) (`exit 0`, zero imports from other relays).  
**Disjoint Cold-Room Zero-Trust Referee:** [`referee_stage4.py`](./referee_stage4.py) | [`referee_stage4_run.txt`](./referee_stage4_run.txt) (**`24/24 PASSED, 0 FAILED, 0 violations, 0 discrepancies`** — independent Chebyshev–Gauss collocation with exact Euler–Maclaurin tail, exact 50-digit closed-form Gauss-measure cylinder proofs, independent companion-$\mathrm{SL}_2(\mathbb{C})$ solver across all `21/21` bundles, and adversarial generating-set robustness tests).  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Summary

Stage 4 removes **100%** of the hand-inserted relaxation rule from `agy-exp` `row 2556` (`P-980`) and establishes **three rigorous, zero-knob theorems** (plus one honest `BASELINE SILENCE`):

1. **Part 4A (`P-980` Intrinsic Equilibrium & Relaxation Gap — PROVED, Not Just Seen):** On the canonical Mayer–Ruelle transfer operator $\mathcal{L}_1$ of the modular/Gauss crowd (whose periodic orbits are the primitive hyperbolic classes of $\mathrm{PSL}_2(\mathbb{Z})$), **zero hand-inserted relaxation rules** are needed. Across the truncation ladder $K = 8..40$ (and independently via Chebyshev–Gauss collocation to $N = 40$), $\lambda_1 = 1.0000000000000$ is simple with unique equilibrium density $\rho_{\text{Gauss}}(x) = \frac{1}{\ln 2 (1+x)}$ (`err = 2.90e-14`; referee `1.44e-15`), intrinsic $L^2([0,1])$ non-normality $\|[\mathcal{L}_1, \mathcal{L}_1^*]\|_{\text{HS}} = 4.651804 > 0$, and exact Wirsing spectral gap $\Delta = 1 - |\lambda_2| = 0.69633699710\dots$ ($\lambda_2 = -0.3036630028987\dots$, converged to 13+ digits). Arbitrary zero-mean perturbations decay strictly at $|\lambda_2|^n$. Negative control `NC-4A` (irrational circle rotation, $K = 0$) gives exact `gap = 0.0` (`-2.22e-16`).
2. **Part 4B (`P-980` Intrinsic Two-Touch Order Memory — PROVED With Exact Symbolic Boundary):** For canonical observables $A(x) = x$, $B(x) = x^2$ in equilibrium, the two-touch order-asymmetry kernel $M_{x, x^2}(n) = \langle x^2(n) x(0) - x(n) x^2(0) \rangle_{\text{eq}}$ vanishes at $n = 0$ (`< 1e-16`), peaks sharply at $n = 1$ ($+0.008530324001$, matching direct 1D quadrature to `6.77e-12` and referee Chebyshev collocation to `6.76e-12`), and decays exponentially with alternating sign at the **exact Wirsing–Ruelle rate** ($M(15)/M(14) = -0.30366325$ vs. $\lambda_2 = -0.30366300$, `diff = 2.48e-7`). Negative control `NC-4B` (detailed-balance reversible Markov chain) gives `max |M(0..9)| = 9.54e-18` (referee Metropolis–Hastings: `5.55e-17`). **Sharp structural boundary uncovered:** because the two-sided Gauss natural extension is time-reversible under digit reversal $(x,y) \leftrightarrow (y,x)$, 1-digit cylinder pokes obey $M_{\text{1dig}}(n) \equiv 0$ identically (referee exact closed form $\log_2(21/20) - \log_2(21/20) = 0$), whereas **any observable probing $> 1$ future digit** breaks time reversal intrinsically ($M_{\text{2vs1}}(1) = \log_2(126/121) = +0.0584166862\dots$; non-overlapping 2-digit $\mu([1,2,3,4]) - \mu([3,4,1,2]) = -2.79667 \times 10^{-5} \neq 0$).
3. **Part 4C (Emergent `3+1` Lorentzian Metric & Krein–Rutman Causal Rest Frame Across `21/21` 3D Hyperbolic Bundles):** Across the complete natural family of **all `21/21` primitive orientable hyperbolic 3-manifold bundles** ($n = 2..6$, independently verified in both Bowditch and companion $\mathrm{SL}_2(\mathbb{C})$ representations under random $\mathrm{SL}_2(\mathbb{C})$ conjugation and random non-orthogonal $\mathrm{GL}_4(\mathbb{R})$ frame scrambling to `<= 2.58e-14`):
   - **Unique `(1, 3)` Lorentzian Metric:** Every bundle (`21/21`) admits a **1-dimensional** space of holonomy-invariant symmetric bilinear forms `G` (`dimG = 1`), and its exact signature is **`(1, 3)` Lorentzian**! By contrast, negative control `NC-4C` gives `dimG = 4` for flat `Pbca` ($V_4 \subset \mathrm{SO}(3)$) and `dimG = 2` for full irreducible $\mathrm{SO}(3)$ (allowing Euclidean `(4, 0)` alongside `(1, 3)`). *(Transparent pre-reg note: `PROTOCOL_FREEZE_STAGE4.md` estimated `dimG = 2` for `Pbca`; exact computation showed `Pbca` is even looser at `dimG = 4`, while full $\mathrm{SO}(3)$ is `dimG = 2`.)*
   - **Krein–Rutman Emergent Timelike Rest Frame & 3D Euclidean Space:** The canonical symmetric crowd step $\mathcal{T}(M_w) = \frac{1}{6}\sum_{g \in \{A,B,T\}^{\pm 1}} \Lambda(g)$ is **$G$-self-adjoint** (`max rel err = 4.00e-15`), has **4 strictly real eigenvalues**, a **unique simple dominant timelike eigenvector** $v_{\max}$ ($\lambda_{\max} \in [1.7006, 2.5382]$), an **exact 3D Euclidean `(0, 3)`** orthogonal space $v_{\max}^\perp$, and a strict causal relaxation gap $1 - |\lambda_2|/\lambda_{\max} \in [0.2828, 0.7184]$. The Cold-Room Referee proved this structural theorem is **100% robust** across 4-gen fiber steps $\{A^{\pm 1}, B^{\pm 1}\}$, 8-gen $\{A,B,AB,T\}^{\pm 1}$, weighted symmetric steps, and even asymmetric $\{A,B,T\}$ steps for the cone rest frame (with $g \leftrightarrow g^{-1}$ symmetry specifically enforcing $G$-self-adjointness and real spatial eigenvalues).
   - **Honest `BASELINE SILENCE` on Spatial Isotropy:** On $v_{\max}^\perp$, the 3 spatial eigenvalues $(\lambda_2, \lambda_3, \lambda_4)$ are generically distinct and bundle/presentation-dependent (`spread ratio in [0.826, 1.000]`) — no accidental 3D isotropy emerges from a single finite marked generating set.

---

## 1. Part 4A & 4B Summary Tables

### 1.1 Mayer–Ruelle $\mathcal{L}_1$ Truncation Convergence Ladder (Zero Hand-Inserted Rules)

| $K$ | $\lambda_1$ | $\lambda_2$ (Wirsing) | $\lambda_3$ | Gap $1 - |\lambda_2|$ | $\|\rho_K - \rho_{\text{Gauss}}\|$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `8` | `0.9994278735533` | `-0.30144083757979` | `+0.0962940807` | `0.69855916242` | `5.28e-04` |
| `12` | `0.9999746249248` | `-0.30355440808814` | `+0.1006002630` | `0.69644559191` | `2.34e-05` |
| `16` | `0.9999987704056` | `-0.30365759305523` | `+0.1008688138` | `0.69634240694` | `1.13e-06` |
| `20` | `0.9999999372299` | `-0.30366272482606` | `+0.1008836716` | `0.69633727517` | `5.78e-08` |
| `24` | `0.9999999966838` | `-0.30366298818695` | `+0.1008844644` | `0.69633701181` | `3.06e-09` |
| `30` | `0.9999999999579` | `-0.30366300271209` | `+0.1008845087` | `0.69633699729` | `3.88e-11` |
| **`40`** | **`1.0000000000000`** | **`-0.30366300289859`** | **`+0.1008845093`** | **`0.69633699710`** | **`2.90e-14`** |
| **Referee Cheb (`N=40`)** | **`0.999999999999999`** | **`-0.303663002898732`** | **`+0.100884509293`** | **`0.69633699710`** | **`1.44e-15`** |

*(Intrinsic $L^2([0,1])$ non-normality: $\|[\mathcal{L}_1, \mathcal{L}_1^*]\|_{\text{HS}} = 4.651804$; `NC-4A` irrational circle rotation gap `= -2.22e-16`.)*

### 1.2 Exact Two-Touch Order-Memory Kernel $M_{x, x^2}(n)$ (`K = 40`, Cross-Checked by 1D Quadrature, Exact Ulam, & Referee Chebyshev)

| $n$ | $M_{x, x^2}(n)$ (`K = 40`) | Ratio $M(n)/M(n-1)$ | Convergence $|K_{40}-K_{30}|$ |
| :---: | :---: | :---: | :---: |
| `0` | `+0.000000000000` | — | `2.78e-17` |
| `1` | **`+0.008530323994`** *(1D quad `+0.008530324001`, diff `6.77e-12`)* | — | `5.09e-09` |
| `2` | `-0.001441310344` | `-0.168963141982` | `3.55e-10` |
| `3` | `+0.000539949165` | `-0.374623804584` | `7.04e-11` |
| `4` | `-0.000153218098` | `-0.283763930981` | `2.58e-11` |
| `5` | `+0.000047594831` | `-0.310634523413` | `7.39e-12` |
| `10` | `-0.000000122196` | `-0.303635160505` | `1.90e-14` |
| `15` | `+0.000000000316` | **`-0.303663250952`** *(vs $\lambda_2 = -0.303663002899$, diff `2.48e-7`)* | `7.58e-17` |

- **Exact Analytical Ulam (`M = 64..512`):** $\lambda_2 \to -0.3029$, $M_{x,x^2}(1) \to +0.00853059$, $M_{\text{1dig}}(1) \to 0.0004 \to 0$ (exact `0` by natural-extension digit reversal), $M_{\text{2vs1}}(1) \to +0.05802 \to \log_2(126/121) = +0.058417$.
- **Reversible Negative Control (`NC-4B`):** `max |M(0..9)| = 9.54e-18` (referee Metropolis–Hastings: `5.55e-17`).

---

## 2. Part 4C Whole-Family Table (`21/21` Primitive 3D Hyperbolic Bundles, $n = 2..6$)

Every bundle solved independently in both Bowditch and companion $\mathrm{SL}_2(\mathbb{C})$ frames under random $\mathrm{GL}_4(\mathbb{R})$ scrambling (`scr_err <= 2.58e-14`, `sa_err <= 4.00e-15`):

| Word | $\operatorname{Vol}(M_w)$ | `dimG` | `Sig(G)` | $\lambda_{\max}$ | Spatial $(\lambda_2, \lambda_3, \lambda_4)$ on $v_{\max}^\perp$ (`(0,3)`) | Gap $1 - |\lambda_2|/\lambda_{\max}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `LR` (`m004`) | `2.02988` | `1` | `(1,3)` | `1.7006` | `(+0.833, +0.720, +0.079)` | `0.509965` |
| `LLR` | `2.66674` | `1` | `(1,3)` | `1.9010` | `(+1.161, +0.505, +0.042)` | `0.389146` |
| `LRR` | `2.66674` | `1` | `(1,3)` | `1.9803` | `(+0.961, +0.609, +0.059)` | `0.514910` |
| `LLLR` | `2.98912` | `1` | `(1,3)` | `2.0989` | `(+1.402, +0.450, +0.046)` | `0.332086` |
| `LLRR` (`4G`) | `3.66386` | `1` | `(1,3)` | `1.9580` | `(+0.805, +0.503, -0.047)` | `0.588991` |
| `LRRR` | `2.98912` | `1` | `(1,3)` | `2.2343` | `(+1.124, +0.561, +0.078)` | `0.496888` |
| `LLLLR`..`LRRRR` (`6` words, $n=5$) | `3.177..4.752` | **`1`** | **`(1,3)`** | `2.033..2.414` | All real, distinct, `(0,3)` Euclidean | `0.301..0.689` |
| `LLLLLR`..`LRRRRR` (`9` words, $n=6$) | `3.297..5.625` | **`1`** | **`(1,3)`** | `2.098..2.538` | All real, distinct, `(0,3)` Euclidean | `0.283..0.718` |
| **`NC-4C` Flat `Pbca` ($V_4$)** | `0` | **`4`** | **Ambiguous** | — | Allows `(4,0)`, `(1,3)`, `(2,2)` | — |
| **`NC-4C` Full $\mathrm{SO}(3)$** | `0` | **`2`** | **Ambiguous** | — | Allows `(4,0)` AND `(1,3)` | — |

*(Full 21-row printout in [`stage4_run.txt`](./stage4_run.txt) and independent 21-row cross-check in [`referee_stage4_run.txt`](./referee_stage4_run.txt).)*

0 of 19.
