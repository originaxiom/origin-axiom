# Card M126 (Blind, P-933, 0 of 19): How Many Numbers Stay Free, and Whose Are They?

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations commit:** `24ca39407` ([EXPECTATIONS.md](EXPECTATIONS.md), committed & pushed before any code was written or run; untouched since)
- **Blind & scope discipline:** `0 of 19` (strictly data-free). Only `B2085` and `B2088` from prior commit `1a9ef2a74` were consulted for the exact algebra and field lists cited in the card. Main's three sealed answers (`05589d...`, `ff4283...`, `2b290a...`) were NOT read.
- **Verification script & outputs:**
  - [m126_how_many_numbers_stay_free.py](m126_how_many_numbers_stay_free.py)
  - [m126_how_many_numbers_stay_free_run.json](m126_how_many_numbers_stay_free_run.json)
  - [m126_parameter_counts_four_theories.plate-data.json](m126_parameter_counts_four_theories.plate-data.json) (`seat_data_problems == []`)
  - [m126_184_states_and_19_numbers.plate-data.json](m126_184_states_and_19_numbers.plate-data.json) (`seat_data_problems == []`)

---

## Executive Summary (The Three Counts)

1. **Part 1 — In the history's own language (deformations $d + X$ of $d$ in the `B2085` algebra keeping $(d + X)^2 = 0$ and the measure, modulo measure-preserving even renamings):**
   - Because $H^0(X_1) = \mathbb{C}$, $H^{1,2,3}(X_1) = 0$ on a closed odd history with no axis, and $\operatorname{div}_\theta : W_{\text{even}}(0|5) \to \Lambda^{\text{even}}(\mathbb{C}^5)$ is **surjective** (`rank = 16/16`), every measure-preserving exact odd derivation in $\mathcal{I}_\mu^{\text{odd}}$ is a measure-preserving coboundary $[Y, d]$ ($\operatorname{sdiv}(Y) = 0$). The deformation problem reduces strictly to Maurer–Cartan elements $X \in S(0|5)_{\text{odd}} = S_0 \oplus S_2 \oplus S_4$ (`dim 65`) with $[X, X] = 0$, modulo $\exp(S_1 \oplus S_3) = \mathrm{SL}(5) \ltimes \exp(\overline{\mathbf{40}})$ (`dim 64`).
   - **Raising forms and letters together by $+1$ (as $d$ does: $X \in S_2(0|5)$ mod $\mathrm{SL}(5)$):**
     - **How many numbers:** **At most `2`** continuous numbers (`2` on the maximal generic component $A_{5,7}^{\lambda_1,\lambda_2,\lambda_3,\lambda_4}$ with $\sum \lambda_i = 0$ [and its real forms $A_{5,13}, A_{5,17}$]; `1` on $A_{5,19}^\alpha$; `0` on the three rigid components $A_{5,33}^{-1,-1}$, $\mathfrak{sl}(2)\ltimes V_2$, $\mathfrak{sl}(2)\oplus\mathbb{C}^2$).
     - **Other name:** **5-dimensional unimodular Lie algebras** (their Chevalley–Eilenberg differentials $X = \frac{1}{2} c^a{}_{bc} \theta^b \theta^c \partial_a$: $X^2 = 0 \iff$ Jacobi identity, $\operatorname{div}_\theta(X) = 0 \iff c^a{}_{ab} = 0$, unimodularity).
   - **Without the total-degree $+1$ restriction ($X = X_0 + X_2 + X_4 \in S_0 \oplus S_2 \oplus S_4$ mod $\exp(S_1 \oplus S_3)$):**
     - **How many numbers:** **At most `3`** continuous numbers across all six irreducible cone components through $X = 0$:
       - **Open $X_0 \neq 0$ component (`dim 32`, orbit `31`):** **EXACTLY `1`** number ($X \sim a\partial_1 + b\theta^2\theta^3\theta^4\theta^5\partial_1$, exact $\mathrm{SL}(5)\ltimes\exp(S_3)$-invariant $b / a^2$, acyclic differential).
       - **$X_0 = 0$ locus ($\mathcal{L}_5^{\text{unimod}} \times S_4$, exact product because $S_5(0|5) = 0 \implies [X_2, X_4] \equiv 0$ identically):**
         - **`3`** on $A_{5,7}^\lambda + X_4$ (`2` from $X_2$ + `1` from $X_4$: invariants $\lambda_2/\lambda_1, \lambda_3/\lambda_1, \kappa\lambda_1^2$),
         - **`3`** on $A_{5,33}^{-1,-1} + X_4$ (`0` from $X_2$ + `3` from $X_4$: symmetric $2\times 2$ block $(M_{44}, M_{55}, M_{45})$),
         - **`2`** on $A_{5,19}^\alpha + X_4$ (`1 + 1`) and $(\mathfrak{sl}(2)\oplus\mathbb{C}^2) + X_4$ (`0 + 2`),
         - **`1`** on $(\mathfrak{sl}(2)\ltimes V_2) + X_4$ (`0 + 1`), and **`1`** on the pure-$X_4$ boundary stratum $X_0 = X_2 = 0, X_4 \neq 0$ ($\det M$ on $S_4 \cong \operatorname{Sym}^2(\overline{\mathbf{5}})$ mod $\mathrm{SL}(5)$).
     - **Other name:** **Volume-preserving homological vector fields** — i.e., **unimodular $Q$-manifolds** / **unimodular curved $L_\infty$-algebras** on $\mathbb{C}^{0|5}$ (with curvature $X_0$, binary bracket $X_2$, and 4-ary bracket $X_4$).

