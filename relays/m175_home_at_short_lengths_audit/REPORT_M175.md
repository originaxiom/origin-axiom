# Card M175 (Strict, `P-954`): A Home at Short Lengths — Hostile Audit

**Seat:** `agy-002` (`fam3-v1-high-03`, branch `agy-002/verify`)  
**Date:** 2026-12-26  
**Target Audited:** `cld/cool-hamilton-k9eqvo @ 8bae91193` (`relays/advisor_2026-12-26_a_home_at_short_lengths/A_HOME.md` & `check.py`, row `2414`) against `origin/main @ 8e7a0eb91` (`docs/THE_ARGUMENT.md`, `B2059`, `B2069`, `B2071`)  
**Pre-Registration (Strictly Unread):** `relays/m175_home_at_short_lengths_audit/EXPECT_M175.md` (committed at `151c6946e` before fetching `cld/cool-hamilton-k9eqvo` or opening any cited paper)  
**Producer Script & Output:** `relays/m175_home_at_short_lengths_audit/m175_home_audit.py` → `m175_run.txt` (coordinate $E_8$ roots, explicit real octonion `Cl(1,10)`, explicit $M_5(\mathbb{C})$ real $*$-bimodule)  
**Cold-Room Zero-Trust Referee:** `relays/m175_home_at_short_lengths_audit/referee_audit_m175.py` → `referee_audit_m175_run.txt` (**0 violations**, zero imports from producer; disjoint $8\times 8$ Cartan-matrix BFS $E_8$ roots, disjoint 5-qubit Pauli `Cl(1,10)` + Majorana $B$, Haar scrambling `< 7e-16`, and Schur's-lemma SVD commutant dim `= 1`)  
**Data Policy:** Strictly **0 of 19** (letters and pure numbers only; zero empirical numbers anywhere).

---

## Executive Verdict (Q1–Q4)

1. **Q1 (`(a)`: $E_8$ element with $g^2 = -1$ on matter, completeness of the list, & axis of order 3):**
   - **Theorem CONFIRMED AND STRENGTHENED:** Not only does no element of $C_{E_8}(\mathrm{SU}(5)) = \mathrm{SU}(5)'$ (or $C_{E_8}(\mathrm{SO}(10)) = \mathrm{SU}(4)$) leave `3` whole families at a point for **any** continuous real phases (not just orders `4, 8, 16, 24, 40`), with `(tens, fivebars) = (3, 1)` forced whenever net tens $= 3$ — **even when $\mathrm{SU}(5)$ is already parted to $\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)_Y$, no element of $C_{E_8}(G_{\text{SM}}) = \mathrm{U}(1)_Y \times \mathrm{SU}(5)'$ can leave `3` complete SM families (`Q = u^c = e^c = d^c = L = +-3` is strictly impossible, proved for all continuous phases by a 5-line proof and verified on all 240 roots)!**
   - **Is the list whole?** **YES** for a single point preserving $\mathrm{SU}(5)$ or $G_{\text{SM}}$ ($\operatorname{Out}(E_8) = 1$, $Z(\mathrm{SU}(5))$ is already absorbed in $\mathrm{SU}(5)'$ because the 5 weights of $(\mathbf{10}, \mathbf{5})$ sum identically to `0`, and the outer automorphism of $\mathrm{SU}(5)$ swaps $\mathbf{10} \leftrightarrow \overline{\mathbf{10}}$ giving `0` net chirality). Outside the list sit only: matter localized outside the gauge adjoint (Acharya–Witten), unequal special points (`4 + 2` or `2 + 1`), and turns of order divisible by `3`.
   - **What changes with an axis of order 3?** **The determinant parity obstruction disappears completely:** BOTH order-3 turns ($g^3 = 1$, phases $\pm 1/3$: $h = (0,0,1,1,1)/3$, $x = (0,1,1,1)/3$, and central $\operatorname{diag}(\omega,\omega,\omega) \in Z(\mathrm{SU}(3)) \subset E_6 \times \mathrm{SU}(3)$) AND order-6 turns ($g^3 = -1$ on matter, phases $\pm 1/6$: $h = (0,1,1,1,3)/6$ and $x = (1,1,1,3)/6$, with **zero** extra `5+5-bar` pairs!) immediately allow **exact `3` whole families at a single point**. However, the commuting family gauge group ($\mathrm{SU}(3)_{\text{fam}}$ or $\mathrm{U}(1)$) still carries a cubic anomaly (`+27` for `3 x 27`, `+16` for `3 x 16`, `B2059` / §1(c)) unless completely broken; and on a closed odd history with an order-3 axis, `B2069` already proved that putting the undisturbed state in $\mathrm{SU}(2) \subset \mathrm{SU}(3)$ gives only **one** `27` while open and cannot close.

2. **Q2 (`(d)`: Which numbers of directions can be turned over in 11D, "soundness", & the cited arXiv papers):**
   - **Exact 11D Clifford algebra $\mathrm{Cl}(1, 10)$** (verified in two disjoint $32 \times 32$ bases — real octonion Fano and 5-qubit Pauli with Majorana $B B^* = +I$, Haar err $\le 8.95 \times 10^{-16}$): in 11D M-theory's $\mathrm{Pin}^+$ convention (single spatial reflection $R_1^2 = +1$), turning over $k$ spatial directions squares to $+1$ for **`k = 1, 4, 5, 8, 9`** and to $-1 = (-1)^F$ for **`k = 2, 3, 6, 7, 10`** (confirming `A_HOME.md`; contrast $\mathrm{Pin}^-$ which gives $+1$ for `k = 3, 4, 7, 8`).
   - **In what sense is the theory shown to be "sound" in `arXiv:1908.09916` (Freed & Hopkins)?** Strictly in the sense of **low-energy global parity-anomaly cancellation in 11D supergravity on closed smooth $\mathrm{Pin}^+$ 11-manifolds** with a $w_1$-twisted integral lift of $w_4$ (via 12D $\mathrm{Pin}^+$ bordism, Rarita–Schwinger $\eta$-invariants, and the $C_3$ cubic form) — NOT a non-perturbative UV construction of M-theory. Moreover, smooth $\mathrm{Pin}^+$ itself does **not** forbid turning over `3` directions ($P_3 = R_1 R_2 R_3 \in \mathrm{Pin}^+(11)$ simply squares to $(-1)^F$); what breaks at $k = 3$ is **11D supersymmetry** (order `4` on the 11D gravitino projects out constant supercharges), leaving singular $k = 3$ fixed loci outside the supersymmetric M-theory orbifolds (`k = 1, 4, 5, 8, 9`) where singularity resolution is known.
   - **Literature verification of all four papers (`1102.0285`, `1908.09916`, `1407.6362`, `hep-th/9603095`):** all four checks completed below.

3. **Q3 (Section 2: Can no small algebra beside the space hold five letters under one force?):**
   - **Headline CONFIRMED, with TWO sharp corrections to Section 2's proof and scope:**
     1. `A_HOME.md`'s one-line additivity argument (*"$c$ would have to act as $c \cdot c$, which does not add"*) rules out only a **one-sided left module** of $M_5(\mathbb{C})$ — it does **NOT** rule out Connes' actual framework of a **real associative $*$-algebra bimodule**! Explicitly, $H_F = M_5(\mathbb{C}) \oplus M_5(\mathbb{C})$ with $L(A)(\psi, \tilde\psi) = (A\psi, \overline{A}\tilde\psi)$ and antiunitary $J(\psi, \tilde\psi) = (\tilde\psi^\dagger, \psi^\dagger)$ obeys EVERY real spectral-triple axiom (`J^2 = +1`, `[L(A), R(B)] = 0`, additivity) AND yields $\operatorname{Ad}(U)\psi = U \psi U^T$, where $U = e^{i\theta} I_5$ legally acts as $e^{2i\theta}$.
     2. **The TRUE obstruction (Schur's Lemma):** $\mathbf{5} \otimes \mathbf{5} = \mathbf{10} \oplus \mathbf{15}$ is **irreducible** as an $M_5(\mathbb{C})$-bimodule (rank `25`, Schur commutant dimension `= 1`, min nonzero singular value `9.86`). No bimodule projection can separate the antisymmetric $\mathbf{10}$ from the symmetric $\mathbf{15}$, so any finite associative $*$-algebra holding $\mathbf{10}$ is **forced to drag in `15` unwanted symmetric fermions** (also breaking $\mathrm{SU}(5)^3$ anomaly cancellation: $A(\mathbf{10} \oplus \mathbf{15} \oplus \overline{\mathbf{5}}) = +9 \neq 0$).
     3. **Scope caveat on *"gives three and two a place"*:** Small algebras do not uniquely force `3 + 2` first — **Pati–Salam** $A_F = M_2(\mathbb{H}) \oplus M_4(\mathbb{C})$ ($\mathrm{SU}(4) \times \mathrm{SU}(2)_L \times \mathrm{SU}(2)_R$, Chamseddine–Connes–van Suijlekom `2013`) holds a full 16-state family in pure bifundamentals $(\mathbf{4}, \mathbf{2}, \mathbf{1}) \oplus (\overline{\mathbf{4}}, \mathbf{1}, \mathbf{2})$ without parting into `3 + 2`.

4. **Q4 (One sentence for Weak Place 6 of `docs/THE_ARGUMENT.md`):**
   > **A force in seven dimensions needs something behind it at short lengths, and the two homes one tries first do not take the list as it stands: strings and eleven-dimensional supergravity have no bulk field for line 10, turning three directions breaks their supersymmetry, and a half-turn in $E_8$ never leaves three whole families at one point (even after parting the force, unless an axis of order three or unlike points are brought in); while a small associative algebra beside the space cannot hold five letters under one force without dragging in fifteen unwanted states alongside the ten.**

---

## Q1. Exact Audit of §1(a): $E_8$ Turns, Completeness, & Order-3 / Order-6 Axes

### 1.1 Completeness of the Single-Point $E_8$ List (Unbroken AND Parted Force!)
Both Producer (coordinate roots) and Referee ($8\times 8$ Cartan-matrix BFS) verify the exact `240`-root decomposition of $E_8$:
- Under $\mathrm{SU}(5)_{\text{gauge}} \times \mathrm{SU}(5)'$: `20` gauge roots, `20` centralizer roots ($\mathrm{SU}(5)'$), `5 x 10` of $(\mathbf{10}, \mathbf{5})$, `5 x 10` of $(\overline{\mathbf{10}}, \overline{\mathbf{5}})$, `10 x 5` of $(\overline{\mathbf{5}}, \mathbf{10})$, and `10 x 5` of $(\mathbf{5}, \overline{\mathbf{10}})$.
- **Exact absorption of $Z(\mathrm{SU}(5))$:** Because $\operatorname{Out}(E_8) = 1$, every single turn $g \in E_8$ commuting with $\mathrm{SU}(5)$ is conjugate into the maximal torus of $C_{E_8}(\mathrm{SU}(5))$. The sum of the `5` weights of $(\mathbf{10}, \mathbf{5})$ projected onto $C_{E_8}(\mathrm{SU}(5))$ is identically `(0, 0, 0, 0)` (verified in both coordinate and Cartan bases!), and $\Lambda^2(\text{weights of } (\mathbf{10}, \mathbf{5})) = \text{weights of } (\overline{\mathbf{5}}, \mathbf{10})$ (`10/10` exact). Thus EVERY element of $C_{E_8}(\mathrm{SU}(5))$ — including $Z(\mathrm{SU}(5))$ — satisfies $\sum_{a=1}^5 \phi_a \equiv 0 \pmod 1$ and $\phi(\overline{\mathbf{5}}) = \phi_a + \phi_b$, for all continuous real phases.
- **Outer automorphism of $\mathrm{SU}(5)$ (normalizer outside centralizer):** Swaps $\mathbf{10} \leftrightarrow \overline{\mathbf{10}}$ and $\overline{\mathbf{5}} \leftrightarrow \mathbf{5}$, giving strictly `0` net chirality.
- **STRENGTHENING — Parted force $C_{E_8}(\mathrm{SU}(3) \times \mathrm{SU}(2) \times \mathrm{U}(1)_Y) = \mathrm{U}(1)_Y \times \mathrm{SU}(5)'$:**
  Adding a continuous $\mathrm{U}(1)_Y$ hypercharge phase $y \in \mathbb{R}/\mathbb{Z}$ shifts the `5` SM multiplets inside $(\mathbf{10}, \mathbf{5})$ and $(\overline{\mathbf{5}}, \mathbf{10})$ by $-6 Y y$:
  $$Q: \phi_a - y, \quad u^c: \phi_a + 4y, \quad e^c: \phi_a - 6y, \quad d^c: \phi_a + \phi_b - 2y, \quad L: \phi_a + \phi_b + 3y.$$
  **Continuous 5-line proof that `3` complete SM families remain impossible:** Put $u_a = \phi_a - y$ and $\delta = 5y \pmod 1$, so $Q$ has phases $u_a$, $u^c$ has $u_a + \delta$, and $e^c$ has $u_a - \delta$. To get $n_Q = +3$ from `5` numbers $u_1, \dots, u_5$, at least `3` of them must equal $+1/4$.
  1. If $\delta \equiv 0 \pmod 1$ ($5y \in \mathbb{Z}$), then $\sum u_a = \sum \phi_a - 5y \equiv 0 \pmod 1$ and all phases reduce identically to unbroken $\mathrm{SU}(5)$, forcing `(tens, fivebars) = (3, 1)`.
  2. If $\delta \not\equiv 0 \pmod 1$: the `3` copies with $u_a = 1/4$ shift to $1/4 + \delta \neq 1/4$ in $u^c$. If $\delta \not\equiv 1/2$, at most the remaining `2` entries can land on $1/4$, so $n_u \le 2 < 3$; if $\delta \equiv 1/2$, those `3` entries land on $3/4$ (`-3`), so $n_u \le -3 + 2 = -1 < 3$. QED.
  Confirmed directly on all `240` $E_8$ roots by both Producer (`N = 4, 8, 12, 16, 20, 24`) and Referee (`N = 4, 8`, direct 5-parameter Cartan scan): complete SM families $\in \{-4, -2, -1, 0, 1, 2, 4\}$ — **never `+-3`**.

### 1.2 What Changes With an Axis of Order 3 (and Order 6)

| Turn / Chirality Rule | Subgroup in $E_8$ | Allowed Net Whole Families / Point | Exact 3-Family Witness |
|---|---|---|---|
| Order 2/4 ($g^2 = -1$, $\pm 1/4$) | $\mathrm{SO}(10) \times \mathrm{SU}(4)$ | `0, +-1, +-2, +-4` (`0, +-2, +-4` full) | **NONE** |
| Order 2/4 ($g^2 = -1$, $\pm 1/4$) | $\mathrm{SU}(5) \times \mathrm{SU}(5)'$ | `0, +-1, +-2, +-4` (`(3, 1)` forced) | **NONE** |
| Order 2/4 ($g^2 = -1$, $\pm 1/4$) | **Parted $G_{\text{SM}} \times \mathrm{U}(1)_Y \times \mathrm{SU}(5)'$** | `0, +-1, +-2, +-4` | **NONE** |
| **Order 3 ($g^3 = 1$, $\pm 1/3$)** | $E_6 \times \mathrm{SU}(3)$ | **`0, +-3`** | $\operatorname{diag}(\omega, \omega, \omega) \in Z(\mathrm{SU}(3))$ (`3 x 27`) |
| **Order 3 ($g^3 = 1$, $\pm 1/3$)** | $\mathrm{SO}(10) \times \mathrm{SU}(4)$ | **`0, +-3`** | $x = (0, 1, 1, 1)/3$ (`3 x 16`) |
| **Order 3 ($g^3 = 1$, $\pm 1/3$)** | $\mathrm{SU}(5) \times \mathrm{SU}(5)'$ | **`0, +-3`** | $h = (0, 0, 1, 1, 1)/3$ (`+3` tens, `6-3 = +3` fivebars) |
| **Order 6 ($g^3 = -1$, $\pm 1/6$)** | $\mathrm{SO}(10) \times \mathrm{SU}(4)$ | **`0, +-1, +-2, +-3`** | $x = (1, 1, 1, 3)/6$ (`3 x 16`, `0` tens) |
| **Order 6 ($g^3 = -1$, $\pm 1/6$)** | $\mathrm{SU}(5) \times \mathrm{SU}(5)'$ | **`0, +-1, +-2, +-3`** | $h = (0, 1, 1, 1, 3)/6$ (`+3` tens, `+3` fivebars, **0** anti-fivebars!) |
| **Order 6 ($\sin(2\pi p) \gtrless 0$)** | $\mathrm{SU}(5) \times \mathrm{SU}(5)'$ & $\mathrm{SO}(10)$ | **`0, +-1, +-2, +-3, +-4`** | $h = (0, 0, 2, 2, 2)/6$; $x = (0, 2, 2, 2)/6$ |

**Key caveat on order 3:** While an axis of order 3 completely breaks §1(a)'s determinant obstruction, it does **not** escape §1(c)'s anomaly obstruction (`SU(3)_fam` has cubic anomaly `+27` for `3 x 27` or `+16` for `3 x 16`, matching `B2059`) unless the commuting family force is broken completely; and on a closed odd history with an order-3 axis, `B2069` already proved that putting the undisturbed state in $\mathrm{SU}(2) \subset \mathrm{SU}(3)$ yields only **one** `27` while open and cannot close.

---

## Q2. Exact Audit of §1(d): 11D Reflections, "Soundness", & the Four Cited Papers

### 2.1 Explicit 11D Majorana $\mathrm{Cl}(1, 10)$ Verification
Two completely disjoint $32 \times 32$ matrix constructions of $\mathrm{Cl}(1, 10)$ ($\eta = \operatorname{diag}(-1, +1, \dots, +1)$, real Majorana representation verified explicitly via octonion Fano construction AND 5-qubit Pauli construction with $B B^* = +I$, Haar scrambling err $\le 8.95 \times 10^{-16}$) confirm:
- **$\mathrm{Pin}^+$ (11D M-theory convention, single spatial reflection $R_1^2 = +1$):**
  $$P_k^2 = (\gamma_1 \cdots \gamma_k)^2 = (-1)^{k(k-1)/2} = \begin{cases} +1 & k \in \{1, 4, 5, 8, 9\} \quad (\text{M9, K3, OM5, } T^8/\mathbb{Z}_2\text{, OM1}), \\ -1 & k \in \{2, 3, 6, 7, 10\} \quad (\text{order } 4 \text{ on Majorana spinors}). \end{cases}$$
- **$\mathrm{Pin}^-$ contrast ($R_1^2 = -1$):** gives $P_k^2 = +1$ for $k \in \{3, 4, 7, 8\}$ — opposite parity! M-theory selects $\mathrm{Pin}^+$ (Wick rotation of real 11D Lorentzian spatial reflection $R_1 = \gamma_1$ with $\gamma_1^2 = +1$).

### 2.2 In What Sense Is 11D M-Theory Shown to Be "Sound"? (And Audit of All Four Cited Papers)
1. **`arXiv:1908.09916` (Daniel S. Freed & Michael J. Hopkins, *Consistency of M-Theory on nonorientable manifolds*):**
   - **Sense of "sound":** Freed and Hopkins prove **absence of the global parity anomaly in the low-energy effective field theory approximation (11D supergravity)** on **closed smooth $\mathrm{Pin}^+$ 11-manifolds** equipped with a $w_1$-twisted integral lift of $w_4$ (encoding $G_4$ flux quantization), by computing the 12D $\mathrm{Pin}^+$ bordism group, Rarita–Schwinger $\eta$-invariants, and the $C_3$ Chern–Simons cubic form.
   - **Critical refinement to `A_HOME.md` §1(d):** Freed–Hopkins is a **low-energy global anomaly-cancellation theorem on smooth $\mathrm{Pin}^+$ manifolds**, not a UV construction of M-theory. Moreover, turning over **$k = 3$ directions is NOT forbidden by $\mathrm{Pin}^+$ itself**: $P_3 = R_1 R_2 R_3$ lies inside $\mathrm{Pin}^+(11)$ and simply satisfies $P_3^2 = -1 = (-1)^F$. What actually breaks at $k = 3$ is **11D supersymmetry** (order `4` on the 11D gravitino projects out constant supercharges because 11D gravity has no internal $E_8$ phase to absorb the $-1$), leaving singular $k = 3$ fixed planes without the supersymmetric M-theory orbifold resolution established for $k \in \{1, 4, 5, 8, 9\}$.
2. **`arXiv:1102.0285` (Christoph Lüdeling, *Seven-Dimensional Super-Yang–Mills Theory in $\mathcal{N}=1$ Superfields*):**
   - **Check requested by `A_HOME.md` (*"no matter beside the forces' own"*): CONFIRMED.** Minimal rigid supersymmetry in 7D has **16 real supercharges** (4D $\mathcal{N}=4$). Unlike 5D/6D theories (which have 8 supercharges and admit matter hypermultiplets), 7D–10D rigid supersymmetric gauge theories contain **only the adjoint vector multiplet** (1 vector superfield + 3 adjoint chiral superfields in 4D $\mathcal{N}=1$ language: gauge boson, 3 real adjoint scalars, symplectic-Majorana gaugino) and **no separate bulk matter multiplets**.
3. **`arXiv:1407.6362` (Michael Blaszczyk, Stefan Groot Nibbelink, Orestis Loukas, Saúl Ramos-Sánchez, *Non-supersymmetric heterotic model building*):**
   - **CONFIRMED.** Studies orbifold and smooth Calabi–Yau compactifications of the 10D non-supersymmetric, tachyon-free $\mathrm{SO}(16) \times \mathrm{SO}(16)$ heterotic string (Dixon–Harvey `1986`, built from $E_8 \times E_8$ by a $(-1)^F$-type orbifold sign; gauge bosons without superpartners, left-handed spinors in $(\mathbf{128},1)\oplus(1,\mathbf{128})$ and right-handed fermions in $(\mathbf{16},\mathbf{16})$). They construct 4D 3-generation SM-like models, though without supersymmetry non-zero 1-loop cosmological constants / dilaton tadpoles and stability remain open.
4. **`hep-th/9603095` (Fedele Lizzi, Gianpiero Mangano, Gennaro Miele, Giuseppe Sparano, *Constraints on Unified Gauge Theories from Noncommutative Geometry*):**
   - **Check requested by `A_HOME.md` (*"exact words of the last"*): CONFIRMED.** Proves that standard simple GUT groups ($\mathrm{SU}(5)$, $\mathrm{SO}(10)$) are incompatible with Connes–Lott noncommutative geometry (with real structure and Poincaré duality) because fermions in non-fundamental representations like $\mathbf{10}$ cannot be fitted without enlarging the fermion content (dragging in extra particles) or dropping standard associativity.

---

## Q3. Exact Audit of Section 2: Small Algebras Beside the Space

### 3.1 Nuance Caught in `A_HOME.md`'s One-Line Proof vs. the True Bimodule Theorem
`A_HOME.md` §2 writes: *"Five by five matrices act on a letter. On a product of two they do not: a number $c$ would have to act as $c\, c$, and that does not add."*
- **Hostile check:** That one-line proof rules out only a **one-sided left module** of $M_5(\mathbb{C})$. In Connes' real spectral triple, $A_F$ is a **real** associative $*$-algebra acting from BOTH sides via left action $L(A)$ and commuting right action $R(B) = J L(B^\dagger) J^{-1}$.
- **Explicit counterexample to the one-line proof (verified in both Producer and Referee):** On $H_F = M_5(\mathbb{C}) \oplus M_5(\mathbb{C})$, set $L(A)(\psi, \tilde\psi) = (A\psi, \overline{A}\tilde\psi)$ and antiunitary $J(\psi, \tilde\psi) = (\tilde\psi^\dagger, \psi^\dagger)$, giving $R(B)(\psi, \tilde\psi) = (\psi \overline{B}, \tilde\psi B)$. This satisfies **every** Connes real spectral-triple bimodule axiom (`J^2 = +1`, `[L(A), R(B)] = 0`, right anti-homomorphism, full $\mathbb{R}$-additivity of $L$ and $R$), AND its gauge lift $\operatorname{Ad}(U) = L(U) R(U^\dagger)$ acts as:
  $$\operatorname{Ad}(U)\psi = U\,\psi\,U^T \qquad \text{(giving } e^{2i\theta}\psi \text{ for } U = e^{i\theta} I_5\text{ without breaking additivity!)}$$
- **Why Section 2's HEADLINE STILL HOLDS (True Irreducibility Obstruction):**
  As an $M_5(\mathbb{C})$-bimodule, $M_5(\mathbb{C}) = \mathbf{5} \otimes \mathbf{5} = \mathbf{10} \oplus \mathbf{15}$ is **irreducible**:
  - Producer: the bimodule generated by any antisymmetric $\mathbf{10}$ has exact rank **`25`** (`sym_leak = 1.5881`).
  - Referee (Schur's Lemma): the commutant of $\{L(A), R(B)\}$ in $\operatorname{End}(\mathbb{C}^{25})$ has exact dimension **`1`** (smallest nonzero singular value `9.86`).
  Therefore, no finite associative $*$-algebra bimodule can isolate the antisymmetric $\mathbf{10}$ without dragging in the symmetric **$\mathbf{15}$** alongside it — adding `15` unwanted fermions and breaking $\mathrm{SU}(5)^3$ anomaly cancellation ($A(\mathbf{10} \oplus \mathbf{15} \oplus \overline{\mathbf{5}}) = 1 + 9 - 1 = +9 \neq 0$). *(By contrast, $\mathrm{Cl}(10) \cong M_{32}(\mathbb{C})$ holds $\Lambda^\bullet(\mathbb{C}^5)$ as a module, but its unitary group is $\mathrm{U}(32)$, not one $\mathrm{SU}(5)$ or $\mathrm{Spin}(10)$ force.)*

### 3.2 Scope Caveat on *"Gives Three and Two a Place"*
Section 2 remarks that taking the family after the parting is *"the only thing on this page that gives three and two a place."* That slightly overstates what finite associative algebras force: **Pati–Salam** $A_F = M_2(\mathbb{H}) \oplus M_4(\mathbb{C})$ ($\mathrm{SU}(4) \times \mathrm{SU}(2)_L \times \mathrm{SU}(2)_R$, Chamseddine–Connes–van Suijlekom `2013`) is also a small finite associative $*$-algebra that holds a complete 16-state family in pure bifundamentals $(\mathbf{4}, \mathbf{2}, \mathbf{1}) \oplus (\overline{\mathbf{4}}, \mathbf{1}, \mathbf{2})$ **without** parting into `3 + 2`. Thus small associative algebras refuse *one simple force* $\mathrm{SU}(5)$, not every unified force larger than `3 + 2`.

---

## Q4. One Sentence for Weak Place 6 of `docs/THE_ARGUMENT.md`

> **A force in seven dimensions needs something behind it at short lengths, and the two homes one tries first do not take the list as it stands: strings and eleven-dimensional supergravity have no bulk field for line 10, turning three directions breaks their supersymmetry, and a half-turn in $E_8$ never leaves three whole families at one point (even after parting the force, unless an axis of order three or unlike points are brought in); while a small associative algebra beside the space cannot hold five letters under one force without dragging in fifteen unwanted states alongside the ten.**
