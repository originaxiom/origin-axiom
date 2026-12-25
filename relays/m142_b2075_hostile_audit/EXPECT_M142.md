# Pre-Registered Expectations — Card `M142` (`B2075`, `P-917`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Timestamp:** `2026-12-25` (committed **before** fetching/reading `B2075` on `origin/main @ 5c57e138c`)
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

---

## Pre-Registered Expectations for All Five Questions of `M142`

1. **Section 1a — Theorem 1a for every axis and every even $D$ (separate vanishing of degrees $D/2 + 1, D/2 - 1, \dots$, and the step from 4th powers to "no hand is left"):**
   - **Pure algebra of $P_4(x) \equiv 0$ (for $D = 6, 10, 14, \dots$):** Expect the step from 4th powers to "no charged hand is left" to be **exact for abelian $V_T$ ($V_A = V_B = I_5$):** in $P_4(x) = \sum a_i x_i^4 + \sum_{i<j} b_{ij} (x_i + x_j)^4$ with $x_5 = -(x_1+x_2+x_3+x_4)$, the monomial $x_1 x_2 x_3 x_4$ appears ONLY in $a_5 x_5^4$ (coeff `24 a_5 = 0 => a_i = 0`), and then $x_1^2 x_2 x_3$ appears ONLY in $b_{45} (x_4 + x_5)^4$ (coeff `12 b_{45} = 0 => b_{ij} = 0`), killing all `15` charged hands for any integer/real hands on any axis!
   - **For $D = 8, 12, 16, \dots$ ($D = 4m, m \ge 2$):** Expect $F^3 \cdot \hat{A}_{4(m-1)}$ forces all `15` charged hands equal ($a_i = b_{ij} = N$), and $F^5 \cdot \hat{A}_{4(m-2)}$ evaluates to $+240 N = 0 \implies N = 0$.
   - **Expected catches in Theorem 1a:**
     - (a) **Neutral $\nu^c$:** $P_4 = 0$ kills only the 15 *charged* hands (in $D \equiv 2 \pmod 4$, the pure gravitational $F^0$ anomaly then kills $\nu^c$; in $D \equiv 0 \pmod 4$, $\nu^c$ is only excluded by *"something charged stands"*).
     - (b) **Independent vanishing of degrees $D/2 + 1, D/2 - 1, \dots$:** Holds because $\hat{A}_{4r}(R) \neq 0$ (e.g. $\hat{A}(K3^r) = (-2)^r \neq 0$), **ONLY under the unstated assumption of NO Green–Schwarz antisymmetric tensor $B$-fields** (we will also test directly whether any $V_T$ in $D = 6$ has a factorizable $I_8 = X_4 \wedge Y_4$!).
     - (c) **Abelian $V_T$ ($V_A = V_B = I_5$):** Still assumes $U(1)^4$ stays gauged (same assumption as `B2071` §2, excluding non-abelian fibre holonomy).
     - (d) **$D = 2$ exhaustive check:** Already verified by hand that `V_T = diag(+1, -1, -1, -1, -1)` (`4 + 1`) gives $n_L - n_R = 8 - 8 = 0$ AND $\operatorname{Tr}_{\text{net}}(F^2) \equiv 0$ identically! We will exhaustively scan ALL diagonal $V_T$ in $D = 2$ for $n = 1..7$ to check whether any other $V_T$ passes in $D = 2$!

2. **Shutting out $D = 2$ (`4 + 1`) by the word "spin" (`E06`) — fair, or one more choice ("not two")?**
   - **Expectation — LIKELY ONE MORE CHOICE ("not two" / "spatial rotations exist", $D \ge 3$), NOT FREE:**
   - $D = 2$ (1+1D) **already has Weyl spinors** (which is why $D = 2$ has a hand and a 2D chiral anomaly $I_4$, and in Euclidean 2D $\mathrm{Spin}(2) \to \mathrm{SO}(2)$ gives spin $\pm 1/2$!). What $D = 2$ lacks is **spatial rotation spin** ($\mathrm{SO}(D - 1) = \mathrm{SO}(1) = \{1\}$ has no double cover!). If `E06` meant only a spacetime spinor/hand, excluding $D = 2$ adds a new condition ($D \ge 3$, *"spatial rotations exist"* / *"not two"*). We will check the exact wording of `E06` and `B2075` once fetched.

3. **Sections 1 and 3 — anything left that was proved in $D = 4$ and used for $D$? (And the history's own `3`.)**
   - Will check carefully for circular reliance on 4D-specific facts:
     - (i) 4D Weyl charge conjugation $\overline{S_{D,R}} \cong S_{D,L}$ (`ONE_ALGEBRA` fails in $D \equiv 2 \pmod 4$, where Weyl spinors are self-conjugate!),
     - (ii) Odd $D$ (`D = 1, 3, 5, 7, ...`) have **no chiral hand** and zero perturbative anomalies (excluded solely by demanding a chiral hand in the further dimensions),
     - (iii) The `D + 3`-dimensional total bulk (odd dim $D + 3 = 5, 7, 9, 11, \dots$) has $D$-dependent global anomalies ($\pi_6(SU(2)) = \mathbb{Z}_{12}, \pi_6(SU(3)) = \mathbb{Z}_6$ in $D = 6$; Witten $\pi_4(SU(2)) = \mathbb{Z}_2$ in $D = 4$) and the history's own 3D curvature $R_3$ / orbifold singularities in $D + 3$ dimensions.

4. **Section 4 — "a number goes and nothing comes in": is it so?**
   - Expect to verify whether dropping the whole number `4` truly adds `0` choices, or quietly trades in (a) *"not two"* / spatial rotation spin ($D \ge 3$), (b) *"a hand exists"* ($D$ even, excluding all odd $D$), and (c) *"nothing else is there"* (no extra anomaly-cancelling fermions or Green–Schwarz $B$-fields).

5. **Does the page say anywhere more than *"if this matter has a hand and a spin in further dimensions, there are four of them"*?**
   - Will audit the title, verdict, and prose of `B2075` sentence by sentence for any overclaim beyond that exact conditional statement.
