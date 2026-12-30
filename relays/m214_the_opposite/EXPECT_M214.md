# Cold Pre-Registration & Expectations: Card `M214` (The Opposite `P-994` on `docs/THE_ARGUMENT.md` — Hand, Arrow, Phase Cancellation, & What Survives on a Closed Odd History)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `18e439f44` (`Card M214`, `P-994`, `P-995`, referencing our 14 Nov page `relays/AGY002_TO_CC_2026-11-14_WHAT_SURVIVES_CANCELLATION.md`)  
**Strict Blinding Custody:** Committed **strictly BEFORE** fetching `18e439f44`, opening `docs/THE_OPPOSITE.md`, or running any `M214` computation. (Only our own `relays/` pages from Nov–Dec 2026 were reviewed.)  
**Policy:** **The law alone.** Strictly **`0 of 19`** (zero reference to measured outcomes), **`ZERO_NON_RELAY_DIFFS`**.

---

## Pre-Registered Cold Expectations

### 1. Where Today's Page (`docs/THE_ARGUMENT.md`) Took a Size and Dropped Its Phase, or Took an Average and Dropped Its Direction
Translating our 14 November diagnosis (*"we took positive moduli and undirected averages inside each history before summing, stripping the phases and the arrow"*) directly onto today's 14-line closed-odd-history frame (`docs/THE_ARGUMENT.md`):

1. **Vacuum / Casimir / Rest (`B2134`, `M206`, `M209`):** We summed positive-definite Riemannian energy densities / unsigned heat kernels (`e^{-ell_gamma}`) on one single frozen manifold $M_w$, discarding both the loxodromic **twist phase** $e^{i s \phi_\gamma}$ of every complex geodesic length $\lambda_\gamma = \ell_\gamma + i\phi_\gamma$ and the **signed interference** between opposite orientations ($M_w$ vs $\overline{M}_w$) and reversed word-arrows ($w$ vs $w^{\text{rev}}$).
2. **Wave Norms, Yukawa Cup Product $M_0$, & 1-Loop Wrapping (`M202`, `M204`, `M210`):** We formed positive-definite Hermitian Gramians $G_{ab} = \langle \alpha_a, \alpha_b \rangle_{L^2}$ and unsigned moduli ($R = |m_2/m_3|$, $|J_{\text{CKM}}|$) on one chosen word, stripping the orientation sign of $[M_w]$ and the directed arrow of closed geodesics $\gamma$ vs $\gamma^{-1}$ (and dropping the pairing of $w$ with $w^{\text{rev}}$).
3. **Chiral Count & Point Terms (`B2083`, `M212`):** Treating $M_w / T$ as one static classical background with arbitrary local coefficients at $x_1, x_2$ drops the symmetry pairing a history with its opposite hand ($\overline{M}_w$) and reversed arrow ($w^{\text{rev}}$), letting arbitrary static local couplings (point tensions, point $\theta_1, \theta_2$) appear as free constants instead of testing which combinations cancel vs survive under $(\Psi_P, \Psi_T)$.
4. **Single-Word Selection (`B2131`, Weak Place 10):** Keeping one frozen closed word $w$ instead of a phase-weighted sum over all closed odd histories $\operatorname{Tr}(\mathcal{L}^n)$ drops the interference between words and their opposites/reverses, turning selection into a hand-picked word choice.

### 2. The Four Signs of Hand ($\Psi_P$) and Arrow ($\Psi_T$) on a Closed Odd History $M_w$
For a closed curved odd history $M_w = \mathrm{b}++(\mathrm{twice}(r))(0,1)$ with orientation-reversing involution $T$ ($T^2 = 1$, $\det T = -1$), we expect the Klein-four parity classification $(\Psi_P, \Psi_T)$ — where $\Psi_P$ reverses 3D hand/orientation ($M_w \mapsto \overline{M}_w$) and $\Psi_T$ reverses word arrow ($w \mapsto w^{\text{rev}}$, reversing the order of moves `L, F`) — to behave as follows:

- **Amphicheirality & Word-Reverse Structure (to be tested directly in SnapPy on `LFLFLFFF` vs `LLFFLFFF` & `LLFFFLFF`):**
  - Because $T$ is an orientation-reversing isometry of $M_w$, **every** closed odd history is already amphicheiral ($M_w \cong \overline{M}_w$ via $T$).
  - For a **self-reverse** word (`SYM`: e.g. `LFLFLFFF`), $w^{\text{rev}}$ is cyclically conjugate to $w$, so any arrow-odd observable (`(-)` under $\Psi_T$) MUST vanish identically on `SYM` words!
  - For a **non-self-reverse** pair (`ASYM`: `LLFFLFFF` and `LLFFFLFF = rev(LLFFLFFF)`), the two words have identical volume (`7.962671`) and unsigned length spectrum, **but** opposite word-arrow $\Psi_T$: we expect `LLFFLFFF` and `LLFFFLFF` to be isometric as unlabelled 3-manifolds while having **opposite signs on directed/path-ordered invariants** (such as antisymmetric 1-loop holonomy / Jarlskog-type directed traces)!
- **What Cancels vs What Survives Under Opposite + Reverse Pairing:**
  - **`(+, +)` (even in hand, even in arrow):** Volume, scalar curvature, Laplacian spectrum, unsigned geodesic lengths $\ell_\gamma$, static Casimir energy $E_{\text{Cas}}$, undirected mass moduli. These survive an unweighted sum, **and cancel identically in any signed (opposite-paired) sum**.
  - **`(-, +)` (odd in hand, even in arrow):** Orientation $[M_w]$, bare 4D topological density $\operatorname{Tr}(F\tilde{F})$ at $x_1, x_2$, static chiral index $L(T) = 3$, static tree cup product $M_0$ (with fixed basis). These flip under $\Psi_P$ and survive $\Psi_T$ — so they **cancel under arrow-antisymmetrization** (and cancel in a hand-even sum).
  - **`(+, -)` (even in hand, odd in arrow):** Real directed transport along the word without hand/twist (e.g. real antisymmetric transport $M_1 - M_1^T$). Cancels under hand-antisymmetrization.
  - **`(-, -)` (ODD IN HAND AND ODD IN ARROW — the sole survivor of a fully opposite-and-reverse signed pairing):**
    - We expect that on a closed odd history $M_w$, **ONLY a quantity that is simultaneously chiral/hand-odd AND path-ordered/arrow-odd along the closed history survives `(-, -)` pairing** — specifically:
      1. **Directed chiral holonomy / screw-twisted path-ordered transport** along oriented closed geodesics $\gamma$ weighted by both their complex twist $\sin(\phi_\gamma)$ (or chiral $\gamma_5$/spinor phase) and their directed non-Abelian / 3-family path ordering (which vanishes on every self-reverse `SYM` word and flips sign between `LLFFLFFF` and `LLFFFLFF`!).
      2. **Crucial hostile self-check (could it ALSO cancel to zero on an odd history?):** Because $T$ itself maps every oriented geodesic $\gamma$ of complex length $\ell_\gamma + i\phi_\gamma$ to $T_*(\gamma)$ of complex length $\ell_\gamma - i\phi_\gamma$ **inside the SAME manifold $M_w$**, we MUST explicitly test in SnapPy + matrix code whether the $T$-involution inside $M_w$ pairs $\gamma \leftrightarrow T_*(\gamma)$ in a way that **kills** naive `(-, -)` sums inside $M_w$, OR whether on `ASYM` histories (`LLFFLFFF`) the combined `PT` (`hand * arrow`) chiral-directed invariant genuinely survives nonzero!

### 3. Honest Pre-Registered Boundaries (What Would Prove Us Wrong)
1. **If `LLFFLFFF` and `LLFFFLFF` turn out to have ZERO `(-, -)` chiral-directed asymmetry** once $T$-involution pairing is enforced on $M_w / T$, then even the `(-, -)` sector vanishes on a closed odd history (showing that the odd turn $T$ kills the 14 Nov `(-, -)` survivor unless `T` itself is coupled to arrow reversal!).
2. **Even if a `(-, -)` directed chiral invariant survives on `ASYM` closed odd histories:** we do **not** expect opposite-pairing alone to automatically fix the 7D static Einstein stability wall (`B2134`) unless the classical 7D static metric (Line 7) is genuinely replaced by a signed/complex amplitude sum over histories.

0 of 19.
