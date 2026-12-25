# M139 Hostile Referee Report — SM Seat's `ONE_ALGEBRA.md` (`sm/banking @ a815b66da`, `P-918`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Pre-registration:** [`EXPECT_M139.md`](./EXPECT_M139.md) committed prior to fetching/opening `ONE_ALGEBRA.md` at `a1deaab70` (`sha256: 71256b72359180b7672d1fdb5c4774592d66019d713d6012dc60a1f3bc170c2e`).
- **Independent verifier:** [`m139_audit.py`](./m139_audit.py) and raw output [`m139_audit_run.txt`](./m139_audit_run.txt) (zero `main`/SM/builder code or data imported).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

---

## Executive Verdict (All Three Questions of `M139`)

### 1. Is it the same field, with the same equation, on every closed odd history?
- **YES — EXACTLY THE SAME FIELD AND EQUATION ON EVERY CLOSED ODD HISTORY, EVEN WITH ARBITRARY NON-ABELIAN $SU(5)$ GAUGE FIELDS (`m139_audit.py` `[M139-1]`):**
  - State for state: $S_{4, L} \otimes \Lambda^{\text{even}}(T^*N_{\mathbb{C}} \oplus \mathbb{C}^5) = (S_{4,L} \otimes \Omega^{\text{even}} \otimes \mathbf{16}) \oplus (S_{4,L} \otimes \Omega^{\text{odd}} \otimes \overline{\mathbf{16}})$ (`128` 4D Weyl states = `256` complex components), which is the exact 4D charge conjugate on the second summand ($\psi_2 = C_4 \star_5 \psi_R^*$) of `B2071`'s $(S_{4,L} \otimes \Omega^{\text{even}} \otimes \mathbf{16}) \oplus (S_{4,R} \otimes \Omega^{\text{odd}} \otimes \mathbf{16})$.
  - Equation for equation: with a random **non-abelian** $SU(5)$ gauge field $A = (A_1, A_2, A_3) \in \mathfrak{su}(5)^3$ and wavevector $k \in \mathbb{R}^3$, verified:
    - Exact Majorana-Weyl symmetry of the paired operator $M(k) = (I_8 \otimes W_{\text{top},5})(d_A + d_A^*)$: **`|M(k)^T - M(-k)| = 4.44e-16`** (the two minus signs from $e_a - e_a^*$ and $A_a \in \mathfrak{su}(5)$ cancel!).
    - Exact intertwining with `B2071`'s covariant Dirac–Kähler operator (`|U D_odd(k) U^T - D_even(-k)^*| = 4.44e-16`), exact KK mass-spectrum match (`max |sv(B2071) - sv(ONE_ALGEBRA)| = 8.88e-15`), and exact flat-bundle $V_T \in SU(5)$ intertwining (`|W_eo Lambda^odd(V_T) W_eo^T - Lambda^even(V_T)^*| = 4.26e-15`).
  - **One structural caveat on the equation:** `D_A = d_A + d_A^*` maps $\Lambda^{\text{even}}(T^*N_{\mathbb{C}} \oplus \mathbb{C}^5)$ **strictly outside itself** into $\Lambda^{\text{odd}}$ (`|D_A|_{even->even}| = 0.00e+00`), so writing the wave equation **still breaks `3 + 5` completely apart** (acting with $d_A + d_A^*$ and metric inner product ONLY on the real `3`, and contracting ONLY the complex `5` via $\wedge_5$).