2. **Part 2 — In the language of books (4D order-$\le 4$ $\mathrm{SU}(5)$-invariant real parameters modulo field redefinitions):**
   Using the textbook rule of plain $\mathrm{SU}(5)$ (self-conjugate scalars $\mathbf{24}, \mathbf{1}$ real, complex irreps complex, linear tadpoles on gauge-singlet scalars shifted away by $s_a \to s_a + v_a$, $\theta_5$ included unless rotated away by massless charged fermions):

   | 4D $\mathrm{SU}(5)$ theory | Gauge | Fermion bare mass | Yukawas (real) | Scalar pot `(1, 2, 3, 4)` | Broken $G_F$ (unbroken) | **Free numbers** (tadpoles shifted) | *(Tadpoles kept / no $\theta_5$)* |
   |---|---:|---:|---:|---|---:|---:|---|
   | **Force + matter of `B2088` alone** (`1×24`, `3×(1,10,5bar)`) | `2` ($\theta_5 \to 0$) | `12` | `0` | `(0, 0, 0, 0)` | `10` (`17`) | **`4`** | `4` / `4` |
   | **Plain $\mathrm{SU}(5)$** (`3×(10,5bar)`, real `1×24`, cplx `1×5`) | `2` | `0` | `30` | `(0, 2, 2, 5)` = `9` | `18` (`1`) | **`23`** | `23` / `22` |
   | **`B2088` §1** (real `24, 3×1`; cplx `40bar, 3×5, 3×10bar`) | `2` | `12` | `252` | `(3, 26, 169, 1281)` = `1476` | `49` (`0`) | **`1,693`** | `1,696` / `1,692` |
   | **`B2088` §6 scalars** (real `3×1`; cplx `4×5bar, 3×10, 45, 15bar`) | `2` | `12` | `336` | `(3, 33, 233, 2059)` = `2325` | `57` (`0`) | **`2,618`** | `2,621` / `2,617` |

   *(Alternative scalar-reality conventions, also verified to the exact integer: for `B2088` §1, **`2,552`** [`2,558` w/ tadpoles] if `3×1` is complex & `24` real, and **`3,152`** [`3,158` w/ tadpoles] if all scalars including `24` are complex; for `B2088` §6, **`3,732`** [`3,738` w/ tadpoles] if `3×1` is complex.)*

3. **Part 3 — If all that can stand does, so does every term that can (under `3 + 2`):**
   - **Massless states among the `184` of `B2088` §1:** **`57`** (`12` of `24` forces: $8g + 3W + 1B$; `45` of `48` matter: `3 × 15` chiral SM fermions, while `3` $\nu^c$ get Majorana mass; **`0`** of `112` scalars, since every scalar irrep has a $G_{\text{SM}}$-invariant mass $\Phi^\dagger \Phi$).
   - **How many of the `57` are known:** **ALL `57` of `57`!** (Not one unknown massless state survives, and the observed Higgs doublet is *not* among the `57`.)
   - **Of the `19` numbers of the Standard Model:**
     - **Without a doublet:** **`3`** (`g_3, g_2, g_1`, because massless quarks have nonzero chiral $\mathrm{SU}(3)_c^2 \mathrm{U}(1)_A$ anomaly — coeff `12` — rotating $\theta_{\text{QCD}}$ strictly to `0`; `4` only before rotating $\theta_{\text{QCD}}$ away).
     - **Brought by the doublet:** **`16`** (`2` Higgs [$v, \lambda$] + `9` charged fermion masses + `4` CKM [3 angles, 1 phase] + `1` physical $\bar\theta_{\text{QCD}}$ activated once quarks get mass; `15` if $\theta_{\text{QCD}}$ counted without a doublet).

---

## 1. Part 1: Deformations $d + X$ of the `B2085` Algebra

### 1.1 Exact Reduction from $\operatorname{Der}_\mu(\Omega^\bullet(X_1) \otimes \Lambda^\bullet(\mathbb{C}^5))$ to $S(0|5)_{\text{odd}}$

On $\mathcal{A} = \Omega^\bullet(X_1) \otimes \Lambda^\bullet(\mathbb{C}^5)$ ($X_1$ a closed odd history with no axis, so $H^0(X_1) = \mathbb{C}$ and $H^1 = H^2 = H^3 = 0$), a deformation $d' = d + X$ with $X \in \operatorname{Der}_{\text{odd}, \mu}(\mathcal{A})$ satisfies the Maurer–Cartan equation
$$(d + X)^2 = 0 \;\iff\; [d, X] + \frac{1}{2}[X, X] = 0, \qquad \operatorname{sdiv}(X) = 0,$$
modulo conjugation by measure-preserving even automorphisms $\Phi = \exp(Y)$ ($Y \in \operatorname{Der}_{\text{even}, \mu}(\mathcal{A})$).

