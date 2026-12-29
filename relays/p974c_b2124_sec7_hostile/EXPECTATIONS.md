# Proactive P-974c — Pre-Registered Hostile Audit Expectations: B2124 Section 7 ("Whose sign is it?")

- **Seat:** `agy-exp` (`fam3-v1-high-02`), branch `agy/self-consistent-loop-2026-11-11`
- **Target:** `B2124` Section 7 (*"Whose sign is it? Each of the four sides belongs to a thing"*) and `verification/what_two_records_make.py` on `origin/main` (`aa82bfd0c`), plus `sm3`'s `row 2506` boundary on `add = -1` (pointed to by `M157`: *"P-974 and B2124, section 7, have no answer yet from the closed line"*)
- **Scope & Guardrails:** Pure representation theory of $\mathrm{GL}_2(\mathbb{Z})$, $\mathrm{PGL}_2(\mathbb{Z})$, $S_3 \times \mathbb{Z}/2\mathbb{Z}$, and finite congruence quotients $\mathrm{GL}_2(\mathbb{Z}/N\mathbb{Z})$, paired with direct Chebyshev–Hurwitz Mayer transfer operators on the modular surface $\mathcal{D}_+ = \mathbb{H}^2 / \mathrm{PGL}_2(\mathbb{Z})$. Zero measured numbers; `0 of 19`; strict zero-trust reconstruction from scratch without importing `what_two_records_make.py`.
- **Timestamp:** Pre-registered, committed, and pushed BEFORE writing or executing any audit code.

---

## 1. Core Claims in `B2124` Section 7 Under Hostile Inspection

Let $T = \begin{pmatrix}1 & 1 \\ 0 & 1\end{pmatrix}$ (`add`) and $J = \begin{pmatrix}0 & 1 \\ 1 & 0\end{pmatrix}$ (`exchange`) generate $\mathrm{PGL}_2(\mathbb{Z})$ (and together with $-I$ generate $\mathrm{GL}_2(\mathbb{Z})$). `B2124` Section 7 tabulates the four 1D sign characters $(s, e) \in \{\pm 1\}^2$ of $(T, J)$ — `(+,+)` (nothing), `(+,-)` (the area $\Lambda^2(\mathbb{C}^2)$), `(-,-)` (the sign $\operatorname{sgn}_{S_3}$ of the permutation action on the three nonzero vectors $\mathbb{F}_2^2 \setminus \{0\}$), and `(-,+)` (both together) — and asserts:

1. **Commuting vs. anticommuting records:** Anticommuting records produce `(+,+)` (degree 0) and `(+,-)` (degree 2, the area); commuting records produce no such 1D sign state (checked to degree 8).
2. **One, two, and three pieces carrying $\mathbb{F}_2^2 \setminus \{0\}$ signs:** One piece (paired with 0-form or 2-form) has `(+,+)` and `(+,-)` and neither of the other two sides; *"two or three pieces of unlike signs taken together have the other two"* (`(-,-)` and `(-,+)`).
3. **Unipotent direction boundary (`row 2506`):** On the standard 2D representation $\mathbb{C}^2$ and all tensor/exterior/symmetric constructions built from it, $T$ can never act as $-1$ on any 1D eigenspace.
4. **Explicitly named vulnerability in Section 7:** *"The sum of section 1 is one over the surface of all shapes, and that each side of it is the sum for the thing in this table is by the signs alone; a thing that goes round may bring more than its sign."*

---

## 2. Pre-Registered Hostile Tests & Predictions

