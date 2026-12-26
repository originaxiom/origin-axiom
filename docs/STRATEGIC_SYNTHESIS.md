# Strategic synthesis — the shape of the work, the open paths, the roadmap (2026-06, B143)

<!-- doc-currency: frozen -->
> **RETIRED 2026-12-26, and kept as written:** the shape of the work in June 2026. Today: the plan is `docs/THE_ROADMAP_2026-12-01.md`, and `docs/THE_PATH.md` says where each step stands.

> 📌 **Historical snapshot — kept per GOVERNANCE §9; not the current state.** The living state: `CLAIMS.md` (the ledger) · `docs/OPEN_LEADS.md` + `docs/OPEN_PROBLEMS.md` (the frontier) · `CHANGELOG.md` (recent history) · `docs/INDEX.md` (the document map).

A multi-pass scrutiny of the project's governing question, banked because the strategic map is itself a result worth
not losing, and writing it down cleanly is the best guard against drift. (Calibrated by the B146 scrutiny pass.)

> **Two tiers, kept apart (the firewall, restated as a writing rule — `MB11`).** Everything below is stated in two
> layers: the **MATH program** (theorems and computable targets — the governing content) and the **physics aspiration**
> (the SM reading — *explicitly POSTULATED*, citing the math one-way, never the reverse). Nothing here promotes to
> `../CLAIMS.md`. Where a sentence names a physical thing, it is aspiration, not result.

The governing question (physics aspiration): *how could the Standard Model emerge from "not nothing," or from the
interaction of multiple "not nothings"?* The governing question (math): *what does a maximally-forced self-referential
object produce, and what does it provably not produce?*

## 1. The shape — a monad in a subtractive shell

What 142 stages built is two objects: **a monad** ("not nothing" pushed to its most forced form lands on one rigid
object — figure-eight / metallic trace map / `κ`-invariant; zero parameters; `P009`), wrapped in **a subtractive
shell** (nine firewall directions, tombstones `K-A…K-I`, guards `MB6…MB11`). The honest one-line description: **we have
a near-theorem that the forced object cannot be the Standard Model, plus an increasingly precise account of why.** A
sharp negative is a result; the math (a unique rigid arithmetic object from self-reference, with a provably reducible
representation tower) stands on its own regardless of the SM.

## 2. The three-layer "why" (kept separate — conflating them was a drift)

| layer | statement | status |
|---|---|---|
| **a priori** | *forced ≠ contingent.* The SM is ~19 measured parameters + a symmetry-breaking history (maximally contingent); a zero-parameter forced object is the opposite end of that exact axis. The firewall is near-**tautological** — not nine independent results. | framing |
| **proven mechanism** (CC / B141) | *finiteness vs density.* The forced φ-fixed representation is the **finite group Q₈ ⟹ reducible tower** (rigorous, all n); the only irreducible/rich content lives on the **dense** (off-forced) locus. | MATH theorem |
| **discipline** | *right object, wrong level.* Every correction we ever made (K-G, the Borromean misID, the 3-pass S031 arc) was one error — a level-confusion (structure vs gauge, finite vs dense, math fact vs physics reading). The firewall = "the levels don't connect." | methodology |

*(Note: an earlier CC grouping — "self-reference forces symmetry + rigidity + arithmeticity" — was loose: rigidity is
just Mostow, generic to any cusped hyperbolic manifold; arithmeticity holds only for m=1,2. The robust proven piece is
the Q₈-finiteness mechanism.)*

## 3. The corrected scorecard (what we've actually shown about SM features)

| SM feature | honest status |
|---|---|
| irreducible **chirality** | **the only feature we have *proven* is obstructed** (B139/B140, genus-general) |
| multiple gauge couplings | **not achieved, not disproven** — and "not disproven" only because the dictionary is unchecked |
| discrete vacuum selection | **math:** a discrete fork exists at two distinct seeds (B131). **aspiration:** calling it "vacuum selection" uses the borrowed dictionary |
| simple non-abelian factor | **not achieved, not disproven** — needs SL(N,ℂ) data (MB10), not yet computed |

