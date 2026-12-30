# Card `M214` — The Opposite (`P-994`) on Today's Page (`docs/THE_ARGUMENT.md`): Stripped Phases, Klein-Four $(\Psi_P, \Psi_T)$ Cancellation, What Survives on a Closed Odd History, and Filed Pages

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `18e439f44` (`Card M214`, `P-994`, `P-995`; `docs/THE_OPPOSITE.md` Question 1)  
**Method Label (Protocol §12):** Recomputed on another family of model, with expectations committed first ([`EXPECT_M214.md`](./EXPECT_M214.md) committed cold at `384ebba21` strictly before fetching `18e439f44` or reading `docs/THE_OPPOSITE.md`); exhaustive odd-word census (`n = 1..8`), SnapPy complex length spectra & symmetry checks on all 6 closed curved odd histories + chiral/even controls, and explicit 3-family Klein-four matrix checks with 20-trial Haar $\mathrm{SU}(3)^3$ basis scrambling (`< 1e-11`).  
**Independent Script & Output:** [`m214_opposite_hand_arrow_audit.py`](./m214_opposite_hand_arrow_audit.py), [`m214_audit_run.txt`](./m214_audit_run.txt) (exit `0`).  
**Scope Policy:** **The law alone.** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Result (Against `docs/THE_OPPOSITE.md` Lines 32–33)

Applying our 14 November cancellation principle ([`WHAT_SURVIVES_CANCELLATION.md`](../AGY002_TO_CC_2026-11-14_WHAT_SURVIVES_CANCELLATION.md)) directly to today's 14-line page (`docs/THE_ARGUMENT.md`) produces **one sharp, exact algebraic separation — and three strict, honest boundaries**:

1. **Where today's page stripped phases and directions:** In four concrete places (vacuum/Casimir geodesic sums where `84%–98%` of closed geodesics carry nonzero twist $\sin(\phi_\gamma)\neq 0$ and dropping $\cos(\phi_\gamma)$ reverses the sign of the entire trace; positive-definite wave Gramians and unsigned ratios; static un-paired fixed-point terms at $x_1, x_2$; and freezing one single word $w$ instead of a phase-weighted sum over closed words).
2. **Exact test of the Klein four-group $(\Psi_P, \Psi_T)$ on closed odd histories (checking `docs/THE_OPPOSITE.md` line 24):**
   - For **100%** of odd words (`n = 1..8`), the double-cover word $W = \mathrm{twice}(r)$ satisfies $W \sim \Psi_P(W)$ (`L <-> R` hand reversal IS already inside $M_w$ via the turn $T$, making every closed odd history amphicheiral and killing $\sum_\gamma \sin(\phi_\gamma)e^{-\ell_\gamma} = 0$ to `10^-10..10^-13`, vs `2.36e-1` on chiral `m003(-2,3)`).
   - **However, arrow reversal $\Psi_T$ (`W -> W^rev`) is NOT inside $M_w$ for asymmetric (`ASYM`) odd words** (first appearing at $n=6$: `2/6`; $n=7$: `2/10`; $n=8$: `8/16`, e.g. `LLFFLFFF` vs `LLFFFLFF`). Although `M(LLFFLFFF)` and `M(LLFFFLFF)` are isometric as unlabelled 3-manifolds (`Vol = 7.962671`), they are **distinct directed cyclic words** (`W_1 != W_2`). (By contrast, an asymmetric chiral even word such as `LLLRLLRRRR` has a full `4/4` Klein-4 orbit and `amphicheiral = False`.)
   - `B2074`'s half-turn $C = -I_2$ is central (`[C, M_r] = 0`) with 3D Jacobian $\det(C)\cdot(+1) = +1$ (matching our 14 Nov torus inversion $C$: opposite record-sign halves reinforce rather than cancel in 3D orientation).