By `B2085`, $\ker(\operatorname{ad}_d|_{\operatorname{Der}_{\text{odd}, \mu}}) = \mathcal{I}_\mu^{\text{odd}} \oplus S(0|5)_{\text{odd}}$. Every exact odd derivation $X = [Y, d]$ satisfies $\operatorname{sdiv}(X) = -d(\operatorname{sdiv}(Y))$. When $\operatorname{sdiv}(X) = 0$, the closed form $\operatorname{sdiv}(Y)$ splits as $c(\theta) + d(\beta)$ with $c(\theta) \in \Lambda^{\text{even}}(\mathbb{C}^5)$. Shifting $Y \mapsto Y + \mathcal{L}_{K_1} + D_{W_0}$ (which leaves $[Y, d]$ unchanged) kills $d(\beta)$ via $\tau(K_1) = -\beta$ and kills $c(\theta)$ via $\operatorname{div}_\theta(W_0) = c(\theta)$ **because $\operatorname{div}_\theta : W_{\text{even}}(0|5) \to \Lambda^{\text{even}}(\mathbb{C}^5)$ is surjective** (verified by exact matrix SVD: `rank = 16/16` across $W_1 \to \Lambda^0$ [`1/1`], $W_3 \to \Lambda^2$ [`10/10`], $W_5 \to \Lambda^4$ [`5/5`]).

*(Note on $W_{\text{odd}}$: $\operatorname{div}_\theta : W_{\text{odd}}(0|5) \to \Lambda^{\text{odd}}(\mathbb{C}^5)$ has `rank = 15/16`, missing only the Berezin top form $\Lambda^5$. This produces one extra even cohomology class $Y_{\text{top}} = \theta^1\theta^2\theta^3\theta^4\theta^5\,d \in H^0_{\text{even}}(\operatorname{Der}_\mu, \operatorname{ad}_d)$; however, for any $X \in S(0|5)_{\text{odd}}$, $[Y_{\text{top}}, X] = -X(\theta^1\cdots\theta^5)\,d \in \mathcal{I}_\mu^{\text{odd}}$ is exact and acts trivially on $S(0|5)_{\text{odd}}$.)*

Hence the inclusion $S(0|5) \hookrightarrow \operatorname{Der}_\mu(\mathcal{A})$ is a quasi-isomorphism on odd deformations: every law $d + X$ near $d$ is equivalent to $d + X$ with $X \in S(0|5)_{\text{odd}} = S_0 \oplus S_2 \oplus S_4$ (`dim = 5 + 45 + 15 = 65`) satisfying $[X, X] = 0$, modulo $\exp(S_1 \oplus S_3) = \mathrm{SL}(5) \ltimes \exp(\overline{\mathbf{40}})$ (`dim = 24 + 40 = 64`).

### 1.2 Part 1A: Total Degree $+1$ ($X \in S_2(0|5)$ mod $\mathrm{SL}(5)$) — 5D Unimodular Lie Algebras

Since $d$ raises `(form degree + letter degree)` by $+1$, preserving total degree $+1$ restricts $X$ to $S_2(0|5)$ (`dim 45`, letter degree $+1$, $\theta^b \theta^c \partial_a$) and even renamings to $S_1(0|5) = \mathfrak{sl}(5)$ (`dim 24`, letter degree $0$). Writing $X = \frac{1}{2} c^a{}_{bc} \theta^b \theta^c \partial_a$:
- $X^2 = 0 \iff c^a{}_{bc}$ satisfies the **Jacobi identity** (Chevalley–Eilenberg differential of a 5D Lie algebra $\mathfrak{g}$);
- $\operatorname{div}_\theta(X) = 0 \iff \sum_a c^a{}_{ab} = 0$ (**unimodularity**, $\operatorname{tr}(\operatorname{ad}_v) = 0$).

Evaluating exact tangent cohomology $H^1_{+1}(X) = \ker(\operatorname{ad}_X|_{S_2}) / \operatorname{im}(\operatorname{ad}_X|_{S_1})$ and Kuranishi quadratic obstructions across all `25` unimodular families in Mubarakzyanov's 5D classification (every entry verified to `MC err <= 1.1e-16`, `meas_err = 0.0e+00`):

| Smooth irreducible component of $\mathcal{L}_5^{\text{unimod}}$ | Generic representative | $\dim\ker(\operatorname{ad}_X|_{S_2})$ | $\dim\operatorname{Orb}_{\mathrm{SL}(5)}$ | **Moduli $\dim H^1_{+1}$** | Quad. obstr. |
|---|---|---:|---:|---:|---:|
| **Maximal solvable (abelian nilradical $\mathbb{C}^4$)** | $A_{5,7}^{\lambda_1,\lambda_2,\lambda_3,\lambda_4}$ ($\sum\lambda_i = 0$) *(and real forms $A_{5,13}, A_{5,17}$)* | `19` | `17` | **`2`** | `6.9e-16` |
| **Solvable (nilradical $\mathfrak{h}_3 \oplus \mathbb{C}$)** | $A_{5,19}^{\alpha, -1-2\alpha}$ | `19` | `18` | **`1`** | `2.5e-16` |
| **Rigid 2D-Cartan solvable ($\mathbb{C}^2 \ltimes \mathbb{C}^3$)** | $A_{5,33}^{-1,-1}$ | `19` | `19` | **`0`** | `0.0e+00` |
| **Rigid Levi indecomposable** | $\mathfrak{sl}(2) \ltimes V_2$ ($\mathfrak{asl}(2)$) | `19` | `19` | **`0`** | `0.0e+00` |
| **Rigid Levi decomposable** | $\mathfrak{sl}(2) \oplus \mathbb{C}^2$ | `18` | `18` | **`0`** | `0.0e+00` |
| *(Special unimodular slice of 4D-filiform ext.)* | $A_{5,30}^{-4/3}$ | `19` | `19` | **`0`** | `0.0e+00` |

