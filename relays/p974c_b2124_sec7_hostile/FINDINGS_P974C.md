# Proactive P-974c — Hostile Audit Findings: B2124 Section 7 ("Whose sign is it?")

- **Seat:** `agy-exp` (`fam3-v1-high-02`), branch `agy/self-consistent-loop-2026-11-11`
- **Target audited:** `B2124` Section 7 (*"Whose sign is it? Each of the four sides belongs to a thing"*), `verification/what_two_records_make.py`, and `row 2506` on `origin/main` (`aa82bfd0c`)
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed & pushed at `b15e9252f` before any code was written; unmodified)
- **Independent script & data:** [p974c_b2124_sec7_audit.py](p974c_b2124_sec7_audit.py), [results_p974c.json](results_p974c.json)
- **Plate data (`plate-data/1`, validated `seat_data_problems == []`):**
  - [plate_p974c_opening_two_vs_three_pieces.json](plate_p974c_opening_two_vs_three_pieces.json)
  - [plate_p974c_critical_line_lambda2_vs_lambda3.json](plate_p974c_critical_line_lambda2_vs_lambda3.json)
  - [plate_p974c_sym2_shifted_and_area_tones.json](plate_p974c_sym2_shifted_and_area_tones.json)
- **Scope:** Pure representation theory of $\mathrm{GL}_2(\mathbb{Z})$, $\mathrm{PGL}_2(\mathbb{Z})$, $S_3 \times \mathbb{Z}/2\mathbb{Z}$, and $\mathrm{GL}_2(\mathbb{Z}/N\mathbb{Z})$, plus direct raw-matrix Chebyshev–Hurwitz Mayer transfer operators. Zero measured numbers; `0 of 19`.

---

## Executive Verdict

**`B2124` Section 7's four-row sign table is exact as a classification of 1D common eigenvectors of $(T, J)$, AND `row 2506` stands on all finite-dimensional algebraic representations of $\mathrm{GL}_2$. However, Section 7's *own named vulnerability* ("a thing that goes round may bring more than its sign") BREAKS the simple side identification for every composite except 0-pieces and 3-unlike-pieces ($\Lambda^3(\mathbb{C}^3)$):**

1. **Two unlike pieces do NOT isolate `(-,-)` or `(-,+)`, and without the area they STILL HEAR THE RIEMANN OPENING:**
   - `what_two_records_make.py`'s `joint(add, ex)` searches only for 1D common eigenspaces and silently discards the 2D irreducible $S_3$ representation $V_2$ (which comprises $2/3$ of the state space of both 1-piece $\Lambda^1(\mathbb{C}^3)$ and 2-piece $\Lambda^2(\mathbb{C}^3)$).
   - In the exact closed-history Mayer operator built directly from raw $3 \times 3$ exterior-power matrices (zero pre-decomposition; factorization verified to relative error $1.07 \times 10^{-14}$):
     - **Two unlike pieces without area** ($\Lambda^2(\mathbb{C}^3) = (-,-) \oplus (V_2, +)$) have **no chance** at $s = 1$ ($|\det| = 1.3526$), yet **VANISH at all five Riemann half-zeros** $s_n = \frac{1}{4} + i\gamma_n/2$ ($|\det| = 2.61 \times 10^{-12} \dots 1.86 \times 10^{-7}$, empirical zero order $0.9851$), AND vanish at the even `(+,+)` old-form tone $r = 13.7798$ ($|\det| = 9.36 \times 10^{-12}$), all brought in by $(V_2, +)$ — contradicting any reading that identifies two unlike pieces with the pure `(-,-)` side (which has no opening and $|\det| = 2.213$ at $13.78$).
     - **Two unlike pieces with area** ($\Lambda^2(\mathbb{C}^3) \otimes \det = (-,+) \oplus (V_2, -)$) have no opening, yet mix in the entire $(V_2, -)$ Maass spectrum (vanishing at the area old-form tone $r = 9.5337$ to $5.93 \times 10^{-12}$, whereas pure `(-,+)` has $|\det| = 1.284$).
     - **One piece without area** ($\Lambda^1(\mathbb{C}^3) = (+,+) \oplus (V_2, +)$) has a **double zero** at every Riemann half-zero ($|\det| = 1.31 \times 10^{-25}$ at $s_1$, empirical order $1.9896$) and at $13.7798$ ($2.39 \times 10^{-24}$), while keeping a simple zero at $s = 1$ ($5.98 \times 10^{-15}$).
     - **ONLY three antisymmetric pieces** ($\Lambda^3(\mathbb{C}^3)$, dim 1) isolate the pure `(-,-)` (without area) and `(-,+)` (with area) sides with zero $V_2$ contamination and zero opening.
     - Symmetric powers behave differently again: $\operatorname{Sym}^2(\mathbb{C}^3) = 2(+,+) \oplus 2(V_2,+)$ has **zero** `(-,-)` component; $\operatorname{Sym}^3(\mathbb{C}^3) = 3(+,+) \oplus (-,-) \oplus 3(V_2,+)$ reaches `(-,-)` only at degree 3 via the cubic Vandermonde alternating polynomial.