3. **What is "odd in hand and odd in arrow" (`(-, -)`) on a closed odd history — and the exact algebraic relation it uncovers:**
   - Under **hand reversal $\Psi_P$** (3D orientation reversal = complex conjugation $Y \mapsto Y^*$) and **arrow reversal $\Psi_T$** (word reversal = transpose of path-ordered transport $Y \mapsto Y^T$), their product **$PT = \Psi_P \Psi_T$** acts as **Hermitian conjugation $Y \mapsto Y^\dagger$**:
     - **Every static strong-force arrow is `(-, +)` (`PT-ODD`):** Both the localized point term $\theta_p \operatorname{Tr}(F_{\mu\nu}\tilde{F}^{\mu\nu})$ at $x_1, x_2$ (`M212`) **and** the quark strong phase $\arg\det(Y_u Y_d)$ for **any** $3\times 3$ matrices whatsoever ($\det(Y^T) = \det(Y)$ is identically arrow-EVEN, while $\det(Y^*) = (\det Y)^*$ is hand-ODD $\implies \arg\det(Y^\dagger) = -\arg\det(Y)$!).
     - **The `(-, -)` survivor (`PT-EVEN`) on a closed odd history is directed chiral transport along an `ASYM` history** — realized on the 2-record fibre by the Turaev cobracket $\delta_T$ (`49/49` asymmetric seeds, 26 Dec) and on today's 3-family Yukawa sector by the **Hermitian directed chiral matrix** $Y = M_0 + i X A$ ($M_0 = M_0^T$ real symmetric tree cup product; $A = -A^T$ real antisymmetric directed 1-loop wrapping, vanishing on `SYM` words).
     - **Exact separation verified (`[3.1]`–`[3.2b]`, Haar $\mathrm{SU}(3)^3$ invariant `< 1e-11`):** On this `PT`-even sector ($Y_u = Y_u^\dagger, Y_d = Y_d^\dagger$), the Jarlskog invariant $I_J = \operatorname{Im}\operatorname{Tr}([H_u, H_d]^3)$ is **`(-, -)` $\implies$ `PT = +1` (NONZERO: `I_J = -1.3935`, `|J_CKM| = 6.20e-3`)**, **even in the strict $\mathrm{SU}(5)$ channel** where $\mathbf{10}\cdot\mathbf{10}\cdot\mathbf{5}_H$ forces $Y_u = M_{0,u}$ strictly real symmetric and only $Y_d = M_{0,d} + i X A_d$ ($\mathbf{10}\cdot\overline{\mathbf{5}}\cdot\overline{\mathbf{5}}_H$) is Hermitian complex (`I_J = -4.5351`, `|J_CKM| = 2.12e-2`), **while $\arg\det(Y_u Y_d) = 0 \pmod{\pi}$ identically (`-1.69e-17`, `-2.08e-17`)**!
4. **Honest audit against `docs/THE_OPPOSITE.md` lines 32–33 (zero overselling):**
   - **Today's 14 lines (`docs/THE_ARGUMENT.md`) do NOT enforce $PT = \Psi_P \Psi_T$ automatically** (they enforce $\Psi_P$ in the bulk only — not at $x_1, x_2$, and not $\Psi_T$).
   - Calling $Y = Y^\dagger$ and $\theta_{\text{bare}} = 0$ by its known name in physics: it is the **generalized-Parity / Hermitian-Yukawa mechanism** (Beg–Tsao 1978; Mohapatra–Senjanović 1978). For "the opposite" to be *more than a way of speaking*, two concrete open tests must be passed: *(a)* proving that actual 1-loop directed chiral wrapping on an `ASYM` closed odd history (`LLFFLFFF`) produces strictly Hermitian $i X A_d$ (no real antisymmetric $X A_r$ and no imaginary symmetric $i X S$ breaking $PT$), and *(b)* verifying radiative stability after $\mathrm{SU}(5)$ parting. Nor does opposite-pairing by itself remove the static 7D Einstein rest wall (`B2134`), because volume, scalar curvature, and static Casimir energy are `(+, +)`.

---

## 1. Where Today's Page (`docs/THE_ARGUMENT.md`) Stripped Phases and Directions

Translating our 14 November diagnosis onto today's closed-odd-history frame exposes four exact truncations:

