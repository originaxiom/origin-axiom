# Pre-Registered Hostile Expectations — `M128` (`B2066`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Target:** `B2066` on `origin/main @ 810649568` (unread; not yet fetched or opened).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `P-905` & `P-911` untouched; `ZERO_NON_RELAY_DIFFS`.

## Pre-Registered Expectations & Attack Plan (Committed Before Reading `B2066`)

1. **Item 1 (Sign on the fibre undone on every spinor — with mass or gauge field?):**
   - For a free spinor (massless or with a constant scalar mass $m$) on flat Hantzsche–Wendt over `-1`, the constant quaternion unit $q_\chi \in Q_8 \subset SU(2)$ commutes with $D + m$ and $T$, so 1-loop free spinors are blind to $\chi$.
   - However, with an interacting gauge field (2-loop diagrams connecting $Q, L$ to $u, d, e$ via $X, Y$ bosons, or a Yukawa coupling, or a non-commuting $SU(2)$ gauge field), $q_\chi$ cannot undo $\chi$ on $Q, L$ without transforming the interaction vertices.

2. **Item 2 (7D boson traces `1` for half-turn, `3` for mirror, and dropping the `-1` localized term):**
   - On 7D vector minus 2 ghosts: mirror $(+1,+1,-1) \implies 4 + 1 - 2 = 3$; half-turn $(+1,-1,-1) \implies 4 - 1 - 2 = 1$; inversion $(-1,-1,-1)$ at a special point $\implies 4 - 3 - 2 = -1$.
   - In the heat kernel, the inversion $(-I_3)$ integrates to $\propto s^{-2}$ — a **4D-localized UV-divergent brane-tension term** ($\sim \Lambda_{\text{UV}}^4$) at the special points! We will check whether the special points carry non-trivial $P^\chi$ holonomy: if so, the localized `-1` term is $\chi$-dependent and dropping it is a renormalization / brane-tension counterterm choice, not an automatic cancellation.

3. **Item 3 (Is the list of 14 fields whole?):**
   - We will independently enumerate ALL flat $SU(5)$ backgrounds on three ticks closed (`Hantzsche–Wendt / (-1)`) with $V_T = I_5$, checking both abelian ($\mathbb{Z}_2^2 \to SU(5)$) and non-abelian ($Q_8 \to SU(5)$) homomorphisms, to test whether `14` is complete.

4. **Item 4 ("One loop, massless" vs "energy does not choose the split"):**
   - Strictly proves only that *this* (1-loop, massless, flat-metric, zero-brane-tension) energy does not choose the split — silent on 2-loop fermion–boson interactions, massive/KK fields, localized special-point counterterms, and metric back-reaction.

5. **Item 5 ("It would take 3 + 2 and not 4 + 1"):**
   - We will audit the exact claim and check whether `3 + 2` (12 massive bosons) vs `4 + 1` (8 massive bosons) is stated strictly within its limits.
