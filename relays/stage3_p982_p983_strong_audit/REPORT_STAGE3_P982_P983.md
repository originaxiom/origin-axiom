# Stage 3 (Probe B) Report: `P-982` Single-Involution Obstruction, `P-983` 4-Fermion Singlet & Indistinguishability Audit, and Non-Perturbative MAC Two-Lock Selection of `3+2` at `N = 5`

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-29  
**Pre-Registration Commit:** [`PROTOCOL_FREEZE_STAGE3.md`](./PROTOCOL_FREEZE_STAGE3.md) committed strictly before any code at `1e5ca0a7c`.  
**Producer Script & Log:** [`stage3_p982_p983_audit.py`](./stage3_p982_p983_audit.py) | [`stage3_run.txt`](./stage3_run.txt) (`exit 0`, 100% computed tables).  
**Disjoint Cold-Room Zero-Trust Referee:** [`referee_stage3.py`](./referee_stage3.py) | [`referee_stage3_run.txt`](./referee_stage3_run.txt) (**`18/18 PASSED, 0 FAILED, 0 violations, 0 discrepancies`** — fresh Haar-scrambled $\mathrm{Cl}(10)$ basis $U \in U(32)$, exact integer Weyl-character plethysm, pure `Fraction` weight anomalies/MACs, plus independent cross-check of Stage 2 Theorem E1 to `2.05e-14`).  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Summary

Stage 3 delivers **two crisp algebraic no-go theorems (`P-982`, `P-983`)** and **one major non-perturbative breakthrough (the Two-Lock Selection of `3+2` at `N = 5`)**:

1. **`P-982` (EXACT OBSTRUCTION — NO SINGLE INVOLUTION DOES BOTH):** No linear or antilinear involution on $\mathrm{Cl}(10)$ simultaneously has commutant $\mathfrak{su}(5)$ (`24`) and restricts diagonal $SU(5)$ Wilson lines to $\mathbb{Z}_2$ signs. Antilinear $\mathcal{C} = B_+ K$ commutes with **all `45`** of $\mathfrak{so}(10)$ and **all** continuous diagonal Wilson lines (`err = 0.00`); linear $B_+$ restricts diagonal Wilson lines strictly to $\mathbb{Z}_2$ signs (`3+2` and `4+1`, both strictly $U_W^2 = +I_{32}$ to `1.39e-15`), **but** cuts $\mathfrak{su}(5)$ down to $\mathfrak{so}(5)$ (`10`) and $\mathfrak{so}(10)$ down to $\mathfrak{so}(5)\oplus\mathfrak{so}(5)$ (`20`). As the Cold-Room Referee proved over the entire commutant $\operatorname{End}_{\mathfrak{su}(5)}(\mathbb{C}^{32})$ (`dim_C = 8`), because $U_{\text{spin}}(W) = \exp(X_W)$ with $X_W \in \mathfrak{su}(5)$ has real Taylor coefficients, **no** operator commuting pointwise with $\mathfrak{su}(5)$ can ever quantize $W$ to $\mathbb{Z}_2$. Keeping `SU(5)` requires fixing the complex structure $J_0 = \operatorname{ad}(i Q_X)$ (`dim 45 -> 25 -> 24`); quantizing $W$ to $\mathbb{Z}_2$ requires the independent real structure $B_+$ (which reverses $J_0 \mapsto -J_0$ and stabilizes $\mathfrak{su}(5)$ only as a *set*, `err = 1.80e-15`).
2. **`P-983` (EXACT NO-GO ON `6 -> 3` VIA INTERNAL FORCES):** On `ALL-32` ($t = 5$), an explicit unitary $16\times 16$ intertwiner $U_{\text{eo}} = B_+|_{V_{\text{even}}\to V_{\text{odd}}}$ proves $(\Lambda^{\text{odd}}_R)^c \cong \Lambda^{\text{even}}_L$ identically under **all `45`** of $\mathrm{Spin}(10)$, `25` of $U(5)$, and `24` of $SU(5)$ (`max_err = 0.00`, `dim Hom = 1`, negative control without conjugation `dim Hom = 0`). Thus `3` topological families of `ALL-32` form `6` **identical** $\mathbf{16}_L$ representations with an exact $U(6)$ flavor symmetry commuting with all of $\mathrm{Spin}(10)$. Even though 4-fermion singlets exist (`Spin(10)`: `S_(2,2)=1`, `16^x4=2`; `U(5)`: `Lam^4=1, S_(2,2)=2, 16^x4=20`; `SU(5)`: `Sym^4=1, Lam^4=1, S_(2,2)=2, 16^x4=21`; `SM`: `Sym^4=4, Lam^4=6, S_(2,2)=10, 16^x4=117`), **no force or 4-fermion interaction inside $\mathrm{Spin}(10)/U(5)/SU(5)/\text{SM}$ can gap 3 of the 6 families while sparing the other 3**.
3. **NON-PERTURBATIVE MAC BREAKTHROUGH (THE TWO-LOCK SELECTION OF `N = 5`, `3+2`):** Stage 2 showed that the **all-allowed hyperbolic crowd** universally selects **`N = 5`** over all sound odd $N \ge 7$ (`c_crowd >= 8/3 >> 1/2`), while perturbative 1-loop Casimir on the crowd favored **`4+1`** ($SU(4)\times U(1)_Y$) over `3+2`. Stage 3 now proves why **`4+1` and `5+0` self-gap completely non-perturbatively** under Most Attractive Channel (MAC) confinement, leaving **`3+2`** ($SU(3)\times SU(2)\times U(1)_Y$) as the **UNIQUE parting of `N = 5`** that preserves **both a massless $U(1)$ photon AND unconfined electrically charged light fermions ($e^-, e^+$)**! Whole-family honesty check across $N = 3, 5, 7, 9$ shows $N = 3$ is anomalous, $N = 9$ has zero asymptotically free factors ($b_0 \le -31$), and at $N = 7$ the `(N-2)+2` photon survival repeats at `5+2` (though near the Banks–Zaks window with $b_0(SU(5)) = +7/3$ and IR-free $SU(2)$, $b_0 = -26/3$) — proving that **Stage 2 (Lock 1: crowd selects `N = 5`) + Stage 3 (Lock 2: strong-coupling MAC selects `3+2`) work together as a clean two-lock mechanism**.