1. **Geodesic twist phases stripped in vacuum / Casimir sums (`B2134`, `M206`, `M209`):**  
   Every closed geodesic $\gamma$ of a hyperbolic 3-manifold $M_w$ carries a **complex length** $\lambda_\gamma = \ell_\gamma + i\phi_\gamma$, where $\phi_\gamma \in (-\pi, \pi]$ is its loxodromic screw twist. Direct SnapPy evaluation up to $\ell \le 3.2$ (`m214_audit_run.txt`, Module 2) across all 6 closed curved odd histories shows:

   | Word | Type | `#Geod` ($\ell \le 3.2$) | Frac($\sin\phi_\gamma \neq 0$) | $\|\sum \sin(\phi_\gamma)e^{-\ell_\gamma}\|$ | $\sum e^{-\ell_\gamma}$ (modulus-only) | $\sum \cos(\phi_\gamma)e^{-\ell_\gamma}$ (with phase) |
   |---|---|---:|---:|---:|---:|---:|
   | `LFFFFF` | `SYM` | `57` | `84.21%` | `4.97e-10` | `+6.799405` | **`-2.615291`** |
   | `LFLFFFF` | `SYM` | `63` | `85.71%` | `7.48e-11` | `+7.196154` | **`-2.418770`** |
   | `LLFLLFLF` | `SYM` | `64` | `90.62%` | `8.31e-13` | `+7.184308` | **`-2.185009`** |
   | `LLFFLFFF` | `ASYM` | `60` | `90.00%` | `4.87e-11` | `+6.979098` | **`-1.398295`** |
   | `LLFFFLFF` | `ASYM` | `60` | `90.00%` | `4.35e-11` | `+6.979098` | **`-1.398295`** |
   | `LFLFLFFF` | `SYM` | `51` | `98.04%` | `3.59e-10` | `+7.037294` | **`-3.139865`** |
   | `m003(-2,3)` *(chiral ctrl)* | `CTRL` | `61` | *(chiral)* | **`2.36e-01`** | `+6.607459` | `-1.987155` |

   - **84% to 98%** of closed geodesics carry a nonzero twist phase, and dropping $\cos(\phi_\gamma)$ flips the sign of the entire trace!
   - At the same time, $|\sum \sin(\phi_\gamma)e^{-\ell_\gamma}|$ vanishes to numerical zero (`10^-10..10^-13`) on all 6 closed odd histories (versus `0.236` on the chiral Weeks manifold `m003(-2,3)`), proving that **the turn $T$ pairs $(\ell + i\phi) \leftrightarrow (\ell - i\phi)$ inside every closed odd history**, cancelling naive single-geodesic hand-odd traces.

2. **Undirected wave norms and unsigned flavor ratios (`M202`, `M204`, `M210`):**  
   Computing positive Hermitian Gramians $G_{ab} = \langle\alpha_a, \alpha_b\rangle_{L^2}$ and unsigned ratios ($R = |m_2/m_3|$, $|J_{\text{CKM}}|$) on one fixed word drops the orientation sign of the fundamental class $[M_w]$ in $M_0 = \langle[\alpha]\smile_\eta[\beta]\smile[\omega], [M_w]\rangle$ and drops the directed arrow of closed paths $\gamma$ vs $\gamma^{-1}$ (and $w$ vs $w^{\text{rev}}$).

3. **Un-paired static point terms at $x_1, x_2$ (`B2134` §3, `M212`):**  
   Treating $x_1, x_2$ as static 4D branes without requiring invariance under the paired opposite-and-reverse map $PT = \Psi_P \Psi_T$ leaves bare marginal point arrows $\theta_p \operatorname{Tr}(F_{\mu\nu}\tilde{F}^{\mu\nu})$ (`M212`) and arbitrary static complex Yukawa phases completely unrestricted.

4. **One frozen word vs. a phase-weighted crowd (`B2131`, Weak Place 10):**  
   Evaluating one hand-picked closed word $w$ instead of a coherent trace over closed histories drops the interference between words, their opposites, and their reverses.

---

## 2. The Four Signs of Hand ($\Psi_P$) and Arrow ($\Psi_T$) on a Closed Odd History