### Test 1 — Complete Decomposition vs. 1D Common-Eigenvector Truncation (`what_two_records_make.py`)
- Independently compute the full irreducible decomposition of $\Lambda^k(\mathbb{C}^3)$ and $\operatorname{Sym}^k(\mathbb{C}^3)$ ($k = 0, 1, 2, 3$) as $S_3 \times \mathbb{Z}/2\mathbb{Z}$-modules (with and without the area character $\det$), and prove the exact abelianization $\mathrm{PGL}_2(\mathbb{Z})^{\text{ab}} \cong (\mathbb{Z}/2\mathbb{Z})^2$ and absence of 1D common eigenvectors on $\operatorname{Sym}^k(\mathbb{C}^2)$ for all $k \ge 1$.
- **Predictions:**
  1. `B2124` Section 7's 1D sign table is **exact** for 1D common eigenvectors, and $\mathrm{PGL}_2(\mathbb{Z})^{\text{ab}} \cong (\mathbb{Z}/2\mathbb{Z})^2$ confirms there are no other 1D characters of $\mathrm{PGL}_2(\mathbb{Z})$.
  2. However, `joint(add, ex)` silently discards the dominant 2D irreducible representation $V_2$ of $S_3$:
     - 1 piece ($\Lambda^1(\mathbb{C}^3) = \mathbf{1} \oplus V_2$) carries $2/3$ of its dimension in $(V_2, \pm)$.
     - **2 pieces of unlike signs ($\Lambda^2(\mathbb{C}^3) = \operatorname{sgn}_{S_3} \oplus V_2$)** ALSO carry $2/3$ of their dimension in $(V_2, +)$ (without area) or $(V_2, -)$ (with area) — they do **NOT** isolate `(-,-)` or `(-,+)`.
     - **ONLY 3 antisymmetric pieces ($\Lambda^3(\mathbb{C}^3) = \operatorname{sgn}_{S_3}$)** isolate the pure `(-,-)` and `(-,+)` sides without $V_2$.
     - Symmetric composites differ sharply: $\operatorname{Sym}^2(\mathbb{C}^3) = 2\mathbf{1} \oplus 2V_2$ has **zero** `(-,-)` component; $\operatorname{Sym}^3(\mathbb{C}^3) = 3\mathbf{1} \oplus \operatorname{sgn}_{S_3} \oplus 3V_2$ reaches `(-,-)` only at degree 3 via the Vandermonde alternating cubic.

### Test 2 — Direct Raw-Matrix Mayer Transfer Operator on $\Lambda^k(\mathbb{C}^3)$ and $\operatorname{Sym}^k(\mathbb{C}^3)$
- Without pre-decomposing into irreps, construct the exact Chebyshev–Hurwitz Mayer transfer operator $\mathcal{L}_\rho(s)$ directly from the raw $d \times d$ matrices $\rho(T)$ and $\rho(J)$ for $\rho \in \{\Lambda^0, \Lambda^1, \Lambda^2, \Lambda^3, \operatorname{Sym}^2, \operatorname{Sym}^3\}$ (with and without $\det$).
- Evaluate $\det(1 - \mathcal{L}_\rho(s))$ at $s = 1$ (chance), at the first five Riemann half-zeros $s_n = \frac{1}{4} + i \gamma_n/2$ (the opening), and across the critical line $s = \frac{1}{2} + i r$ ($r \in [0, 15]$), checking exact multiplicative factorization against the 6 irreducible sectors of $S_3 \times \mathbb{Z}/2\mathbb{Z}$ (`P-974b`).
- **Predictions:**
  1. Raw-matrix $\det(1 - \mathcal{L}_\rho(s))$ matches the predicted irreducible product $\prod_\alpha \det(1 - \mathcal{L}_\alpha(s))^{m_\alpha(\rho)}$ to $< 10^{-11}$ everywhere.
  2. **Refutation of Section 7's two-piece side identification in the actual closed-history sum:** Because $\Lambda^2(\mathbb{C}^3) = (-,-) \oplus (V_2, +)$ (without area), the closed-history determinant for **two unlike pieces without area VANISHES at every Riemann half-zero $s_n = \frac{1}{4} + i\gamma_n/2$** (inheriting the opening from $(V_2, +)$, whereas pure `(-,-)` has no opening at all!), while staying nonzero at $s = 1$ (no chance), and mixes the $(V_2, +)$ Maass spectrum alongside `(-,-)`'s `5.88, 8.04, 9.86`.
  3. **One piece without area** ($\Lambda^1(\mathbb{C}^3) = (+,+) \oplus (V_2, +)$) has a **double zero** at every Riemann half-zero $s_n = \frac{1}{4} + i\gamma_n/2$ (order 1 from $(+,+)$ plus order 1 from $(V_2, +)$) and a simple zero at $s = 1$ (chance from $(+,+)$ alone).
  4. **Three unlike pieces** ($\Lambda^3(\mathbb{C}^3)$) give the pure `(-,-)` (without area) and `(-,+)` (with area) spectra with zero $V_2$ contamination and zero opening.