*(Nilpotent algebras such as $\mathbb{C}^5, \mathfrak{h}_3 \oplus \mathbb{C}^2, A_{5,1\dots 6}$ sit as singular boundary points in the closures of these smooth components, with obstructed tangent cones.)* On $A_{5,7}^\lambda$, $\mathrm{SL}(5)$ absorbs the overall scale via $\operatorname{diag}(c^{-1}, 1, 1, 1, c)$ ($e_5 \mapsto c e_5, e_1 \mapsto c^{-1} e_1$), leaving **exactly `2`** continuous $\mathrm{SL}(5)$-invariants $(\lambda_2/\lambda_1,\; \lambda_3/\lambda_1)$.

### 1.3 Part 1B: Unrestricted Odd $X = X_0 + X_2 + X_4$ mod $\exp(S_1 \oplus S_3)$ — Volume-Preserving $Q$-Manifolds on $\mathbb{C}^{0|5}$

Dropping the degree-$+1$ requirement, $[X, X] = 0$ decomposes by $\theta$-degree into:
$$[X_0, X_2] = 0, \qquad [X_2, X_2] + 2[X_0, X_4] = 0, \qquad [X_2, X_4] = 0.$$
A key structural identity simplifies the entire moduli space: **$\dim S_5(0|5) = 0$** (because $\operatorname{div}_\theta : W_5(0|5) \to \Lambda^4(\mathbb{C}^5)$ is an isomorphism, `rank = 5/5`), so **$[X_2, X_4] \equiv 0$ holds identically for ALL $X_2 \in S_2$ and $X_4 \in S_4$** (verified: `max |[S_2, S_4]| = 2.22e-16`)!

This yields the **complete classification** of all irreducible components of $\{X \in S(0|5)_{\text{odd}} : [X, X] = 0\} / (\mathrm{SL}(5) \ltimes \exp(S_3))$:

1. **Component 0 ($X_0 \neq 0$, acyclic curved differential):** Whenever $X_0 \neq 0$, $\mathrm{SL}(5)$ maps $X_0 \to a\partial_1$; then $[X_0, X_2] = 0$ forces $X_2$ to be $\theta^1$-free, and $\operatorname{ad}_{\partial_1} : S_3 \to \ker(\operatorname{ad}_{\partial_1}|_{S_2})$ is surjective (`rank = 26/26`), so $\exp(S_3)$ gauges $X_2 \to 0$ exactly. Then $[\partial_1, X_4] = 0$ and $\operatorname{div}_\theta(X_4) = 0$ force $X = a\partial_1 + b\,\theta^2\theta^3\theta^4\theta^5 \partial_1$. Under $\mathrm{SL}(5) \ltimes \exp(S_3)$, `dim(variety) = 32`, `dim(orbit) = 31`, leaving **EXACTLY `1`** continuous volume modulus: **$b / a^2$** (exact $\mathrm{SL}(5)$-invariance verified to `1.11e-16`; also verified after random $\exp(Y_3)$ conjugation giving nonzero $X_0, X_2, X_4$: `ker = 32, orb = 31, H1 = 1`).
2. **Components 1–5 ($X_0 = 0$: exact product $\mathcal{L}_5^{\text{unimod}} \times S_4$):** Because $[X_2, X_4] \equiv 0$, $X_4 \in S_4(0|5) \cong \operatorname{Sym}^2(\overline{\mathbf{5}})$ (`dim 15`) is completely unconstrained for every $X_2 \in \mathcal{L}_5^{\text{unimod}}$, while $\exp(S_3)$ shifts $X_4$ by $\operatorname{im}(\operatorname{ad}_{X_2} : S_3 \to S_4)$:

