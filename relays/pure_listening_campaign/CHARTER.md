# Independent Pure Listening Campaign Charter (`agy-002`, `0 of 19`)

- **Date:** `2026-12-02`
- **Seat / Branch:** `agy-002`, `agy-002/verify` (base commit `8bd6cf3ae04abe4668c2e349262d53b1bd2acc6a`)
- **Directory Scope:** `relays/pure_listening_campaign/` ONLY (`ZERO_NON_RELAY_DIFFS`; **ZERO** new Claim Cards in `relays/claims/` per `M87` item 3 unless a result genuinely lands on a locked roadmap step).
- **Epistemic Discipline:** Strictly **`0 of 19`**. Zero Frame C scaffolding, zero Standard Model targets, zero experimental ratios, zero fitting. We listen to what the bare mathematical object ($F_2 = \langle a, b \rangle$, its character varieties, automorphisms, endomorphisms, canonical quantization, symplectic geometry, higher-rank lift, and 3D $\to$ 4D census topology) actually produces on its own — recording **Genuine Structural Gems** and **Proved Exhaustion / No-Go Walls** with equal honesty.

---

## Non-Negotiable Verification Rules (All 6 Voices)

1. **Pre-registration:** This Charter is committed to git before any voice computation runs.
2. **Exact & Deterministic:** Every voice script `voiceN_<slug>.py` uses `python3 -I`, zero RNG, zero bare AST float literals in authoritative logic, and zero hardcoded verdict booleans (Guardrail #2: every identity, eigenvalue, fixed point, relation, and invariant is computed directly from explicit algebraic/geometric objects).
3. **Adversarial Control:** Every voice script supports `--control`, introducing a concrete mathematical perturbation that MUST fail cleanly (exit code `1`, `0` stderr) to prove the verifier is live and non-tautological.
4. **Independent Cold-Room Zero-Trust Referee:** Every voice is independently audited by a fresh cold-room referee script `voiceN_<slug>_referee.py` with **zero imports** of the producer script, using disjoint algorithms, required to reach `VERDICT: PASS` with `0` unresolved defects.
5. **No Duplication:** Never re-prove `B1983–B2010` or `a2_listening_tower_v4` (`L1–L3`: mod-$3^k$ step sizes `[2,2,3,7,7,7,12]`, `B2010` `S_3 x Z_3` exceptions, `B2008` mirror lock). Every voice pushes into genuinely unheard mathematical territory.

---

## The Six Unheard Native Voices

### Voice 1 — The 3-Adic Bridge $\mathcal{V}_{-2}(\mathbb{Z}_3)$ & Real-to-$p$-Adic Spectral Dichotomy (`B1992`'s Open Question)
- **Object:** The Markoff cubic $f(x, y, z) = x^2 + y^2 + z^2 - x y z = 0$ ($\kappa = -2$) over $\mathbb{Z}/p^k\mathbb{Z}$ and $\mathbb{Z}_3$, together with the real integer Markoff tree rooted at $(3, 3, 3)$, the 3-regular Vieta Schreier operator $T_V = \frac{1}{3}(V_1 + V_2 + V_3)$, and the 4-regular $\mathrm{SL}(2,\mathbb{Z})$ walk $W_{\text{sym}} = \frac{1}{4}(L + L^{-1} + R + R^{-1})$.
- **Falsifiable Questions:**
  1. **Exact 3-adic valuation & shell structure:** Where does the infinite real Markoff tree sit inside $\mathbb{Z}_3^3$? Does it remain trapped on a single 3-adic sphere around $(0,0,0)$, and how do the singular-cone shells $v_3 \ge 1$ scale in $|\mathcal{V}_{-2}(\mathbb{Z}/p^k\mathbb{Z})|$ (the Igusa $p$-adic point-count series for $p = 2, 3, 5$)?
  2. **Vertical 3-adic amenability vs horizontal prime expansion:** Compute the exact spectral gap $1 - \lambda_2$ of $T_V$ and $W_{\text{sym}}$ on the non-zero Markoff orbit $\mathcal{O}_{3^k}$ ($k = 1, 2, 3, 4$; sizes `8, 72, 648, 5832`) AND horizontally across prime orbits $\mathcal{O}_p$ ($p = 2, 3, 5, 7, 11, 13, 17, 19$). Does the 3-adic tower lose its spectral gap ($\lambda_2(3^k) \to 1$, continuous spectrum to $0$ in the pro-3 limit) while the horizontal prime sequence retains a uniform Bourgain–Gamburd gap?
  3. **Real-tree folding & equidistribution:** Does the real Markoff tree (depths $D \le 12$) hit 100% of $\mathcal{O}_{3^k}$ ($k = 1, 2, 3$) and converge to uniform Haar measure on $\mathcal{O}_{3^k}$?
- **Exhaustion Criterion:** Complete exact valuation theorem, exact Igusa count table for $p = 2, 3, 5$, exact spectra through $k = 4$ and $p = 19$, and real-tree equidistribution measurements.

### Voice 2 — Non-Invertible Strata $\mathrm{End}(F_2)$ (The $\kappa$-Flow, Commutator Obstruction & Arrow of Time)
- **Object:** Primitive non-invertible endomorphisms $\phi: F_2 \to F_2$ inducing exact polynomial maps $\Phi_\phi: \mathbb{C}^3 \to \mathbb{C}^3$ on $(x, y, z) = (\operatorname{tr} A, \operatorname{tr} B, \operatorname{tr}(AB))$ and acting on the compact $\mathrm{SU}(2)$ character ball $\mathcal{B}_{\text{SU}(2)} = \{(x,y,z) \in [-2,2]^3 : \kappa \in [-2,2]\}$.
- **Falsifiable Questions:**
  1. **Exact commutator-foliation obstruction:** Does ANY non-invertible endomorphism in a systematic catalog of short endomorphisms (power maps $(a^m, b^n)$, period-doubling $(ab, a^2)$, Thue–Morse $(ab, ba)$, skewed $(ab, b^2)$, $(a^2 b, a b^2)$, etc.) preserve the $\kappa$-foliation ($\kappa' = f(\kappa)$ independent of $(x,y,z)$), or does non-invertibility necessarily shear across leaves?
  2. **Exact fate of $(0,0,0)$ vs $(2,2,2)$ and finite cyclotomic bound states:** Classify the exact orbit, stability (Jacobian eigenvalues at $(0,0,0)$ and $(2,2,2)$), parity selection (e.g., odd vs even powers preserving $(0,0,0)$ vs collapsing it to $\kappa = +2$), and preimage branching degree of $\Phi_\phi$.
  3. **Irreversible $\kappa$-flow & arrow of time on $\mathcal{B}_{\text{SU}(2)}$:** Pushing forward the canonical Haar measure on $\mathrm{SU}(2) \times \mathrm{SU}(2)$ (and exact grid/moment evolution) under non-invertible $\phi$, what is the exact stationary/pushed $\kappa$-density on $[-2, 2]$? Does an intrinsic attractor or preferred $\kappa^*$ emerge, or does Haar measure remain invariant / relax to Wigner semicircle?
- **Exhaustion Criterion:** Exact symbolic trace maps derived from $2\times 2$ $\mathrm{SL}(2)$ matrices for the full catalog, exact fixed-point stability & parity theorems, and deterministic measure-pushforward / moment evolution on $\mathcal{B}_{\text{SU}(2)}$.

### Voice 3 — Canonical Quantization: Kauffman Bracket Skein Algebra $\mathrm{Sk}_A(\Sigma_{1,1})$
- **Object:** The unique canonical non-commutative deformation of $\mathbb{C}[\mathcal{V}_\kappa]$: the Bullock–Przytycki / Kauffman bracket skein algebra $\mathrm{Sk}_A(\Sigma_{1,1})$ with cyclic relations $A X Y - A^{-1} Y X = (A^2 - A^{-2}) Z$, central boundary Casimir $\Omega_A$, and exact Chekhov–Fock 3-shear quantum trace embedding.
- **Falsifiable Questions:**
  1. **Exact algebraic quantization & quantum $\mathrm{SL}(2,\mathbb{Z})$:** Verify symbolically $[\Omega_A, X] = [\Omega_A, Y] = [\Omega_A, Z] = 0$, the exact Chekhov–Fock embedding into the 3-generator quantum torus ($Z_i Z_{i+1} = A^4 Z_{i+1} Z_i$, central $H = Z_1 Z_2 Z_3$), and exact quantum automorphisms $L_A, R_A, C$.
  2. **Roots of unity & Bonahon–Wong Chebyshev–Frobenius center ($N = 2, 3, 4, 5, 6, 7$):** Construct explicit finite-dimensional irreducible matrix representations at $q = A^2 = e^{2\pi i / N}$, verify $T_N(X) = x_{\text{cl}} I, T_N(Y) = y_{\text{cl}} I, T_N(Z) = z_{\text{cl}} I, T_N(\Omega_A) = \kappa_{\text{cl}} I$, and test whether singular classical points like $(0,0,0)$ exhibit dimension collapse / reducibility vs generic smooth points.
  3. **Quantum modular matrices & selection test:** Construct explicit quantum intertwining matrices $U_S, U_T$ on the finite-dimensional irreps, verify their projective $\mathrm{SL}(2,\mathbb{Z})$ relation $(U_S U_T)^3 = e^{i\phi} U_S^2$, and test whether quantization canonically selects any special level $N$ or classical point — or yields an unobstructed flat tower over all $N \ge 2$.
- **Exhaustion Criterion:** Complete symbolic derivation, explicit verified matrix irreps across $N = 2..7$ (both generic and singular $(0,0,0)$), exact Chebyshev–Frobenius checks to `< 1e-12`, and projective modular matrix spectrum.

### Voice 4 — Canonical Goldman Symplectic Geometry on Compact $\mathrm{SU}(2)$ Leaves ($\kappa \in (-2, 2)$)
- **Object:** The compact real character sphere $\mathcal{V}_\kappa^{\text{SU}(2)}$ for $\kappa = 2\cos\theta \in (-2, 2)$ ($\theta \in (0, \pi)$) equipped with Goldman's canonical symplectic 2-form $\omega = \frac{dx \wedge dy}{2z - xy}$ and area-preserving $\mathrm{SL}(2,\mathbb{Z})$ diffeomorphisms $L, R$.
- **Falsifiable Questions:**
  1. **Exact symplectic volume law $V(\theta)$:** Compute the symplectic area $V(\theta) = \int_{\mathcal{V}_{2\cos\theta}^{\text{SU}(2)}} |\omega|$ directly by high-precision quadrature across $\theta \in (0, \pi)$ and prove its exact closed-form Duistermaat–Heckman law, including exact pinch asymptotics at $\theta \to \pi^-$ (approaching $(0,0,0)$) and $\theta \to 0^+$ (the pillowcase $T^2/\mathbb{Z}_2$).
  2. **Action-angle twist periods:** Verify directly that $\alpha = \arccos(x/2)$ is an exact global action variable (constant Hamiltonian period on every regular level circle of $x$!).
  3. **Chaos & mixing curve across $\kappa \in (-2, 2)$:** Compute the exact deterministic Lyapunov exponent $\lambda_{\text{Lyap}}(RL; \kappa)$ of the Anosov-like diffeomorphism $RL$ across $\kappa \in (-2, 2)$ and verify both endpoints: integrable cube rotation $\lambda \to 0$ as $\kappa \to -2^+$ vs Arnold cat map $\lambda \to 2\ln\varphi$ as $\kappa \to +2^-$, checking whether any special interior extremum or transition point $\kappa^*$ exists.
- **Exhaustion Criterion:** 25-digit verified volume law + closed-form proof, exact action-angle period verification, and smooth high-precision Lyapunov/symplectic-spectrum curve across $(-2, 2)$.

### Voice 5 — Higher-Rank Bare Characters: $\mathrm{SL}(3)$ on the Exact Same Seed $F_2$
- **Object:** Lawton's 8-dimensional $\mathrm{SL}(3)$ character variety $\mathcal{X}(F_2, \mathrm{SL}(3)) \subset \mathbb{C}^9$ (`9` traces $(t_1, t_{-1}, t_2, t_{-2}, t_3, t_{-3}, t_4, t_{-4}, t_9)$ satisfying $t_9^2 - P t_9 + Q = 0$), with native chirality $\iota: g \mapsto (g^T)^{-1}$ and exact moves $L: (A, B) \mapsto (A, AB)$, $R: (A, B) \mapsto (BA, B)$.
- **Falsifiable Questions:**
  1. **Native chirality & exact split of the common point $(0,0,0)$:** Verify Lawton's exact polynomial relation from symbolic $3\times 3$ matrices, and prove whether the rank-1 achiral common point $(0,0,0)$ splits in $\mathrm{SL}(3)$ into a **chiral conjugate pair** $\mathbf{0}_\pm$ ($[A, B] = \omega^{\pm 1} I_3$, $\operatorname{tr}[A, B] = 3\omega^{\pm 1}$) preserved by $\mathrm{SL}(2,\mathbb{Z})$ and swapped by mirror $\tau$ and outer involution $\iota$.
  2. **Rank-2 tangent group at $\mathbf{0}_\pm$:** Compute the exact $8\times 8$ linearized Jacobians $dL|_{\mathbf{0}_\pm}, dR|_{\mathbf{0}_\pm}$ over $\mathbb{Q}(\omega)$! What is the rank-2 analogue of the rank-1 cube group $S_4$? Compute its exact group order (or prove infiniteness) and exact irreducible representation decomposition over $\mathbb{Q}(\omega)$.
  3. **Finite-field $\mathbb{F}_p$ prime dichotomy ($p = 2, 3, 5, 7$):** Which prime plays the role of $p = 2$ (collision of $\mathbf{0}_\pm$ with trivial/parabolic) and $p = 3$ (tangent-cone fusion)? Exhaustively map exact $\langle L, R \rangle$ orbits and chiral-hand pairing on $\mathrm{SL}(3, \mathbb{F}_p)$ commutator leaves for $p = 2, 3, 5, 7$.
- **Exhaustion Criterion:** Exact symbolic Lawton relation + $L, R$ verification, exact $\mathbf{0}_\pm$ chiral-pair & tangent-group theorem, and exhaustive finite-field orbit census for $p = 2, 3, 5, 7$.

### Voice 6 — Bare 3D $\to$ 4D Topological Voice Across the 1,199 Census
- **Object:** All $H_1 = \mathbb{Z}$ manifolds in the frozen 1,199 orientable one-cusped census (`relays/a2_m81_frozen_census_refiles/a2_frozen_census_1199_proj.json`), with spotlight on the 7-manifold `2T + E8` family (identified directly from the census presentations without hardcoding).
- **Falsifiable Questions:**
  1. **Exact Fox-calculus Alexander & 4D obstruction census:** Compute directly from `(generators, relators)` the exact symmetric Alexander polynomial $\Delta_M(t)$ for EVERY $H_1 = \mathbb{Z}$ manifold in the 1,199 census, extracting exact Fox–Milnor slice obstructions, exact Rochlin/Arf 4D spin-cobordism invariants $\operatorname{Arf}(M) \in \mathbb{Z}/2\mathbb{Z}$, exact unit-circle vs real root counts (Levine–Tristram signature jump loci), exact Mahler measure $M(\Delta_M)$, and exact Casson-surgery invariant $\frac{1}{2}\Delta''_M(1)$.
  2. **Exact $S^3$-complement vs homology-sphere gate:** Test meridian killing $\pi_1(M)/\langle\langle\mu\rangle\rangle$ via finite non-abelian quotients across all $H_1 = \mathbb{Z}$ manifolds (identifying non-$S^3$-knot complements like `s447` from presentations alone).
  3. **Exact Neumann–Zagier geometric volume, cusp shape & Bloch Chern–Simons chirality:** Directly solve the exact gluing equations from `gluing_rect` for the 7-manifold `2T + E8` family to compute hyperbolic volume, cusp modulus $\tau_{\text{cusp}}$, and exact Chern–Simons parity/chirality invariant $\operatorname{CS}(M) \pmod{\pi^2}$.
  4. **Honest 3D $\to$ 4D Gate Accounting:** Separate rigorously what 4D topological invariants the bare 3-manifolds force vs what 4D physical structure (Lorentzian signature, bulk action, unique 4-manifold fill) remains strictly unforced.
- **Exhaustion Criterion:** 100% of $H_1 = \mathbb{Z}$ census manifolds computed cleanly from raw presentations, complete 7-manifold Neumann–Zagier geometric table, and clear forced-vs-unforced 4D accounting.

---

## Global Stopping & Exhaustion Criterion

The campaign concludes ONLY when:
1. All 6 Voices have verified, self-contained, zero-AST-float, zero-RNG scripts with passing main runs and cleanly failing (`rc = 1, stderr = 0`) `--control` runs;
2. All 6 Voices pass independent **Cold-Room Zero-Trust Referee** verification (`VERDICT: PASS`, `0` defects);
3. Every result is synthesized cleanly into the **Complete Bare-Object Pure Listening & Exhaustion Atlas** (distinguishing Genuine Structural Gems from Proved Exhaustion Walls, with an honest accounting of whether any voice remains unheard);
4. All campaign files live cleanly under `relays/pure_listening_campaign/`, `ZERO_NON_RELAY_DIFFS` holds, and everything is pushed to `origin/agy-002/verify`.

0 of 19.