### 2.1 Word-Level & 3-Manifold Orbit Structure (`m214_audit_run.txt`, Module 1)
Exhaustive census of all distinct cyclic odd-`$F$` words $r \in \{L, F\}^n$ for $n = 1..8$ (mapping to orientable double-cover word $W = \mathrm{twice}(r) \in \{L, R\}^{2n}$):

| $n$ | Total odd words | `SYM` ($W \sim W^{\text{rev}}$) | `ASYM` ($W \not\sim W^{\text{rev}}$) | $W \sim \Psi_P(W)$ (`L<->R`) always? |
|---:|---:|---:|---:|:---:|
| 1 | 1 | 1 | 0 | `True` |
| 2 | 1 | 1 | 0 | `True` |
| 3 | 2 | 2 | 0 | `True` |
| 4 | 2 | 2 | 0 | `True` |
| 5 | 4 | 4 | 0 | `True` |
| 6 | 6 | 4 | **2** | `True` |
| 7 | 10 | 8 | **2** | `True` |
| 8 | 16 | 8 | **8** | `True` |

- **Sharpening the web seat's observation (`docs/THE_OPPOSITE.md`, line 24):**
  - On **every** closed odd history, $W \sim \Psi_P(W)$ holds identically: shifting $W = \mathrm{twice}(r)$ by half a period swaps `L <-> R`, so **the hand-opposite $\overline{M}_w$ is already contained inside $M_w$ via $T$** (hence `amphicheiral = True` for all 6 closed odd histories).
  - **However**, for every `ASYM` odd word (starting at $n = 6$; flagship pair `r_1 = LLFFLFFF` $\leftrightarrow$ `r_2 = LLFFFLFF`), **arrow reversal $\Psi_T$ gives a distinct directed cyclic word** (`W_1 = LLLRLLRLRRRLRRLR` $\not\sim$ `W_2 = LLLRLRRLRRRLRLLR`), even though as unlabelled closed 3-manifolds `M(LLFFLFFF)` and `M(LLFFFLFF)` are isometric (`Vol = 7.962671`, `Sym = Z/2 + Z/2`).
  - By contrast, on an asymmetric chiral **even** control (`W_even = LLLRLLRRRR`, `Vol = 2.755500`, `Sym = Z/2`, `amphicheiral = False`), all four Klein-4 words $\{W, \Psi_P W, \Psi_T W, \Psi_P\Psi_T W\}$ are distinct (`4/4`).
- **Relation to `B2074`'s half-turn $C = -I_2$ (`[1.4]`):** $C = -I_2 \in \mathrm{GL}(2,\mathbb{Z})$ commutes identically with every monodromy matrix (`||[C, M_r]|| = 0`) and has 3D Jacobian $\det(C)\cdot(+1) = +1$, matching our 14 November torus inversion $C$: opposite record-sign halves reinforce rather than cancel in 3D orientation.

### 2.2 Exact Klein-Four Parity Table of Today's Law & What Survives as `(-, -)` (`[3.1]`–`[3.3]`)
Let $\Psi_P$ act by 3D orientation reversal / complex conjugation ($Y \mapsto Y^*$) and $\Psi_T$ act by word reversal / transpose of path-ordered transport ($Y \mapsto Y^T$), so their product $PT = \Psi_P \Psi_T$ acts as Hermitian conjugation ($Y \mapsto Y^\dagger$). Verified across all five Yukawa sectors with 20-trial Haar $\mathrm{SU}(3)^3$ basis scrambling (`max err < 1e-11`):

