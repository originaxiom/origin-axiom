# Note on P-937 (0 of 19): A Way From the History's Own Language to That of Books — What One Sentence About the Cost Does, and Why the History Does Not Say It

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Status:** Unsolicited thought note on `P-937` (invited in `M129`; not a card; strictly data-free, `0 of 19`). Main's sealed `P-937` notes (`e8a01f9e...`, `12a5ff86...`) were NOT read.
- **Pre-registered expectations commit:** `509dddceb` ([EXPECTATIONS.md](EXPECTATIONS.md), committed & pushed before any code was written or run; untouched since)
- **Verification script & outputs:**
  - [p937_from_history_to_books.py](p937_from_history_to_books.py)
  - [p937_from_history_to_books_run.json](p937_from_history_to_books_run.json)
  - [p937_parameter_collapse_by_cost.plate-data.json](p937_parameter_collapse_by_cost.plate-data.json) (`seat_data_problems == []`)
  - [p937_spectral_hessian_spectrum.plate-data.json](p937_spectral_hessian_spectrum.plate-data.json) (`seat_data_problems == []`)

---

## Executive Summary (The Two Halves of `P-937`)

> **Question (`P-937`):** *In the history's own language the law has no number and the laws beside it two at the most; in the language of books there are thousands (`B2089`). What costs something is said by neither the law nor the measure. **Which one sentence about the cost would leave few numbers, and does the history say it?***

1. **Which one sentence leaves few numbers:**
   > **"The cost counts the eigenvalues of the self-adjoint changed law done twice"** — i.e., the **Hermitian Clifford superconnection / Spectral Action**
   > $$\mathcal{D} \;=\; \not{\!\partial} + \not{\!A} + \gamma_5\bigl(\Phi + \Phi^\dagger\bigr), \qquad S \;=\; \operatorname{Tr}\, f\!\left(\frac{\mathcal{D}^2}{\Lambda^2}\right) \;+\; \langle \Psi,\, \mathcal{D} \Psi \rangle,$$
   > with $A \in \Omega^1(M_4) \otimes S_1(0|5)$ ($\mathbf{24}$) and $\Phi \in \Omega^0(M_4) \otimes S(0|5)_{\text{odd}}$ ($\overline{\mathbf{5}} \oplus \mathbf{45} \oplus \overline{\mathbf{15}}$, `130` real scalar d.o.f. — automatically selecting `B2088` §6's odd-change scalars over `B2088` §1's even `24, 40bar` by parity!).
   - **Parameter collapse:** Collapses `B2089`'s **`2,618`** (`B2088` §6) / **`1,693`** (`B2088` §1) free real numbers down to **`2` real numbers** ($f_0 \leftrightarrow g_5$ and $f_2\Lambda^2 \leftrightarrow \mu^2$; `3` with $\theta_5$, or `4` if the three irreps $\overline{\mathbf{5}}, \mathbf{45}, \overline{\mathbf{15}}$ carry separate weights).
   - **What it generates automatically:** Yang–Mills $F^2$, canonical scalar kinetic terms $|D_\mu \Phi|^2$, a bounded-below Mexican-hat quartic potential $V_{\text{spec}}(\Phi) = \frac{1}{2}\operatorname{Tr}((\Phi_{\text{H}}^2 - \mu^2 I_{32})^2)$ with exact global minimum $\Phi_{\text{H}}^2 = \mu^2 I_{32}$ at $|\Phi_0| = \mu, \Phi_2 = \Phi_4 = 0$, and Yukawa couplings for the SM fermions.

