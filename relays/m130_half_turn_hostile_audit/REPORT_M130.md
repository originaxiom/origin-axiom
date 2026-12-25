# M130 Hostile Referee Report — SM Seat's `THE_HALF_TURN.md` (`sm/banking @ f03eeada3`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Pre-registration:** [`EXPECT_M130.md`](./EXPECT_M130.md) committed prior to fetching/opening `THE_HALF_TURN.md` at `1beee2c30` (`sha256: 32fefded8132d9713d2c0d04e9a7101fae0a402373ef890c19c9e6044590cefe`).
- **Independent verifier:** [`m130_audit.py`](./m130_audit.py) and raw output [`m130_audit_run.txt`](./m130_audit_run.txt) (zero `main`/SM code imported).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `P-905` untouched; `ZERO_NON_RELAY_DIFFS`.

---

## Executive Verdict (All Four Questions of `M130`)

### 1. May a closed run be read up to a move ($h$) that only the states do not see?
- **Algebraic premise verified (`m130_audit.py` `[1.1]`):** $k = a b - b a$ indeed conjugates $(a, b) \mapsto (a^{-1}, b^{-1})$ in $\mathrm{SL}(2, \mathbb{C})$ whenever $\operatorname{tr}[a, b] \neq 2$ (`max_err = 6.42e-15` across 50 random pairs).
- **Geometric catch — NO, NOT AS A FREE EQUIVALENCE:** Reading a closed run "up to $h$" is **not** modding out a redundancy; it is taking a **codimension-2 $\mathbb{Z}_2$ orbifold quotient** $N_{\text{closed}} \to N_{\text{closed}} / \langle h \rangle$ (replacing the punctured torus fibre $T^2 \setminus \{0\}$ by the 2-orbifold $S^2(2, 2, 2, \infty)$ and introducing **three 1D singular half-turn lines** running through the entire 3-space — turning `Pbca` [no axes] into `Ibca` [three singular lines], and turning `P a -3` into `Ia-3`). Because $h$ acts non-trivially on the 3-space itself (with codimension-2 fixed locus), dividing by $h$ changes the topology and requires specifying orbifold boundary/twisted-sector conditions along the three singular lines. (§5 rightly counts this as a new choice.)