| Smooth component of $X_0 = 0$ ($\mathcal{L}_5^{\text{unimod}} \times S_4$) | $\operatorname{rank}(\operatorname{ad}_{X_2}: S_3 \to S_4)$ | Variety dim | Orbit dim | **Total moduli $\dim H^1_{\text{full}}$** | Breakdown (`X_2 + X_4`) | Quad. obstr. |
|---|---:|---:|---:|---:|---|---:|
| **$A_{5,7}^\lambda + X_4$** *(and $A_{5,13}, A_{5,17}$)* | `14 / 15` | `34` | `31` | **`3`** | `2 + 1` ($\lambda_2/\lambda_1, \lambda_3/\lambda_1, \kappa\lambda_1^2$) | `9.9e-16` |
| **$A_{5,33}^{-1,-1} + X_4$** ($\mathbb{C}^2 \ltimes \mathbb{C}^3$) | `12 / 15` | `34` | `31` | **`3`** | `0 + 3` (sym $2\times 2$ block $M_{44}, M_{55}, M_{45}$) | `1.8e-15` |
| **$A_{5,19}^\alpha + X_4$** | `14 / 15` | `34` | `32` | **`2`** | `1 + 1` | `9.8e-16` |
| **$(\mathfrak{sl}(2) \oplus \mathbb{C}^2) + X_4$** | `11 / 15` | `33` | `31` | **`2`** | `0 + 2` | `7.9e-16` |
| **$(\mathfrak{sl}(2) \ltimes V_2) + X_4$** | `14 / 15` | `34` | `33` | **`1`** | `0 + 1` | `8.7e-16` |
| *(Boundary stratum $X_0 = X_2 = 0, X_4 \neq 0$)* | `0 / 15` | `15` *(stratum)* | `14` *(on $S_4$)* | **`1`** *(stratum)* | `0 + 1` ($\det M$ on $\operatorname{Sym}^2(\overline{\mathbf{5}})$) | *(cone)* |

Explicit diagonal $\mathrm{SL}(5)$ conjugation confirms invariance of $(\lambda_2/\lambda_1,\; \lambda_3/\lambda_1,\; \kappa\lambda_1^2)$ on $A_{5,7}^\lambda + \kappa\theta^1\theta^2\theta^3\theta^4\partial_5$ to **`1.11e-16`**. An independent randomized Gauss–Newton Maurer–Cartan search (`15/15` converged) lands strictly inside `{0, 1}` for Part 1A and `{1, 2, 3}` for Part 1B (`max = 3`), confirming no hidden higher-moduli component exists. Because $[tX, tX] = t^2[X, X] = 0$, every component is a cone through $X = 0$, so all `2` (degree $+1$) and `3` (unrestricted) continuous numbers appear arbitrarily near $d$.

---

## 2. Part 2: Exact 4D Order-$\le 4$ $\mathrm{SU}(5)$ Parameter Counts

Using exact $\mathrm{SU}(5)$ weight multisets constructed from $\mathbf{5}$ (verified against the Weyl dimension formula) and exact Polya–Molien + Weyl-$S_5$ singlet integration $\dim U^{\mathrm{SU}(5)} = \sum_{\sigma \in S_5} \operatorname{sgn}(\sigma) [t^{\rho - \sigma(\rho)}] \chi_U(t)$ (independently cross-checked to the exact integer by multinomial species-by-species expansion, plus textbook benchmarks: pure complex $\mathbf{5} \to (0,1,0,1)$, pure real $\mathbf{24} \to (0,1,1,2)$, pure complex $\mathbf{10} \to (0,1,0,2)$, plain $\mathrm{SU}(5) \to (0,2,2,5)$):

### 2.1 Primary Results (Self-Conjugate Scalars $\mathbf{24}, \mathbf{1}$ Real — Same Rule as Plain $\mathrm{SU}(5)$)

1. **Force + matter of `B2088` alone (`1×24` force, `3×(1, 10, 5bar)` matter, no scalars):**
   - Raw: `2` gauge ($g_5, \theta_5$) + `12` real Majorana bare masses (`6` cplx symmetric $M_{ij}\nu^c_i\nu^c_j$) = `14`.
   - Flavor group $G_F = \mathrm{U}(3)_1 \times \mathrm{U}(3)_{10} \times \mathrm{U}(3)_{\bar 5}$ (`dim 27`): `17` unbroken ($\mathrm{SU}(3)_{10}\times\mathrm{SU}(3)_{\bar 5}\times\mathrm{U}(1)_{\text{anom-free}}$), `10` broken (`9` of $\mathrm{U}(3)_1$ diagonalizing $M_{ij}$ to `3` real positive masses + `1` anomalous $\mathrm{U}(1)$ rotating $\theta_5 \to 0$).
   - **Exact free numbers = `4`** (`g_5` + `3` real Majorana masses; `5` only if $\theta_5$ is not rotated away).

2. **Plain $\mathrm{SU}(5)$ (`1×24` force, `3×(10, 5bar)` matter, real `1×24` scalar, complex `1×5` scalar):**
   - Raw: `2` gauge ($g_5, \theta_5$) + `0` fermion bare mass + `30` real Yukawas (`6` cplx $\mathbf{10}\cdot\mathbf{10}\cdot\mathbf{5}$ + `9` cplx $\mathbf{10}\cdot\overline{\mathbf{5}}\cdot\mathbf{5}^\dagger$) + `9` scalar potential (`2` quad + `2` cub + `5` quart) = `41`.
   - Flavor group $G_F = \mathrm{U}(3)_{10} \times \mathrm{U}(3)_{\bar 5} \times \mathrm{U}(1)_5$ (`dim 19`): `1` unbroken (exact anomaly-free $\mathrm{U}(1)_X$), `18` broken.
   - **Exact free numbers = `23`** (`22` without $\theta_5$).

