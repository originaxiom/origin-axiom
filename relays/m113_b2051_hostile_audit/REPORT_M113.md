# M113 — Hostile Referee Audit & Independent Second Computation of `B2051` (The Anomaly Test)

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Card:** `M113` (`origin/main` @ `030e1bc3b`, P-892)  
**Target Audited:** `B2051` (`030e1bc3b:frontier/B2051_.../FINDINGS.md`), plus `main`'s correction on $\widetilde E_+ \oplus \widetilde E_-$ on $M/T$.  
**Pre-Registration:** [`EXPECT_M113.md`](./EXPECT_M113.md) committed first at `7b4c1b460` (`sha256: fb81ba1ff03ffad0dc50436eacb759f0e53801fa80853facfab322626f446d5f`) prior to opening `B2051`.  
**Independent Verifier:** [`m113_audit.py`](./m113_audit.py) / [`m113_audit_run.txt`](./m113_audit_run.txt) (ZERO `main`/`B2051` scripts or `.npz` files imported; uses our own `a2_level8_complete.py` + from-scratch root systems for $G_2, F_4, E_6, E_7, E_8$).

---

## 1. Executive Verdict

**VERDICT: `B2051`'s CORE RESULTS STAND (Item 0, Section 1, Section 2 for connected $H^0$ off walls, Section 3 exceptional table, and the 2x-`16` adjoint remark all independently reproduced and confirmed), with 3 sharp referee qualifications on Section 2's scope, the input ledger, and the parity of `16`s.**

---

## 2. Point-by-Point Hostile Audit

### Item 0 — `main`'s Correction on $\widetilde E_+ \oplus \widetilde E_-$ on $M/T$
- **CONFIRMED (`main` is right; we retract our `M112` "vector-like" conclusion for $\widetilde E_+ \oplus \widetilde E_-$):**
  - On $M/T$, $\widetilde E_+ = (E, +X)$ and $\widetilde E_- = (E, -X)$ are **non-isomorphic** irreducible representations of $\Gamma_{\mathrm{Gies}}$, and $C \bar X C^{-1} = -X$ gives $\overline{\widetilde E_+} \cong \widetilde E_-$.
  - Verified directly in [`m113_audit.py`](./m113_audit.py): $J_{\text{tot}} = \begin{pmatrix} 0 & C \\ C & 0 \end{pmatrix}$ satisfies $J_{\text{tot}}^* J_{\text{tot}} = -I$ (`0.00e+00`) and $J_{\text{tot}} \overline{X_{\text{tot}}} J_{\text{tot}}^{-1} = +X_{\text{tot}}$ (`0.00e+00`), and the unbroken $U(1)$ commuting with both $X_{\text{tot}}$ and $\mathcal{C}_7$ (`0.00e+00`) is $\mathrm{diag}(e^{+i\theta}, e^{-i\theta})$.
  - Thus $\widetilde E_+$ (charge $+1$, hand $R$) and $\widetilde E_-$ (charge $-1$, hand $L$) form a genuine conjugate pair on $M/T$, reducing under $\mathcal{C}_7$ to **1 chiral 4D Weyl fermion of $U(1)$ charge $-1$** (the exact mechanism behind $\mathrm{Spin}(11) \to \mathrm{Spin}(10)$ for `1 x 19` in $E_8$!).