---

## 1. Part 3A (`P-982`): Exact Commutant & Wilson-Line Table on $\mathrm{Cl}(10)$

All commutant dimensions were computed directly from SVD nullspaces of explicit $32\times 32$ anti-Hermitian Lie algebra bases (and verified by the Cold-Room Referee in a random Haar-scrambled unitary basis $U \in U(32)$, `err <= 1.18e-14`):

| Operator / Structure | $\mathfrak{so}(10)$ `[45]` | $\mathfrak{u}(5)$ `[25]` | $\mathfrak{su}(5)$ `[24]` | Diagonal $W \in SU(5)$ Allowed |
| :--- | :---: | :---: | :---: | :--- |
| Antilinear $\mathcal{C} = B_+ K$ ($\mathcal{C}^2 = +I$) | **`45`** (`anti: 0`) | **`25`** (`a: 0`) | **`24`** (`a: 0`) | **ALL continuous** (`err = 0.00`) |
| Antilinear $\mathcal{C}_- = B_- K$ ($\mathcal{C}_-^2 = -I$) | **`45`** (`anti: 0`) | **`25`** (`a: 0`) | **`24`** (`a: 0`) | **ALL continuous** |
| Chirality $\Gamma_{11} = (-1)^N$ | **`45`** (`anti: 0`) | **`25`** (`a: 0`) | **`24`** (`a: 0`) | **ALL continuous** |
| Linear $B_+$ (`real struct on` $\mathbb{C}^5$) | **`20`** (`anti: 25`) | **`10`** (`a: 15`) | **`10`** (`a: 14`) | **$\mathbb{Z}_2$ signs ONLY** (`3+2` & `4+1`, `err <= 1.39e-15`; $\mathbb{Z}_3, \mathbb{Z}_4$, cont. fail by $\ge 7.3$) |
| Complex structure $J_0 = \operatorname{ad}(i Q_X)$ | **`25`** (`anti: 0`) | **`25`** (`a: 0`) | **`24`** (`a: 0`) | **ALL continuous** |