3. **`B2088` Section 1 (`1×24` force, `3×(1, 10, 5bar)` matter, scalars `1×24` [real], `3×1` [real], `1×40bar` [cplx], `3×5` [cplx], `3×10bar` [cplx]; `dim V_real = 197`):**
   - Raw gauge (`2`) + fermion bare masses (`12` real) = `14`.
   - Raw Yukawas: **`252` real (`126` complex)** — itemized: `18` ($\mathbf{1}\cdot\mathbf{1}\cdot\mathbf{1}_S$) + `27` ($\mathbf{1}\cdot\mathbf{10}\cdot\overline{\mathbf{10}}_S$) + `27` ($\mathbf{1}\cdot\overline{\mathbf{5}}\cdot\mathbf{5}_S$) + `18` ($\mathbf{10}\cdot\mathbf{10}\cdot\mathbf{5}_S$) + `27` ($\mathbf{10}\cdot\overline{\mathbf{5}}\cdot\mathbf{5}_S^\dagger$) + `9` ($\overline{\mathbf{5}}\cdot\overline{\mathbf{5}}\cdot\overline{\mathbf{10}}_S^\dagger$); `24` and `40bar` have `0` Yukawas.
   - Raw scalar potential: order `1` = **`3`** (tadpoles of `3×1`, eliminated by constant shifts $s_a \to s_a + v_a$), order `2` = **`26`** (`1 + 6 + 1 + 9 + 9`), order `3` = **`169`**, order `4` = **`1,281`** $\implies$ **`1,476`** (tadpoles shifted) / **`1,479`** (tadpoles kept).
   - Flavor group $G_F = \mathrm{U}(3)_1 \times \mathrm{U}(3)_{10} \times \mathrm{U}(3)_{\bar 5} \times \mathrm{O}(1)_{24} \times \mathrm{O}(3)_1 \times \mathrm{U}(1)_{\overline{40}} \times \mathrm{U}(3)_5 \times \mathrm{U}(3)_{\overline{10}}$: $\dim G_F = 27 + 3 + 19 = \mathbf{49}$, **`0` unbroken** (verified by algorithmic $\mathrm{U}(1)$ rank check across all Yukawa/cubic/quartic terms!), **`49` broken**.
   - **Exact free numbers = `1,693`** (tadpoles shifted; **`1,696`** if the `3` tadpoles are kept; **`1,692`** without $\theta_5$).

4. **`B2088` Section 6 scalars (`4×5bar, 3×10, 1×45, 1×15bar` [cplx], `3×1` [real]; `dim V_real = 223`):**
   - Note that `B2088` §6 combines `1×5bar` (letters) + `3×5bar` (places) into **`4` like $\overline{\mathbf{5}}$ scalars**, giving $\mathrm{U}(4)_{\bar 5}$ (`dim 16`) when like fields are renamed!
   - Raw gauge (`2`) + fermion bare masses (`12` real) = `14`.
   - Raw Yukawas: **`336` real (`168` complex)** — itemized: `18` ($\mathbf{1}\cdot\mathbf{1}\cdot\mathbf{1}_S$) + `27` ($\mathbf{1}\cdot\mathbf{10}\cdot\mathbf{10}_S^\dagger$) + `36` ($\mathbf{1}\cdot\overline{\mathbf{5}}\cdot\overline{\mathbf{5}}_S^\dagger$) + `24` ($\mathbf{10}\cdot\mathbf{10}\cdot\overline{\mathbf{5}}_S^\dagger$) + `3` ($\mathbf{10}\cdot\mathbf{10}\cdot\mathbf{45}_S$) + `36` ($\mathbf{10}\cdot\overline{\mathbf{5}}\cdot\overline{\mathbf{5}}_S$) + `9` ($\mathbf{10}\cdot\overline{\mathbf{5}}\cdot\mathbf{45}_S^\dagger$) + `9` ($\overline{\mathbf{5}}\cdot\overline{\mathbf{5}}\cdot\mathbf{10}_S$) + `6` ($\overline{\mathbf{5}}\cdot\overline{\mathbf{5}}\cdot\overline{\mathbf{15}}_S^\dagger$).
   - Raw scalar potential: order `1` = **`3`**, order `2` = **`33`** (`6 + 16 + 9 + 1 + 1`), order `3` = **`233`**, order `4` = **`2,059`** $\implies$ **`2,325`** (tadpoles shifted) / **`2,328`** (tadpoles kept).
   - Flavor group $G_F = \mathrm{U}(3)^3_{\text{ferm}} \times \mathrm{O}(3)_1 \times \mathrm{U}(4)_{\bar 5} \times \mathrm{U}(3)_{10} \times \mathrm{U}(1)_{45} \times \mathrm{U}(1)_{\overline{15}}$: $\dim G_F = 27 + 3 + 27 = \mathbf{57}$, **`0` unbroken**, **`57` broken**.
   - **Exact free numbers = `2,618`** (tadpoles shifted; **`2,621`** if the `3` tadpoles are kept; **`2,617`** without $\theta_5$).

### 2.2 Alternative Scalar-Reality Variants (For Complete Convention Transparency)