2. **Non-sign algebraic $\mathrm{GL}_2(\mathbb{Z})$ representations (commuting degree-2 $\operatorname{Sym}^2(\mathbb{C}^2)$ and 1-forms $\Lambda^1(\mathbb{C}^2)$) shift the spectral lines AND commuting degree-2 still brings the unshifted area factor `(+,-)`:**
   - Although `what_two_records_make.py` returns `[]` for commuting degree $k \ge 1$ (confirmed for all $k \ge 1$ by $\mathrm{GL}_2$-irreducibility of $\operatorname{Sym}^k(\mathbb{C}^2)$), building the exact raw $3 \times 3$ vector-valued Chebyshev–Hurwitz Mayer operator $\mathcal{L}_{\operatorname{Sym}^2}(s)$ proves
     $$\det(1 - \mathcal{L}_{\operatorname{Sym}^2}(s)) = \det(1 - \mathcal{L}_{(+,+)}(s - 1)) \cdot \det(1 - \mathcal{L}_{(+,-)}(s)) \cdot \det(1 - \mathcal{L}_{(+,+)}(s + 1))$$
     (verified to $5.96 \times 10^{-7}$ at generic points and to $10^{-15} \dots 10^{-11}$ at zeros). Thus commuting degree-2 records move chance from $s = 1$ to **$s = 2$** ($|\det| = 4.33 \times 10^{-15}$), move the even Maass tone $13.7798$ to **$\operatorname{Re}(s) = 3/2$** ($6.66 \times 10^{-13}$) and the opening to $\operatorname{Re}(s) = 5/4$ ($2.63 \times 10^{-13}$), while **still vanishing at the exact unshifted area tones $9.5337$ ($1.63 \times 10^{-11}$) and $12.1730$ ($1.20 \times 10^{-10}$) on $\operatorname{Re}(s) = 1/2$**.
   - Meanwhile, **1-forms** ($\Lambda^1(\mathbb{C}^2) = \mathbb{C}^2$, omitted from the $k$-piece routine in `what_two_records_make.py`) satisfy $(-I) = -I \ne +I$, so they **do not factor through $\mathrm{PGL}_2(\mathbb{Z})$** at all; under the positive continued-fraction lift $M_k = \begin{pmatrix}0&1\\1&k\end{pmatrix} \in \mathrm{GL}_2(\mathbb{Z})$, the raw $2 \times 2$ Mayer operator satisfies
     $$\det(1 - \mathcal{L}_{\Lambda^1}(s)) = \det(1 - \mathcal{L}_{(+,+)}(s - 1/2)) \cdot \det(1 - \mathcal{L}_{(+,-)}(s + 1/2)),$$
     moving chance to $s = 3/2$ ($4.81 \times 10^{-15}$), the even tone $13.7798$ to $\operatorname{Re}(s) = 1$ ($6.74 \times 10^{-13}$), the area tone $9.5337$ to $\operatorname{Re}(s) = 0$ ($1.25 \times 10^{-11}$), and the opening to $\operatorname{Re}(s) = 3/4$ ($2.99 \times 10^{-13}$).

3. **Sharp congruence boundary of `row 2506` (`add = -1`):**
   - On every finite-dimensional algebraic representation $\operatorname{Sym}^k(\mathbb{C}^2)$ ($k = 0..10$ verified exactly in SymPy), $(T - I)^{k+1} = 0$, so $\operatorname{spec}(T) = \{+1\}$ strictly (`row 2506` is airtight in characteristic 0).
   - Across finite congruence quotients $\mathrm{GL}_2(\mathbb{Z}/N\mathbb{Z})$ ($N = 2..7$ computed exactly), $|\mathrm{GL}_2(\mathbb{Z}/N\mathbb{Z})^{\text{ab}}| = \phi(N)$ for odd $N$ (purely $\det$; `ord_ab(T) = 1`, zero characters with $\chi(T) = -1$) and $2\phi(N)$ for even $N$ (`ord_ab(T) = 2`, every character with $\chi(T) = -1$ pulling back from level-2 $\operatorname{sgn}_{S_3}$). The exact same even-$N$ parity law governs eigenvalue $-1$ of $T$ on the finite projective line $\mathbb{P}^1(\mathbb{Z}/N\mathbb{Z})$.