**Key proof tightened by Cold-Room Referee (`R1`):** Every operator $L$ (linear or antilinear) that commutes pointwise with all 24 real anti-Hermitian generators of $\mathfrak{su}(5)$ (`dim_C End_{su(5)}(C^32) = 8`) automatically commutes with $U_{\text{spin}}(W) = \exp(X_W)$ for every continuous $W \in SU(5)$ (`max_err = 3.47e-14` over 20 random draws), because $\exp(X_W) = \sum_{n\ge 0} \frac{1}{n!} X_W^n$ has real coefficients. Hence `P-982` cannot merge *"keep `SU(5)`"* and *"quantize Wilson lines to $\mathbb{Z}_2$"* into a single commutant condition. (Note also that under linear $B_+$, **both** $\mathbb{Z}_2$ splits `3+2` $(+1,+1,+1,-1,-1)$ and `4+1` $(-1,-1,-1,-1,+1)$ satisfy $U_{\text{spin}}(W)^2 = +I_{32}$ and $B_+ U_{\text{spin}}(W) B_+^{-1} = +U_{\text{spin}}(W)$ strictly.)

---

## 2. Part 3B (`P-983`): Exact Even/Odd Isomorphism & 4-Fermion Singlet Counts

### 2.1 Representation Indistinguishability
- Explicit $16\times 16$ unitary intertwiner $U_{\text{eo}} = B_+|_{V_{\text{even}}\to V_{\text{odd}}}$ (`unitarity err = 0.00`):
  - $\max \|U_{\text{eo}} T_{\text{even}} U_{\text{eo}}^\dagger - (T_{\text{odd}})^*\| = 0.00$ across all `45` of $\mathrm{Spin}(10)$, `25` of $U(5)$, and `24` of $SU(5)$ (referee Haar-scrambled: `3.04e-15`).
  - Independent Hom-space SVD: $\dim \operatorname{Hom}_{\mathrm{Spin}(10)}(\Lambda^{\text{even}}_L, (\Lambda^{\text{odd}}_R)^c) = 1$ (`min sv = 6.28e-15`), negative control without conjugation $\dim \operatorname{Hom}_{\mathrm{Spin}(10)}(\Lambda^{\text{even}}_L, \Lambda^{\text{odd}}_L) = 0$ (`min sv = 3.00`).

### 2.2 Exact 4-Fermion Gauge-Singlet Table in $\mathbf{16} = \Lambda^{\text{even}}(\mathbb{C}^5)$
Computed directly by producer via exact Lie-algebra zero-weight kernels AND independently verified identically by Cold-Room Referee via exact integer Weyl-character Frobenius plethysm (plus 4D discrete torus quadrature to `2.84e-14`):

| Gauge Group | $\operatorname{Sym}^4(\mathbf{16})$ | $\Lambda^4(\mathbf{16})$ | $S_{(2,2)}(\mathbf{16})$ (`1-flav` 4D scalar) | $\mathbf{16}^{\otimes 4}$ (full) |
| :--- | :---: | :---: | :---: | :---: |
| $\mathrm{Spin}(10)$ `[45]` | `0` | `0` | **`1`** | **`2`** |
| $U(5) = SU(5)\times U(1)_X$ `[25]` | `0` | **`1`** | **`2`** | **`20`** |
| $SU(5)$ `[24]` | **`1`** (`\nu_R^4`) | **`1`** | **`2`** | **`21`** |
| SM $SU(3)\times SU(2)\times U(1)_Y$ `[12]` | **`4`** | **`6`** | **`10`** | **`117`** |

*(Clarification tightened per Cold-Room Referee: for a single Weyl flavor, $\Lambda^4(\mathbf{2}_{\text{Lor}}\otimes \mathbf{16})^{\mathrm{SL}_2(\mathbb{C})} = S_{(2,2)}(\mathbf{16})$ is the unique Lorentz-scalar 4-fermion space; once $n_g \ge 2$ flavors are present, **both** $\operatorname{Sym}^4(\mathbf{16})$ and $\Lambda^4(\mathbf{16})$ open up via Kronecker $g_{(2,2),(1^4),(2,2)} = 1$, verified explicitly at $n_g = 2$ with 36 nonzero Grassmann 4-monomials. None of these singlets can break the exact $U(6)$ flavor equivalence between the 3 even and 3 odd $\mathbf{16}_L$ copies on `ALL-32`.)*