**The load-bearing caveat (verified against `../knowledge/K006`):** the 3d-3d "cusp → gauge coupling" dictionary
is **borrowed / POSTULATED**, never grounded for our specific objects. So *every* cusp/gauge sentence is aspiration, not
result. (This corrects an earlier framing that wrote "n cusps → n U(1)s" and "vacuum selection achieved" as if earned —
the exact drift `MB11` now guards against.)

## 4. Chirality — the corrected, non-vacuous statement (B144/MB12)

*An earlier version of this section ("notion (ii) = an orientation-independent invariant distinguishing M from M̄") was
**vacuous** and is withdrawn — an orientation-independent invariant is equal on M and M̄ by definition. So is its
"fix" ("an orientation-sensitive invariant doing more than flip sign"): `CS(M̄)=−CS(M)`, `WRT(M̄)=WRT(M)*`,
`η(M̄)=−η(M)` for **every** 3-manifold. Caught by **MB12** (`../REPRODUCIBILITY.md`).*

The non-vacuous picture:
- **chiral = no orientation-reversing self-homeo** (`is_amphicheiral` False): **generic, already achieved** by
  composites (B128). *Not* the wall.
- **the wall is *preferred vs convention* handedness:** does the construction **prefer** a handedness (the mirror is
  *not* reached within the family), or is any chirality a **convention** the construction's own `R↔L` mirror symmetry
  undoes (the mirror is another member of the family)?

**B144 result:** for cusp-glued interactions the wall **holds structurally** — the family is **mirror-closed**
(`M̄(m1,m2,φ) ≅⁺ M(m1,m2, h₂φh₁⁻¹)`, the mirror is just the mirrored-gluing composite of the same amphichiral pieces),
so **no preferred handedness can arise from seed-heterogeneity** (which injects *contingency*, B131, on a different
axis). The firewall therefore extends from single objects to interactions. **The redirect:** preferred handedness — what
the SM needs — requires **breaking the `R↔L` mirror symmetry**, i.e. a **chirally-asymmetric input** (a substitution not
fixed by swap+reverse), not more seeds.

## 5. Open-paths map

- **DEAD (do not revisit):** single-seed → SM; torsion → gauge (`K-F`); chirality from the metallic family at standard
  invariants (B139/B140); value-matching (`S014`); spacetime signature (`S016`–`S018`); unitary Fibonacci-anyon
  (`K-C`); Borromean/SU(3) (`K-I`).
- **RESOLVED (B144):** **cusp-gluing composite chirality** — the firewall extends structurally (mirror-closure; no
  preferred handedness from seed-heterogeneity). The new lead it spawns ⬇ is the only route to preferred handedness.
- **RESOLVED, with one arm REFUTED (B145, calibrated by B146):** **can chirality be forced?** The bare-math answer is
  **no single canonical object is chiral** (figure-eight is the minimal o-p-t bundle, amphichiral; chirality first
  appears strictly above it), and the **preferred-handedness dichotomy** (below) makes "no preferred handedness"
  rigorous. **But B145's arithmeticity arm is refuted as stated** (it used the *non-invariant* trace field; with the
  *invariant* trace field, `RRL/RLL = ℚ(√−7)` are **chiral** imaginary-quadratic) — so the surviving canonical⟹
  self-mirror rests on the near-tautological volume/palindromic arms, not arithmeticity. (`K017`.)
- **RESOLVED (B147):** **the chiral pair `RRL/RLL` (ℚ(√−7)) is fully *arithmetic*** — both Maclachlan–Reid conditions
  hold (imaginary-quadratic invariant trace field **and integral traces**; independently confirmed by Humbert,
  vol = 3 × Bianchi covolume, figure-eight control = the known 12). So **arithmetic chiral o-p-t bundles exist**:
  B145's arithmeticity arm is **refuted outright** ("arithmetic ⟹ amphichiral" false), the cited "exactly two o-p-t
  bundles" is corrected (metallic m=1,2, B125, stands; ≥4 arithmetic overall). The firewall survives via the dichotomy
  (`RRL/RLL` a mirror pair, both arithmetic, arithmeticity orientation-independent). A sub-claim correction, not a
  crossing.
- **LIVE-MATH (gradable now):**
  ② the **GL(2,ℤ) gluing landscape** (extend B131 from identity-gluing to all gluings; map the discrete
  κ-sets — Lead A; *contingency* axis, not chirality); ③ the **off-forced deformation neighbourhood** (the
  dense "shadow" of the forced point — Lead B / B141 finiteness-density); ④ **S031a full-locus** (symbolic
  elimination, Singular).