| Variant | $\dim V_{\text{real}}$ | Yukawas (real) | Scalar pot `(1, 2, 3, 4)` | Broken $G_F$ | Free (tadpoles shifted) | Free (tadpoles kept) |
|---|---:|---:|---|---:|---:|---:|
| `B2088` §1 (`24` real, `3×1` **complex**) | `200` | `288` | `(6, 41, 275, 1989)` = `2305` | `55` | **`2,552`** | `2,558` |
| `B2088` §1 (**all complex**: `24` & `3×1` complex) | `224` | `288` | `(6, 43, 316, 2547)` = `2906` | `56` | **`3,152`** | `3,158` |
| `B2088` §6 (**all complex**: `3×1` complex) | `226` | `372` | `(6, 48, 360, 3001)` = `3409` | `63` | **`3,732`** | `3,738` |

---

## 3. Part 3: Massless States Among the `184` Under `3 + 2`, and the `19`-Number Split

Parting the five letters into `3 + 2` selects $G_{\text{SM}} = S(\mathrm{U}(3) \times \mathrm{U}(2))$ ($6Y = -2d_1 - 4d_2 - 6d_3 - 3d_4$). Applying *"if all that can stand does, so does every term that can"* — hence whatever can have a $G_{\text{SM}}$-invariant mass has one — directly to every weight of all `184` states of `B2088` §1:

| Sector | Total states | Can have a mass (`3 + 2`) | **Cannot have a mass** | **Known among massless** | Reason |
|---|---:|---:|---:|---:|---|
| **Force (`1×24`)** | `24` | `12` ($X, Y$ coset, $6Y = \pm 5$) | **`12`** ($8g + 3W + 1B$) | **`12`** | Unbroken $G_{\text{SM}}$ gauge invariance |
| **Matter (`3×(1,10,5bar)`)** | `48` | `3` ($3\times\mathbf{1}_R$, weight `(0,0,0,0)`) | **`45`** (`3 × 15` chiral SM) | **`45`** | No opposite-weight partner in $\Psi$ (chirality) |
| **Scalars (`24, 40bar, 3×5, 3×10bar, 3×1`)** | `112` | `112` (every scalar, incl. `3` doublets) | **`0`** | **`0`** | Every scalar irrep admits $\Phi^\dagger \Phi$ (or $\Phi^2$) |
| **Total** | **`184`** | **`127`** | **`57`** | **`57` (all `57`!)** | Exact coincidence with the massless SM! |