---

## 1. Part 1: Complete $S_3 \times \mathbb{Z}/2\mathbb{Z}$ Decompositions vs. 1D Truncation

In $S_3 \times \mathbb{Z}/2\mathbb{Z}$ generated by $T = ((12), +1)$ and $J = ((23), -1)$, $(T J)^3 = (\mathrm{id}, -1)$ detects the $\mathbb{Z}/2\mathbb{Z}$ area twist. Exact character inner products over all 6 conjugacy classes (order 12) yield:

| Composite on $\mathbb{C}^3 = \mathbb{C}[\mathbb{F}_2^2 \setminus \{0\}]$ | Dim | Without area (0-form) | With area (2-form $\det$) | $V_2$ dim share | `joint(add, ex)` sees |
|---|---:|---|---|---:|---|
| $\Lambda^0(\mathbb{C}^3)$ (0 pieces) | 1 | `(+,+)` | `(+,-)` | $0\%$ | complete |
| $\Lambda^1(\mathbb{C}^3)$ (1 piece) | 3 | `(+,+) ⊕ (V2,+)` | `(+,-) ⊕ (V2,-)` | $66.7\%$ | drops $(V_2, \pm)$ |
| **$\Lambda^2(\mathbb{C}^3)$ (2 unlike pieces)** | 3 | **`(-,-) ⊕ (V2,+)`** | **`(-,+) ⊕ (V2,-)`** | **$66.7\%$** | **drops $(V_2, \pm)$** |
| $\Lambda^3(\mathbb{C}^3)$ (3 unlike pieces) | 1 | `(-,-)` | `(-,+)` | $0\%$ | complete |
| $\operatorname{Sym}^2(\mathbb{C}^3)$ (2 sym pieces) | 6 | `2(+,+) ⊕ 2(V2,+)` | `2(+,-) ⊕ 2(V2,-)` | $66.7\%$ | no `(-,±)` at all |
| $\operatorname{Sym}^3(\mathbb{C}^3)$ (3 sym pieces) | 10 | `3(+,+) ⊕ (-,-) ⊕ 3(V2,+)` | `3(+,-) ⊕ (-,+) ⊕ 3(V2,-)` | $60.0\%$ | drops $3(V_2, \pm)$ |

Meanwhile, on $\mathrm{PGL}_2(\mathbb{Z}) = \langle S, U, J \mid S^2 = U^3 = J^2 = 1, J S J = S, J U J = U^{-1} \rangle$, the relation $J U J = U^{-1}$ kills $U$ in the abelianization, so $\mathrm{PGL}_2(\mathbb{Z})^{\text{ab}} \cong (\mathbb{Z}/2\mathbb{Z})^2$ generated by $T = S U$ and $J$: all four 1D characters of $\mathrm{PGL}_2(\mathbb{Z})$ are already in Section 7's table and factor through level 2.

---

## 2. Part 2: Direct Raw-Matrix Mayer Operator Audit of $\Lambda^k(\mathbb{C}^3)$

Using Chebyshev–Lobatto collocation on $[0, 1.6]$ ($N = 40$, $K_{\text{ex}} = 32$, $R_{\text{tail}} = 11$; every continued-fraction branch $M_k([0, 1.6]) \subset [1/(k+1.6), 1/k] \Subset (0, 1.6)$ maps strictly into the interior while keeping $\arg(x + k) = 0$), we constructed $\mathcal{L}_\rho(s) = E \otimes \mathcal{L}_{\text{even}}(s) + (E A) \otimes \mathcal{L}_{\text{odd}}(s)$ directly from the raw $d \times d$ matrices $(A, E)$ of all 12 composites without pre-decomposing into irreps.

Across all 12 composites and all 11 test points ($s = 1$, first 5 Riemann half-zeros, 5 reference Maass tones), raw-matrix $\det(1 - \mathcal{L}_\rho(s))$ matches $\prod_\alpha \det(1 - \mathcal{L}_\alpha(s))^{m_\alpha(\rho)}$ with maximum relative error **$1.074 \times 10^{-14}$** (away from zeros) and maximum absolute error **$< 10^{-11}$** at zeros:

| Composite (raw Mayer $\det$) | $s = 1$ (chance) | $R_1$ ($\frac{1}{4} + i\gamma_1/2$) | $R_5$ ($\frac{1}{4} + i\gamma_5/2$) | Empirical order at $R_1$ | $r = 5.8794$ `(-,-)` | $r = 9.5337$ `(+,-)` | $r = 13.7798$ `(+,+)` |
|---|---:|---:|---:|---:|---:|---:|---:|
| $\Lambda^0$ no area `(+,+)` | $3.53 \times 10^{-15}$ | $1.20 \times 10^{-13}$ | $3.43 \times 10^{-9}$ | $0.9973$ | $0.958$ | $1.811$ | $5.65 \times 10^{-13}$ |
| $\Lambda^1$ no area (1 piece) | $5.98 \times 10^{-15}$ | **$1.31 \times 10^{-25}$** | **$6.46 \times 10^{-17}$** | **$1.9896$** | $1.822$ | $2.304$ | **$2.39 \times 10^{-24}$** |
| **$\Lambda^2$ no area (2 unlike)** | **$1.3526$** | **$2.61 \times 10^{-12}$** | **$1.86 \times 10^{-7}$** | **$0.9851$** | $2.43 \times 10^{-4}$ | $1.861$ | **$9.36 \times 10^{-12}$** |
| $\Lambda^2$ with area (2 unlike) | $0.9075$ | $4.609$ | $247.2$ | — | $2.178$ | **$5.93 \times 10^{-12}$** | $4.367$ |
| $\Lambda^3$ no area (3 unlike) | $0.7932$ | **$2.391$** | **$9.882$** | **$-0.0071$** | $1.28 \times 10^{-4}$ | $1.463$ | $2.213$ |
| $\Lambda^3$ with area (3 unlike) | $1.1552$ | $2.741$ | — | — | $2.050$ | $1.284$ | $2.130$ |

See [plate_p974c_opening_two_vs_three_pieces.json](plate_p974c_opening_two_vs_three_pieces.json) and [plate_p974c_critical_line_lambda2_vs_lambda3.json](plate_p974c_critical_line_lambda2_vs_lambda3.json).

---

## 3. Part 3: Vector-Valued Mayer Operator for $\operatorname{Sym}^2(\mathbb{C}^2)$ and $\Lambda^1(\mathbb{C}^2)$

For any closed continued-fraction word $M = M_{k_1} \cdots M_{k_L}$ ($M_k = \begin{pmatrix}0&1\\1&k\end{pmatrix}$, $\det M = (-1)^L$, eigenvalues $e^{\ell/2}, (-1)^L e^{-\ell/2}$), direct verification over all 340 words of length $L = 1..4$ ($k_i \in \{1..4\}$) confirms:
- $\operatorname{tr}(M) = e^{\ell/2} + (-1)^L e^{-\ell/2}$ (max error $5.68 \times 10^{-14}$),
- $\operatorname{tr}(\operatorname{Sym}^2(M)) = e^{\ell} + (-1)^L + e^{-\ell}$ (max error $2.91 \times 10^{-11}$).

Expanding $\rho(M_k) = \sum_{p=0}^P k^p C_p$ in powers of $u = x + k$ via $k = u - x$ gives an exact Hurwitz-zeta analytic continuation of the vector-valued Mayer operator $\mathcal{L}_{\rho, s}$ at $2s - q + r$ ($0 \le q \le P$). Evaluating $\det(1 - \mathcal{L}_\rho(s))$ directly from the raw $3N \times 3N$ ($\operatorname{Sym}^2$) and $2N \times 2N$ ($\Lambda^1$) matrices confirms the exact shifted factorizations (max generic relative error $5.96 \times 10^{-7}$ for $\operatorname{Sym}^2$ and $4.61 \times 10^{-7}$ for $\Lambda^1$):