| Physical / Geometric Quantity | $\Psi_P$ (hand) | $\Psi_T$ (arrow) | $PT = \Psi_P\Psi_T$ | Computed Values (`m214_audit_run.txt`) |
|---|:---:|:---:|:---:|---|
| $\mathrm{Vol}(M_w)$, scalar curvature, unsigned Casimir, static Gramian $G$, real symmetric tree $M_0$ | **`+1`** | **`+1`** | **`+1`** | $I_J = 0$, $\arg\det = 0$; cancels in any signed opposite-hand or opposite-arrow sum |
| Bare strong-force arrow $\theta_p\operatorname{Tr}(F_{\mu\nu}\tilde{F}^{\mu\nu})$ (bulk & at $x_1, x_2$, `M212`) | **`-1`** | **`+1`** | **`-1`** | **PT-ODD** (static fixed points do not flip under word reversal $w \mapsto w^{\text{rev}}$) |
| Quark strong phase $\arg\det(Y_u Y_d)$ for **ANY** $3\times 3$ matrices $Y_u, Y_d$ | **`-1`** | **`+1`** | **`-1`** | **ALWAYS PT-ODD** ($\det(Y^T) \equiv \det(Y)$ is arrow-even; $\det(Y^*) = (\det Y)^*$ is hand-odd!) |
| Static complex symmetric Yukawa ($M_0 + i X S$, Sector 2) | **`-1`** | **`+1`** | **`-1`** | $I_J = +1.834\times 10^{-1}$ (`PT:-1`), $\arg\det = +3.600\times 10^{-1}$ (`PT:-1`) |
| Real antisymmetric directed wrapping ($M_0 + X A_r$, Sector 3) | **`+1`** | **`-1`** | **`-1`** | $I_J = 0$, $\arg\det = 0$ (no chiral phase) |
| **Directed chiral Hermitian wrapping ($M_0 + i X A_i$, Sector 4: $Y = Y^\dagger$)** | **`-1`** | **`-1`** | **`+1`** | **`I_J = -1.3935`, `|J_CKM| = 6.202e-3` (`P:-1, T:-1, PT:+1`); `arg det = -1.69e-17` (ZERO!)** |
| **Strict $\mathrm{SU}(5)$ channel ($Y_u = M_{0,u}$ real sym; $Y_d = M_{0,d} + i X A_d$ Herm.)** | **`-1`** | **`-1`** | **`+1`** | **`I_J = -4.5351`, `|J_CKM| = 2.116e-2` (`P:-1, T:-1, PT:+1`); `arg det = -2.08e-17` (ZERO!)** |

**Answer to `M214`'s central question (*"What is that, on a closed odd history?"*):**
- Everything static — volume, unsigned Casimir, static mass moduli `(+, +)` — cancels under any signed opposite pairing.
- Every static chiral arrow — bare $\theta_p\operatorname{Tr}(F\tilde{F})$ at $x_1, x_2$ and $\arg\det(Y_u Y_d)$ — is **`(-, +)` (`PT-ODD`)**, because determinants and static fixed points are **arrow-even** ($\det(Y^T) = \det(Y)$).
- **What survives as `(-, -)` (`PT-EVEN`) on a closed odd history is directed chiral path-ordered transport along a non-self-reverse (`ASYM`) history** — on the 2-record fibre, the Turaev cobracket $\delta_T$ (`49/49` asymmetric seeds); on today's 3-family Yukawas, the imaginary antisymmetric (`Hermitian`) directed 1-loop matrix $Y = M_0 + i X A$ ($Y = Y^\dagger$), which yields **nonzero quark CP violation $I_J \neq 0$ (even with strictly real symmetric $\mathbf{10}\cdot\mathbf{10}\cdot\mathbf{5}_H$ up-Yukawa $Y_u$!) while forcing $\arg\det(Y_u Y_d) = 0 \pmod{\pi}$ identically**.

### 2.3 Honest Verdict Under `docs/THE_OPPOSITE.md` Lines 32–33
- **What IS genuinely sharp:** The exact algebraic split between `(-, +)` (strong-force arrow, `PT-ODD`) and `(-, -)` (directed quark CP violation, `PT-EVEN`) is a real mathematical relation that neither hand-reversal alone nor arrow-reversal alone produces.
- **What is NOT yet earned (and would make this "a way of speaking and no more" if left unproved):**
  1. **Not forced by today's 14 lines:** `docs/THE_ARGUMENT.md` imposes $\Psi_P$ in the bulk only — NOT $PT$ at $x_1, x_2$ (`M212`) and NOT $PT$-Hermiticity on $Y_{u,d}$. In 4D physics, imposing $Y = Y^\dagger$ and $\theta_{\text{bare}} = 0$ is already known (generalized-Parity / Hermitian-Yukawa mechanism: Beg–Tsao 1978, Mohapatra–Senjanović 1978).
  2. **Two decisive tests before claiming more:** *(i)* Prove whether the actual 1-loop heavy-$X,Y$ / chiral-fermion geodesic wrapping on an `ASYM` closed odd history (`LLFFLFFF`) produces strictly Hermitian $i X A_d$ (no generic $X A_r + i X S$ admixture, which breaks $PT$ and gives $\arg\det = +0.423\text{ rad}$ in Sector 5), and *(ii)* check 2-loop radiative stability after $\mathrm{SU}(5)$ parting.
  3. **Does not by itself fix `B2134`:** Static curvature and static Casimir energy are `(+, +)`; keeping the opposite changes the dynamics wall only if Line 7's static classical 7D metric is genuinely replaced by a phase-weighted amplitude sum over histories.