- **How many of the `184` can have no mass:** **`57`** (`12` gauge bosons + `45` chiral Weyl fermions + `0` scalars).
- **How many of those `57` are known:** **ALL `57` of `57`!** Not a single unseen state is protected from getting a mass — and the one seen scalar (the Higgs doublet, `2` complex states in `B2088`'s count of `59` known states) is **not** among the `57`.
- **Of the `19` numbers of the Standard Model:**
  - **Without a doublet:** **`3`** — the three gauge couplings $(g_3, g_2, g_1)$. Because all `36` colored right-handed quark states are strictly massless, a uniform chiral phase rotation shifts $\theta_{\text{QCD}}$ with nonzero $\mathrm{SU}(3)_c^2 \mathrm{U}(1)_A$ anomaly coefficient (`12`), rotating $\theta_{\text{QCD}}$ identically to `0`. *(Counted before rotating $\theta_{\text{QCD}}$ away: `4`.)*
  - **Brought by the doublet:** **`16`** — `2` Higgs potential parameters ($v, \lambda$) + `9` charged fermion masses ($u,c,t; d,s,b; e,\mu,\tau$) + `4` CKM mixing parameters (`3` angles + `1` CP phase) + `1` physical strong CP angle $\bar\theta_{\text{QCD}}$ (which becomes physical the moment all quarks acquire mass from the doublet!). *(Counted if $\theta_{\text{QCD}}$ was already assigned without the doublet: `15`.)*

---

## 4. What the First Two Answers Mean Side by Side (Not Under Seal)

Put the three answers on one table:

- **In the history's own algebra (`Part 1`):** **`2`** free numbers (degree $+1$: 5D unimodular Lie algebras), or at most **`3`** without the degree-$+1$ rule (unimodular $Q$-manifolds on $\mathbb{C}^{0|5}$; **`1`** on the acyclic $X_0 \neq 0$ branch).
- **In 4D QFT with the `B2088` field list (`Part 2`):** **`1,693`** free numbers in §1 (`2,618` in §6), versus **`23`** in plain $\mathrm{SU}(5)$ and **`4`** for force + matter alone.
- **After naturalness removes every unprotected state (`Part 3`):** **`57`** massless states (all `57` known), **`0`** scalars, and **`3`** of the `19` numbers ($g_3, g_2, g_1$) — leaving **`16` of the `19` numbers** riding on the one unprotected weak doublet.

Placed side by side, Parts 1 and 2 reveal a **double mismatch in opposite directions** — and pinpoint the exact missing link of the `B2085`/`B2088` construction:

1. **Translating the standing changes into independent 4D QFT fields destroys all parsimony — and the scalar zoo is almost the entire culprit.**
   Force and matter alone have only **`4`** free numbers (`g_5` + `3` heavy $\nu^c$ Majorana masses). Turning on `B2088`'s scalars inflates `4` to **`1,693`** in §1 (`2,618` in §6) — **`74×` plain $\mathrm{SU}(5)$ (`23`)** and **`89×` the Standard Model (`19`)**. Over **`87%`** of those numbers (`1,476 / 1,693` in §1, `2,325 / 2,618` in §6 — overwhelmingly scalar quartics, `1,281` and `2,059`) come from treating the algebra's even (or odd) standing changes as independent elementary 4D scalar fields with arbitrary $\mathrm{SU}(5)$-invariant self-couplings. Worse, under *"if all that can stand does, so does every term that can"* (`Part 3`), generic values of those `1,693` numbers give heavy masses to **all `112` scalars** and leave **no light Higgs doublet at all**, reducing the low-energy world to the `57` known massless states and `3` gauge couplings!

2. **Conversely, staying inside the `B2085` algebra's own deformations (`d + X`) is far too rigid to hold the `16` doublet-borne numbers — unless something dramatic bridges the two.**
   In the algebra's own language, the law $d$ sits at the apex of a tiny cone with at most **`2`** (degree $+1$) or **`3`** (unrestricted) continuous parameters, and those parameters classify **5D unimodular Lie algebras / unimodular $Q$-manifolds on the five letters**, not 4D quartic potentials or $3 \times 3$ Yukawa matrices. There is **no** way to unpack `1,693` arbitrary 4D couplings out of `2`–`3` algebraic moduli — nor, conversely, can `2`–`3` continuous parameters fit `16` independent flavor and electroweak numbers without either (i) massive, sharp **over-determination** (predicting at least `13` exact relations among the `16` doublet-borne SM parameters from `2–3` algebraic invariants — which would be falsifiable on the spot once any bridge from $d + X$ to 4D Yukawas is written down), or (ii) admitting that **the `B2085` algebra fixes kinematics (`57` protected states and `1` unified force) while the `4D` dynamics of electroweak symmetry breaking and flavor (`16` of `19` numbers) does not live in $d + X$ at all**.

3. **The sharp diagnostic:**
   The `1,693`-vs-`2` chasm is the quantitative proof that **the dictionary from the `B2085` algebra to 4D physics cannot be "promote every standing derivation to an independent 4D field and write every $\mathrm{SU}(5)$-invariant Lagrangian term."** Either the algebra's own structure strictly constrains the 4D couplings (collapsing `1,693` down toward `O(1)` — in which case one must derive the 4D action *from* the algebra rather than *from* $\mathrm{SU}(5)$ alone, and face the `2–3` vs `16` bottleneck directly!), or the scalar list of `B2088` is an unconstrained EFT with a thousand-plus free parameters and an unexplained light doublet.

---

## 5. Pre-Registered Expectations Scorecard (Commit `24ca39407`)

| ID | Pre-registered expectation (`24ca39407`) | Computed outcome | Verdict |
|---|---|---|---|
| **E1** | $\operatorname{div}_\theta : W_{\text{even}}(0|5) \to \Lambda^{\text{even}}(\mathbb{C}^5)$ surjective; Part 1A = **`2`** (5D unimodular Lie algebras); Part 1B = `1` on $X_0 \neq 0$, `1` on pure $X_4$, `2` or `3` on $X_2 + X_4$ (volume-preserving $Q$-manifolds) | Exact `rank = 16/16`; Part 1A max smooth moduli = **`2`** ($A_{5,7}^\lambda$); Part 1B = **`1`** on $X_0 \neq 0$, **`1`** on pure $X_4$ stratum, **`3`** on BOTH $A_{5,7}^\lambda + X_4$ (`2+1`) and $A_{5,33}^{-1,-1} + X_4$ (`0+3`), confirmed by `15/15` random MC samples! | **PASS** *(exact resolution of `2 or 3` $\to$ **`3`**, plus discovery of the second `3`-modulus component $A_{5,33}^{-1,-1} + X_4$!)* |
| **E2** | Force+matter alone = **`4`**; plain $\mathrm{SU}(5)$ = **`23`** (`9` scalar pot); `B2088` §1 & §6 explode into hundreds/thousands, exact via Polya–Molien + Weyl-$S_5$ | Force+matter = **`4`**; plain $\mathrm{SU}(5)$ = **`23`** (`0, 2, 2, 5`); `B2088` §1 = **`1,693`** (`1,696` w/ tadpoles; `2,552` / `3,152` cplx variants); `B2088` §6 = **`2,618`** (`2,621` w/ tadpoles; `3,732` cplx), all cross-checked by multinomial expansion! | **PASS** |
| **E3** | Under `3 + 2`, **`57`** of `184` massless (`12 + 45 + 0`), all **`57`** known; `19` SM numbers split **`3`** without doublet + **`16`** with doublet | Exact $G_{\text{SM}}$ weight check: `12 + 45 + 0 = 57` massless, all `57` known; chiral $\mathrm{SU}(3)^2\mathrm{U}(1)_A$ anomaly coeff `12 != 0` rotates $\theta_{\text{QCD}} \to 0$ $\implies$ **`3`** without doublet + **`16`** with doublet! | **PASS** |
| **E4** | Strict blind, `0 of 19`, zero empirical data | Zero data touched; sealed answers untouched | **PASS** |