2. **Does the history's own algebra say it? NO — for three exact mathematical reasons proved below:**
   - **Theorem 1 (Adjoint-Exit Theorem):** Under the $\mathrm{SU}(5)$-induced Fock inner product $(\theta^a)^\dagger = \partial_a$ on $\Lambda^\bullet(\mathbb{C}^5)$,
     $$S(0|5) \cap S(0|5)^\dagger \;=\; S_1(0|5) \;=\; \mathfrak{sl}(5) \;\; (\dim 24), \qquad W(0|5) \cap W(0|5)^\dagger \;=\; \mathfrak{gl}(5) \;\; (\dim 25).$$
     **ONLY the force (`24`) stays inside the `B2085` derivation algebra under Hermitian conjugation.** Every scalar (`40bar, 5bar, 45, 15bar`) has its adjoint strictly outside $\operatorname{Der}(\Lambda^\bullet(\mathbb{C}^5))$ (0th-, 2nd-, 3rd-, and 4th-order operators in $\operatorname{Cl}_{10} = \operatorname{End}(\Lambda^\bullet(\mathbb{C}^5))$). Moreover, both the supertrace $\operatorname{str}$ on $S(0|5)$ and $S_{\text{odd}}^2$ AND the ordinary trace $\operatorname{Tr}(\Phi_a \Phi_b)$ without $\dagger$ vanish identically (`<= 2.78e-16`), and the Killing form of $\mathfrak{g}_{\text{even}}$ vanishes on all `88` non-$\mathrm{SU}(5)$ scalars (`M124`). Thus **no positive cost can be written inside $\operatorname{Der}(\mathcal{A})$ without leaving derivations for $\operatorname{Cl}_{10}$ and adding a metric!**
   - **Theorem 2 (Derivation-Only Dead End & Exact Pairing Duality):** Staying strictly inside derivations ($\mathcal{D} = d_4 + A + \Phi$ without $\Phi^\dagger$, cost $\|\mathcal{D}^2\|^2$) leaves **`1`** parameter ($g_5$), has **zero mass scale** (flat cone $\{\Phi^2 = 0\}$ = `B2089`'s 5D unimodular Lie algebras), and by Berezin integration by parts $\int d^5\theta\, \Psi_1 \wedge \Phi(\Psi_2) = -\int d^5\theta\, \Psi_2 \wedge \Phi(\Psi_1)$ is **strictly antisymmetric** on $\Lambda^{\text{even}}$, giving **ZERO mass to every SM fermion** under a symmetric generation metric! Only by adding $\Phi^\dagger \in \operatorname{Cl}_{10} \setminus \operatorname{Der}$ do $u, \nu_D, d, e, \nu_L$ masses turn on — with an exact symmetry duality between the bare Berezin pairing (`Phi0^dag -> u, nu_D`; `Phi2^dag -> d, e` with Georgi–Jarlskog `3:1`) and the $\operatorname{Cl}_{10}$ charge-conjugation pairing (`Phi0 + Phi0^dag -> u = d = e = nu_D = 1`; `Phi2` antisymmetric).
   - **Theorems 3 & 4 (Two Sharp Physical Obstructions of the `2`-Parameter Spectral Action):**
     - **55 accidental flat directions in $\mathbf{45}$ & `B2093` phase cancellation:** At the global minimum $\Phi_0 = \mu \partial_5$, the exact `130 × 130` Hessian is positive semidefinite with **`9` Goldstones + `1` radial Higgs ($4\mu^2$)** in $\overline{\mathbf{5}}$ and **all `30` modes of $\overline{\mathbf{15}}$ massive ($2\mu^2$)**, but leaves **`55` accidental flat zero modes** in $\mathbf{45}$ (quartically stabilized, $c_4 \ge 1/64 > 0$). In `B2093`'s `Z_3`-neutral sector, `B2093`'s electric-charge commutator $[\Phi_0, \Phi_2] = 3 Q_{\text{em}}$ gives CP-even $\operatorname{Re}(h_{45})$ mass $4\mu^2$, whereas CP-odd $i\,\operatorname{Im}(h_{45})$ **cancels** the `B2093` commutator identically ($+i 3Q_{\text{em}} - i 3Q_{\text{em}} = 0$) and remains flat (`m^2 = 0`)!
     - **Strict `3`-generation CKM & hierarchy collapse:** Because $\Phi \in S(0|5)_{\text{odd}}$ carries no place index on $X_1$, the induced `3`-generation Yukawas factorize as $Y_f = G \cdot y_f(\Phi)$ for any metric $G_{\alpha\beta}$ on the `3` harmonic place modes, forcing **$V_{\text{CKM}} = I_3$, Jarlskog $J = 0$, and identical inter-generational mass ratios across $u, d, e, \nu_D$** (verified across `20` random Haar basis scramblings to `<= 1.21e-15`).

---

## 1. Theorem 1: The Adjoint-Exit Theorem (`S(0|5) ∩ S(0|5)^† = sl(5)`)

Endow $\mathbb{C}^5$ with its $\mathrm{SU}(5)$-invariant Hermitian inner product, inducing the canonical Fock inner product on $\Lambda^\bullet(\mathbb{C}^5)$ (`dim 32`, orthonormal exterior monomials) in which $(\theta^a)^\dagger = \partial_a$ (verified: `fock_adj_err = 0.00e+00`) and $\operatorname{End}(\Lambda^\bullet(\mathbb{C}^5)) \cong \operatorname{Cl}_{10}$ (`dim 1024`).

| Space in $\operatorname{End}(\Lambda^\bullet(\mathbb{C}^5))$ | $\dim$ | $\dim(\,\cdot\, \cap S(0|5)^\dagger)$ | $\dim(\,\cdot\, \cap W(0|5)^\dagger)$ | Operator order of adjoint |
|---|---:|---:|---:|---|
| $S_0 = \overline{\mathbf{5}}$ ($\partial_a$) | `5` | **`0`** | **`0`** | `0`th order (wedge mult $\theta^a$) |
| **$S_1 = \mathbf{24} = \mathfrak{sl}(5)$** | **`24`** | **`24`** | **`24`** | **`1`st order (derivation!)** |
| $S_2 = \mathbf{45}$ ($\theta^b\theta^c\partial_a$) | `45` | **`0`** | **`0`** | `2`nd order ($\theta^a\partial_c\partial_b$) |
| $S_3 = \overline{\mathbf{40}}$ ($\theta^b\theta^c\theta^d\partial_a$) | `40` | **`0`** | **`0`** | `3`rd order |
| $S_4 = \overline{\mathbf{15}}$ ($\theta^b\theta^c\theta^d\theta^e\partial_a$) | `15` | **`0`** | **`0`** | `4`th order |
| **All $S(0|5)$ / All $W(0|5)$** | `129` / `160` | **`24`** | **`24`** / **`25`** ($\mathfrak{gl}(5)$) | Only $k = 1$ stays a derivation |

Furthermore, across all orthonormal basis matrices of $S(0|5)$:
- `max |str(S)| = 1.11e-16`, `max |str(S_odd^2)| = 1.56e-17` (supertrace vanishes identically);
- `max |Tr(S_odd^2) without dagger| = 2.78e-16` (ordinary trace without $\dagger$ vanishes identically because $S_1 = \mathfrak{sl}(5)$ is traceless, and hence $\frac{1}{2}\operatorname{Tr}((\Phi + \Phi^\dagger)^2) = \operatorname{Tr}(\Phi^\dagger \Phi)$ is strictly canonical!).

**Consequence for `P-937`:** The `B2085` algebra alone ($\operatorname{Der}(\mathcal{A}), d, \mu$) is $\mathrm{SL}(5)$-invariant and has **zero** non-degenerate invariant bilinear form on scalars. Writing *any* positive scalar cost requires stepping from $\mathrm{SL}(5)$ to $\mathrm{SU}(5)$ (a length on $\mathbb{C}^5$), and forming a self-adjoint superconnection $\Phi + \Phi^\dagger$ immediately **exits** $\operatorname{Der}(\Lambda^\bullet(\mathbb{C}^5))$ into $\operatorname{Cl}_{10}$.

---

## 2. Theorem 2: Derivation-Only Cost vs Hermitian Clifford Cost (Exact Yukawa Duality)

Let $B(\Psi_1, \mathcal{O}\Psi_2) = \int d^5\theta\, \Psi_1 \wedge \mathcal{O}(\Psi_2)$ be the bare Berezin pairing on $\Lambda^{\text{even}}(\mathbb{C}^5) = \mathbf{1}_R \oplus \mathbf{10}_R \oplus \overline{\mathbf{5}}_R$, and let $C_{\text{Cl}_{10}} = P_{\text{top}} \cdot \operatorname{diag}((-1)^{k(k-1)/2})$ be the standard $\operatorname{Cl}_{10}$ spinor charge-conjugation pairing (flipping the relative sign of $\Lambda^2 = \mathbf{10}$ against $\Lambda^0, \Lambda^4$).

- **Berezin integration-by-parts theorem:** For every $\Phi \in S(0|5)_{\text{odd}}$ ($\operatorname{div}_\theta(\Phi) = 0$) and $\Psi_1, \Psi_2 \in \Lambda^{\text{even}}$, $0 = \int d^5\theta\,\Phi(\Psi_1 \wedge \Psi_2) = B(\Phi\Psi_1, \Psi_2) + B(\Psi_1, \Phi\Psi_2)$, proving $B(\Psi_1, \Phi\Psi_2) = -B(\Psi_2, \Phi\Psi_1)$ is **strictly antisymmetric** (`sym_norm = 0.0` across all of $S_0, S_2, S_4$), whereas every adjoint $\Phi^\dagger \in S_0^\dagger, S_2^\dagger, S_4^\dagger$ is **strictly symmetric** (`anti_norm = 0.0`)!

| Neutral VEV operator (letters `0,1,2` = color; `4` = neutral weak) | Bare Berezin $P_{\text{top}}$ (`u, d, e, nu_D, nu_L`) | $\operatorname{Cl}_{10}$ charge-conj. $C_{\text{Cl}_{10}}$ (`u, d, e, nu_D, nu_L`) |
|---|---|---|
| **Derivation-only $\Phi_0 = \partial_5 \in \overline{\mathbf{5}}$** | `0, 0, 0, 0, 0` *(strictly antisymmetric!)* | `0, 1, 1, 0, 0` ($d = e$, no $u$ or $\nu_D$) |
| **Derivation-only $\Phi_2 \in \mathbf{45}$ (`B2093` §3)** | `0, 0, 0, 0, 0` | `0, 0, 0, 0, 0` |
| **Derivation-only $\Phi_4 \in \overline{\mathbf{15}}$** | `0, 0, 0, 0, 0` | `0, 0, 0, 0, 0` |
| **Hermitian $\Phi_0 + \Phi_0^\dagger$ ($\overline{\mathbf{5}} \oplus \mathbf{5}$)** | **`1, 0, 0, 1, 0`** ($u = \nu_D$, no $d, e$!) | **`1, 1, 1, 1, 0`** (exact $u = d = e = \nu_D$!) |
| **Hermitian $\Phi_2 + \Phi_2^\dagger$ ($\mathbf{45} \oplus \overline{\mathbf{45}}$)** | **`0, 1, 3, 0, 0`** (**Georgi–Jarlskog `|e/d| = 3`!**) | `0, 0, 0, 0, 0` *(antisymmetric in gen.!)* |
| **Hermitian $\Phi_4 + \Phi_4^\dagger$ ($\overline{\mathbf{15}} \oplus \mathbf{15}$)** | **`0, 0, 0, 0, 1`** (**Type-II seesaw $\nu_L\nu_L$!**) | **`0, 0, 0, 0, 1`** (**Type-II seesaw $\nu_L\nu_L$!**) |

**Notable exact duality:** Under $P_{\text{top}}$, $\Phi_0^\dagger$ gives mass strictly to $(u, \nu_D)$ while $\Phi_2^\dagger$ gives mass strictly to $(d, e)$ with the exact Georgi–Jarlskog ratio `3:1`; under $C_{\text{Cl}_{10}}$, $\Phi_0 + \Phi_0^\dagger$ gives equal masses to all four Dirac fermions $(u, d, e, \nu_D)$ while $\Phi_2 + \Phi_2^\dagger$ turns strictly antisymmetric in generation indices!

---

## 3. Theorem 3: Exact Spectral Action Potential, `130 × 130` Hessian Spectrum, and `B2093` Phase Cancellation

For the Spectral Action $\operatorname{Tr}\, f(\mathcal{D}^2 / \Lambda^2)$ with $\mathcal{D} = \not{\!\partial} + \not{\!A} + \gamma_5 \Phi_{\text{H}}$, $\Phi_{\text{H}} = \Phi + \Phi^\dagger$ (`130` canonical real coordinates of $S(0|5)_{\text{odd}}$, kinetic orthonormality verified to `4.44e-16`), the tree-level scalar potential is
$$V_{\text{spec}}(\Phi) \;=\; \frac{1}{2}\operatorname{Tr}_{\Lambda(\mathbb{C}^5)}\!\Bigl(\bigl(\Phi_{\text{H}}^2 - \mu^2 I_{32}\bigr)^2\Bigr) \;\ge\; 0.$$

1. **Exact global minimum:** Solved identically ($V_{\text{spec}} = 0.00\text{e+00}$, $\|\Phi_{\text{H}}^2 - \mu^2 I_{32}\|_{\max} = 0.00\text{e+00}$) by $\Phi_0 = \mu \partial_5 \in \overline{\mathbf{5}}$ (with $\Phi_2 = \Phi_4 = 0$), breaking $\mathrm{SU}(5) \to \mathrm{SU}(4)$ (or $S(\mathrm{U}(3)\times\mathrm{U}(2)) \to \mathrm{SU}(3)\times\mathrm{U}(1)_{\text{em}}$ once `B2093`'s `3+2` split is imposed!). Neither $\Phi_2 \in \mathbf{45}$ nor $\Phi_4 \in \overline{\mathbf{15}}$ can reach $V_{\text{spec}} = 0$ on its own because $(\Phi_2 + \Phi_2^\dagger)(1) = (\Phi_4 + \Phi_4^\dagger)(1) = 0$.
2. **Exact `130 × 130` analytic Hessian at $\Phi_0 = \mu \partial_5$ ($H_{ab} = \operatorname{Tr}(\{\Phi_{0,\text{H}}, \delta_a\}\{\Phi_{0,\text{H}}, \delta_b\}) \ge 0$, block-diagonal across $\overline{\mathbf{5}}, \mathbf{45}, \overline{\mathbf{15}}$ to `4.44e-16`):**
   - **$\overline{\mathbf{5}}$ (`10` real modes):** `9` exact Goldstones (`m^2 = 0`, $\mathrm{SU}(5)/\mathrm{SU}(4)$) + `1` radial Higgs at **`m^2 = 4\mu^2`**.
   - **$\overline{\mathbf{15}}$ (`30` real modes):** **ALL `30` modes strictly massive at `m^2 = 2\mu^2`** (`0` flat directions!).
   - **$\mathbf{45}$ (`90` real modes):** `35` massive modes (`12` at `2\mu^2`, `8` at `3\mu^2`, `15` at `4\mu^2`) + **`55` accidental flat zero modes** (`m^2 = 0` at quadratic order, every one strictly quartically stabilized with $\frac{1}{2}\operatorname{Tr}(\delta^4) \ge \frac{1}{64} > 0$).
3. **Exact link to `B2093` Theorem 3 on the `Z_3`-neutral scalars $(h_5, h_{45}, \Delta_{15})$:**
   - Verified $[\Phi_0, \Phi_2]|_{\Lambda^1} = \operatorname{diag}(-1, -1, -1, +3, 0) = 3 Q_{\text{em}}$ (`offdiag err = 0.00e+00`).
   - Evaluating $V_{\text{spec}}(h_5 \Phi_0 + h_{45} \Phi_2 + \Delta_{15} \Phi_4)$ at the $h_5 = \mu$ minimum gives:
     - $\Delta_{15}$ (both real & imag): strictly massive, **$m^2 = 2\mu^2$**;
     - **CP-even $\operatorname{Re}(h_{45})$ (in phase with $h_5$):** strictly massive, **$m^2 = 4\mu^2$** (driven by `B2093`'s $+3Q_{\text{em}} + 3Q_{\text{em}} = 6Q_{\text{em}}$ cross-term!);
     - **CP-odd $i\,\operatorname{Im}(h_{45})$ ($\pi/2$ out of phase with $h_5$):** **`m^2 = 0` exact flat direction!** Because $\{\Phi_0, i\Phi_2\} + \{\Phi_0^\dagger, -i\Phi_2^\dagger\} = i(3Q_{\text{em}}) - i(3Q_{\text{em}}) = 0$, a $\pi/2$ relative phase cancels `B2093`'s electric-charge commutator identically!

---

## 4. Theorem 4 & Side-by-Side Comparison: The `2`-vs-`16` Bottleneck

Across `20` random Haar unitary basis scramblings $(U_Q, U_u, U_d, U_e) \in \mathrm{U}(3)^4$ for a generic positive-definite metric $G_{\alpha\beta}$ on the `3` harmonic place modes $\mathbb{C}^3$:
- Because $\Phi \in S(0|5)_{\text{odd}}$ carries no place index, $Y_f = y_f(\Phi)\, G$, giving **`max |||V_CKM| - I|| = 1.21e-15`**, **`max |J| = 4.11e-31`**, and **`max ratio diff = 6.11e-16`** (zero quark mixing and identical inter-generational mass ratios across $u, d, e, \nu_D$).

| Cost rule ("one sentence") | Free real numbers *(excl. $\theta_5$)* | Bounded Mexican-hat EWSB? | All SM fermion masses nonzero? | CKM mixing & distinct $u/d/e$ hierarchies? | Lives strictly inside `B2085` $\operatorname{Der}(\mathcal{A})$? |
|---|---:|---|---|---|---|
| **Book EFT (`B2088` §6 scalars)** | `2,617` | Yes *(arbitrary)* | Yes | Yes (`16/16`) | No |
| **Book EFT (`B2088` §1 scalars)** | `1,692` | Yes *(arbitrary)* | Yes | Yes (`16/16`) | No |
| **Plain $\mathrm{SU}(5)$ (`24 + 5`)** | `22` | Yes *(arbitrary)* | Yes | Yes (`16/16`) | No |
| **Force + matter of `B2088` alone** | `4` | No *(no scalars)* | No | No (`0/16`) | Partial (`24` only) |
| **Spectral Action on $\operatorname{Cl}_{10}$ ($\Phi + \Phi^\dagger$)** | **`2`** *(`g_5, \mu^2`)* | **Yes** *(`55` flat modes in `45`)* | **Yes** *(via $\Phi^\dagger$)* | **No (`V_CKM = I_3`, `J = 0`)** | **No** *(exits $\operatorname{Der}$ via $\Phi^\dagger$)* |
| **Derivation YM ($\|\mathcal{D}^2\|^2$, $\Phi$ alone)** | **`1`** *(`g_5`)* | **No** *(flat cone $\{\Phi^2=0\}$)* | **No** *(all `0` under $P_{\text{top}}$)* | **No (`0/16`)** | Needs Fock norm on $\mathbb{C}^5$ |

**Bottom line for `P-937`:** The Spectral Action / Hermitian Clifford superconnection is the cleanest one-sentence cost rule that collapses `B2089`'s thousands of numbers (`2,618` → **`2`**) while preserving Yang–Mills, spontaneous breaking, and Yukawas — **and yet it proves two hard limits at once:** (1) the history's own derivation algebra does **not** say it (forming $\Phi^\dagger$ exits $\operatorname{Der}(\Lambda^\bullet(\mathbb{C}^5))$ into $\operatorname{Cl}_{10}$ for every scalar, leaving only the `24` inside $\operatorname{Der}$), and (2) `2` numbers on a single letter superconnection still cannot supply the **`16` doublet-borne numbers** (in particular `V_CKM = I_3`, `J = 0`, identical generation ratios, and `55` flat directions in $\mathbf{45}$). Any genuine bridge to the `16` numbers must couple the `3` place modes of $X_1$ **non-factorizably** to the five letters inside $\mathcal{D}$ itself.

---

## 5. Pre-Registered Expectations Scorecard (Commit `509dddceb`)

| ID | Pre-registered expectation (`509dddceb`) | Computed outcome | Verdict |
|---|---|---|---|
| **E1** | $S \cap S^\dagger = S_1$ (`24`), $W \cap W^\dagger = W_1$ (`25`), `0` overlap on all $S_{k \neq 1}$ | Exact `24/129` and `25/160`, `0` on $S_0, S_2, S_3, S_4$; `str = 0`, `Tr(S_odd^2) = 0` | **PASS** |
| **E2** | Derivation-only $\Phi$ misses $u, \nu_D, \overline{\mathbf{15}}$; Hermitian $\Phi + \Phi^\dagger$ collapses `2,618` → `2` and activates all Yukawa channels | Confirmed — PLUS sharper theorem: derivation-only $\Phi$ is **100% antisymmetric** under bare Berezin (all `0`!), and $P_{\text{top}}$ vs $C_{\text{Cl}_{10}}$ exhibit exact `5bar`/`45` symmetry duality! | **PASS** |
| **E3** | Global min at $\Phi_0 = \mu\partial_5$ (`V=0`), `9` Goldstones in $\overline{\mathbf{5}}$, measure full `130×130` Hessian and `B2093` portal | Confirmed (`V=0`, `9` Goldstones + `1` at `4\mu^2` in `5bar`, all `30` of `15bar` at `2\mu^2`), PLUS discovery of **`55` quartically-stabilized flat modes in `45`** and exact **CP-odd $\pi/2$ cancellation** of `B2093`'s $Q_{\text{em}}$ commutator! | **PASS** |
| **E4** | Strict factorization $Y_f = y_f G \implies V_{\text{CKM}} = I_3$, $J = 0$, identical ratios across `u, d, e` | Confirmed across `20` random Haar trials (`<= 1.21e-15`) | **PASS** |
| **E5** | Strictly `0 of 19`, zero empirical data, sealed notes untouched | Confirmed | **PASS** |
