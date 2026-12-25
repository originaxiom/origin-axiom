# EXPECT_M146 — Pre-Registered Hostile Audit Expectations for `B2079` (`P-916`, `P-917`)

**Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
**Target:** `B2079` ("three fixed lengths", K7 / `main` at `0dd8b96b0`)
**Status at time of writing:** **STRICTLY UNREAD** (`origin/main` NOT yet fetched past `a59604581`; `B2079` NOT opened).
**Data discipline:** `0 of 19` (zero empirical data).

---

## Pre-Registered Mathematical Predictions & Hostile Failure Modes

### 1. Part (b) — Self-Reverse Runs $W = U U'$, Reversal on the Two-Sided Closed Space, and Letter Count
- **Algebraic factorization:** In a free monoid $\{R, L\}^*$, a cyclic word $W$ is cyclically equal to its own reverse $\mathrm{rev}(W)$ if and only if $W$ is cyclically $U U'$ where both $U$ and $U'$ are palindromes (allowing $U'$ empty or length $1$).
  - *Check for letter-count / parity bugs:*
    - If $|W| = 2k$ is even, a cyclic reversal involution on the $2k$-cycle either fixes $2$ opposite vertices (giving $U, U'$ both of **odd** length, summing to $2k$) or fixes $2$ opposite edges (giving $U$ of **even** length and $U'$ empty, or two **even**-length palindromes summing to $2k$).
    - If $|W| = 2k+1$ is odd, it fixes $1$ vertex and $1$ opposite edge (one palindrome of odd length and one of even length, including $0$).
    - Crucially, in $SL(2,\mathbb{Z})$ with $R = \begin{pmatrix}1&1\\0&1\end{pmatrix}$ and $L = \begin{pmatrix}1&0\\1&1\end{pmatrix}$, there are **two distinct** notions of reversal:
      1. Pure word reversal $\mathrm{rev}(W)$ (preserving $R, L$), which satisfies $P\,\mathrm{rev}(W)\,P^{-1} = W^{-1}$ with $P = \mathrm{diag}(-1,1)$ ($\det P = -1$);
      2. Transpose / reverse-with-swap $W^T = \overline{\mathrm{rev}(W)}$ (swapping $R \leftrightarrow L$), which satisfies $S W^T S^{-1} = W^{-1}$ with $S = \begin{pmatrix}0&-1\\1&0\end{pmatrix}$ ($\det S = +1$).
    - I will check whether `B2079` distinguishes these two, whether the letter count (total length, $\#R$, $\#L$, or parity of $U, U'$) is exact, and whether any empty/length-1 boundary case or cyclic-vs-linear slip occurs.
- **Open group vs. two-sided closed space:**
  - Showing $P W P^{-1} = W^{-1}$ (or $S W S^{-1} = W^{-1}$) proves an automorphism of the **open** punctured-torus bundle $M_W$ (reversing base $t \mapsto 1-t$ and acting by $P$ or $S$ on the fiber $\Sigma_{1,1}$).
  - Extending that involution to a **closed** space (a Dehn filling $M_W(p/q)$, or the two-sided closed quotient / orientation double cover / half-turn closed space) is **NOT automatic**:
    1. One must check the action on the **cusp boundary torus** $(\ell, m)$, including the central framing / boundary-twist shift in $B_3 \to SL(2,\mathbb{Z})$ (determined by the writhe / Rademacher–Meyer invariant `#R - #L` or its mod-something residue), and verify that the **filling slope** is preserved up to sign!
    2. One must check whether the reversal preserves the **orientation** of the 3-manifold (remember: $t \mapsto 1-t$ reverses base orientation, so $\det(\text{fiber map}) = -1$ gives an orientation-**preserving** 3D isometry, whereas $\det(\text{fiber map}) = +1$ gives an orientation-**reversing** 3D isometry!).
    3. One must check whether it commutes with (or normalizes) the **two-sidedness / half-turn deck group** and actually maps the closed space to itself (and verify WHICH two of the three fixed curves it swaps, if any — note that $P = \mathrm{diag}(-1,1) \equiv I \pmod 2$ fixes all three nonzero 2-torsion points individually, whereas $S \equiv J \pmod 2$ swaps two and fixes the third, and a conjugate $g P g^{-1}$ can swap two iff $g \not\equiv I \pmod 2$ or via a base-translation shift!).

### 2. "Where Neither Holds Nothing Makes Two of Them Equal" — Missing Third Symmetry?
- **Strong prior expectation: LIKELY FALSE or INCOMPLETE.**
- Even purely inside the fibered $PGL(2,\mathbb{Z})$ normalizer of a primitive hyperbolic $W \in SL(2,\mathbb{Z})$ (neither a proper power $W = V^k$ nor a pure reversal), there are **two** immediate fibered candidates that are neither powers in $SL(2,\mathbb{Z})$ nor one fixed type of reversal:
  1. **Orientation-reversing glide-swap / twisted square ($W \sim \overline{W}$, i.e., $W = U \overline{U}$):** There exists $\tau \in GL(2,\mathbb{Z})$ with $\det \tau = -1$ and $\tau W \tau^{-1} = W$ (in fact $\tau^2 = W$ when $W$ is primitive!). It is **not** a power in $SL(2,\mathbb{Z})$ and **not** a reversal ($W$ need not be conjugate to $W^{-1}$), yet it acts as a half-period orientation-reversing isometry of $M_W$ (Wait: $t \mapsto t + 1/2$ preserves base orientation, $\det \tau = -1$ reverses fiber orientation, so it is an orientation-reversing isometry of $M_W$ — still an isometry of lengths!). And since $J \equiv \begin{pmatrix}0&1\\1&0\end{pmatrix} \pmod 2$ is a transposition, it CAN swap two of the three fixed curves and force their lengths to be equal!
  2. **The other reversal class** ($W \sim W^T$ with $\det = +1$ vs. $W \sim \mathrm{rev}(W)$ with $\det = -1$): if `B2079` only accounts for one of them, the other is a missing symmetry.
  3. **Non-fibered isometries of the closed hyperbolic 3-manifold** (symmetries of $N_{\text{closed}}$ not preserving the fibration $M_W \to S^1$, e.g., from alternative fibrations or symmetric Dehn fillings) or **non-isometric equal-length geodesics** (isospectral / trace coincidences in $PSL(2,\mathbb{C})$).
- I will test systematically across a whole family of histories whether any history with neither a power nor `B2079`'s reversal still has two equal lengths (and classify the exact mechanism).

### 3. Floating-Point Lengths — "Shortest" vs. "Shortest Met"
- Computing geodesic lengths from finite word enumeration or an uncertified numerical search only proves an **upper bound** ("shortest met"), never global minimality ("the shortest").
- For one explicit chosen history from `B2079`, I will construct the hyperbolic structure / holonomy independently (and/or Dirichlet domain / certified length-spectrum search) and test:
  1. Whether the floating-point values reported in `B2079` are accurate (to full precision / verified algebraically via trace field where feasible);
  2. Whether the three curves are genuinely the **globally shortest** closed geodesics in $N_{\text{closed}}$ (or in their respective classes), with a **rigorous completeness bound** — checking specifically whether the Dehn-filling core geodesic(s) or any other short non-fixed curve is shorter than one or more of the three!

### 4. Section 3 — 47 Histories vs. 13 Histories with "Matter the Forms"
- Moving from spinors to differential forms (`B2071`) drops spin-specific obstructions (such as requiring a spin structure or specific spin-lift parity), which plausibly enlarges an eligible list of histories from 13 to 47.
- **Hostile check:** Does Frame E with "matter = forms" STILL require part of the old condition? Specifically, I will test every candidate in the full family against:
  - existence & orientability / two-sidedness of the closed space (`E03`, `E04`);
  - compatibility with the half-turn (`E12`–`E13`) and the level-5 / $P_{3+2}$ structure (`E15`);
  - the condition that actually yields **three** fixed curves / net index 3 (not just 1 or 0 fixed curves, and not opposite-sign cancellations);
  - whether any of the `47 - 13 = 34` newly admitted histories break hyperbolicity, two-sidedness, the half-turn, the three-curve structure, or the chiral/index count.

### 5. Overclaims ("What Does the Page Say That It Should Not?")
- I will flag any:
  - uncertified claim that numerically found lengths are globally shortest;
  - false uniqueness/exhaustiveness claim ("nothing makes two equal") if a third symmetry (especially glide-swap $W \sim \overline{W}$, second reversal $W \sim W^T$, non-fibered isometry, or trace coincidence) exists;
  - conflation of open-manifold group automorphism with closed-manifold isometry without checking slope/framing/two-sidedness;
  - unpriced physics/expectation-proxy language (e.g., equating three unequal geodesic lengths to three fermion masses or claiming a mass hierarchy without a dynamical operator derivation, or violating `0 of 19`).
