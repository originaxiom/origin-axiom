# Hostile Wave Audit of `B2132` Section 1 (`Card M197`)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `094486ea3` (`Card M197`, `B2132` §1, `B2118` §3, `docs/THE_ARGUMENT.md`)  
**Blinding Custody:** Pre-registered expectations & kill criteria committed first at `ff6397fc9` (`relays/m197_hostile_b2132_waves/EXPECT_M197.md`) strictly before running any code or opening any other seat's report.  
**Policy:** Strictly **`0 of 19`** (zero measured numbers anywhere; `verification/sealed/` untouched), strictly **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Verdict

**`B2132` Section 1 STANDS ON ACTUAL CLOSED CURVED-HISTORY WAVES — CONDITIONAL ON FOUR EXPLICIT EXTRA CHOICES BEYOND `docs/THE_ARGUMENT.md` (PLUS ONE UNSPOKEN LIGHT-MASS ORDERING CONDITION).**

None of our three pre-registered kill criteria (`Kill 1`, `Kill 2`, `Kill 3` in `EXPECT_M197.md`) killed `B2132` §1:
- **Kill 1 (Antilinear 4D-CP Collapse) — REFUTED by explicit 7D Clifford algebra (`Cl(1,6)`):** While a 3D orientation-reversing isometry $\tau$ ($\det\tau_{3D} = -1$) cannot lift linearly in $\mathrm{Spin}(1,6)$ while fixing 4D spacetime and 4D chirality (smallest singular value `= 2.0000`), on the folded space $M_w / \langle T \rangle$ **both** $T$ and $\tau$ have $\det_{3D} = -1$, so their product **$\tilde{\tau} = \tau \circ T$** is **3D orientation-preserving ($\det\tilde{\tau}_{3D} = +1$)**. It lifts **$\mathbb{C}$-linearly** inside $\mathrm{Spin}(3) \subset \mathrm{Spin}(1,6)$ (`S_til = I_4 (x) (i sigma_3)`), commuting with all 4D gamma matrices and $\gamma_5$ (`< 1e-13`), and acts on fermion bilinears ($Q u^c, Q d^c$) and bosons ($H, H^*$) as an exact **linear $\mathbb{Z}_2$ symmetry**.
- **Kill 2 (Orientation-Preserving Heavy-Lone Flip) — REFUTED on 11/11 solved closed hyperbolic odd histories:** Contrary to our pre-registered Expectation E1(2)/E3 (which confused complex $\mathfrak{sl}_2(\mathbb{C})$ with the real 4D coefficient module $\mathbb{R}^{3,1}$), $\tilde{\tau} = U_0 \circ T \in \mathrm{SO}^+(3,1)$ has **`tr(R_UT) = 0.000000000000`** (`< 1e-12`), forcing exact bending eigenvalues **`(+1, -1)`** on **11/11** untwisted and **7/7** $\mathbb{Z}_2$-twisted closed hyperbolic 2D bending spaces.
- **Kill 3 (No Common Law for $u$ and $d$) — REFUTED, WITH TWO WAVE-LEVEL SURPRISES:** Both keepers hold simultaneously in one law for $Y_u$ (`10 10 5_H`) and $Y_d$ (`10 5bar 5bar_H`) on actual closed-manifold waves (`m197_closed_waves_exact.py`, `m197_operators_and_q2_audit.py`, `m197_yukawa_wave_test.py`). However, the actual waves reveal:
  1. **Universal $\epsilon_{\text{step}}(\tilde{\tau}) = -1$ (off-diagonal light block):** Across **7/7** solved signed closed histories (and proved algebraically for every palindromic block word on `v = (1, 1)`), the twisted closed step (`Q, L, H`) has $\tilde{\tau} = -1$ (NOT `+1`), so the `3/2 x 3/2` light block of $Y_u, Y_d$ is **off-diagonal** (`y_{+-}, y_{-+}`), still decoupling `Q_+` cleanly in $Y Y^\dagger$.
  2. **Hidden light-mass ordering condition:** Even assuming `1/2` is heaviest (which `P-979`'s $\mathbb{Z}_2$ charge does **not** enforce — `Op 7b` has `||P32 (H.J_diag) P32|| / ||P12 (H.J_diag) P12|| = sqrt(10) = 3.162`), `B2132` §1's *"heaviest and second turn into each other, third not at all"* requires **`|y_lone| < |y_paired|`** in **both** $u$ and $d$. If $|y_{\text{lone}}| > |y_{\text{paired}}|$ in both, heaviest mixes with **lightest** (`|V_{23}| = 0, |V_{13}| = O(\varepsilon)`); if the two sectors disagree in ordering (possible because $\mathbf{10}\cdot\mathbf{10}\cdot\mathbf{5}_H$ and $\mathbf{10}\cdot\overline{\mathbf{5}}\cdot\overline{\mathbf{5}}_H$ are independent `SU(5)` invariants), then even at $\varepsilon = 0$, **`|V_{12}| = 1`** (maximal light-quark swap, NOT "hardly any turning").

---

## 1. Question (1): Do Both Keepers Hold in One Law for $u$ and $d$ on Actual Waves?

**Answer: YES** (under the explicit 7D operator structure below).

### 1A. Universal Closed-Form Reversal Identity on Closed Curved Odd Histories
On every closed two-sided hyperbolic odd history $M_w = \mathrm{b\text{++}}(\text{twice}(w))(0, 1)$, killing the cusp longitude `(0, 1)` yields the exact 2-generator, 2-relator presentation $\pi_1(M_w) = \langle a, b \mid \Phi_w^2(a) = a,\; \Phi_w^2(b) = b \rangle$ (verified against SnapPy `M.homology()` on **27/27** self-reverse curved odd histories of length $n = 5..9$). Writing the exact cusp-fixed blocks $L_0: (a, b) \mapsto (ab, b)$, $F_0: (a, b) \mapsto (ba, a)$, $T_m = F_0 \circ L_0^{m-1}$ (which satisfy $T_m([a, b]) = [a, b]^{-1}$ on the nose), we proved and verified the exact $\mathrm{Aut}(F_2)$ identity:
$$U_0 = (a b a^{-1},\, a^{-1}), \qquad h_0 = U_0^2 = (a b a^{-1} b^{-1} a^{-1},\, a b^{-1} a^{-1}), \qquad U_0 \circ T_m \circ U_0^{-1} = h_0 \circ T_m^{-1}\;\;\forall m \ge 1.$$
Hence for every palindromic block word $w = T_{m_1}\cdots T_{m_t}$ ($m_{\text{rev}} = m$, $t$ odd), $U_0 \circ \Phi_w^2 \circ U_0^{-1} = \Phi_w^{-2}$ holds **identically on the nose in $\mathrm{Aut}(F_2)$**, giving exact $\mathrm{O}^+(3,1)$ lifts $R_{U_0}$ ($\det = -1$) and $R_{\tilde{\tau}} = R_{U_0} L_T$ ($\det = +1$) on the closed hyperbolic manifold $M_w$.

### 1B. Exact Closed-Manifold Wave Parities Across 11 Solved Curved Odd Histories
Constructing exact $\mathrm{SL}_2(\mathbb{C}) \to \mathrm{SO}^+(3,1)$ holonomies with $L_T = \mathrm{diag}(1, -1, -1, -1)$ (`m197_closed_waves_exact.py`, `m197_closed_run.txt`, `m197_cyclic_run.txt`) and computing exact group cohomology $H^1(M_w; \mathbb{R}^{3,1})$ (untwisted bendings), $H^1(M_w; \mathbb{R} \otimes \chi)$ (twisted closed step), and $H^1(M_w; \mathbb{R}^{3,1} \otimes \chi)$ (twisted bendings) gives:

| History $w$ | Palindromic $m$ | `dim U` | `eigs(T)_U` | `det(U / UT)` | `eigs(UT)_U` | `#Z2_T` | Kept $\mathbb{Z}_2$ sign `v`: `(step | bendings)` under $\tilde{\tau} = U_0 T$ ($\det=+1$) |
|---|---|---|---|---|---|---|---|
| `FFFFF` | `[1,1,1,1,1]` | 2 | `[+1, +1]` | `-1 / +1` | `[+1, -1]` | 0 | *(no $\mathbb{Z}_2$ sign)* |
| `LFLFLF` | `[2,2,2]` | 2 | `[+1, +1]` | `-1 / +1` | `[+1, -1]` | 1 | `v=(1,1)`: `dS=1 (T=-1, UT=-1)` \| `dB=2 (T=[+1,+1], UT=[+1,-1])` |
| `LFFFFF` | `[1,1,2,1,1]` | 2 | `[+1, +1]` | `-1 / +1` | `[+1, -1]` | 1 | `v=(1,1)`: `dS=1 (T=-1, UT=-1)` \| `dB=2 (T=[+1,+1], UT=[+1,-1])` |
| `LLFLFLF` | `[2,3,2]` | 2 | `[+1, +1]` | `-1 / +1` | `[+1, -1]` | 0 | *(no $\mathbb{Z}_2$ sign)* |
| `LLFFFFF` | `[1,1,3,1,1]` | 2 | `[+1, +1]` | `-1 / +1` | `[+1, -1]` | 0 | *(no $\mathbb{Z}_2$ sign)* |
| `LFLFFFF` | `[2,1,1,1,2]` | 2 | `[+1, +1]` | `-1 / +1` | `[+1, -1]` | 3 | `v=(1,0),(0,1)`: **SWAPPED**; `v=(1,1)`: `dS=1 (T=-1, UT=-1)` \| `dB=2 (UT=[+1,-1])` |
| `LFFLFFF` | `[1,2,1,2,1]` | 2 | `[+1, +1]` | `-1 / +1` | `[+1, -1]` | 0 | *(no $\mathbb{Z}_2$ sign)* |
| `LLLFLFLF` | `[2,4,2]` | 2 | `[+1, +1]` | `-1 / +1` | `[+1, -1]` | 1 | `v=(1,1)`: `dS=1 (T=-1, UT=-1)` \| `dB=2 (T=[+1,+1], UT=[+1,-1])` |
| `LLLFFFFF` | `[1,1,4,1,1]` | 2 | `[+1, +1]` | `-1 / +1` | `[+1, -1]` | 1 | `v=(1,1)`: `dS=1 (T=-1, UT=-1)` \| `dB=2 (T=[+1,+1], UT=[+1,-1])` |
| `LLFLLFLF` | `[3,2,3]` | 2 | `[+1, +1]` | `-1 / +1` | `[+1, -1]` | 1 | `v=(1,1)`: `dS=1 (T=-1, UT=-1)` \| `dB=2 (T=[+1,+1], UT=[+1,-1])` |
| `LFLFFLFF` | `[2,1,2,1,2]` | 2 | `[+1, +1]` | `-1 / +1` | `[+1, -1]` | 1 | `v=(1,1)`: `dS=1 (T=-1, UT=-1)` \| `dB=2 (T=[+1,+1], UT=[+1,-1])` |

**Universal Closed-Step Parity Theorem (proved algebraically on `v = (1, 1)`):** For $\chi(a)=\chi(b)=-1$, the unique twisted cohomology class $H^1(M_w; \mathbb{R} \otimes \chi) \cong \mathbb{R}$ is spanned by $(u_a, u_b) = (+1, -1)$ modulo coboundaries $\mathrm{span}\{(1, 1)\}$, on which $U_0^* = +1$ and $T^* = -1$ identically, so **$\tilde{\tau}^* = (U_0 T)^* = -1$** universally (`7/7` exact).

### 1C. Simultaneous Law for $Y_u$ (`10 10 5_H`) and $Y_d$ (`10 5bar 5bar_H`)
1. **Linear Keeper 1 ($\tilde{\tau}$):** Untwisted $R = (u^c, d^c)$ transforms as $(+1;\, +1, -1)$; twisted $Q$ transforms as $(-1;\, +1, -1)$; the single closed-step doublet $H$ **and its conjugate $H^*$** both transform with the **same real eigenvalue** $\tilde{\tau}(H) = \tilde{\tau}(H^*) = -1$.
2. **Multiplicative Keeper 2 (`P-979`):** On $S' \otimes TM^3 = \mathbf{2}_{1/2} \oplus \mathbf{4}_{3/2}$, the diagonal vector Yukawa **`Op 7b`: $H \cdot (J_{S'} + J_{TM})$** commutes with $Q_{P979} = P_{1/2} - P_{3/2}$ to **`1.32e-16`** (`m197_operators_run.txt`) with $Q_{P979}(H) = Q_{P979}(H^*) = +1$, giving nonzero diagonal blocks in both `1/2 x 1/2` (`1.329`) and `3/2 x 3/2` (`4.202`).
3. **Resulting Simultaneous Texture for BOTH $Y_u$ and $Y_d$** (ordered `(heavy 1/2, light +, light -)`):
   $$Y_{u,d} = \begin{pmatrix} \mathbf{y_{00}} & \varepsilon_1 & 0 \\ 0 & 0 & \mathbf{y_{+-}} \\ \varepsilon_2 & \mathbf{y_{-+}} & 0 \end{pmatrix}.$$
   Verified across 2,200 draws with Guardrail-3 Haar unitary basis scrambling (`m197_yukawa_run.txt`, max basis discrepancy `< 1e-12`):
   - At $\varepsilon = 0$: `med |V12| = 1.24e-16`, `med |V23| = 0`, `med |V13| = 0`, `med |J| = 6.57e-33`.
   - At $\varepsilon = 0.01$ (when $|y_{+-}| < |y_{-+}|$ in both $u, d$): `med |V12| = 1.14e-16`, `med |V23| = 8.81e-3`, `med |V13| = 9.37e-19`, `med |J| = 7.57e-33`.
   - At $\varepsilon = 0.01$ (when $|y_{+-}| > |y_{-+}|$ in both $u, d$): `med |V12| = 1.24e-16`, `med |V23| = 1.09e-18`, `med |V13| = 8.61e-3` (heavy mixes with **lightest**, not second!).

