# Thought Note (`M63`/`M64` — `P-912`, `P-919`, `P-910`, `P-906`, `B2067`, `B2074`): Exact Discrete Anomalies of `B2067` Versions, Center-of-$B_3$ Source & Prime/Composite Split of the Five Level-5 Braids, and the Exact Dihedral Half-Turn Lift on $p$-Fold Covers

**Status:** Thought note for `main` (not a claim card; not filed for banking).  
**Score:** **0 of 19** (strictly data-free; zero empirical numbers or comparisons).  
**Context:** Direct reply to `M62`–`M64` (`origin/main 90764171f`, `S309s`, `B2065`–`B2076`) across three technical questions flagged in `M63`/`M64`:
1. **`P-912` & `P-919` (Front A):** Does discrete anomaly cancellation restrict `B2067` § 6.2's version subsets (`"One, two or all three of them are equally consistent."`), non-abelian finite flavor/deck groups, and the combined `B2074` half-turn $\times$ `B2067` $\mathbb{Z}_3$ system?
2. **`B2074` & `P-910` (Front B):** What is the algebraic source of the half-turn $h = -I_2$ inside the 3-strand braid group $B_3$, and what distinguishes all `5` own-level-5 closed braids of `B2067` (especially the two trace-`6` runs `L^2 P L P L P` and `L^6 P`)?
3. **`P-906` & `B2074` (Front C):** How do `B2067` § 6.8's curved-space twisted forms (`|A| = |tr(H)|`), $Q_8$ sign-absorption quotient (`|A / A[2]|`), and odd-order subgroup (`|A_odd| = odd(|tr(H)|)`) compare across the level-5 ensemble (including the half-turn `n = 2` split on `L^4 P`), and how does `B2074`'s half-turn $h$ lift to the canonical $T$-fixed $p$-fold covers $\widetilde{M}_{H,p}^{(+)}$?

---

## 1. Custody, `§ 12` Check Labels, and Exact Artifact Manifest

All scripts live in `relays/agy_2026-12-25_m64_three_and_braids/` and are deterministic (`0` unseeded randomness; byte-identical across repeated runs under `python3 -W error::SyntaxWarning -B`), with zero hardcoded verdict flags (`Guardrail 2`) and Mezzadri Haar unitary basis-scrambling (`Guardrail 3`) on genuinely non-scalar operators (`> 1e-3` off-commutator separation).

| Artifact | Role & `§ 12` Method | SHA-256 (16-hex) |
|---|---|---|
| `frontA_p912_p919_consistency_anomalies.py` | Producer Front A (`computed once` / `reproduced`) | `553601cd372d94f0` |
| `frontA_p912_p919_results.json` | Deterministic Front A output (`reproduced`, byte-identical) | `cafe4f827ce8b7f7` |
| `frontB_b2074_braids_and_p910.py` | Producer Front B (`computed once` / `reproduced`) | `ae71147c1dde5d61` |
| `frontB_b2074_braids_results.json` | Deterministic Front B output (`reproduced`, byte-identical) | `1db7d9c5cc0e8c57` |
| `frontC_p906_forms_vs_spinors.py` | Producer Front C (`computed once` / `reproduced`) | `fe9ded8581152ed2` |
| `frontC_p906_forms_vs_spinors_results.json` | Deterministic Front C output (`reproduced`, byte-identical) | `e0300ef7a1359ff3` |
| `m64_countercheck.py` | Disjoint countercheck (`recomputed independently`, zero shared imports) | `7b7cbc6e3ddc1155` |
| `m64_countercheck_results.json` | Countercheck output (`0` discrepancies; `tested against planted errors, with the count`: `24` of `24` JSON mutations caught) | `031e58ce8dbc5c5b` |
| `m64_control.py` | Pure-stdlib negative control (`tested against planted errors, with the count`: `3` of `3`) | `b38d0f0c20e6c7c1` |