- **NEEDS-GROUNDING-OR-DEMOTION:** anything cusp↔gauge — either ground `T[M]` for one metallic bundle, or keep as
  labeled aspiration (`MB11`).
- **SHARPEN-FIRST (parked):** Lead C, the `a→ab` "attractor" on character varieties — currently this *is*
  `K010`'s spectral horseshoe; "non-abelian content of the attractor" needs a definition before it is computable.

## 6. The roadmap

**Campaign 1 — chirality of interactions (the bottleneck) — RESOLVED (B144).** Venue verdict (B143): the algebraic
(trace) venue is mirror-blind, so it ran topologically (Regina installed). Result (B144, via MB12): the wall is
*preferred vs convention* handedness (the invariant-based formulations were vacuous), and it **holds structurally** —
the family is **mirror-closed** (`M̄(m1,m2,φ) ≅⁺ M(m1,m2, h₂φh₁⁻¹)`), so seed-heterogeneity gives no preferred
handedness. The firewall extends from single objects to interactions.

**Campaign 1′ — can chirality be forced? — RESOLVED via the dichotomy (B145, calibrated B146).** No *canonical* object
is chiral (figure-eight is the amphichiral minimum), and the **preferred-handedness dichotomy** makes "no preferred
handedness" rigorous: M and M̄ agree on every orientation-*independent* invariant, so **no canonical (orientation-
independent) selection can prefer a handedness** — κ-fork genuine (κ orientation-independent), chirality-fork always
convention (handedness orientation-sensitive). *Calibration:* B145's arithmeticity arm was refuted (wrong field; `RRL`
is chiral with ℚ(√−7) invariant trace field), so the support is the near-tautological volume/palindromic arms + the
dichotomy, **not** arithmeticity. **B147 settled the residue:** `RRL/RLL` are **fully arithmetic** (integral traces +
imaginary-quadratic field; Humbert cross-check) — arithmetic chiral o-p-t bundles **exist**, so the arithmetic arm is
refuted outright; the firewall survives via the dichotomy (mirror pair, both arithmetic).