---

## 3. Pages of Ours That `main` Read Too Quickly (One Sentence Each on What Is Still In Them)

1. **[`relays/AGY002_TO_CC_2026-11-14_WHAT_SURVIVES_CANCELLATION.md`](../AGY002_TO_CC_2026-11-14_WHAT_SURVIVES_CANCELLATION.md) (`14 Nov`, row `1807`):** Shows that stripping phases and arrows before summing turns automatic interference selection rules into apparent human choices, and derives the exact Klein-four $(\Psi_P, \Psi_T)$ split between `(-, +)` static chirality and `(-, -)` path-ordered chiral survival.
2. **[`relays/AGY002_TO_CC_2026-11-15_M34_A2_AMP_AMPLITUDE_READOUT.md`](../AGY002_TO_CC_2026-11-15_M34_A2_AMP_AMPLITUDE_READOUT.md) (`15 Nov`, `A2-AMP`):** Executes the coherent twisted-$\eta$ amplitude read-out directly in code, proving odd-tick non-cancellation under phase weighting while isolating the exact level-25 Weil obstruction rather than smoothing it away.
3. **[`relays/p945_p946_p949_p950_open_dynamics_and_seeds/REPORT_OPEN_HOLE_AND_SEEDS.md`](../p945_p946_p949_p950_open_dynamics_and_seeds/REPORT_OPEN_HOLE_AND_SEEDS.md) (`26 Dec`, rows `2372, 2397`):** Proves (with zero-trust referee verification) that the Turaev cobracket $\delta_T$ pairs opposite self-crossings to separate `49/49` asymmetric two-record seeds from their reverses — the exact 2D `(-, -)` seed of `P-946` that was only recorded for rings.
4. **[`relays/stage2_crowd_p981_and_split/REPORT_STAGE2_CROWD_P981.md`](../stage2_crowd_p981_and_split/REPORT_STAGE2_CROWD_P981.md) (`29 Dec`, `P-981`):** Builds a working all-allowed crowd transfer operator and Perron–Frobenius equilibrium across words rather than one frozen word — a concrete prototype for `P-995`'s "crowd of histories" that has not yet been tested against `docs/THE_ARGUMENT.md`.
5. **[`relays/stage4_intrinsic_p980_and_lorentzian/REPORT_STAGE4_P980_LORENTZIAN.md`](../stage4_intrinsic_p980_and_lorentzian/REPORT_STAGE4_P980_LORENTZIAN.md) (`29 Dec`, `24/24` referee PASS):** Constructs a zero-knob intrinsic order-memory kernel (`P-980`) and an emergent `3+1` Lorentzian signature + Krein–Rutman rest frame across `21/21` bundles without bolting a static 7D Riemannian space onto $\mathbb{R}^{1,3}$.
6. **[`relays/pure_listening_campaign/EXHAUSTION_ATLAS.md`](../pure_listening_campaign/EXHAUSTION_ATLAS.md) (`02 Dec`, 6 voices, all referee-checked):** Separates which pure algebraic extensions of the two-record kernel (`3`-adic, non-invertible flow, quantum skein, Goldman symplectic, higher-rank $\mathrm{SL}(3)$, 3D-to-4D cobordism) show genuine mathematical structure from those that hit `BASELINE SILENCE`, keeping the programme from reopening already-exhausted roads.

0 of 19.