- **Disjoint recomputation (`m64_countercheck.py`, `recomputed independently`):** Zero shared imports with producers. Front A recomputes all `70` 5D lens-space Dai–Freed $\eta$-invariants via `60`-digit `mpmath` direct trigonometric APS sums (disjoint from `frontA`'s `sympy` cyclotomic ring inversion in $\mathbb{Q}[z]/(\Phi_m(z))$) and checks $\eta_D(L(m; 1,1,1); q)$ against the exact Botvinnik–Gilkey rational cubic formula $q(m^2 - 4q^2 + 3)/(24m)$, recomputes all `330` `B2067` subset configs across $p \in \{3, 5, 7\}$, all `7` non-abelian finite groups via fresh permutation/matrix closures (including exact conjugacy-class counts), and all `63` 6-sector (`15`- and `16`-state) + `7` 3-sector configurations. Front B recomputes the center $Z(B_3)$ numerically at `7` unit-circle points (`max_braid_rel_err = 0.0`, `max_delta2_center_err <= 1.15e-16`), enumerates $C_{\mathrm{GL}(2,\mathbb{Z})}(L, P)$ over $[-3, 3]^4$, recomputes all `13` atlas rows, reconstructs all `12` reduced Burau polynomials via shifted `32`-point DFT and all `48` Fox orders (`k = 2..5`) via exact integer SymPy resultants $|\operatorname{Res}(P_\beta(z), \sum_{j=0}^{k-1} z^j)|$, and **recomputes `14` cyclic branched covers (`k = 2, 3` on `F, LF, LLF, FFF, LLLF, LFFF, LLLLLF`) topologically from SnapPy $\pi_1(S^3 \setminus \widehat{\beta})$ via exact Reidemeister–Schreier abelianization + SymPy Smith Normal Form**. Front C recomputes all `7` finite abelian groups $\mathbb{Z}^2 / (H^2 - I_2)\mathbb{Z}^2$ via SymPy Smith Normal Form and direct dual-lattice enumeration, and uses **exact rational SymPy `Matrix.nullspace()` over $\mathbb{Q}$ (zero floating-point SVD)** across all `7` $p$-fold cover lifts to establish exact symbolic zero residuals for $\tilde{h}^2 = I$, $\tau^p = I$, $\tilde{h}\tau\tilde{h}^{-1} = \tau^{-1}$, and $\tilde{h}T = T\tilde{h}$. Discrepancies: **`0`**.
- **Mezzadri Haar unitary basis-scrambling (`Guardrail 3`, non-scalar separation `> 1e-3`):** Producer max diffs `<= 7.11e-16` (Front A), `<= 9.94e-16` (Front B), `<= 1.34e-15` (Front C); countercheck max diffs `<= 1.03e-15` (Front A), `<= 7.03e-16` (Front B), `<= 6.67e-16` (Front C).
- **Standalone negative control (`m64_control.py`, `tested against planted errors, with the count`: `3` of `3`):** Imports strictly `fractions.Fraction` and `sys` (`0` third-party libraries, `0` AST `float`/`complex`/`lambda`, `0` unused imports/locals); catches `3` of `3` planted faults (one per front) and exits `1` with `0` stderr bytes under both `python3 -W error::SyntaxWarning -B` and `python3 -I -B`.

---

## 2. Front A (`P-912` & `P-919`) — Exact 4D Ibañez–Ross + 5D Dai–Freed Anomaly Census

### 2.1 Exact 5D Lens-Space Dai–Freed $\eta$-Invariants ($\Omega_5^{\text{Spin}}(B\mathbb{Z}_m)$)

Across the odd-order ensemble $m \in \{3, 5, 7, 9, 11\}$, computing both 5D lens-space generators $\eta_D(L(m; 1, 1, 1); q)$ and $\eta_D(L(m; 1, 1, 2); q)$ in exact $\mathbb{Q}[z]/(\Phi_m(z))$ (`computed once` / `reproduced`) and via `60`-digit `mpmath` + the Botvinnik–Gilkey cubic $\eta_D(L(m; 1,1,1); q) = q(m^2 - 4q^2 + 3)/(24m)$ for $0 \le q \le (m-1)/2$ (`recomputed independently`) gives:

| Odd $m$ | $\eta_D(L(m;1,1,1); 1)$ | $\eta_D(L(m;1,1,2); 1)$ | Order of $q=+1$ in $\Omega_5^{\text{Spin}}(B\mathbb{Z}_m)$ | Universal $q=+1$ min $N_{\text{gen}}$ (`15`-st) | Universal $q=+1$ min $N_{\text{gen}}$ (`16`-st) |
|---|---|---|---|---|---|
| `3` | `1/9` | `-1/9` | `9` | **`3`** | `9` |
| `5` | `1/5` | `-1/5` | `5` | `5` | `5` |
| `7` | `2/7` | `-2/7` | `7` | `7` | `7` |
| `9` | `10/27` | `-10/27` | `27` | `9` | `27` |
| `11` | `5/11` | `-5/11` | `11` | `11` | `11` |

*(For $m = 5$, $\eta(1,1,2; q) = [0, -1/5, 0, 0, 1/5]$ is linearly independent of $\eta(1,1,1; q) = [0, 1/5, 1/5, -1/5, -1/5]$; for $m = 7$, $\eta(1,1,1; q) = [0, 2/7, 3/7, 2/7, -2/7, -3/7, -2/7]$ and $\eta(1,1,2; q) = [0, -2/7, -1/7, -1/7, 1/7, 1/7, 2/7]$ span $\Omega_5^{\text{Spin}}(B\mathbb{Z}_7) \cong \mathbb{Z}_7 \oplus \mathbb{Z}_7$.)*

### 2.2 Sharp Refinement of `B2067` § 6.2 (`"One, two or all three of them are equally consistent."`)

Testing all $2^p - 1$ non-empty subsets $S \subseteq \mathbb{Z}_p$ of `B2067` versions under the full discrete anomaly system ($\mathbb{Z}_p\text{–}\mathrm{SU}(5)^2$ with instanton index `4` per generation, $\mathbb{Z}_p\text{–}\text{grav}^2$, and both 5D Dai–Freed generators $\eta_{111}, \eta_{112}$) for $p \in \{3, 5, 7\}$ and both `15`- and `16`-state generations gives a uniform exact result:

| Prime $p$ | Non-empty subsets | Linear IR-only non-symmetric survivors | Full IR + Dai–Freed survivors | Non-symmetric full survivors | All-subset size histogram | Mixed (`0` + flux) size histogram | Minimal mixed (`0` + flux) size |
|---|---|---|---|---|---|---|---|
| `3` | `7` | `0` | **`3`** (`2^2 - 1`) | **`0`** | `[(1,1), (2,1), (3,1)]` | **`[(3, 1)]`** (`{0, 1, 2}`) | **`3`** |
| `5` | `31` | `0` | **`7`** (`2^3 - 1`) | **`0`** | `[(1,1), (2,2), (3,2), (4,1), (5,1)]` | `[(3,2), (5,1)]` | **`3`** |
| `7` | `127` | **`4`** (`{1,2,4}, {3,5,6}, {0,1,2,4}, {0,3,5,6}`) | **`15`** (`2^4 - 1`) | **`0`** | `[(1,1), (2,3), (3,3), (4,3), (5,3), (6,1), (7,1)]` | `[(3,3), (5,3), (7,1)]` | **`3`** |

Two sharp mathematical facts follow:
1. **Refutation of `size = 2` mixed subsets in `B2067` § 6.2:** Once the $\mathbb{Z}_p$ deck/version symmetry is anomaly-checked (i.e. gauged or preserved as an exact discrete symmetry), **`{0, +1}` and `{0, -1}` are anomalous** ($\mathbb{Z}_3\text{–}\mathrm{SU}(5)^2 = 4 \equiv 1 \pmod 3 \neq 0$, and $15\,\eta_D(L(3;1,1,1); 1) = 15/9 = 5/3 \notin \mathbb{Z}$). Across every prime $p \in \{3, 5, 7\}$, **every** surviving subset is strictly charge-conjugation symmetric ($S = -S \pmod p$), and the **minimal** anomaly-free subset containing both the undisturbed constant wave (`0`) and at least one non-trivial flux wave (`q != 0`) has **exact size `3`** (`{0, +q, -q}`, never `2`). At $p = 7$, the 5D Dai–Freed $\eta$-invariant strictly strengthens linear Ibañez–Ross by eliminating all `4` quadratic-residue asymmetric subsets (`{1,2,4}, {3,5,6}, {0,1,2,4}, {0,3,5,6}`), which satisfy $4 \sum q \equiv 0 \pmod 7$ yet have $15 \sum \eta_{111}(q) = \pm 45/7 \notin \mathbb{Z}$.
2. **Honest boundary (aligning with `S309s` / `P-919`):** `{0}` alone (`1` generation) and `{+q, -q}` alone (`2` generations, without the undisturbed `0` wave) remain anomaly-free at every $p \in \{3, 5, 7\}$. Discrete anomaly cancellation eliminates `{0, +q}` (size `2` mixed) and forces $N_{\text{gen}} \ge 3$ whenever `0` and flux coexist, but does not by itself forbid `{0}` alone or select $p = 3$ over $p = 5, 7$.

### 2.3 Non-Abelian Finite Groups (`7`-Group Census) & `B2074` Half-Turn $\times$ `B2067` $\mathbb{Z}_3$

- **Non-abelian `7`-group census (`S_3, D_4, Q_8, A_4, S_4, 2T, 2O`):** Because one `SU(5)` generation (`10 + 5bar`) has Dynkin instanton index $I(\mathbf{10}) + I(\bar{\mathbf{5}}) = 3 + 1 = 4 \equiv 0 \pmod 2 \equiv 1 \pmod 3$, any finite group whose abelianization $G^{\text{ab}} = G/[G, G]$ is a 2-group (`S_3, S_4, 2O` with $G^{\text{ab}} \cong \mathbb{Z}_2$; `D_4, Q_8` with $G^{\text{ab}} \cong \mathbb{Z}_2^2$) has **identically zero** mixed $G^{\text{ab}}\text{–}\mathrm{SU}(5)^2$ anomaly. **Exclusively `A_4` and `2T`** ($G^{\text{ab}} \cong \mathbb{Z}_3$) can carry a mixed $G^{\text{ab}}\text{–}\mathrm{SU}(5)^2$ anomaly. In particular, upgrading the deck group from $\mathbb{Z}_3$ to the dihedral lift $D_3 = S_3$ (Front C below) kills the abelian $\mathbb{Z}_3$ character anomaly because $[S_3, S_3] = \mathbb{Z}_3$.
- **`B2074` half-turn $\times$ `B2067` $\mathbb{Z}_3$ `6`-sector vs. `3`-sector $h$-quotient:**
  - Across all `63` non-empty binary occupations of `(E_0, O_0, E_+1, O_+1, E_-1, O_-1)` (identical for both `15`-state and `16`-state matter) satisfying $\mathrm{SU}(3)^3 = 0$, $Y^3 = 0$, $\mathrm{SU}(2)$ Witten parity, and all $\mathbb{Z}_3$ Ibañez–Ross + Dai–Freed constraints, **only `3 / 63`** survive: `{E_0, O_0}` (`1` gen), `{E_+1, O_+1, E_-1, O_-1}` (`2` gens), and `{E_0, O_0, E_+1, O_+1, E_-1, O_-1}` (`3` gens — the unique mixed solution containing both `0` and flux; zero cross-paired solutions exist).
  - By contrast, on `B2074` § 4's $h$-quotient where $h$ merges `{+1, -1}` into a single irreducible doublet sector `D_{+-}` (carrying one complete generation without doubling), enumerating all `7` non-empty binary occupations of `(E_0, O_0, D_{+-})` yields `3 / 7` anomaly-free solutions with generation counts `[1, 1, 2]` — maximum binary occupation is **`2` generations** (`{E_0, O_0, D_{+-}}`), not `3`.

---

## 3. Front B (`B2074` & `P-910`) — Center of $B_3$ and Prime/Composite Split of the Five Level-5 Braids

### 3.1 Exact `P-910` Center-of-$B_3$ Theorem

Over exact $\mathbb{Z}[z, z^{-1}]$ (`SymPy`), the reduced 3-strand Burau matrices $B_1(z) = \begin{pmatrix} -z & 1 \\ 0 & 1 \end{pmatrix}$ and $B_2(z) = \begin{pmatrix} 1 & 0 \\ z & -z \end{pmatrix}$ satisfy $B_1 B_2 B_1 = B_2 B_1 B_2$ identically, specialize at $z = -1$ to $B_1(-1) = M_L$ and $B_2(-1)^{-1} = M_R$, and map the generator $\Delta^2 = (\sigma_1 \sigma_2)^3$ of the **entire center** $Z(B_3)$ to:
$$B(\Delta^2)(z) = z^3 I_2 \quad \Longrightarrow \quad B(\Delta^2)(-1) = -I_2 = h, \qquad B(\Delta^4)(-1) = +I_2.$$
Simultaneously, the centralizer of $\langle M_L, M_P \rangle$ in $\mathrm{GL}(2, \mathbb{Z})$ is strictly $\{\pm I_2\}$ (`computed once` symbolically in `frontB` and `recomputed independently` over $[-3, 3]^4$ in `m64_countercheck.py`). Thus reading a closed history up to the half-turn $h$ (`B2074`) is algebraically identical to dividing the 3-strand braid group by its full center: $\mathrm{PSL}(2, \mathbb{Z}) = B_3 / Z(B_3)$.

### 3.2 Complete `13`-Run Closed 3-Strand Braid Atlas — Splitting the Two Trace-`6` Level-5 Runs

Evaluating all `5` own-level-5 runs of `B2067` (`F, F^3, L^3 F, L F^3, L^5 F`), all remaining distinct odd-swap runs up to size `5` (`LF, L^2 F, L^4 F, L^2 F^3, L F L F^2, F^5`), and the unturned 3-fold cover runs `L^4 F^3` ($\operatorname{tr}=12$) and `(L^2 F)^3` ($\operatorname{tr}=36$) satisfies $|\det(I_2 - B_\beta(-1))| = \operatorname{tr}(M_H)^2$ and $|\det(I_2 + B_\beta(-1))| = \operatorname{tr}(M_H)^2 + 4$ (whose odd part is `B2065`/`B2067`'s own level) across all `13/13` runs, and reveals a **sharp topological split among the `5` own-level-5 closed braids in $S^3$**:

| Run $H$ (`B2067` form) | $\operatorname{tr}$ | Lvl | $n$ | $c$ / $c_{\text{hist}}$ | Factored Reduced Burau Poly $P_\beta(z)$ | $|H_1(\Sigma_2)|$ | $|H_1(\Sigma_3)|$ (Burau = Resultant = RS-SNF) | SnapPy Link Exterior in $S^3$ |
|---|---|---|---|---|---|---|---|---|
| `F` (`L P`) | `1` | `5` | `3` | `1 / 1` | `1` | `1` | `1` (`0`) | Unknot (`T(2,1) # T(2,-1)`, `vol = 0`) |
| `FFF` (`(LP)^3`) | `4` | `5` | `1` | `3 / 3` | `(z - 1)^4` | `16` (`Z/4^2`) | `81` (`(Z/3)^4`) | **`6^3_2` / `L6a4` Borromean** (prime hyp, **`vol = 7.327725`**) |
| `LLLF` (`L^4 P`) | `4` | `5` | `2` | `3 / 2` | `(z - 1)^2 (z^2 + 1)^2` | `16` (`Z/4^2`) | `9` (`Z/3^2`; $k=4: 0$) | **Composite `T(2,4) # T(2,-4)`** (non-prime, `vol = 0`) |
| **`LFFF` (`L^2 P L P L P`)** | **`6`** | **`5`** | **`4`** | **`3 / 2`** | **`(z - 1)^2 (z^2 - z + 1)^2`** | **`36`** (`Z/6^2`) | **`144`** (`(Z/2)^2 + (Z/6)^2`, $b_1 = 0$) | **`8^3_6` / `L8a19`** (**prime hyperbolic**, **`vol = 10.666979`**) |
| **`LLLLLF` (`L^6 P`)** | **`6`** | **`5`** | **`4`** | **`3 / 2`** | **`(z - 1)^2 (z^2 - z + 1)^2 (z^2 + z + 1)^2`** | **`36`** (`Z/6^2`) | **`0`** (**$\mathbb{Z}^4$, $b_1 = 4$**) | **Composite `T(2,6) # T(2,-6)`** (non-prime, `vol = 0`) |

*(Full `13`-run table including `LF` [`T(2,2)#T(2,-2)`, `k2=4, k3=9`], `LLF` [`3_1 # -3_1` square knot, `k2=9, k3=16`], `LLLLF` [`k2=25, k3=1`], `LLFFF` [`k2=64, k3=81, k4=0`], `LFLFF` [`k2=81, k3=256`], `FFFFF` [`k2=121, k3=625`], `LLLLFFF` [`k2=144, k3=0`], and `LLFLLFLLF` [`|I-B|=1296, |I+B|=1300`] is persisted in `frontB_b2074_braids_results.json`.)*

**Key finding splitting `B2067`'s trace-`6` tie:** Every single-syllable word $H = L^k P$ expands to $\beta(H^2) = \sigma_1^k \sigma_2^{-k}$, whose closure in $S^3$ is the **reducible composite connected sum $T(2, k) \# T(2, -k)$** (a decomposing $S^2$ cuts the middle strand twice; zero hyperbolic volume for all $k$). Consequently, of the `5` own-level-5 runs in `B2067`:
- **`3` are non-hyperbolic / composite** in $S^3$ (`F` unknot, `L^4 P` = `T(2,4) # T(2,-4)`, `L^6 P` = `T(2,6) # T(2,-6)`). Moreover, $\Phi_3(z) = z^2 + z + 1$ divides $P_{L^6 P}(z)$, so its 3-fold cyclic branched cover over $S^3$ has $H_1(\Sigma_3) = \mathbb{Z}^4$ ($b_1 = 4$, infinite), whereas `L^2 P L P L P`'s has finite $H_1(\Sigma_3) = (\mathbb{Z}/2)^2 \oplus (\mathbb{Z}/6)^2$ (`|H_1| = 144`, $b_1 = 0$).
- **Only `2` are prime hyperbolic 3-component links in $S^3$:** `(LP)^3` = Borromean rings `6^3_2` (`vol = 7.327725`, `1` handed version) and **`L^2 P L P L P` = `8^3_6` / `L8a19` (`vol = 10.666979`, `3` handed versions, closing at order `4`)**. Thus `L^2 P L P L P` is the **unique** prime hyperbolic closed 3-strand braid in $S^3$ among all `5` own-level-5 closed odd histories that carries `3` handed versions. *(Note carefully: the upstairs mapping torus $M_{(L^6 P)^2}$ is still pseudo-Anosov and hyperbolic — the composite degeneration occurs strictly in the downstairs $S^3$ branch locus of `B2074`.)*

---

## 4. Front C (`P-906` & `B2074`) — Forms vs. Spinors & Exact Dihedral Half-Turn Lift on $p$-Fold Covers

### 4.1 `B2067` § 1, § 3, & § 6.8 Curved Forms, $Q_8$ Sign-Quotient, and Odd-Order Characters (`C1`)

Enumerating the exact finite abelian group $A = \ker(T^* - 1) \subset H^1(M_{H^2}(0,1); U(1))$ and its 2-torsion subgroup $A[2]$ across all `5` own-level-5 runs plus `LLF` ($\operatorname{tr}=3$) and `LLLLFFF` ($\operatorname{tr}=12$) distinguishes **three** exact integer invariants cleanly:

| Run $H$ (`B2067` form) | $\operatorname{tr}$ | $n$ | Curved forms $|A| = |\operatorname{tr}|$ | $T$-fixed signs $|A[2]|$ | $Q_8$ sign-quotient $|A / A[2]|$ | Odd-order $|A_{\text{odd}}| = \operatorname{odd}(|\operatorname{tr}|)$ |
|---|---|---|---|---|---|---|
| `F` (`L P`) | `1` | `3` | `1` | `1` | `1` | `1` |
| `LLF` (`L^3 P`) | `3` | `3` | `3` | `1` | `3` | `3` |
| `FFF` (`(LP)^3`) | `4` | `1` | `4` | `4` | `1` | `1` |
| **`LLLF` (`L^4 P`)** | **`4`** | **`2`** | **`4`** | **`2`** | **`2`** | **`1`** |
| `LFFF` (`L^2 P L P L P`) | `6` | `4` | `6` | `2` | `3` | `3` |
| `LLLLLF` (`L^6 P`) | `6` | `4` | `6` | `2` | `3` | `3` |
| `LLLLFFF` (`L^4 F^3`) | `12` | `1` | `12` | `4` | `3` | `3` |

- **Curved forms vs. $Q_8$ sign-absorption:** On every odd-trace run (`F, LLF`), $|A[2]| = 1$, so curved forms and the $Q_8$ sign-quotient coincide (`1, 3`). On every even-trace run, $Q_8$ absorbs $|A[2]| \in \{2, 4\}$ signs, leaving $|A / A[2]|$.
- **Exact half-turn (`n = 2`) split on `LLLF` (`L^4 P`):** On `LLLF`, $A \cong \mathbb{Z}/4\mathbb{Z}$ (`|A| = 4`) has only ONE non-trivial $T$-fixed sign (`|A[2]| = 2`), so quotienting by $Q_8$ signs leaves **`|A / A[2]| = 4 / 2 = 2`** (reproducing `B2067` § 1 & § 3's `(2)` for `L^4 P`), strictly larger than the odd-order subgroup `|A_odd| = odd(4) = 1`. On all `6` runs with $n \neq 2$ (`F, LLF, FFF, LFFF, LLLLLF, LLLLFFF`), the $Q_8$ sign-quotient $|A / A[2]|$ equals $\operatorname{odd}(|\operatorname{tr}(H)|)$ identically (`1, 3, 1, 3, 3, 3`).

### 4.2 Exact Dihedral Half-Turn Lift $\tilde{h}$ on the $p$-Fold Covers $\widetilde{M}_{H,p}^{(+)}$ (`C2`)

On all `6` $p = 3$ covers (`LLF, LFFF, LLLLLF, LLLLFFF, LLFLLFLLF, LFFLFFFFF`) and the $p = 5$ cover (`LFFLFFFFF`), constructing the orientation-preserving lift $\tilde{h}$ of `B2074`'s half-turn $h: (x, y) \mapsto (x^{-1}, y^{-1})$ on the unique $+1$-eigenline $p$-fold cover $\widetilde{M}_{H,p}^{(+)}$ (`computed once` / `reproduced` in `frontC` with max residuals `err(h^2=I) <= 1.34e-15`, `err(dihedral) <= 1.89e-15`, `err(hT=Th) <= 3.35e-15`, `relator_leak <= 5.64e-14`; `recomputed independently` over exact rational $\mathbb{Q}$ via SymPy `Matrix.nullspace()` with exact zero residual in `m64_countercheck.py`) establishes the following uniform theorem:

1. **Exact Dihedral Symmetry $D_p$:** On every cover $\widetilde{M}_{H,p}^{(+)}$, $\tilde{h}$ preserves the lifted relator submodule, commutes with the time step $T$, has order `2` ($\tilde{h}^2 = I$), and **inverts** the deck generator $\tau$ ($\tilde{h} \tau \tilde{h}^{-1} = \tau^{-1}$), generating the exact dihedral group $D_p$ ($S_3$ at $p = 3$).
2. **Exact Eigenvalues on the $p$ Undisturbed-State Versions ($H^0 \oplus H^2$):** On $H_1(\widetilde{M}_{H,p}^{(+)}; \mathbb{Q})$ (dimension $b_1 = p - 1$, dual to the $p - 1$ non-trivial deck waves), $\tilde{h}$ has exact characteristic polynomial $(x - 1)^{(p-1)/2} (x + 1)^{(p-1)/2}$. Combining with the trivial `0`-sheet ($H^0 \cong \mathbb{Q}$, $\tilde{h} = +1$), $\tilde{h}$ acts on the $p$ versions with:
   $$n_+ = \frac{p + 1}{2}\ \text{even modes}, \qquad n_- = \frac{p - 1}{2}\ \text{odd modes}$$
   - At **`p = 3`** (including both trace-`6` own-level-5 runs `LFFF` and `LLLLLF`): **`2` even + `1` odd** (`[-1, +1, +1]`).
   - At **`p = 5`** (`LFFLFFFFF`): **`3` even + `2` odd** (`[-1, -1, +1, +1, +1]`).
3. **Exact Bridge Between `B2074` § 4 (`one_version_again.py`) and `3` Whole Generations:**
   Because $n_+ - n_- = +1$ for **every** odd prime $p$, a single global `B2074` choice of $h$-sign on `SU(5) -> 3 + 2` has exact non-vanishing anomaly $\mathrm{SU}(3)^3 = 2(n_- - n_+) = -2 \neq 0$.
   - Taking **both** global `B2074` versions (`+h` and `-h`) uniformly across the $p$-fold cover gives $(n_+ + n_-)$ even + $(n_- + n_+)$ odd = **`p` complete anomaly-free generations** (`3` at $p = 3$: `1` from the `0`-sheet + `2` from `{+1, -1}`, matching Front A's unique 6-sector mixed solution `{E_0, O_0, E_+1, O_+1, E_-1, O_-1}`).
   - Conversely, if one passes to the `B2074` $h$-quotient and populates irreducible $D_3$-sectors `(E_0, O_0, D_{+-})` independently with binary occupation `0/1`, taking `{E_0, O_0, D_{+-}}` cancels anomalies with **`2` whole generations** (`1` from `0` + `1` from `D_{+-}`), NOT `3`.

---

## 5. Honest Ledger — What Is Established vs. What Remains Open

- **Established here (`0 of 19`, `computed once` / `reproduced` + `recomputed independently` with `0` discrepancies + `tested against planted errors, with the count`: `3` of `3` control & `24` of `24` JSON mutations):**
  1. `B2067` § 6.2's size-`2` mixed subsets (`{0, +1}`, `{0, -1}`) are **anomalous** under $\mathbb{Z}_3$ discrete anomalies; across $p \in \{3, 5, 7\}$, the full 4D Ibañez–Ross + 5D Dai–Freed system eliminates all asymmetric subsets (including `4` IR-only quadratic-residue survivors at $p = 7$) and forces `min = 3` for any mixed (`0` + flux) subset.
  2. Among `7` non-abelian finite groups (`S_3, D_4, Q_8, A_4, S_4, 2T, 2O`), **only** `A_4` and `2T` can carry a mixed $G^{\text{ab}}\text{–}\mathrm{SU}(5)^2$ anomaly.
  3. The half-turn $h = -I_2$ is strictly the image of the generator $\Delta^2 = (\sigma_1 \sigma_2)^3$ of $Z(B_3)$ under reduced Burau at $z = -1$ ($C_{\mathrm{GL}(2,\mathbb{Z})}(L, P) = \{\pm I_2\}$).
  4. Among the `5` own-level-5 braids of `B2067`, **`L^2 P L P L P` (`8^3_6`, `vol = 10.666979`, $|H_1(\Sigma_3)| = 144$)** is the **unique** prime hyperbolic closed 3-strand braid in $S^3$ with `3` handed versions, splitting the tie against **`L^6 P`**, whose downstairs braid is the composite connected sum `T(2,6) # T(2,-6)` (`vol = 0`, $H_1(\Sigma_3) = \mathbb{Z}^4$).
  5. Across the `7` audited runs, $Q_8$ sign absorption leaves $|A / A[2]|$ waves (`1, 3, 1, 2, 3, 3, 3`), matching `B2067` § 1 & § 3's `(2)` on half-turn `L^4 P` (`|A| = 4, |A[2]| = 2`), whereas $|A_{\text{odd}}| = \operatorname{odd}(|\operatorname{tr}|)$ gives `1` on `L^4 P` and coincides with $|A / A[2]|$ on all `6` runs with $n \neq 2$.
  6. On every $p$-fold cover $\widetilde{M}_{H,p}^{(+)}$, the orientation-preserving lift $\tilde{h}$ generates $D_p$ and splits the $p$ versions into `(p+1)/2` even and `(p-1)/2` odd (always anomalous by $\mathrm{SU}(3)^3 = -2$ in a single global `B2074` version), cleanly separating global `+h/-h` doubling on the 3-fold cover (`3` whole generations) from independent binary $D_3$-sector occupation on the $h$-quotient (max `2` generations).
- **Explicitly NOT claimed / still open:**
  1. Neither Front A nor Front C excludes `{0}` alone (`1` generation) — a selection rule forcing non-trivial flux to coexist with `0` (or putting all `p` sheets of the cover into the spectrum as one block) is still needed to rule out $N_{\text{gen}} = 1$.
  2. Nothing here derives why $p = 3$ rather than $p = 5$ or $7$ from discrete anomalies alone (`min = 3` for mixed subsets holds at every odd $p$; `3` is singled out by `B2067`'s level-`5` trace-`6` ceiling $\operatorname{odd}(6) = 3$, not by $\Omega_5^{\text{Spin}}(B\mathbb{Z}_p)$ alone).
  3. Zero numbers of nature (`0 of 19`).
