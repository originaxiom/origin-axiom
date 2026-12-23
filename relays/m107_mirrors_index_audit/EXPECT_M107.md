# EXPECT_M107 — Pre-Registered Hostile Referee Expectations for `THE_MIRRORS_INDEX.md`

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Card:** `M107` (`origin/main` @ `a831bd580`, P-889, P-891)  
**Target:** Builder's `THE_MIRRORS_INDEX.md` (in its `M141` handoff folder on `cld/cool-hamilton-k9eqvo @ eb1ff31b5`).  
**Blindness Declaration:** This file is written and committed **before** fetching or opening `cld/cool-hamilton-k9eqvo @ eb1ff31b5` or `THE_MIRRORS_INDEX.md`.

---

## 1. Pre-Registered Proof-Step Attack Checklist (Item 1)

We will audit every claimed step as a hostile referee whose job is to break it:

1. **Operator algebra ($m^2 = 1$ and $m D = -D m$):**
   - Check explicitly in $\mathbb{H}^3$ Dirac coordinates whether the mirror lift $m$ satisfies $m^2 = +1$ (not $-1$) and $m D = -D m$ (not $+D m$).
   - Check whether the lift $U_T$ on a mirror-invariant flat unitary representation $\rho: \pi_1(M) \to U(r)$ always satisfies $U_T^2 = +I$ (or $\rho(T^2)$), whether $U_T \mapsto -U_T$ flips both $\operatorname{tr}(m|_{\ker D})$ and $S$ consistently, and whether real vs pseudoreal/quaternionic bundles obstruct $m^2 = +1$.
2. **Manifoldness of $M/T$ ($T$ fixed-point-free):**
   - Verify explicitly whether the builder's deck transformation $T$ on $\mathbb{H}^3$ is a fixed-point-free glide reflection generating the smooth non-orientable Gieseking manifold $M/T$ ($T^2 \in \pi_1(M)$ non-trivial), or whether any coset $g T$ has fixed points in $\mathbb{H}^3$ (making $M/T$ an orbifold with fixed locus, which would add a local Lefschetz term to the index).
3. **Non-orientable 3-manifold APS vs equivariant APS & cusp cylinder decay:**
   - Classical APS (1975) applies to **compact even-dimensional oriented** manifolds with product boundary. Here $M$ is **non-compact, 3-dimensional**, and $M/T$ is **non-orientable**.
   - Check whether the proof properly invokes **Donnelly's equivariant APS theorem** (or non-orientable $\mathrm{Pin}^\pm$ / twisted-orientation APS) together with the **cusp-end / $L^2$ index reduction** (conformal rescaling from the hyperbolic warped cusp $ds^2 = (dt^2 + dx^2 + dy^2)/t^2$ to a metric cylinder, verification that $L^2_{\text{hyp}}$ zero modes correspond exactly to decaying APS cylinder modes when $\ker D_\partial = 0$, and verification that no continuous-spectrum / scattering / extended-$L^2$ defect enters when there is no zero-frequency cusp line).
4. **Index theorem signs:**
   - Independently re-derive the sign of $\operatorname{tr}(m|_{\ker D}) = \pm \frac{1}{2} \eta_T(D_\partial, 0)$ from the boundary normal orientation ($\partial_t$ inward vs outward), the splitting $D = \sigma_3(\partial_t + D_\partial)$, and the $\pm 1$ eigenspaces of $m$.
5. **The alternating $\eta$-invariant sum at $s = 0$:**
   - Independently evaluate $\eta_{\text{alt}}(\alpha, s) = \sum_{n \in \mathbb{Z}} (-1)^n \operatorname{sgn}(n + \alpha) |n + \alpha|^{-s}$ analytically via Hurwitz/Lerch zeta functions and numerically by high-precision analytic continuation at $s = 0$:
     - Check its exact value on $\alpha \in (0, 1)$, its anti-periodicity under $\alpha \mapsto \alpha + 1$, its behavior at $\alpha \in \mathbb{Z}$ (zero-frequency cusp line), and how the 2D torus frequency lattice reduces to this 1D alternating sum under $T$ (pairing non-fixed frequencies vs keeping $T$-fixed cusp lines).

---

## 2. Pre-Registered Independent Numerical Check Plan (Item 2)

Using **only our own Dirac solver** (`relays/a2_w1_dirac_derivations/a2_w1_b2041.py` / `m104_extract.py` architecture, zero builder code):
- **Level 4:** Re-check mirror-invariant bundles in `2T x H_4` (both hitting bundles with nonzero $\ker D$ — including the `2'' x 15` / `2' x 18` pair and `3 x 13` — and non-hitting controls where $\ker D = 0$), directly computing the action of $m$ on our independently solved zero-mode basis and comparing $\operatorname{tr}(m|_{\ker D})$ against $-S/2$.
- **Level 8:** Independently construct mirror-invariant flat unitary bundles at **level 8** (from $\pi_1(M)$ quotients at level 8, including both hitting bundles with large $|S|/2$ and non-hitting or borderline bundles), solve $\ker D$ with our own solver at two heights + unseen OOS points, and directly compare $\operatorname{tr}(m|_{\ker D})$ against $-S/2$.

---

## 3. Pre-Registered Verdict Structure (Item 3)

We will classify `THE_MIRRORS_INDEX.md` honestly as one of:
- **THEOREM AS WRITTEN** (every step rigorous, all signs and analytic continuations exact, 100% agreement with our independent level-4 and level-8 solver);
- **TRUE FORMULA, INCOMPLETE PROOF** (formula $\operatorname{tr}(m|_{\ker D}) = -S/2$ holds on all valid bundles, but specific proof steps — e.g. cusp compactness, non-orientable/equivariant APS justification, sign convention, or bundle-lift hypothesis — have gaps; we will state the exact missing lemmas/hypotheses needed to make it a theorem); or
- **FALSE / COUNTEREXAMPLE FOUND** (explicit bundle satisfying the stated hypotheses where $\operatorname{tr}(m|_{\ker D}) \neq -S/2$, or an irredeemable algebraic/analytic error).