### Item 1 — Section 1 (Linking Formula & Two Protected Waves)
- **CONFIRMED (100% exact across all tested pairs):**
  - Direct tensor-product verification of $S(E \otimes F^*) = K(W_E, U_F) - K(W_F, U_E)$ across **`594`** ordered pairs from our own `24` protected Level-8 bundles + trivial `1 x 1` (checking walls across **all** $E_c \otimes \overline{F_{-c}}$ blocks including $c = \pm i$, matching `B2051`'s *"in any block"*): **`594 / 594` walls match**, **`425 / 425` open $S$ values exact**.
  - Protected-vs-protected open pairs: **`382 / 382` have $S(E \otimes F^*) = 0$** identically.
  - Independent verification of $R$-symmetry ($R b_0 R^{-1} = b_0^{-1} a^2 b_0^{-1} a^{-1} b_0 a$, exact word `BaaBAba`) and its $c = -1$ consequence: **`24 / 24` protected bundles have balanced $U$-subspace signs at every meridian angle**, forcing $K(W, U) = 0$.
  - Independent verification of `1 x 19` (`1 x H8s1_7_2`): $\det(a) = \det(b_0) = \det(X) = 1.0000$; hands $(-S/2)$ on $SU(4)$ reps are **`4: -1.0`, `6: 0.0`, `10: 0.0`, `15+1: 0.0`** (all `nz = 0`); and `6` has **`dim = 1` invariant on $M$** (with $X$-eigenvalue **`-1.0000`**), giving **`dim = 0` invariants on $M/T$** — directly confirming $\mathrm{Spin}(11)$ on $M$ vs $\mathrm{Spin}(10)$ on $M/T$.

### Item 2 — Section 2 (Classical Groups Theorem on $SU(N), SO(N), Sp(N)$)
- **THEOREM AS STATED HOLDS (for connected $H^0$, off walls):**
  - The $SU(N)$ shift trick (since $\sum n_i n_j I_{ij}(t_i - t_j)^3$ is shift-invariant, vanishing on $\sum n_i t_i = 0$ is equivalent to vanishing on all of $\mathbb{R}^k$), the $SO/Sp$ $t_i^2 t_j, t_i t_j^2$ elimination of $I_\pm$, the $8B+C=0, 2B+C=0 \implies B=C=0$ elimination, the $2 n_i$ determinant for $SU(n_i)^2 t_i$ ($n_i \ge 2$; direct $B = I_{\text{sym}} = 0$ for $n_i = 1$), and $m_a > 1$ via $SO(m_a)^2 t_i$ / $Sp(m_a)^2 t_i$ (including $SO(2) \cong U(1)$) are all algebraically airtight.
- **THREE HOSTILE REFEREE QUALIFICATIONS:**
  1. **Disconnected centralizer $\pi_0(Z_{SO(N)}(\rho))$ loophole ($m_a = 1$):** If $SO(N)$ has $\ge 3$ self-dual $m_a = 1$ pieces $W_1, W_2, W_3$ with $I(V_1 \otimes W_1) = +k$, $I(V_1 \otimes W_2) = -k$, $I(V_1 \otimes W_3) = 0$ ($C = 0$), the spectrum is vector-like under the **connected** group $H^0 = U(n_1)$ (as `B2051` carefully states!), **but** the discrete gauge element $g_{13} = \mathrm{diag}(-1\text{ on }W_1, +1\text{ on }W_2, -1\text{ on }W_3) \in Z_{SO(N)}(\rho)$ assigns opposite $\mathbb{Z}_2$ gauge charges to the right-handed and left-handed $n_1$'s (anomalous via Ibáñez–Ross for odd $k$, **discrete-anomaly-free AND mass-forbidding for even $k$**!).
  2. **Witten global $SU(2)$ anomaly:** Perturbative anomalies already force $I = 0$ on all chiral pieces and $I(W_a \otimes W_b) = 0$ on self-dual pieces, so no $SU(2)$ doublet escapes with net hand off walls.
  3. **Walls (`n_zero > 0`):** The theorem genuinely requires *"and no wall"* — at a wall, `T-MIRRORS-INDEX` does not apply and continuous spectrum enters.

### Item 3 — Section 3 (Exceptional Table from Independent Root Systems)
Independently constructed $G_2$ (`12` roots), $F_4$ (`48`), $E_6$ (`72`), $E_7$ (`126`), $E_8$ (`240`) from scratch in [`m113_audit.py`](./m113_audit.py):

| $G$ | Regular $SU(4)$ Centralizer $H$ | Partner of `4` | Chiral in $H$? | Grav `\|sum w\|` | Cubic `max\|T_abc\|` | Consistent? |
|---|---|---:|:---:|---:|---:|:---:|
| $G_2$ | (no $SU(4)$) | — | — | — | — | — |
| $F_4$ (long & short $A_3$) | $SU(2)$ (`2` roots) | vector-like (`4+4_bar`) | **No** | — | — | — |
| $E_6$ | $SU(2) \times SU(2) \times U(1)$ (`4` roots) | `4` | **Yes** | `0.00e+00` | `8.66e-01` | **No (anomalous)** |
| $E_7$ | $SU(4) \times SU(2)$ (`14` roots) | `8` | **Yes** | `3.57e-16` | `1.00e+00` | **No (anomalous)** |
| **$E_8$** | **$\mathrm{Spin}(10)$ (`40` roots)** | **`16`** | **Yes** | **`4.58e-16`** | **`2.22e-16`** | **YES (anomaly-free!)** |

- **First wave `2 x 0` in $E_8$:** Regular $SU(2)$ has centralizer $E_7$ (`126` roots) and doublet partner $\mathbf{56}$. The two order-4 lifts $g \in E_7$ with $g^2 = -1$ on $\mathbf{56}$ leave $SU(8)$ with $\mathbf{28}$ (cubic $A = 4 \neq 0$, anomalous) and $E_6 \times U(1)$ with $\mathbf{27} + \mathbf{1}$ (grav $= 28 \neq 0$, anomalous) — **exact match with `B2051`**.
- **Alternative embeddings:** Because `1 x 19` has net hand `0` on `6`, `10`, and `15`, any embedding of $SU(4)$ factoring through $SO(6)$ vector (`6`) or adjoint (`15`) without spinor (`4`/`4_bar`) blocks automatically has **zero** net chirality; other non-regular / higher-index embeddings are properly noted as untested under *"Not claimed"*.

### Item 4 — Audit of *"What Is Put In"* (Uncounted Inputs)
`B2051` lists 4 inputs, but **3 additional premises** are used without being counted in items 1–4:
1. **No-wall restriction (`n_zero = 0`)** (required for `T-MIRRORS-INDEX` and Section 2).
2. **Normalizable / vanishing cusp-boundary gauge fields** (mentioned only in *"Not claimed"*, needed so the 4D gauge sector is well-defined on the finite-volume cusp without cusp-end edge modes).
3. **Unconstrained complex 7D adjoint fermion** (or doubled symplectic-Majorana adjoint) rather than a single real 7D adjoint field (which does not exist in 7D, see Item 5).

### Item 5 — Adjoint Field Holding $\mathbf{16}$ Twice With the Same Hand
- **CONFIRMED AND SHARPENED:** Because $\mathbf{248}$ is real ($\nu_2 = +1$) and 7D spinors are symplectic ($B_7^* B_7 = -I_8$), no single-copy 7D symplectic-Majorana reality condition exists on an adjoint 7D fermion in $E_8$.
- Consequently, a single complex 7D adjoint fermion fills BOTH $(\mathbf{4}, \mathbf{16})$ (one Right-handed $\mathbf{16}$ = one Left-handed $\overline{\mathbf{16}}$) AND $(\bar{\mathbf{4}}, \overline{\mathbf{16}})$ (one Left-handed $\overline{\mathbf{16}}$) independently $\implies$ **TWO $\mathbf{16}$'s with the SAME hand**.
- **Sharpening:** Even a **7D symplectic-Majorana doubled adjoint** ($\mathbf{248} \oplus \mathbf{248}$ with $\epsilon_{ab}$) halves `4 -> 2` copies of $\mathbf{16}$ — **still TWO $\mathbf{16}$'s with the same hand!** Thus a 7D adjoint fermion in $E_8$ on `1 x 19` **always yields an even number of $\mathbf{16}$'s (minimum `2`, never `1` and never `3`)**.

---

## 3. Files Delivered

- [`EXPECT_M113.md`](./EXPECT_M113.md) (committed first at `7b4c1b460`)
- [`m113_audit.py`](./m113_audit.py) & [`m113_audit_run.txt`](./m113_audit_run.txt) — independent verification of Items 0, 1, 3, and 5
- [`REPORT_M113.md`](./REPORT_M113.md) — this report (`0 of 19`, `ZERO_NON_RELAY_DIFFS`)