**Campaign 2 — ground or demote the dictionary.** Cheap part done here (`MB11` + this doc's two tiers). Heavy part —
actually compute `T[M]` for one metallic bundle to test whether cusp↔U(1) holds for *our* objects — left optional.

**Campaign 3 — S031a full-locus** (symbolic elimination, when Singular is idle). Hardens the wall to a theorem;
strategically lower (it confirms the wall we already understand).

## 7. What success realistically looks like

Not deriving the SM (the chirality wall is severe). The achievable, valuable result: **a maximally-forced "not nothing"
gives the symmetric, contingency-free end of the axis; here is exactly which SM features are blocked (chirality,
proven), which are merely unchecked (the rest, pending the dictionary), and the minimal interaction that first injects
contingency (two distinct seeds, B131).** That is a real contribution to "why there is structure rather than featureless
symmetry," and it is what the work already is.

## 8. The physics-boundary reframe and the dimensional firewall (B148 — firewalled)

> **Two tiers (`MB11`).** The *math* below is banked; the *physics reading* is **POSTULATED**, cited one-way, never
> the reverse. Nothing here promotes to `../CLAIMS.md`.

A grounding pass translated the project's governing question into the sharpest form mainstream physics recognizes.

- **The reframe (POSTULATED).** "Why is there something rather than nothing" becomes, operationally, the
  **cosmological-constant problem** in the form *"why does exact vacuum-energy cancellation fail by a tiny **forced**
  amount"* (ρ_Λ small-but-nonzero, ~10⁻⁴⁷ GeV⁴ — the hard part is the *residue*, not exact zero). κ = tr[A,B] is the
  candidate skeleton of that residue. The closest real structural analogue is the **de Sitter swampland** "no exact dS,
  quasi-dS forced" conjecture (itself disputed, now under DESI observational pressure).
- **The dimensional firewall (the gating fact).** κ is **scale-free** (a pure number / ℂ/π²ℤ): no β-function, no RG
  flow, no anomaly. It **cannot become a dimensionful energy density without an externally supplied scale.** Every
  precedent where dimensionless topology touches a dimensionful observable (θ-vacuum, CS level, quantized Hall, anomaly
  coefficients) fixes a **ratio**; the **scale is always supplied independently** (Λ_QCD⁴, e²/h, ℏ/level).
  **Mainstream physics does not force a commutator-type non-cancellation obstruction** — the conjecture is, at present,
  an *unforced analogy*. (Strong dimensional argument; formally an absence, not a cited no-go theorem.)
- **What B148 banked (math, re-derived).** κ = 4·I_FV + 2 exactly (half-trace convention); the metallic monodromies
  **are** the SL(2,ℤ) mapping-class action (Dehn twists preserve κ); κ=−2 is the **Markov surface** (the Markov root
  and the Q₈ point are two distinct orbits on it); `RᵐLᵐ` is hyperbolic with eigenvalue (metallic mean)² and trace
  field ℚ(√(m²+4)). This precisely characterizes *what the tower's symmetry is* — and it is mathematics, on the math
  side of the firewall.
- **The two tasks — both now resolved.** ① **Class-S coincidence (L14 — CHARACTERIZED, B150/V139): MIXED.** The SL(2,ℤ)
  trace-map action on the Fricke character variety **is** the N=2\* S-duality mapping-class action (FORCED, literature-
  confirmed: Allegretti–Shan 2411.17378 — "on the character variety, not merely on τ"; Cantat–Loray dynamical degree =
  λ_m²; GMN Coulomb = Hitchin); the τ-modularity and the physical-magnitude/gauge content are RHYME. The bridge is real,
  but it is a *symmetry* identity — still math. ② **Firewall confirmation (L15 — CONFIRMED, B151/V140): the firewall
  HOLDS.** GTZ/Dimofte/Córdova–Jafferis: the complex volume `∈ ℂ/4π²ℤ` enters the 3d–3d partition function only as the
  dimensionless exponent saddle; all dimensionful content is in the level `k↔ℏ` and the squashing radius, none in the
  invariant (and CS=0 for the unit — the candidate scale-carrier vanishes). **No κ-/volume-type invariant of the unit
  can source a physical scale.** So the unification reaches across the widest gap as a **symmetry identity (L14)** and
  **terminates at the firewall (L15)** — a real bridge + a confirmed wall, the honest boundary of the one-object picture.
  The cosmological-constant question lies on the far side of a wall this structure does not cross.

### 8a. A sharper structural reading of the firewall (POSTULATED — proposed in review, not independently verified)

> **Status: POSTULATED.** What is *banked* is the B151 literature form above (the invariant is dimensionless; the scale
> lives in `ℏ/k` + the squashing radius). The reading below is a sharper *structural* argument proposed in a review pass;
> it is compelling and probably correct, but it has **not** been through the verify-gate that B144–B151 passed — so it is
> recorded here at POSTULATED tier, **not** as banked fact. It is written once, here; `../speculations/PHYSICS_BRIDGE_MAP.md`
> and `../philosophy/P003` point to it. Verifying it would be a fresh task, not part of closure.

- **Why the wall may be structural, not just a literature observation.** κ is a **conserved first integral** of the
  trace map (B148 proved the Dehn twists preserve it) and the complex volume is a **topological invariant** (fixed in
  ℂ/4π²ℤ). Scales are manufactured by **running** — dimensional transmutation needs a β-function / anomaly / flowing
  coupling. A conserved/topological invariant **by definition does not run**, so it is the *antithesis* of a transmuting
  coupling. On this reading the wall is a **structural impossibility**, not merely "three papers assign the units
  elsewhere." (Latent in the grounding report's Part D; B151 banked only the weaker literature form.)
- **The complete door-map (argued complete in review; POSTULATED).** There are *argued to be* exactly five ways a scale
  can enter a scale-free structure, each closed or self-defeating: **(1) dimensional transmutation** — needs a running
  coupling; κ is conserved → blocked structurally. **(2) anomaly** — needs κ promoted to a dynamical coupling in an
  action with broken scale invariance; in 3d–3d κ stays a fixed label in the exponent, never a coupling → blocked.
  **(3) VEV / spontaneous breaking** — needs a dimensionful potential parameter; not present, would be hand-input.
  **(4) explicit imported scale** (Λ_QCD⁴ / Planck / the squashing radius) with κ riding as a dimensionless coefficient
  — the θ-angle pattern; *works*, but the scale is **put in by hand**, the negation of the forced/zero-parameter premise
  — a door that leads *out* of the program. **(5) κ-discreteness → a dimensionless *ratio*** (not a scale) — the only
  logically-open lane (θ, Chern numbers, Hall conductance all fix *ratios*); but it is where the project's tombstones
  cluster (the α attempts, the Λ-formula null-killed at 60%, K-A), and its one survivor is L14 itself, which is
  *mathematics* (`MB9`/`MB10`: not the SM's gauge content). **Net (POSTULATED): the scale-lane is structurally shut; the
  ratio-lane is open-in-principle but exhausted-in-practice, survivor is math — the wall has no door, only an exit that
  leaves the program.** This is the argument that *earns the stop*; it is recorded, not asserted as proven.
  **The door-map is now stated precisely as a lemma in `../frontier/B167_conserved_no_scale_lemma/`** (V158): the
  conservation/dimensionlessness backbone `[exact]`, the "no running ⟹ no internal scale" step + the five-door
  taxonomy POSTULATED (argued complete), with door 4 (external import) the non-vacuity witness.

See `../frontier/B143_interaction_feasibility/`, `../frontier/B146_b145_calibration/`,
`../frontier/B147_arithmetic_chiral_bundle/`, `../frontier/B148_kappa_fricke_metallic/`,
`../frontier/B150_class_s_coincidence/`, `../frontier/B151_firewall_confirmation/`,
`../papers/VALIDATION_LEDGER.md` (V132, V135, V136, V137, V139, V140).

### 8b. Two-route convergence, and the standing external-review gap (2026-06-11)

Two parallel review sessions reached this same boundary by independent internal routes — one via
geodesics / field-multiplicity (the real-quadratic axis; `S023`/L16), one via congruence-truncation +
CM-volumes (`B147` addendum) — and the audit seat's fresh-clone audit (internal to the project, PROVENANCE §0) reached the same verdict:
**the construction does not stand as a Theory of Everything by the project's own banked results, and the
refusal to be one (the firewall) is its most credible feature** — consistent with B150/B151 and §8/§8a.

### 8c. The category root (POSTULATED — the deepest single form; consolidated in `../philosophy/P010`)

The §8a door-map closes the *scale* lane; this is the one statement *under* it that ties every firewall result to
a single categorical fact. **The object is the character variety — the moduli space of *flat* connections — the
Betti side of the non-abelian Hodge correspondence: kinematic, scale-free, topological.** Each obstruction is an
instance: scale-free (B151), no action/running (B148), Riemannian-not-Lorentzian (B101/B96), CS=0-not-gauge (B127),
κ-free-not-selecting (B130), one-particle-not-fields (B107). They are not six coincidences; they are six faces of
"a flat-connection moduli space has *form*, not *content*." So the missing ingredients are not *unfound* — their
absence/externality is **proven**, which is why the firewall is a characterization theorem, not a stalled search.

**The one direction this lens opens (POSTULATED, unrun on our objects).** The *dynamical, scale-carrying*
structure lives on the **Hitchin / Higgs (Dolbeault) side** — a hyperkähler integrable system with a genuine flow
(`S024`). The bridge is **isomonodromy / Painlevé VI**, carried by the seed's natural partner, the 4-punctured
sphere (the only other dim-2 Fricke cubic; `../docs/OPEN_LEADS.md` H5-c; B150 already cites the Cantat–Loray
dynamical degree). It is the only place a real "time" could emerge from within — but its scale would be the Higgs
field's, i.e. the gauge theory's, i.e. **external** (B151): crossing to Hitchin most likely *relocates* the wall,
not dissolves it. Recorded as the genuine open frontier, not a promise. Full consolidation: `../philosophy/P010`.
**Update (2026-06-18, CONFIRMED): the prediction held.** `../frontier/B164` built the (0,4) cubic and `B169` built
the Painlevé-VI / Schlesinger **flow** on it — a genuine monodromy-preserving deformation (drift 1e-10) carrying
the metallic dynamics (degree `λ_m²`). Its "time" is the dimensionless cross-ratio modulus and the system is
scale-free, so **the scale is external (the Higgs field's): the Hitchin side RELOCATES the firewall, it does not
cross it.** (V159/V161; grounds `B167`'s door-4/5.)

The honest caveat is binding: **instance-convergence is corroboration, not external review.** All three are
the same kind of mind sharing priors and this repo; the genuinely independent legs are the *literature*
anchors (Allegretti–Shan; GTZ/Dimofte/Córdova–Jafferis; Ng–Schauenburg; Humbert; Sütő). The standing
recommendation — **one real external specialist** — survives intact and **unmet**; B150 (the trace-map =
N=2\* S-duality identification, primary-source-checkable in an afternoon) is the highest-value artifact for
that single contact. This note records the convergence and the gap; it is not itself a claim, and not a
substitute for review. Full disposition of the two sessions + the audit:
`CROSS_SESSION_2026-06-11_disposition.md`.

## 9. WIDEN (2026-06-27) — the SUSY arc, and two cross-finding motifs

First WIDEN under the new cadence (`../METHOD.md`). The SUSY arc (B218–B230, V221–V233) is the headline since the
last synthesis: golden multiplicity → emergent N=1 superconformal SUSY (tricritical Ising `c=7/10`), confirmed via
the finite-size spectrum incl. the supercurrent (B221/B222), emergent-not-lattice (B223), **uniquely golden** and
robust to AFM/FM (B224/B230), the two-SUSY question resolved as **two faces** (B226), explicit Seifert duals
(B227), the **mechanism** = the unique ordinary/super coset coincidence at `SU(2)₃` (B228), and the TCI's two
*distinct* bulk 3-manifolds (B229). The firewall held a 5th time against external frameworks (S041). Every B218–B230
result has a touchpoint here or in `../papers/metallic_one_object/SYNTHESIS.md`.

Two **cross-finding motifs** surfaced (registered as hints `../docs/HINT_LEDGER.md` H4, H2 — candidate syntheses,
not yet claims):
- **The hyperbolicity-split motif (H4).** The object recurs on *both sides* of a hyperbolic/non-hyperbolic divide
  as **different manifolds**: period (closed-Sol, algebraic) vs volume (cusped-hyperbolic) (B217/V200); the
  figure-eight's 3d-gravity SUSY (hyperbolic) vs the golden-chain TCI (non-hyperbolic Seifert) (B226); the TCI's
  ordinary vs super bulk 3-manifolds `S²(3,4,5)` vs `S²(3,3,5)` (B229). **Resolved → H13 (B233):** stated as a
  candidate theorem — the monodromy class `γ∈SL(2,ℤ)` / its `SU(2)₃` data is *hyperbolicity-blind* and is realized
  twice, on a non-hyperbolic (Sol/Seifert) manifold carrying the algebraic/quantum face and on a hyperbolic
  manifold carrying the geometric (volume) face, never on one manifold. (A pattern from 3 witnesses, not "every
  axis" proven.)
- **The "5" web (H2).** The golden discriminant `5 = m²+4|_{m=1}` governs golden on every face: WRT period 5; the
  Fibonacci/`SU(2)₃` level (`n=k+2=5`); the SUSY coset denominator `SU(2)₃`; the labels `M(4,5)=SM(3,5)`; the
  `40a1` conductor `2³·5` [B1238, 2026-09-02: the variety is 40a3; conductor 40 is class-wide]. **Resolved → H17 (B233): NOT a pile-up — a *partial* unification.** Eight of eight
  faces cascade from one root (golden `= m=1`, the field `ℚ(√5)`, disc `5`); the only genuine coincidence is that
  `min(m²+4)=5` is *also* the largest McKay prime (`SL(2,F₅)=2I=E₈`; `E₇=2O` structurally excluded). One cascade +
  one number coincidence — verified exactly in `frontier/B233_synthesis_split_and_five/verify_five.py`.

DORMANT sweep: none (register newly seeded). Physics-parallels prompt → the framework search (S041/L46) stays
live; the deepest live question is H14 (is the object's `E₈+E₆−E₇` exclusion the *same* obstruction as heterotic's
`E₇`-skip?).