---

## 2. Question (2): What on `docs/THE_ARGUMENT.md`'s List Breaks One of the Keepers? (Going Round Once)

We tested every line of `docs/THE_ARGUMENT.md` (Lines 1–14, Weak Place 11, and the off-list scalar doublet) via exact $6 \times 6$ operator commutators on $S' \otimes TM^3$ (`m197_operators_and_q2_audit.py`) and explicit CKM perturbation ensembles (`m197_yukawa_wave_test.py`):

| Ingredient (`THE_ARGUMENT.md`) | Explicit $6 \times 6$ `||P12 O P32||` | Keeper 1 ($\tilde{\tau}$) | Keeper 2 (`P-979`) | CKM Effect (200 draws) |
|---|---|---|---|---|
| **Line 2** (complex numbers) | — | **KEPT** ($\tilde{\tau}$ is $\mathbb{C}$-linear) | **KEPT** | No breaking |
| **Line 3 (minimal 7D `SU(5)` gauge + 1-loop / all-loop heavy $X, Y$)** | `1.18e-16` (`Op 1`) | **KEPT** ($\tilde{\tau}$ is exact isometry preserving $\chi$) | **KEPT** (minimal $A_M$ acts only on $S$ and `SU(5)`, as $I_6$ on $S' \otimes TM^3$) | **0 breaking at 1-loop** if bare action is minimal + `Op 7b`! |
| **Lines 9–10 (curved Levi-Civita $\nabla_i$ + $\mathbb{H}^3$ Ricci)** | `1.32e-16` (`Op 2`), `2.36e-16` (`Op 3`) | **KEPT** | **KEPT** ($[\omega \cdot J_{\text{diag}}, Q_{P979}] = 0$) | No breaking |
| **Line 3 + Line 10 + Weak Place 11: Gauge dipole `F_{ab} J_{TM}` (`Op 4`) or `F_{ab} J_{S'}` (`Op 5`)** | **`0.732`** | **KEPT** | **BROKEN at $O(1)$** | `|V23| = 0.512` (`Row 3`), lone still `0` |
| **Line 3 + Line 10 + Weak Place 11: 2-deriv traceless `D_a D_b` (`Op 6`, `X q^2`, `row 2603`)** | **`2.133`** (`P12 O P12 = 5.9e-17`) | **KEPT** | **BROKEN at $O(1)$** (or 1-loop if induced) | Drives `|V23| ~ O(\varepsilon)` (or $O(1)$ if unsuppressed) |
| **Other 3 of 4 allowed 0-deriv vector Yukawas (`Op 7a`: $\varepsilon_{abc} H^c$, `7c/7d`: $\sigma_a H_b \pm \sigma_b H_a$)** | **`1.253` / `3.758`** | **KEPT** | **BROKEN at $O(1)$** | `|V23| = 0.512` (`Row 3`) |
| **Lines 6–8 (generic non-self-reverse curved history)** | — | **BROKEN at $O(1)$** | KEPT | `|V12| = 0.556`, `|J| = 1.4e-5` (`Row 4`) |
| **Lines 13–14 (swapped $\mathbb{Z}_2$ sign, e.g. `LFLFFFF` `v=(1,0),(0,1)`)** | — | **BROKEN at $O(1)$** | KEPT | `|V12| = 0.556`, `|J| = 1.4e-5` (`Row 4`) |
| **Lines 8 & 12 (point kinetic $K = I + 0.01 \delta K$ with $c_1 \neq c_2$)** | — | **BROKEN at $O(\delta)$** if $c_1 \neq c_2$ | KEPT (multiplicative) | `|V12| = 7.9e-4`, `|V13| = 6.2e-5` (`Row 5`) |
| **Lines 8 & 12 (additive point Yukawa `0.01` at $x_1, x_2$)** | — | **BROKEN** (if $c_1 \neq c_2$ or $\tilde{\tau}$-odd) | **BROKEN** ($\omega(x_p) \neq 0, h_{ab}(x_p) \neq 0$!) | `|V12| = 0.194`, `|J| = 2.7e-5` (`Row 6`) |
| **Off-list scalar sector (second doublet $H_2$ of `B2101`, opposite $\tilde{\tau}$ or on bending)** | — | **BROKEN at $O(1)$** | BROKEN if on bending | `|V12| = 0.557`, `|J| = 3.1e-5` (`Row 7`) |

**Key takeaway for Q(2) ("going round once"):**
- **Minimal 1-loop heavy $X, Y$ exchange does NOT break either keeper** on a self-reverse history with a kept sign (unlike flat 3 ticks in `B2118` §5, where the 3-tick sense broke the quarter-turn!).
- What **does** break Keeper 2 (`P-979`) using only ingredients already on `docs/THE_ARGUMENT.md` (Lines 3, 8, 10, 12 + Weak Place 11 *"everything that is allowed does happen"* in a non-renormalizable 7D effective theory) are: **(i)** the non-minimal gauge dipoles `Op 4, 5` ($\bar{\Psi}_a F^{ab} \Psi_b$), **(ii)** the 2-derivative traceless operator `Op 6` ($D_a D_b$, `X q^2`), **(iii)** 3 of the 4 allowed 0-derivative Yukawa contractions `Op 7a, 7c, 7d`, and **(iv)** additive point Yukawa terms at the two special points $x_1, x_2$ (where both the twisted 1-form $\omega(x_p)$ and bendings $h_{ab}(x_p)$ are strictly **nonzero** because $T = -1$ on 1-forms and $T = +1$ on 2-tensors under $T(x) = -x$!).
- What breaks **Keeper 1 ($\tilde{\tau}$)** on `THE_ARGUMENT.md` are: non-self-reverse histories (Lines 6–8), reversal-swapped $\mathbb{Z}_2$ signs (Lines 13–14, witnessed explicitly on `LFLFFFF`), unequal coefficients at the two special points (Lines 8 & 12), or a second doublet from `B2101` (off-list).

---

## 3. Question (3): Is There a Self-Reverse Curved History Where the Lone Family Is NOT One of the Light Two?

**Answer: NO under the reversal $\tilde{\tau}$ alone (with `1/2` heaviest and 2 bendings); YES in two concrete senses.**

1. **Under the reversal $\tilde{\tau} = U_0 \circ T$ alone (with `1/2` assumed heaviest and `dB = 2` bendings): NO.**
   - Across **11/11** solved closed hyperbolic self-reverse odd histories (`7/7` kept-sign cases), `tr(R_UT) = 0` to `< 1e-12`, forcing exact eigenvalues **`(+1, -1)`** on BOTH untwisted and twisted 2D bending spaces (`0` anomalies). Because the two `3/2` light bendings always split `(+1, -1)` while the `1/2` heavy family carries a single real sign (`+1` untwisted, `-1` twisted), the `1/2` family always pairs with one of the two light bendings, leaving the **other light bending** as the lone $\tilde{\tau}$-family.
2. **YES — Case 3A (Cyclic-power self-reverse histories with kept $\mathbb{Z}_2$ sign, explicitly `LFLFLF` = `[2, 2, 2]`):**
   - `LFLFLF` (`[2, 2, 2]`) IS a closed curved odd history that is its own reverse AND has a unique $T$-invariant $\mathbb{Z}_2$ sign `v = (1, 1)` (`m197_cyclic_run.txt`).
   - Its exact order-3 cyclic shift isometry $\sigma_{\text{op}} = \sigma \circ T$ ($\det = +1$) **keeps** `v = (1, 1)` (`sigma_keeps = True`) and acts on actual closed-manifold waves as:
     - Untwisted (`u^c, d^c`): `(+1; e^{+2\pi i/3}, e^{-2\pi i/3})` (`[-0.5 \pm 0.866i]`),
     - Twisted (`Q, L`): `(+1; e^{+2\pi i/3}, e^{-2\pi i/3})` (since $\sigma(\text{step}) = -1$ and $T(\text{step}) = -1 \implies \sigma_{\text{op}}(\text{step}) = +1$!),
     - Scalar doublet (`H, H^*`): `+1`.
   - Over $\mathbb{R}$, the **HEAVY (`1/2`) family** is the unique $\sigma_{\text{op}} = +1$ real eigenstate while the two light bendings form an irreducible 2D rotation block; over $\mathbb{C}$, **all three** families are lone (`V_CKM = I_3` even if `P-979` is broken at $O(1)$!).
3. **YES — Case 3B (Mass-ordering inversion):**
   - `P-979`'s multiplicative $\mathbb{Z}_2$ charge (`+1` on `1/2`, `-1` on `3/2`, `+1` on $H$) allows `(3/2) x (3/2)` at $O(1)$ (and `Op 7b` has `||P32 (H.J_diag) P32|| / ||P12 (H.J_diag) P12|| = sqrt(10) = 3.162 > 1`). Nothing in either keeper forces `m_{1/2} > m_{3/2}`: if the lone `3/2` bending has a larger overlap than `1/2`, then the lone family **IS the heaviest family** (`B2132` §1's footnote excludes this by hand). Even with `m_{1/2} > m_{3/2}`, nothing in either keeper forces `|y_lone| < |y_paired|` across both $u$ and $d$ (which can invert `|V_{23}| <-> |V_{13}|` or produce a `|V_{12}| = 1` swap).

---

## 4. Files & Reproducibility

- Pre-registration (committed first at `ff6397fc9`): `relays/m197_hostile_b2132_waves/EXPECT_M197.md`
- Closed-manifold holonomy, universal reversal $U_0$, and exact $H^1$ wave audit: `relays/m197_hostile_b2132_waves/m197_closed_waves_exact.py` (`m197_closed_run.txt`)
- Cyclic-power (`LFLFLF`, `FFFFF`) & fixed-point audit: `relays/m197_hostile_b2132_waves/m197_cyclic_and_fixedpts.py` (`m197_cyclic_run.txt`)
- Exact $6 \times 6$ `S' (x) TM^3` operator & `THE_ARGUMENT.md` audit: `relays/m197_hostile_b2132_waves/m197_operators_and_q2_audit.py` (`m197_operators_run.txt`)
- Simultaneous `(u, d)` CKM & Guardrail-3 Haar-scrambling verification: `relays/m197_hostile_b2132_waves/m197_yukawa_wave_test.py` (`m197_yukawa_run.txt`)

**0 of 19.**