---

## 3. Part 3C: Whole-Family Anomaly, Asymptotic Freedom, & Non-Perturbative MAC Table ($N = 3, 5, 7, 9$)

### 3.1 Whole-Family Anomaly & 1-Loop Beta Ceiling ($n_g = 3$ families of $\Lambda^{\text{even}}(\mathbb{C}^N)$)

| $N$ | Split | Gauge Group | Anomalies (7 checks incl. Witten $SU(2)$) | $T_{\text{tot}}(p)$ | $b_0(SU(p))$ | $b_0(SU(q))$ | $SU(p)$ Matter |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `3` | `3+0`, `2+1` | $SU(3)$, $SU(2)\times U(1)$ | **FAIL** (anomalous NC!) | `0.50` | `+10.00`, `+6.33` | — | Chiral / VL |
| **`5`** | **`5+0`** | $SU(5)$ | **FREE** | `2.00` | **`+14.333`** | — | Chiral |
| **`5`** | **`4+1`** | $SU(4)\times U(1)_Y$ | **FREE** | `2.00` | **`+10.667`** | — | Vector-like |
| **`5`** | **`3+2`** | $SU(3)\times SU(2)\times U(1)_Y$ | **FREE** | `2.00` | **`+7.000`** | **`+3.333`** | Vector-like |
| `7` | `7+0` | $SU(7)$ | FREE | `8.00` | `+9.667` | — | Chiral |
| `7` | `6+1` | $SU(6)\times U(1)_Y$ | FREE | `8.00` | `+6.000` | — | Vector-like |
| `7` | `5+2` | $SU(5)\times SU(2)\times U(1)_Y$ | FREE | `8.00` | `+2.333` *(BZ edge)* | **`-8.667`** *(IR-free)* | Vector-like |
| `7` | `4+3` | $SU(4)\times SU(3)\times U(1)_Y$ | FREE | `8.00` | **`-1.333`** *(IR-free)* | **`-5.000`** *(IR-free)* | Vector-like |
| `9` | all `5` | $S(U(p)\times U(q))$ | FREE | `32.00` | **`-31.00 .. -45.67`** | **`-49.33 .. -56.67`** | All IR-free |

### 3.2 Exact Non-Perturbative MAC Survival Across All Partings of $N = 5$ and $N = 7$