### 2. The count (`14 -> 12` claimed): saving, or four things in one coat? Real + complex in one algebra?
- **`12` IS RULED OUT UNCONDITIONALLY; THE STRICT COUNT IS `14` (ZERO SAVING — AT MOST `13` GENEROUSLY):**
  1. **Claimed saving #1 (*"two rules about even and odd become one"*) is `0` SAVED — a `2`-for-`2` variable relabelling (`[M139-1]`):**
     - Starting from $S_4 \otimes \Omega^*(N) \otimes \Lambda^*(\mathbb{C}^5)$ (`dim 1024`), `B2071` applies **two** independent $\mathbb{Z}_2$ projections: (i) $\gamma_5 (-1)^p = +1$ (hand = form parity), (ii) $(-1)^q = +1$ (even half of `5`).
     - `ONE_ALGEBRA` **STILL** applies **two** independent $\mathbb{Z}_2$ projections: (i) **$\gamma_5 = +1$ (*"all of one hand"*)**, and (ii) **$(-1)^{p+q} = +1$ (*"the even half of $3+5$"*)**!
     - Verified directly: dropping *"all of one hand"* leaves `dim 512` with net 4D chirality `0.0` (vector-like $16_L + 16_R$); dropping *"the even half"* leaves `dim 512` with zero-mode `16_L - 16bar_L = 0.0` (vector-like $16_L + \overline{16}_L$).
     - The SM seat's count of `12` **omits `"all of one hand"`** (Row 4 has a 4D Dirac spinor, not a chiral Weyl spinor!). Rewriting a right-handed $\mathbf{16}$ as a left-handed $\overline{\mathbf{16}}$ is a change of variables, not a removed binary choice — immediately restoring **`12 -> 13`**.
  2. **Claimed saving #2 (*"two exterior algebras become one"*) — real directions + complex places IS charged (`13 -> 14` strictly):**
     - Putting real $T^*N$ (real metric, $O(3)$, differential $d_A + d_A^*$) and complex $\mathbb{C}^5$ ($SU(5)$, zero derivatives, complex top form $\wedge_5$) into one algebra $\Lambda^*(T^*N_{\mathbb{C}} \oplus \mathbb{C}^5)$ requires complexifying $T^*N$ and gluing two heterogeneous spaces with **no shared symmetry** — only to tear `3 + 5` right back apart in the wave equation (`|D_A|_{even->even}| = 0.00e+00`).
     - **Count verdict:** **`14`** strictly (same four choices in a cleaner, manifestly 4D-Weyl coat: `all of one hand`, `even half of 3+5`, `exterior algebra`, `gluing real 3 + complex 5` / split operator). Only if one refuses to charge for gluing real `3` to complex `5` and credits applying $\Lambda^*$ once does it drop by `1` to **`13`** — **never `12`**.

### 3. "It works because the number of places is odd." Is it so?
- **YES — VERIFIED ACROSS `N = 1..8` (`m139_audit.py` `[M139-2]`):**
  - For every **odd** $N \in \{1, 3, 5, 7\}$, $\Lambda^{\text{even}}(\mathbb{C}^N) \wedge \Lambda^{\text{odd}}(\mathbb{C}^N) \to \Lambda^N(\mathbb{C}^N)$ is non-degenerate (`|W_eo| = 1, 2, 4, 8`) and strictly **symmetric (`+1`)**; for every **even** $N \in \{2, 4, 6, 8\}$, it is **identically zero (`0.0000`)** because $\overline{\Lambda^{\text{even}}} \cong \Lambda^{\text{even}}$, leaving the field with no $SU(N)$-invariant wave equation!
- **Three sharp qualifications to keep beside it:**
  1. **Also requires $\det = +1$ ($SU(N)$, NOT $U(N)$):** Verified `SU(N)` invariance `<= 5.80e-15`, whereas a $U(N)$ phase $\det = e^{1.23 i}$ breaks the pairing by **`1.1539`** for every $N = 1..8$.
  2. **Also requires 4D Weyl conjugation ($\overline{S_{4,R}} \cong S_{4,L}$):** In 6D, where Weyl spinors are self-conjugate, you could not rewrite the right-handed half as left-handed.
  3. **Works for *every* odd $N$ (and is 4D $SU(N)^3$-anomaly-free for *every* odd $N \ge 5$):** Verified 4D $SU(N)^3$ cubic anomaly of $\Lambda^{\text{even}}(\mathbb{C}^N)$ is `-1.00` at $N = 3$ (anomalous) and `0` (`<= 6.51e-14`) at $N = 5, 7$ (and every odd $N \ge 5$), so oddness is necessary but does not single out `5`.