### Test 3 — Non-Sign Algebraic $\mathrm{GL}_2(\mathbb{Z})$ Representations in the Closed-History Sum (`1-forms` $\Lambda^1(\mathbb{C}^2)$ and `commuting degree-2` $\operatorname{Sym}^2(\mathbb{C}^2)$)
- Build the exact vector-valued Chebyshev–Hurwitz Mayer operator $\mathcal{L}_{\rho, s}$ directly from the raw $3 \times 3$ matrices $\operatorname{Sym}^2(M_n)$ and raw $2 \times 2$ matrices $\Lambda^1(M_n)$ (for $M_n = \begin{pmatrix}0&1\\1&n\end{pmatrix}$), using Hurwitz-zeta analytic continuation at $2s - 2, 2s - 1, 2s$ (and $2s - 1, 2s$).
- Independently check the closed-history trace sum over primitive continued-fraction words.
- **Predictions:**
  1. For **commuting degree-2 records** $\rho = \operatorname{Sym}^2(\mathbb{C}^2)$ (which factors through $\mathrm{PGL}_2(\mathbb{Z})$ since $(-I)^2 = +I$), the exact Fredholm determinant satisfies
     $$\det(1 - \mathcal{L}_{\operatorname{Sym}^2}(s)) = \det(1 - \mathcal{L}_{(+,+)}(s - 1)) \cdot \det(1 - \mathcal{L}_{(+,-)}(s)) \cdot \det(1 - \mathcal{L}_{(+,+)}(s + 1))$$
     to $< 10^{-11}$ across $\operatorname{Re}(s) > 1/2$ and meromorphic continuation. Thus, although $\operatorname{Sym}^2(\mathbb{C}^2)$ has zero 1D common eigenvectors (`[]` in `what_two_records_make.py`), its closed-history sum **does** contain the exact area factor `(+,-)` at the unshifted $s$, buried under a shifted $(+,+)$ factor whose chance zero moves from $s = 1$ to $s = 2$ (and Maass line shifts to $\operatorname{Re}(s) = 3/2$).
  2. For **1-forms** $\rho = \Lambda^1(\mathbb{C}^2) = \mathbb{C}^2$, $(-I)$ acts as $-I \ne +I$, so the representation does **not** factor through $\mathrm{PGL}_2(\mathbb{Z})$ at all (requiring a matrix lift to $\mathrm{GL}_2(\mathbb{Z})$). Under the positive continued-fraction lift $M_n = \begin{pmatrix}0&1\\1&n\end{pmatrix}$,
     $$\det(1 - \mathcal{L}_{\Lambda^1}(s)) = \det(1 - \mathcal{L}_{(+,+)}(s - 1/2)) \cdot \det(1 - \mathcal{L}_{(+,-)}(s + 1/2))$$
     to $< 10^{-11}$, moving the chance zero to $s = 3/2$, the even Maass line to $\operatorname{Re}(s) = 1$, and the area Maass line to $\operatorname{Re}(s) = 0$.

### Test 4 — Sharp Boundary of `sm3`'s `row 2506` Across Characteristic 0 vs. Congruence Levels $N = 2..7$
- Verify exact nilpotency $(T - I)^m = 0$ on $\operatorname{Sym}^k(\mathbb{C}^2)$ and $\Lambda^k(\mathbb{C}^2)$ for $k = 0..8$ (confirming `row 2506` for all finite-dimensional algebraic representations of $\mathrm{GL}_2$).
- Compute exact commutator subgroups and abelianizations $[\mathrm{GL}_2(\mathbb{Z}/N\mathbb{Z}), \mathrm{GL}_2(\mathbb{Z}/N\mathbb{Z})]$ and the permutation action of $T$ on the finite projective line $\mathbb{P}^1(\mathbb{Z}/N\mathbb{Z})$ across $N \in \{2, 3, 4, 5, 6, 7\}$.
- **Predictions:**
  1. Every finite-dimensional algebraic representation of $\mathrm{GL}_2(\mathbb{C})$ has $\operatorname{spec}(T) = \{+1\}$ strictly (zero $-1$ eigenvalues).
  2. For finite congruence quotients $\mathrm{GL}_2(\mathbb{Z}/N\mathbb{Z})$, a 1D character with $\chi(T) = -1$ exists **if and only if $N$ is even**, and every such character factors through the level-2 $S_3$ sign $\operatorname{sgn}_{S_3}$ (up to a $\det$-character). Likewise, $T$ has eigenvalue $-1$ on the permutation representation of $\mathbb{P}^1(\mathbb{Z}/N\mathbb{Z})$ if and only if $N$ is even.

---

## 3. Falsification Criteria

1. Any raw-matrix Mayer determinant mismatch $> 10^{-10}$ against the predicted irreducible factorization (Test 2) or shifted scalar factorization (Test 3) will be reported as an error in our factorization theorem.
2. If $\Lambda^2(\mathbb{C}^3)$ (without area) failed to vanish at the Riemann half-zeros $s_n = \frac{1}{4} + i\gamma_n/2$, our claim that two unlike pieces bring the opening via $(V_2, +)$ would be refuted.
3. If any odd level $N \in \{3, 5, 7\}$ produced a 1D character or $\mathbb{P}^1(\mathbb{Z}/N\mathbb{Z})$ eigenvalue with $T = -1$, our even-level characterization in Test 4 would be refuted.