| Representation | Test point $s$ | Raw $|\det(1 - \mathcal{L}_\rho(s))|$ | Product $|\det_{\text{pred}}|$ | $|\text{raw} - \text{pred}|$ | Spectral role |
|---|---|---:|---:|---:|---|
| $\operatorname{Sym}^2(\mathbb{C}^2)$ | $2.0$ | $4.33 \times 10^{-15}$ | $4.04 \times 10^{-15}$ | $5.31 \times 10^{-16}$ | Shifted chance from `(+,+)(s-1)` |
| $\operatorname{Sym}^2(\mathbb{C}^2)$ | $0.5 + 9.5337 i$ | **$1.63 \times 10^{-11}$** | $6.50 \times 10^{-12}$ | $9.82 \times 10^{-12}$ | **Unshifted area tone `(+,-)(s)`** |
| $\operatorname{Sym}^2(\mathbb{C}^2)$ | $0.5 + 12.1730 i$ | **$1.20 \times 10^{-10}$** | $2.50 \times 10^{-12}$ | $1.20 \times 10^{-10}$ | **Unshifted area tone `(+,-)(s)`** |
| $\operatorname{Sym}^2(\mathbb{C}^2)$ | $0.5 + 13.7798 i$ | $59.31$ | $59.41$ | $2.68 \times 10^{-1}$ | Non-zero on $\operatorname{Re}(s) = 1/2$ |
| $\operatorname{Sym}^2(\mathbb{C}^2)$ | $1.5 + 13.7798 i$ | **$6.66 \times 10^{-13}$** | $5.64 \times 10^{-13}$ | $1.04 \times 10^{-13}$ | **Shifted `(+,+)` tone on $\operatorname{Re}(s) = 3/2$** |
| $\operatorname{Sym}^2(\mathbb{C}^2)$ | $1.25 + i\gamma_1/2$ | $2.63 \times 10^{-13}$ | $1.36 \times 10^{-13}$ | $1.27 \times 10^{-13}$ | Shifted opening on $\operatorname{Re}(s) = 5/4$ |
| $\Lambda^1(\mathbb{C}^2)$ | $1.5$ | $4.81 \times 10^{-15}$ | $4.24 \times 10^{-15}$ | $8.19 \times 10^{-16}$ | Shifted chance from `(+,+)(s-1/2)` |
| $\Lambda^1(\mathbb{C}^2)$ | $1.0 + 13.7798 i$ | $6.74 \times 10^{-13}$ | $6.20 \times 10^{-13}$ | $5.43 \times 10^{-14}$ | Shifted `(+,+)` tone on $\operatorname{Re}(s) = 1$ |
| $\Lambda^1(\mathbb{C}^2)$ | $0.0 + 9.5337 i$ | $1.25 \times 10^{-11}$ | $5.60 \times 10^{-12}$ | $6.87 \times 10^{-12}$ | Shifted `(+,-)` tone on $\operatorname{Re}(s) = 0$ |
| $\Lambda^1(\mathbb{C}^2)$ | $0.75 + i\gamma_1/2$ | $2.99 \times 10^{-13}$ | $1.49 \times 10^{-13}$ | $1.50 \times 10^{-13}$ | Shifted opening on $\operatorname{Re}(s) = 3/4$ |

See [plate_p974c_sym2_shifted_and_area_tones.json](plate_p974c_sym2_shifted_and_area_tones.json).

---

## 4. Part 4: Exact Congruence-Level Boundary of `row 2506` ($N = 2..7$)

In characteristic 0, exact SymPy computation verifies $(T - I)^{k+1} = 0$ and zero 1D common eigenvectors on $\operatorname{Sym}^k(\mathbb{C}^2)$ for all $k = 1..10$ (and all $k \ge 1$ by $\mathrm{GL}_2$-irreducibility). Across finite congruence quotients $\mathrm{GL}_2(\mathbb{Z}/N\mathbb{Z})$, exact commutator-subgroup closure gives:

| Level $N$ | $|\mathrm{GL}_2(\mathbb{Z}/N\mathbb{Z})|$ | $|\mathrm{GL}_2(\mathbb{Z}/N\mathbb{Z})^{\text{ab}}|$ | $\phi(N)$ | $\operatorname{ord}_{\text{ab}}(T)$ | 1D $\chi(T) = -1$ exists? | $|\mathbb{P}^1(\mathbb{Z}/N\mathbb{Z})|$ | $T$-orbit lengths on $\mathbb{P}^1$ | Multiplicity of $-1$ on $\mathbb{C}[\mathbb{P}^1]$ |
|---:|---:|---:|---:|---:|---:|---:|---|---:|
| 2 | 6 | 2 | 1 | **2** | **1 (yes)** | 3 | `[1, 2]` | **1** |
| 3 | 48 | 2 | 2 | 1 | 0 (no) | 4 | `[1, 3]` | 0 |
| 4 | 96 | 4 | 2 | **2** | **1 (yes)** | 6 | `[1, 1, 4]` | **1** |
| 5 | 480 | 4 | 4 | 1 | 0 (no) | 6 | `[1, 5]` | 0 |
| 6 | 288 | 4 | 2 | **2** | **1 (yes)** | 12 | `[1, 2, 3, 6]` | **2** |
| 7 | 2016 | 6 | 6 | 1 | 0 (no) | 8 | `[1, 7]` | 0 |

Thus `add = -1` separates characteristic-0 algebraic representations (and all odd congruence levels $N$) from even congruence levels $N \in 2\mathbb{Z}$, where every 1D character with $\chi(T) = -1$ pulls back from level 2's $\operatorname{sgn}_{S_3}$.