| $N$ | Split | Confining? | Leading MAC Channel (exact $\Delta C_2$) | $Y_{\text{cond}}$ | Massless $U(1)$ Photon? | Unconfined Charged Light Fermions? |
| :---: | :---: | :--- | :--- | :---: | :--- | :--- |
| **`5`** | `5+0` | YES ($SU(5)$) | $\mathbf{10}\times\mathbf{10}\to\overline{\mathbf{5}}$ (`4.800`, sym) $\to$ tumbles $SU(5)\to SU(4)$ $\to$ $\mathbf{4}\overline{\mathbf{4}}\to\mathbf{1}$ (`3.750`) | `0` | **NO** (total confinement) | **NO** (all gapped / sterile) |
| **`5`** | `4+1` | YES ($SU(4)$) | $\mathbf{6}_{+2}\times\mathbf{6}_{+2}\to\mathbf{1}_{+4}$ (**`5.000`**, sym), then $\mathbf{4}_{-3}\overline{\mathbf{4}}_{-1}\to\mathbf{1}_{-4}$ (`3.750`) | **`+4, -4`** | **NO** ($U(1)_Y \to \mathbb{Z}_4$, `dim=0`) | **NO** (`0` $Y=0$ $SU(4)$ bilinears; $\mathbf{1}_{+4},\mathbf{1}_0$ are $\mathbb{Z}_4$-trivial & pair via $\langle \mathbf{4}\overline{\mathbf{4}}\rangle$) |
| **`5`** | **`3+2`** | **YES ($SU(3)$)** | $(\mathbf{3},\mathbf{2})_{-1}\times(\overline{\mathbf{3}},\mathbf{1})_{+4,-2}\to(\mathbf{1},\mathbf{2})_{\pm 3}$ (`2.667`) | **`+3, -3`** | **YES ($U(1)_{\text{EM}}$, `dim = 1`, $Q = T_3 - Y/6$)** | **YES ($e^-, e^+$ with $Q_{\text{EM}} = \mp 1$)** |
| `7` | `7+0` | YES ($SU(7)$) | $\mathbf{35}\times\mathbf{35}\to\overline{\mathbf{7}}$ (`10.286`, antisym) | `0` | **NO** (tumbles) | **NO** (gapped / sterile) |
| `7` | `6+1` | YES ($SU(6)$) | $\mathbf{20}_{-3}\times\mathbf{20}_{-3}\to\mathbf{1}_{-6}$ (`10.500`, antisym), $\mathbf{15}_{+2}\overline{\mathbf{15}}_{+4}\to\mathbf{1}_{+6}$ (`9.333`, rank 3) | **`-6, +6`** | **NO** ($U(1)_Y \to \mathbb{Z}_6$, `dim=0`) | **NO** ($\mathbf{1}_{+6},\mathbf{1}_0$ are $\mathbb{Z}_6$-neutral) |
| `7` | `5+2` | YES ($SU(5)$) | $(\mathbf{10},\mathbf{1})_{+4,-6}\times(\overline{\mathbf{10}},\mathbf{2})_{+1}\to(\mathbf{1},\mathbf{2})_{\pm 5}$ (`7.200`) | **`+5, -5`** | **YES ($U(1)_{\text{EM}}$, `dim = 1`, $Q = T_3 - Y/10$)** | **YES ($e^-, e^+$ with $Q_{\text{EM}} = \mp 1$)** *(but $b_0(SU(5))=7/3$, $SU(2)$ IR-free)* |
| `7` | `4+3` | **NO** (IR-free) | None ($b_0 = -1.33, -5.00 < 0$) | — | Unconfined | Unconfined (no strong sector) |

**Negative Controls Passed:**
1. Misaligned doublet VEVs in `3+2` and `5+2` break $U(1)_{\text{EM}}$ cleanly (`dim(stabilizer) = 0`), whereas full-rank quark condensation dynamically forces $v_u \perp v_d$, automatically preserving $U(1)_{\text{EM}}$ (`dim = 1`).
2. Exhaustive bilinear scan in `4+1` (referee `R3`): **0** $SU(4)$-charged bilinears have $Y_{\text{cond}} = 0$, and every non-singlet tumbling channel has $\Delta C_2 \le 2.500 < 3.750 < 5.000$.

---

## 4. What Stage 2 + Stage 3 Together Establish (`0 of 19`)

- **Lock 1 (Stage 2 — All-Allowed Crowd `P-981`):** Among all sound anomaly-free odd ranks ($N = 5, 7, 9, \dots$), the universal hyperbolic Haar-twist crowd picks **`N = 5`** with a `5x–18x` margin (`c_crowd in (8/3, 48/5) >> 1/2`), independently re-confirmed here to `2.05e-14` (`referee_stage3.py` Part 4).
- **Lock 2 (Stage 3 — Non-Perturbative Strong-Coupling MAC):** At `N = 5`, both perturbative crowd rivals (`4+1` and `5+0`) completely gap their gauge bosons (no massless photon, no long-range charged matter), leaving **`3+2`** ($SU(3)\times SU(2)\times U(1)_Y$) as the **unique** parting with a surviving massless photon + unconfined charged light fermions.
- **Honest Walls Still Open:** `P-982` cannot fuse `SU(5)` and $\mathbb{Z}_2$ Wilson lines into one involution; `P-983` cannot thin `6 -> 3` families inside $\mathrm{Spin}(10)/U(5)/SU(5)$. Stage 4 (Probe C) next attacks `P-980`'s hand-inserted relaxation rule and the 3D $\mathrm{SL}_2(\mathbb{C}) \cong \mathrm{SO}^+(3,1)$ Lorentzian crowd response.

0 of 19.