### 2. Does $h$ (4 swaps) have the same sign on both halves of $\Lambda^*(\mathbb{C}^5)$? Is `main` right?
- **YES — `MAIN` IS 100% RIGHT (`m130_audit.py` `[2.1]`–`[2.2]`):**
  - $h = S^2 = (L P L^{-1} P L)^2 = -I_2$ contains **4 swaps**. Carrying the moves *exactly* (`B2063`) multiplies each swap by $i M$ ($M = +1$ on $\mathbf{16} = \Lambda^{\text{even}}$, $-1$ on $\overline{\mathbf{16}} = \Lambda^{\text{odd}}$), so 4 swaps give $(i M)^4 = +I_{32}$ — the **same** sign on both halves!
  - Meanwhile, the Weil action of $h$ (`j -> -j` on $\mathbb{C}^5 = L^2(\mathbb{F}_5)$) has eigenvalues **`(+1, +1, +1, -1, -1)`** ($\det = +1$, exact $P_{3+2} \in SU(5)$).
  - Exhaustive check of all 4 ways of §3 with $P_{3+2} = \operatorname{diag}(+1,+1,+1,-1,-1)$ (`[2.2]`):
    - `h_odd = +1, hand_odd = +1` (moves' own $h$): `Q_L + Q^c_L + L_L + L^c_L` $\implies$ **zero net hand (vector-like)**.
    - `h_odd = +1, hand_odd = -1` (moves' own $h$): `2*(Q_L + L_L)` (no singlets) $\implies$ **anomalous**.
    - `h_odd = -1, hand_odd = +1`: `Q_L + L_L + d_L + u_L + e_L + nu_L` $\implies$ **anomalous**.
    - **`h_odd = -1, hand_odd = -1` (the fourth way):** `Q_L + L_L + u^c_L + d^c_L + e^c_L + nu^c_L` $\implies$ **1 whole chiral generation**.
  - Thus the fourth way **cannot** come from the moves' own action of $h$: it **requires an extra sign $M = (-1)^{\text{deg}}$ between the two halves** (equivalently replacing $P_{3+2} \in SU(5)$ by $-P_{3+2} = \operatorname{diag}(-1,-1,-1,+1,+1) \in U(5) \setminus SU(5)$, which has **$\det = -1$**!). That is **one choice more than §5 counts** — moving §5's count from `15` back to **`16`** (no net saving over `B2065`).

### 3. Section 4: "if matter says which of the three it belongs to" vs "matter carries a direction"
- **MATHEMATICALLY IDENTICAL PERMUTATION REPRESENTATION (`m130_audit.py` `[3.1]`):**
  - The three interior fixed points of $h$ on $T^2 \setminus \{0\}$ are literally the three non-zero 2-torsion points $\{(1/2, 0), (0, 1/2), (1/2, 1/2)\}$.
  - $\mathrm{GL}(2, \mathbb{Z})$ permutes them by the **exact same $S_3$ action** (`LP`: `[3]`, `LLP`: `[1, 2]`, `F^3`: `[1, 1, 1]`) as the three parities $(\chi_a, \chi_b, \chi_{ab})$ and the three crystal directions $(x, y, z)$ (`TN^3`).
  - Putting matter on the three half-turn lines (*"saying which of the three it belongs to"*) is thus a **geometric rephrasing** of *"matter carries a direction"* (putting in the same 3-component permutation representation $\mathbb{C}^3 = \mathbf{1} \oplus \mathbf{2}$, or brane-localized 5D matter on three codimension-2 orbifold lines — a stronger QFT assumption than bulk 7D matter).

### 4. Anything along the three lines that anomalies in four dimensions do not show
Four concrete 5D/7D/discrete issues along the three codimension-2 half-turn lines ($\mathbb{R}^{1,3} \times S^1$, transverse $\mathbb{C}/\mathbb{Z}_2$) that 4D perturbative anomalies do **not** see (`m130_audit.py` `[4.1]`):
1. **$\det(-P_{3+2}) = -1 \notin SU(5)$ (non-$SU(5)$ twist):** Implementing the fourth way as an orbifold twist by $h$ along the 3 lines requires a $\mathbb{Z}_2$ element **outside $SU(5)$** (specifically $M = (-1)^{\text{deg}} \leftrightarrow \operatorname{diag}(-1,-1,-1,+1,+1)$, a $B-L$-like / $\det = -1$ generator in $U(5) \setminus SU(5)$).
2. **Non-trivial mod-16 discrete $\mathbb{Z}_2(M)$–gravity anomaly:** On the surviving 16 left-handed states, the extra sign $M = (-1)^{\text{deg}}$ acts as $-1$ on **`8` Weyl fermions** ($u^c, d^c, e^c, \nu^c$). While $8 \equiv 0 \pmod 2$ (and mixed $\mathbb{Z}_2(M)$–$SU(3)^2$ has $1 + 1 = 2 \equiv 0 \pmod 2$, $\mathbb{Z}_2(M)$–$SU(2)^2 = 0$), **`8 != 0 mod 16`** — signalling a non-trivial $\mathbb{Z}_{16}$ ($\mathrm{Pin}^+$ / Dai–Freed) discrete phase when $h$ is gauged on non-orientable 4-manifolds (the 3-generation case $3 \times 8 = 24 \equiv 8 \pmod{16}$ also fails mod 16!).
3. **Non-real 5D $SU(3)$ representation on the 5D fixed lines:** In 5D along each codimension-2 fixed line $\mathbb{R}^{1,3} \times S^1$ (where 5D Dirac spinors are non-chiral, so odd-degree states do not conjugate!), the 16 kept states sit in $Q(3,2) \oplus d(3,1) \oplus u(3,1) \oplus \dots = \mathbf{4 \times 3 \oplus 0 \times \bar{3}}$ of $SU(3)$ — a non-real 5D representation that generates a non-zero 5D $SU(3)^3$ Chern–Simons term on the fixed lines (unlike a vector-like 5D pair).
4. **Broken 7D bulk reality ($\mathcal{C}_7$ incompatible):** As §3 notes, dropping Row 5 ($\mathcal{C}_7 \Psi = \Psi$) is mandatory because the $h$-projected 16 states are **not self-conjugate** ($Q \in \Lambda^2$ is kept while $Q^c \in \Lambda^3$ is dropped), leaving an unconstrained complex 7D fermion whose orbifold projection breaks 7D charge conjugation.
