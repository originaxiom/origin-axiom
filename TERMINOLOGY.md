# TERMINOLOGY — the project's inner vocabulary, glossed (Review 18, 2026-07-15)

This project developed a working vocabulary across hundreds of AI-assisted
sessions. **These are INTERNAL WORKING NAMES, not established mathematical
terminology.** Every load-bearing statement behind a name below is banked as
ordinary mathematics in the referenced artifacts. If a term reads poetic,
that is what it is — the mathematics is in the definition column.

| Inner term | What it actually is |
|---|---|
| **the author** | The person whose programme and axiom this is, who gives the rulings the record carries; the seats are contributors. Named so from 2026-11-13 at his word; before that date the record says "the owner" for the same person, and those entries are kept as written (history is not rewritten). |
| **the object** | The figure-eight knot complement 4₁ (once-punctured-torus bundle, monodromy [[2,1],[1,1]]), and by extension its character varieties and quantum invariants. *[2026-12-27: so the older arcs use it. The foundation says otherwise since: a knot, or any one closed history, is a thread, and the object is the whole of what the moves write (GENESIS, FK13; `docs/THE_WEAVE.md`). A new page names the member that it means.]* |
| **bank / banked** | Committed to the repository with a passing lock (test) and ledger entries; the project's unit of "result". |
| **B-number (B598, …)** | A banked frontier arc, numbered sequentially; lives in `frontier/B*/FINDINGS.md`. |
| **seat / chat-N / cc2** | One AI assistant session among several run in parallel by the owner; seats cross-check each other (INTERNAL verification — see `PROVENANCE.md` §0). |
| **lock** | A pytest test that recomputes a banked fact (heavy ones gated behind `OA_SLOW=1`). |
| **gate** | A repo-wide consistency check (`scripts/gates/`), or, inside a script, a failure-enforcing assertion. |
| **prereg / sealed** | A preregistration document written and SHA-256-hashed before the outcome-bearing computation runs (`ARTIFACT_HASHES.txt`). |
| **firewall** | The governance rule separating mathematics from physics speculation: no Standard-Model quantity is claimed from the mathematics; speculative motivation lives quarantined in `speculations/`, `philosophy/`. |
| **the stage** | A finite quantum model attached to the object: theta functions / Weil representation at level κ, or an affine-Lie-algebra modular datum (e.g. SU(3)₂ ↔ "golden stage" κ=5; "E₆ level 2" = E₆₂). |
| **the fold / θ** | The order-2 outer automorphism (diagram fold) of E₆; "θ-even/odd" = its ±1 eigenspaces. f₄ is the fixed subalgebra. |
| **the dial** | The six peripheral-centralizer directions v_m (one per adjoint block V_m of e₆ under the principal sl₂, m ∈ {1,4,5,7,8,11}); "θ-odd slots" = m ∈ {4,8}. |
| **the weld / the double** | The figure-eight glued to its mirror along the cusp torus (the mirror-double), optionally with a twist exp(t·v_m) at the gluing ("bending", Johnson–Millson). |
| **hearing / deaf** | Whether a (twist-)deformed amplitude differs from the untwisted one at order ε²: "the hearing law" A^tw − A^plain = −2ε²(u†M_odd u) (B593); sectors where this vanishes identically are "deaf". |
| **the sign-flip theorem** | P_odd·C = −P_odd: conjugation flips the θ-odd block of the open weld matrix exactly (B592-OPEN). |
| **the clock** | The order of a monodromy image in a finite stage (e.g. ord(ρ(A₁))); "the clock is not the cat-map period" = B596's null. |
| **width / τ-labels** | Reidemeister-torsion magnitudes per block; used as non-degenerate labels ("width-respect" = a map must not permute them). |
| **the chain / readiness chain** | The 9-step audited checklist (B598) that had to be fully green before the sealed P3 comparison was allowed to run. |
| **arc / campaign** | A themed sequence of banked steps (e.g. "the L85 campaign" = the D1 existence question). |
| **L-numbers, K-numbers, P-numbers, PC-numbers, S-numbers** | Ledger indices: open leads (L), knowledge notes (K), proven claims in `CLAIMS.md` (P), paper candidates (PC), synthesis sessions (S). |
| **the universal boundary ratio** | I_λ/I_μ = −2√−3: the gauge-invariant content of the peripheral restriction, equal at all six blocks (B598 step 3). |
| **the hearing lines / the two integers** | The θ-odd bending responses: rank-2, supported on m ∈ {4,8}, column law N₄(1+√−3) / N₈(1−√−3) with N₄ = 2⁹·3²·5·7·13, N₈ = 2¹⁵·3⁵·5³·7²·11 (B598 step 4b). |
| **outcome A/B/D** | The locked verdict table of the sealed P3 prereg (existence / structure-with-recorded-defect / no map). L85 resolved as B. |
| **vacuity check (MB12)** | The rule that a preregistered test must be able to both pass and fail — applied to the target, the OPERATION, and the CRITERION (two sealing errors of exactly this kind are on record in B598, amended with hashed errata). |
| **verify-don't-trust** | Every cross-seat claim is recomputed in-sandbox before being banked, including claims marked "verified" by another seat. |

For how verification works and what it does NOT imply, read `PROVENANCE.md`
§0. For how to run the checks yourself, read `REPRODUCIBILITY.md`.

## The four mirror manifolds (permanent names; audit Gate 2, 2026-07-15)

No invariant may be transferred between these without an explicit map.

| name | construction | H₁ | notes |
|---|---|---|---|
| **M_Sol(−A₁)** | the closed torus bundle of the mirror-twisted lift −A₁ | ℤ ⊕ ℤ/5 | SOL geometry (B591-M5); the conductor carrier; the C-twisted quantum play (Z_C = +1/φ) |
| **L(5,2)** | the branched double cover Σ₂(4₁) | ℤ/5 | the classical mirror-pairing manifold (B591-M3) |
| **D_g(M)** | the cusp-complement double M ∪_g M̄ per explicit gluing g | g = ±I → ℤ; g = ±A₁ → 0 (homology sphere) | ±A₁ is peripherally INCOMPATIBLE with the banked 27 local system; the B605 D₄-intertwiner gluings are named D_g(M) with g stated |
| **D_bent(M; m)** | the representation-bent B582/B598 amalgam at bend m | — (local-system object) | h¹(D;27) = 2 at m = 4, 8; 5 at none/1/5/7/11 (B635-reproduced) |
| **D_conjθ(M)** | the conj∘θ-twisted double — **RE-SCOPED (cc2's 2026-07-16 withdrawal):** the h¹ = 3 count used an assumed λ-sign, superseded by B637 part 2a's exact D_φ computations (all four involution gluings: h¹ = 5); the "3" stands only for cc2's specific non-geometric line-identification, NOT for any manifold in the named gluing menu. B639 proved the honest realization is a FIBER-PAIRING (θ₂₇∘conj), still unconstructed (L92). | — | SURVIVING: the parity-typed slope criterion and the universal slope = the cusp modulus −2√−3 (all six blocks) |

## Added at Review 20 (2026-07-16) — the B629–B645 stretch's terms

- **the chord / the mirror-coupled double**: the closed 3-manifold obtained
  by gluing the figure-eight complement to its mirror along the cusp torus
  (a "weld"); "the chord's invariants" = cohomological invariants of that
  closed object (B637–B638). Internal name; the mathematics is an amalgam
  / Mayer–Vietoris computation over an explicit gluing.
- **the core law / 24ζ₆**: the banked exact identity Y[023] = 24ζ₆·Y[123]
  between components of the alternating cubic form on the double's twisted
  H¹ (B637; ζ₆ = e^{iπ/3}).
- **the swap σ***: the pullback action of the double's deck involution on
  twisted cocycles (antilinear; B638).
- **the flip τ***: the (attempted) action of the object's amphichiral
  symmetry on the double — proved NOT to act (B643).
- **the congruence shadow / "the conductor is the ear's modulus"**: the
  theorem that the θ-odd hearing representation factors through reduction
  mod 5 (B644); "shadow" = the image in SL(2,𝔽₅).
- **the 13-dial / the unit cross-ratio law**: exact identities of the
  normalization-free invariants of the Y-tensor across the nine computed
  doubles (B645).
- **the audit seat**: a read-only AI seat operating in a separate clone
  (historically phrased "the external audit" — see PROVENANCE.md §0;
  internal to the project like every seat).
- **the calibration campaign / the one-shot license**: the sealed B648
  protocol — exhaust the grammar (Phase A), count its freedoms (GATE B),
  spend at most ONE held-out comparison under pre-committed statistics
  (Phase C); the license is spent regardless of outcome (B648/B653).
- **the C′ event / zero-calibration**: the campaign branch in which range
  physicality fixed the single free bit with zero measurements (the
  Galois image −φ/2 ∉ [0,1]), making the prediction parameter-free
  (B653's design).
- **the grammar table / the freedom count N**: the sealed inventory of
  every constant in the object's interaction grammar, each labeled
  FORCED / CHOSEN / CONVENTION / COMPUTED-MECH-OPEN / WALL; N = the
  number of genuinely free entries (B652: N = 1, discrete).
- **the conductor-clock law**: clock(κ) = ord(A₁ mod 3κ) — the θ-odd
  block's dynamical order reads the conductor 3κ, not the naive modulus
  κ (B656/G4; B596's table thereby DERIVED).
- **the sign-hears-the-discriminant theorem**: det(w) = (−1)^{v_p(det
  B_w)} for every Weyl element w iff v_p(t²−4) is odd (even rank);
  even valuations give exactly the sign-balanced half (B656/G1).
- **the sector-carry law**: the even θ-sector carries a unit iff the
  mirror channel resonates — the direct and mirror generic laws are
  exact negatives (B656/G3).
- **the (i₁, i₂) reduction**: the dimension grammar {h⁰(M), h¹(M);
  h⁰(D), h¹(D)} is determined by i₁ = dim V^holonomy and i₂ =
  dim V^{peripheral ℤ²} (B656/G5); (1,3) ⇒ 3/5/1.
- **the invariant line**: the h⁰ line of the 27 — a 3-weight h_pr-null
  combination with coefficients (1, −1, 1); NOT the Spin(10) singlet
  (the W0a conflation refutation, B657).
- **the portal (law)**: cupping with the invariant line, P(u) = [v₀ × u]
  via the Jordan cross product — a rank-5 isomorphism H¹(D;27) →
  H¹(D;27̄) on both computed objects (B657).
- **the shadow-class law / the stage-universal character law**:
  |tr_odd(W)| = |χ_D(shadow(W))| — the hearing modulus of any word is
  the absolute character of the stage's shadow-irrep on the word's
  mod-conductor image (golden: |χ₂| of 2I mod 5; E₆ level 2: |χ₃| of
  PSL(2,7) mod 7) (B664/B665/B666).
- **the F4 skeleton**: stab_{e6}(v₀) ≅ f4; both metallic holonomies
  lie in one F₄ fixing the same Jordan unit direction; 27 = 1 ⊕ 26
  (B670).
- **the ceiling law**: the per-word supremum max_κ |Z_κ(w)| of the
  exactly-periodic level ladder — the survivor question of Track H's
  refutation (B669/B673; cc2's D4).
- **the generation sum rule**: [P₂₃] + (7983360/13)·ω·[P₃₄] = 0 with
  [P₂₄] independent — the exact rank-2 relation among the solo
  pairings, two-seat verified (B671/B673).
- **the graded sign rule**: in 27⊗27 the Λ²=351-valued cup classes
  are slot-symmetric and the Sym²-valued (351′/27̄) classes
  slot-antisymmetric — the Koszul parity flip (B666/A′ × cc2 D2).
- **H-EAR (the shadow-realization principle)**: the named hypothesis
  that the hearing stage realizes the object's shadow representation
  — L91's first remaining principle (B666/W32).
- **H-CUSP (the cusp-quantization principle)**: a stage can host the
  hearing only if the object's cusp lattice conformally quantizes the
  stage's weight lattice — proven as the A₂-vs-A₄ dichotomy; L91's
  second principle (B672).
- **the Rogers–Ramanujan recognition**: the weight-5 doublet streams
  are F·η-powers with component ratio R(q), the RR continued
  fraction (B672); the golden rotation: the monodromy's modular lift
  is order-10 elliptic with trace exactly φ (B674).
- **being face / hearing face**: the object's two arithmetic ends —
  being = the holonomy/geometry side (ℚ(√−3), Eisenstein, prime 3, 2T,
  E₆); hearing = the monodromy side (ℚ(√5), golden, prime 5, 2I, E₈).
  Named for the observer-coupling reading; the mathematics is the
  bifocal two-ended structure (B247–B261; EISENSTEIN_ATLAS).
- **the two hands**: the being and hearing faces taken as a pair;
  "one hand cannot clap" = the generation no-go (B685). The hands are
  asymmetric, not a mirror (B690/B691).
- **the totient root**: the arithmetic explanation of the being/hearing
  asymmetry — φ(3)=2 prime (minimal self-conjugate doublet) vs φ(5)=4
  composite (golden Gaussian periods t²+t−1) (B691).
- **the divided-power law**: v₅(den cₙ) = v₅(5ⁿn!) exactly for the
  target carrier (q;q)^{−3/5} — a 5-adic exponential; proved
  unconditional, transfers to (q;q)^{−a/p} for every prime p (B683).
- **Frobenius gluing**: the mechanism by which the golden enters — at
  the ζ₅ evaluation of the Habiro object, via gluing of series at a root
  of unity, nontrivial precisely because 5 is inert in ℚ(√−3) (does not
  divide the discriminant); a coupling phenomenon, not object content
  (B697).
- **conductor-15**: the figure-eight A-polynomial's elliptic model has
  conductor 15 = 3·5 (being prime × hearing prime), curve class 15a,
  j = −1/15, bifocal branch locus {φ²,φ⁻²}∪{ω,ω̄} (B674).
- **deaf = non-CM**: the continued-fraction "voice" of a metallic member
  is algebraic exactly at CM cusps and silent (deaf) at the non-CM one;
  bronze (Galois S₄, non-CM) has no algebraic value and no hosting stage
  (B675).
- **the seam**: the object↔observer boundary, made exact (B704) — the
  object canonically fixes an 𝔽₂-vector space V (the maximal multiquadratic
  Galois structure over the stage fields ℚ(√p*): stages = basis, meetings =
  𝔽₂-sums via genus theory) but NO canonical origin (B701); a measurement is
  a choice of point in V. "Where you end and I begin" = the object gives V,
  the observer picks the point (see [[speculations/S069]]).
- **measurement = fiber functor**: the fiber-functor program's thesis
  (B700/B701) — a measurement is a fiber-functor evaluation of the object
  through a stage; the ambiguity of the value is a Galois torsor (the two
  golden irreps of 2I, swapped by Gal(ℚ(√5)/ℚ)), stage-uniform over ℚ(√p*).
  Provably NON-canonical (B701): the object gives the torsor, never the point.
- **the audibility law**: a stage carries an audible metallic tone ⟺ its
  character/weld field ℚ(√p*) is REAL ⟺ p ≡ 1 mod 4 (B702 corrected/B705);
  golden p=5 hears φ, imaginary stages are silent. Types the seam's basis.
- **the Listening Protocol**: the standing methodology gate
  (`docs/LISTENING_PROTOCOL.md`) that makes the firewall CONSTRUCTIVE —
  compare STRUCTURE, never value; the rung hierarchy (1 field · 2 torsor/seam
  · 3 relation are the object speaking; 4 single-ratio needs a forcing
  mechanism, dead for values by B685; 5 fit = meaningless).
  *[2026-12-26, P-827: a rule of method of 2026-07, kept as it was written. On 2026-10-08 the author opened the comparison with
  values again (`docs/KIND_TABLE.md`, "The reopening"): it goes through the kind table and `docs/THE_BAR.md`, under a
  seal made before any data is read, and a last comparison needs the author's word. So "never value" is no longer the rule.]*
- **the structural comparator**: the rung-1 test — is a measured, convention-
  reduced ratio ALGEBRAIC of low degree over a predicted object field ℚ(√p*)
  (membership, base-rate-immune), surviving MORE digits than found it — vs
  the rung-4 "≈ a nice number" (proximity, base-rate-dead). B706 ran it.
- **rung-1 / rung-2**: positions in the Listening Protocol's comparison
  hierarchy — rung-1 = does a quantity live in the object's field?; rung-2 =
  does an external FREEDOM organize as the object's Galois torsor / the 𝔽₂
  seam? (B706 ran both on the SM flavor sector → NO-MATCH.)

## Observer-coupling / physics-of-the-object glosses (added Review 26; source R25-4)
- **the incompleteness / the closing**: the object presents an AMBIGUITY or
  gap it does not itself resolve (no chirality, no real anchor, no time, no
  scale, no value); the observer supplies a CLOSING (a choice that resolves
  it). Reality = the observer's closings of the object's incompletenesses
  (B713–B719). The object supplies boundaries; the observer supplies specifics.
  *[2026-12-26: as of its day. That the observer closes what the object leaves open is retired as an explanation since 2026-10-24 (B1750, PROVED; `GENESIS.md` § 6).]*
- **c-as-swap**: the observer's conjugation c (complex conjugation / orientation
  / time reversal) acts as a SWAP that exchanges the object's two chiral copies
  everywhere (two saddles σ₁↔σ₂, ρ_geom↔ρ̄_geom, τ↔τ̄). The object is
  swap-symmetric; the observer breaks the symmetry by CHOOSING a side. The
  Tomita–Takesaki modular conjugation J realizes it (B713/S070/B723).
- **the child**: a Dehn filling of the cusp of the object (m004) along a slope
  ∈ ℚ∪{∞} → a closed child 3-manifold. SPACE is the observer's choice of slope;
  the being washes out (4₁(5,1)≅5₂(5,1); a non-arithmetic being gives the
  identical child) — reality's structure is the observer's (B716+child/B718).
- **being-only**: a computation that consumes ONLY the object's trace field
  ℚ(√−3) (the "being"), not m004's finer Bianchi/holonomy/cusp arithmetic. The
  field-scoped observer (B723) is being-only; the OBJECT-level observer (m004's
  PSL(2,O₃)) is the next door (cc2's load-bearing catch).
- **native gauge = complex Chern–Simons**: the object's own gauge dynamics is
  SL(2,ℂ) complex Chern–Simons (the 3d–3d correspondence), NOT Yang–Mills;
  T[4₁] is abelian U(1) (B262/B715), no nonabelian gauge on the object.
- **multiplicity = the covering degree**: "how many units" (the trillions, the
  size) is an IMPORTED SCALE = the covering degree, not an object number
  (vol(cover)=deg·base; Mostow fixes shape not size). The count is the
  observer's (B719).
- **the Born ledger**: the arithmetic stratification of the Born rule on the
  object (B725–B729): FORM (\|·\|² conjugation-norm) = being ℚ(√−3) and WEIGHTS
  (non-uniform, 1:φ²) = hearing ℚ(√5) are the object's two QUADRATIC fields (the
  CLASSICAL content); AMPLITUDES ℚ(√(2+φ)) + PHASE ℚ(ζ₅) + associator ℚ(√φ) are
  QUARTIC golden-MTC OVERLAYS (the quantum content), ramified away from the
  object's prime 3. The object supplies the probabilities, not the amplitudes.
- **the First/Second Measurement Theorems (FMT/SMT)**: FMT (P69) — the object's
  2T-superselection charges stratify e₆; three Galois-conjugate first breakings
  (the cubic μ, constant 13³); z = so(10)⊕u(1). SMT — a second measurement of the
  object's own charges lands on su(3)⊕su(2)⊕u(1)³ exactly, skipping SU(5); its
  wall is complex in the split frame and REAL exactly in e₆(2) (B907, sealed).
- **the magic-square identification**: the build IS M(𝕆,ℂ) by explicit
  structure-constants isomorphism (P70; 0/3003 mismatches). The SELECTION of this
  cell by the object's arithmetic is ours; the square itself is classical.
- **the flavor atoms / the pencils**: the 27's intrinsic 15-atom basis (six 3-dim
  colored, nine 1-dim colorless — joint eigenlines of the RATIONAL commuting
  charge family); the colorless 3×3 grid's rows/columns = the even/odd
  transversals of a determinant — whence **I = −1 = the Leibniz sign** (exact).
- **the compact pencil / κ**: the compact charges' wall cubic (constant −19³,
  resolvent √77, field K); its Kummer class EQUALS the charge class (B910's
  One-Class theorem); the numerator law 13⁶/19⁶ per pencil.
- **the canonical gauge / unimodularity**: the basis in which the exact atom
  lines, the primitive ±1 cubic, and the integer H₊ live together; there the
  colorless coupling constant is EXACTLY 1 (B917) — couplings = geometric means
  of H-norms. Cross-observer constants (λ = 2304/953, T = σ₂(t_K)) measure
  basis-relations, not the object (the bridge constant: B916).
- **the value ladder / THE CROSSING**: R1–R4 (norm → scales → table → the sealed
  one-input comparison). The crossing (B915): α_em in, the desert curve out —
  MISS at 16σ; kills "boundary + desert" only; the failure triangle
  (10¹³/10¹⁴/10¹⁶·⁵ GeV, α_s-dominated) is the banked input to R4b (the object's
  D-chain as the desert's replacement, zero free parameters).
- **the One-Class theorem**: all four matter/value cubics (μ, generic, κ, HIER)
  share ONE Kummer class C in F*/(F*)³ (F = ℚ(√77, √−3)), the vacuum its inverse
  (B910 → B918). The compact wall carries the charge orientation; vacuum ⊕ anything
  = split.
- **the observer's place**: the unique degree-one place of K above a split value
  prime. The observer's-place theorem (B918): den(V) = 𝔭₁(953)⁴ exactly — the
  hierarchy's pole lives entirely there; prime-role trichotomy 953-pole /
  421493-trace-zero / 1129-e₂-zero; structure primes decorate numerators, the
  value prime digs the denominator.
- **"measurement" — THE RECONCILING CLAUSE (cc3 audit A3, 2026-08-05)**: the programme
  currently holds TWO formalisms sharing the word: (i) measurement = fiber functor /
  Galois torsor (B700 line; §D of LAW_MAP); (ii) measurement = centralizer of a
  superselection charge (the FMT/SMT line; §F). They are DECLARED DISTINCT NOTIONS
  pending the deciding computation (B787's ι-status question, now re-registered as a
  lead per the audit); no banked result identifies them; any text using the bare word
  should say which. The conjecture that they coincide is open, not assumed.
- **the value-invisibility theorem (B936)**: the sixteen invariant Hermitian
  structures form a torsor Z¹(⟨τ⟩, T_ad[2]) with classes H¹ = (ℤ/2)², and D₂ —
  the hierarchy's carrier — is a COBOUNDARY; **but no value (953, 2304, the
  norms) appears in any invariant of the pair**: the twist-norm law is diagonal,
  frame-relative data. K020's "form, not values" sharpened one level: the object
  does not force the values even cohomologically.
- **the hemisphere check (review protocol item 9)**: every prereg types its
  consumed structures by owning hemisphere (measurement-side vs matter-side);
  an unlicensed cross-hemisphere graft may not seal. Born from B926's autopsy of
  the two dead crossings, which were both such grafts.
- **the three crossings**: B915 (boundary + desert — MISS 16σ), B925 (the object's
  own D-chain as the desert's replacement — OUTCOME B, by the chain's own
  algebra: provably not Pati–Salam), B929 (the twist's shape sheet vs measured
  mixing shape — HIT-SHAPE: mixing-shaped, magnitudes off 5–9×, banked as a
  fenced hint). M0 — the programme as mathematics — is the standing default.

## Added 2026-08-10 (B1013) — two live terminology collisions, named before they cost an arc

- **"conductor" names TWO quantities** (found by B1002 when a check looked open that was banked):
  the **cusp order's conductor** (B675's quantization-index law: golden 4, silver 2) and the
  **word's own conductor / shadow modulus** (B666/B997: m²+4 — golden 5, silver 8). Any sentence
  using "conductor" must say which.
- **"level" now names TWO quantities** (hazard registered by B1012 from the branch): the
  **congruence level** of the Bianchi group (the (4)/(8) doors; the branch line *"the level IS the
  cusp conductor"* is about THIS one) and the **Chern–Simons level k** (Gukov's quantized coupling
  — the one the object is **provably blind to**, ∂S/∂k = −CS = 0). These live in different
  theories; an identification between them would be a **category claim needing its own arc**, and
  no such arc exists.
- **"the value-kernel"** (B1029): the kernel of the frame group's action on the banked coupling
  VALUES — computed to be exactly θ = c∘r (reversal-and-contragredient), because reversal acts on
  values identically to conjugation (SU(2) traces real; unitary characters conjugate under
  inverse). Distinct from θ's rep-level action, which is nontrivial; the scope is the sealed
  inventory (unitary characters × SU(2) traces). "θ-odd value data" is a contradiction in terms
  at this level.
- **"the trit"** (B1025 retype, B1030 verified): the VEV acceptance's residual discrete content —
  one ℤ/3 label choosing which of the 27's three 9-blocks (equivalently which surviving SU(3);
  the two namings are one act via the singlet-bijection) receives the closing. Orbit order
  exactly 3 under triality; log₂3 = 1.585 bits; a finite label, not a modulus. Substrate: B897's
  banked 9-blocks.
- **"the freedom ledger" / "COMPRESSION" / "THE ADDRESS"** (B1028): the retroactive
  look-elsewhere audit of the whole chain. COMPRESSION = structure-bits-out (against declared
  ambient classes) exceed retroactive designer-bits-in; THE ADDRESS = the opposite, with the
  concentrated links named (the campaign's stop-rule trigger). "Retroactive freedom" is distinct
  from "declared inputs" (hypotheses, published and typed): conflating them is a category error
  the ledger prices anyway, in the open.
- **"θ-even" names TWO banked objects** (collision found 2026-08-11 via the audit seat's
  tone-set error and this seat's verification of it, B1032): (1) the **F₄ exponent set
  {1, 5, 7, 11}** — a Lie parity label (B352/B569/B576/B583/B585); (2) **B1011 C6's mirror
  VALUE set** {0, ±¼, ±1/(4φ), ±½, ±1/(2φ), ±φ/4, ±φ/2, ±1} — named "the θ-even value set"
  in its own banked FINDINGS. Any sentence using "θ-even" must say which. Same class as
  two conductors, two levels, three σ's.
- **The value-set registry (B1032)** — four distinct banked menus, never to be conflated in
  pricing: **tones (5)** = |χ_{V₂(2I)}|/2, census 30/24/40/24/2; **mirror (8 magnitudes)** =
  the 2T⊗2I tensor character menu; **the listener family (3)** = (1∓1/√5)/2 and 1 — a
  character-RING element, not a bare character value (the B1032 amendment); **the phases**
  = a ℤ/3 finite label. A nomination prices against the menu it names, with that menu's own
  base rate. Grep lesson attached: search both φ and phi — the corpus writes both.
- **"σ" names THREE quantities** (the collision completed at B1034, after the window
  handoff's two and B945's third): (1) the **gravitational level** σ = ℓ/4G — continuous,
  unquantized, the object SIGHTED in it (∂S/∂σ = −Vol; B1012) — *2026-11-07 (B1851): this σ is the real σ of
  DGLZ's t = k ± σ, whose product with Vol is a modulus; in Witten's t = k + iσ with σ real the leading term is a
  phase, so the two forms are two branches, not one*; (2) the **stage usage** —
  the candidate pin σ = 1 of c = 6σ against c((E₆)₁) = 6 (L154's question; UNDECIDED at
  B1034: unobstructed, unexhibited, the bridge named); (3) **B945's σ = the R↔L swap**
  (fiber orientation flip = chirality) — a discrete ℤ/2 closing bit, an item of the
  price. Any sentence saying only "σ" has not stated its subject (the D-iv clause,
  binding).
- **"κ" names AT LEAST FIVE quantities** (found 2026-09-01 by the audit seat, B1233 — and
  the omission is the point: this register already covered conductor/level/θ-even/σ/π/6 while κ,
  the repo's most-used symbol, was absent from it). The five: (i) **the raw commutator trace**
  κ = tr[A,B] — B285 (√3·e^{±iπ/6}), B126, B330, B131, `frontier/README`, and B109 (*"κ=+2 is the
  void; the parabolic/geometric cusp is κ=−2"*); (ii) **the Fricke commutator-trace DISCRIMINANT**
  κ = tr[A,M] − 2 — `papers/P3_THE_PAPER/main.tex:696`, defined in-line and internally consistent
  (a discriminant naturally carries the −2, since an SL(2) element is parabolic iff tr = ±2);
  (iii) **the stage level** κ (an integer; the θ/Weil level, §"the stage"); (iv) **the conductor**
  in clock(κ) = ord(A₁ mod 3κ); (v) **the compact pencil** κ (the wall cubic, constant −19³).
  **Reading rule:** (i) and (ii) differ by exactly 2 — the void is κ=+2 under (i) and κ=0 under
  (ii), and B1200's "κ−2 = u²" is stated in convention (i). Always say which. **Not an error in
  either document; a collision that was undocumented.**
- **"π/6" names TWO objects of OPPOSITE TYPE** (adjudicated by the audit seat's item 2,
  verified): (1) **arg κ = ∓π/6** — the meridian-commutator trace's phase at u = ω, a
  conjugation-invariant TRACE (no basis freedom exists; Test-1 clean by construction),
  the MATTER FACE's carrier (B285→B303, B1010), with |κ − 2| = 1 the unit obstruction;
  (2) **arg Y[134] = π/6** — a cubic slot in a chosen H¹ basis, **proved pipeline GAUGE**
  (B647 c3; the invariant carrier is cross-ratio = 1). Both sit at ±π/6 because that is
  where √3-type elements of ℚ(√−3) live — the field's geometry, not a shared mechanism.
  One symbol, one content-carrier, one convention: say which.
- **ONE no-canonicity theorem, FOUR vocabularies** (the Field Ladder's FL-2, verified
  2026-08-12): *no canonical basepoint* (B701 = B700 phase 2 — a dir-less arc, cite it
  so), *no equivariant section* (B782), *no canonical origin* (B704), *no canonical
  ℤ/2 representative* (B942) — the same theorem; searches must run all four phrasings.
  **B58 is DE-LINKED** — its "non-canonical" is a pinv/numerics artifact, unrelated.
  **Precision (the audit seat's Task B §3, textbook-verified):** H¹(F, G) is a POINTED
  SET — its base point is the trivial torsor's class. "No canonical point" is true of
  the (non-trivial) TORSOR, never of its classifying set. S069's "I am a vector space
  with no origin" blurs the same line: a vector space HAS an origin (0); the seam's
  choice-space is the AFFINE object — the torsor. The level at which no-canonicity
  holds is the torsor, one level below where loose restatements put it (the B957
  "one level too high" species, again).

- **Bare arc IDs B1025–B1044 name TWO arcs each; B1045–B1059 are RESERVED on main**
  (2026-08-12, the cloud fork collision — `docs/CLOUD_ALIAS_TABLE.md` is the
  permanent resolver): the cloud consolidation branch forked at B1024's seal and
  numbered independently. Cloud arcs are cited **qB1025…qB1053**, cloud leads
  **qL155…qL166**; main's next arc is **B1060**, next lead **L161**. Any bare
  ID in the colliding range written before 2026-08-12 needs the table. Species:
  the dir-less-arc/two-Task-B retrieval hazard at series scale — now with its
  resolver banked.

- **"c" (central charge) names FOUR referents near the gravity lane** (the row sealed in
  advance of G1's prereg, the D-iv precedent, 2026-08-13): (1) **the Sugawara/level-1
  charge c((E₆)₁) = 6** — Level-3 chiral arithmetic, banked exact via the conformal
  embedding (E₆)₁ ⊃ SU(3)₂×(G₂)₁ with c: 16/5 + 14/5 = 6 (B254); (2) **c_BH = 6σ** —
  the Brown–Henneaux charge of the gravitational dictionary, c = 3ℓ/2G with G = ℓ/4σ
  (B1012; its σ is the D-iv row's referent 1, continuous and unquantized); (3) **the
  cusp-torus theory's c** — G1's object: whatever charge the boundary-torus theory of
  the banked complex CS carries. NOT banked equal to (1) or (2) — m004 is cusped, the
  cusp torus is not a conformal boundary, and the B980 fence holds: equating cusp-c
  with c_BH POSITS k_anyon = k_gravity; (4) **B559's c = 1 chain** — banked only as
  "a candidate holographic *boundary*" (B559), a fourth candidate never identified
  with the others. Numerical agreement among referents is not identification — the
  licensing gap between (3) and (2) is exactly what G1 measures. Any sentence saying
  only "c" near the gravity lane has not stated its subject (binding, as the σ clause).

- **"trace field" names TWO objects for the metallic family** (found 2026-08-13 at
  B1062's ingredient check; load-bearing for the Maclachlan–Reid test): (1) **the
  fiber/eigenvalue field ℚ(√(m²+4))** — the monodromy eigenvalue's field (B148:
  m=1 → ℚ(√5) golden, m=2 → ℚ(√2), m=3 → ℚ(√13)); (2) **the Kleinian trace field**
  — the field generated by the holonomy traces of the 3-manifold group (m=1/m004:
  **ℚ(√−3)**, the Eisenstein field, banked corpus-wide). Same member, two fields,
  different mathematics: arithmeticity criteria (Hao Thm 2.3) run on (2), never
  (1). Any sentence saying "the trace field of member m" without the qualifier has
  not stated its subject.

- **"P" (the record swap) names TWO roles** (found at the digest's row 1.03 port,
  2026-08-14; no document separated them before): (1) **the conjugating element** —
  A7's based-level bit (B979: where φ enters, LR vs RL); (2) **the substrate
  operation** — B16's exchange-symmetry axiom (class-level; outside A1–A6; load-bearing
  for the trace-map surface, counted in COMPUTE_THE_PROGRAM §1's addendum, NOT in
  THE_CLAIM whose chain never consumes it). Any sentence using "the swap" says which
  role. The two-referent pattern's newest member.


## "K" (the letter) — FOUR live referents; unqualified "K" means the charge field (ruled 2026-08-18, the W6 consolidation catch)

**Unqualified `K` in any corpus document = the charge field ℚ[t]/μ ≅ ℚ[x]/(x³−12x−5)**
(the S₃ CUBIC, disc 6237 = 3⁴·7·11, resolvent ℚ(√77)). Every other field the letter has
locally named must be written by its radical: **ℚ(√−3)** (the being field — number-theory
convention's "K" in B1067's ray-class sections), **ℚ(√5)** (the hearing field — B1069's
biography sections use K = ℚ(√5) locally, flagged there), **ℚ(√−15)** (the seam). The
instance that forced this row: "K's class group OPEN" (B1067's headline) is about the
CHARGE field's 953-place — not about B1067's subject field ℚ(√−3), whose h = 1 is a
control row. Three documents carried the unlabeled ambiguity (CAMPAIGN_STATUS,
LISTENER_MAP_SPEC, the W6 draft) — labeled as of this rule.

**"conductor" (extension of the standing two-referent row):** the masterplan window added
two more live senses — the ray-class MODULUS (B1067/B1069's Cl_m) and the ORDER-conductor
f of ℤ+fφℤ / ℤ+fωℤ (B1069's tower; B675's cusp sense). Four senses now live: cusp-order
conductor · shadow modulus · ray-class modulus · order-conductor f. Every use names its
sense.

## Added at Review 47 (2026-08-20) — the B1083–B1101 closing-campaign window's terms

- **the origin torsor, typed correctly (the arrow-is-not-a-bit correction, B1083)** — amends
  `THE_FORCED_AND_THE_FREE.md` §0 (2026-08-19). The four natural Fibonacci substitution
  rules form one free transitive K₄-orbit under reversal-conjugation and swap-conjugation;
  the founding choice `a→ab, b→a` is a basepoint-taking on this torsor. The original typing
  ("reversal = time's arrow, swap = chirality") is **corrected**: all four orbit points are
  FORWARD substitutions (no K₄ element inverts the dynamics), so reversal is a **P-type**
  bit (parity, reading direction) and swap is the **C-type** bit (chirality) — but **the
  arrow is not on the torsor at all**. Its true home is the positive monoid's
  non-surjectivity (the word `bb` has no preimage under the substitution, verified
  exhaustively to length 8 — some configurations are initial-only): an intrinsic,
  **unspendable** structure, named **T** (the register's positivity). **The corrected
  ledger: two spendable bits (C, P) + one unspendable structure (T).** Composition fact
  (same arc): `det M = −1` is the tick's own signature (the Breath ℤ/2 pulse), not a
  torsor bit; `M² = [[2,1],[1,1]] = RL` exactly — the tick squares to the figure-eight
  monodromy — and the one-tick object is the non-orientable Gieseking manifold, so
  **orientability and amphichirality are bought together at tick two** (the object is "the
  double tick"). B1097 (re-deriving a second, independently-authored typing of the same
  first act) settles which physical loss is which bit by composing B1083 with B1095 (below):
  order-loss (the substitution's blindness to letter arrangement) = the P/hand bit;
  sign-loss (`det M = −1 → det M² = +1`, forced by orientability) = the orientability/Breath
  tick; **the arrow is neither** — never destroyed because never a bit, structural (T) at
  every level.

- **the two hands — SECOND, UNRELATED referent (collision flag, B1085)** — `TERMINOLOGY.md`
  already glosses **"the two hands"** (Added Review 26) as the being/hearing faces taken as
  a pair ("one hand cannot clap" = the generation no-go, B685). **B1085 introduces an
  unrelated second sense**: on the Fibonacci Hamiltonian at a half-line Dirichlet cut, the
  two hands are the two SIDES of one cut of the bi-infinite golden Sturmian word (the right
  half read forward, the left half read outward) — a 1D quasicrystal edge construction, with
  no arithmetic being/hearing content. **Any sentence using "the two hands" from B1085 forward
  must say which**; prefer "the cut's two hands" for this sense, matching the file's
  standing discipline for repeated words (cf. "σ," "K," "conductor," "θ-even").

- **reversal-closed window (B1095)** — a half-line cut window of size N (a Fibonacci number)
  at which the cut's two hands' (B1085) words are letter-for-letter reversals of one
  another. Occurs exactly at **even** Fibonacci index (verified N = F₁₆ = 987, F₁₈ = 2584);
  fails at **odd** index (N = F₁₇ = 1597, F₁₉ = 4181), where the reversal identity breaks at
  exactly the two cut-adjacent letters. Reversal-closure is the origin torsor's tick-parity
  (B1083's Breath ℤ/2, `det M = −1`) surfacing at the spectral level: an even number of
  ticks closes the palindrome around the cut, an odd number leaves it open.

- **the mirror-isospectral split (B1095)** — at a reversal-closed window the cut's two hands
  are **exactly isospectral**: the exchange matrix J conjugates one half-line Hamiltonian
  into the other (`J·H_R·J = H_L`), forcing spectral agreement to machine precision (max
  difference `1.3×10⁻¹⁵` over 2584 eigenvalues) — the hand is not merely IDS-blind, it is
  spectrally **invisible**. Yet the eleven shared boundary-capable energies localize
  **complementarily**: five bind to the right hand, six to the left (the ±1 a parity
  remainder of one shared odd-sized family — a family of odd size cannot split evenly).
  **The energies are P-invariant (forced); the localization is P-equivariant (free)** — the
  origin torsor's P-bit (B1083) physically realized as *which* shared state binds where.
  Corrects B1085's own headline ("edge-observable, and ONLY edge-observable") and B1091's
  observer-card row to this precise form; both stand corrected in place, citing B1095.

- **THE LOCATION THEOREM (the four-language wall; B1083/B1084/B1086/B1087)** — the theorem that no CLOSED
  assembly of the object (a twisted double, a compactified 3-manifold) can be **chiral in
  matter counts**, proved independently in four registers whose conclusions converge on one
  statement *(scope correction 2026-08-21, B1105: the four domains are pairwise different and no
  banked result derives one register from another — FOUR INDEPENDENT THEOREMS, ONE CONCLUSION;
  the cross-register equivalences are named opens, and independence makes the convergence
  STRONGER as evidence, not weaker)*: **PD-pairing**
  (topology — Poincaré duality forces `h¹(D;27) = h¹(D;27̄)` in every twisted-double cell,
  B1086, the spectrum law); **AW non-isolation** (M-theory/G₂ — on the object's flat G₂
  cone every ADE-enhancement collision is non-isolated, so localized matter is vector-like,
  B1084); **the completion-kernel** (the substitution rule — the arrow a completed/closed
  register discards is exactly the structure a cut restores, B1083); **charge/holonomy
  non-commutativity** (representation theory — the Acharya–Witten U(1) charge operator
  exists on the θ-odd dial, spectrum 1-8-9-8-1, but fails to commute with the cusp
  holonomies on any closed object — not merely unbalanced but **undefinable**, B1087).
  Chirality becomes measurable exactly where the object is **not** closed: at a cut (the
  edge, B1085/B1095) or an isolated transversal point (the hatch, B1084/B1098). Fence
  carried verbatim at every landing: **chirality-at-count is NOT claimed** even where the
  matter content is representation-level complex (B1100).

- **the trinification remnant (B1098)** — the unbroken gauge algebra left when the object's
  own Zariski-dense hyperbolic holonomy ρ: π₁(M) → SL(2,ℂ) is composed with the A2-class
  sl₂-embedding into e₆ (the principal sl₂ of one su(3) factor of the trinification
  `e₆ ⊃ su(3)³`): exactly **su(3) ⊕ su(3)**, dimension 16 = 8+8, rank **exactly 4** — color
  in one factor, su(2)×u(1) inside the other, zero extra u(1)s. Named for the mechanism: the
  object's own geometry, taken through its smallest faithful representation, "eats" exactly
  one of trinification's three su(3) factors. See "the hatch / the landing."

- **the hatch / the landing (B1098 / B1100)** — two stages of one construction on THE RANK
  WALL's single live hatch (non-abelian holonomy, B1094). **The hatch**: the stratum of
  sl₂-embeddings φ: SL(2) → E₆ (twenty conjugacy classes, exhaustively enumerated,
  Bala–Carter-saturated) composed with the object's own holonomy; "the hatch opens" =
  the A2 class's centralizer is the trinification remnant, rank exactly 4, matching the SM
  (B1098; a secondary A1 landing gives su(6), SM plus one extra u(1); seventeen classes fall
  below rank 4; the nearby 2A1 candidate is excluded). **The landing**: the matter content
  AT that stratum — the 27's branching under the A2-class sl₂ plus the surviving rank-4
  Cartan, computed exactly (the trinification triplets+singlets tiling the 27), with the
  headline that **the 27 is complex at the landing, witnessed** (a basis-free asymmetry: a
  multiplicity-3 weight class whose negation class has multiplicity 0) — falsifying B959's
  "every route to rank 4 makes the 27 real" **beyond that theorem's own toral/finite-image
  scope** (B959's sealed text stands untouched on its own ground; the correction lands as an
  addendum beside it, never an edit to it) (B1100). Both the class choice (1-of-20, ≈4.3
  bits) and the exact hypercharge value-match are **priced choices, stated as open
  residuals**, never silently treated as forced or as done.

- **the collapse-form vs bijective-form hypercharge test (B1100 §3)** — two ways a candidate
  direction in a landing's surviving Cartan could reproduce the banked hypercharge
  assignment. **Bijective form**: every one of the landing's fifteen exact weight classes
  maps one-to-one onto the banked 6Y multiset's eight value classes — tested and
  **EXCLUDED, exact** (no direction achieves it). **Collapse form**: the direction
  reproduces only the banked target's DEGENERACY PATTERN (sizes 6,6,4,3,3,2,2,1, several
  weight classes sharing one hypercharge value) — **ESTABLISHED at float grade, and shown
  GENERIC** (the first randomly-tried direction already hits the pattern: the compatible
  cone is open in the rank-4 Cartan, not a tuned point). The exact value-match (solving the
  collapse assignment's four unknowns over the cubic-irrational Cartan coordinates and
  verifying all 27 exactly) is the **named residual** — heavier because the raw coordinates
  are cubic irrationalities, not silently dropped. Until it lands, the test's verdict is
  **compatibility**, not identification.

- **the certification envelope (WORKING_RULES §CE; B1101, 2026-08-20, owner-elected)** — the
  binding procedure for any certifying suite run: the working tree is **read-only by
  convention** — (1) landings stage in the scratchpad and land by explicit filename at bank
  time, never a glob, never a new arc dir mid-suite; (2) pre-commit gate checks run on the
  STAGED state; (3) every ledger digest enters by command substitution, with the
  `seal-digests` gate as the read-time backstop recomputing every digest at gate time
  (latest-row-per-path; corrections-by-append supersede); (4) on collision (the tree moved
  mid-suite): **fold-forward** — bank the pending cells plus the head's currency reads in
  ONE commit, one suite, never re-run a stale certificate. Adopted pre-proven: three
  same-window instances of one species (E46, tree-freeze during certification) were all
  caught by the pre-existing exact-tree gate (E39) while the surrounding procedures failed
  under load; filed alongside E45 (schema-from-memory) and E47/E48 (hash-transcription and
  remap-time digest hazards).

- **differential-first preregistration (L173, 2026-08-20; the audit seat's warning +
  B1095's computation, adopted verbatim)** — a discipline now binding on L173's
  laboratory-prediction spec and generalizable to any object-vs-standard-theory comparison:
  before comparing a candidate measurement (e.g. a photonic/polariton Fibonacci-chain edge
  scan against B1085's ρ-sweep) to the object's prediction, the prereg's **first paragraph**
  must state what the STANDARD theory already forces for the same configuration (here: gap
  labeling + bulk–boundary correspondence) and name exactly where the object's prediction
  **differs** from that standard content. Guards against re-litigating a B724-shaped
  defusal — a prediction that is real but not distinctive, because a generic mechanism
  already produces it; per B1095, the correctly-stated differential for L173 is the
  cross-hand mirror-isospectral split, not the raw edge counts (which are conceded standard
  pumping content, in kind).

- **registerable / registerability (B861/B863/B994 — pre-existing term, glossed late; flagged
  at this window's merge)** — a breaking step (and by extension an algebra reached by one) is
  *registerable* iff the 27's generation structure survives it — *"registerable = the
  generation stays chiral"* (`docs/LAW_MAP.md`, B994 row). The cascade's TERMINATION THEOREM
  (B863) states the SM is the **terminal registerable algebra**; B994 proves the ENDPOINT is
  registerability-forced (all six registerable-respecting selection functions land on the SM)
  while the PATH is not — registerability is the **derived** half of the cascade's selection
  principle (B860/B871), maximal-residual-symmetry the **assumed** half, selecting only the
  path. README's opening uses the term with this gloss inline.

## Added 2026-08-21 — the adelic crossing (B1117–B1122)

- **adelic object**: the reading (B1117) that the figure-eight complement, being an
  arithmetic hyperbolic 3-manifold (Reid), has two kinds of completion — finite and
  archimedean — which are the program's two faces. NOT a claim that the manifold is
  literally an adele ring; a structural analogy made precise by the volume identity below.
- **the finite shadow / the archimedean shadow**: the object's two faces, named by
  completion type. **Finite shadow = structure** (E₆ = reduction mod √−3; being =
  abelianization; CS finite-group-valued). **Archimedean shadow = physics** (volume,
  action, spectra, growth rates, Lorentz). Joined by one number: Vol(m004) = 9√3·ζ_K(2)/π²
  (B1117) — the archimedean shadow is a special value of the finite shadow's zeta.
- **the freedom ledger's three kinds** (B1113/B1118/B1122): {C, P, spin lift} is the
  closed discrete freedom, but its three bits are not one mechanism. {C, P} and the dial
  are COUPLING-READABLE (the t-meter, B1113: free-of-one = forced-of-pair); the spin lift
  is PAIR-INVISIBLE (B1122/L179: its whole content is the central sign operator φ(−I),
  which no seam-word trace on the coupled pair can read) — irreducibly the observer's.

## Added 2026-08-25 (B1144) — the ℚ(√−3) convention map (two unit generators; neither is an error)

ℚ(√−3) = ℚ(ζ₃) = ℚ(ζ₆) has two natural unit generators, and different memos use different ones.
Reading one basis's statement in the other's column produces a spurious "error" (this cost B1141
two withdrawn errata). The map, once and for all:

| generator | value | root of unity | minpoly | trace g+ḡ | norm N(x+yg) |
|---|---|---|---|---|---|
| **q** | e^{iπ/3} = (1+√−3)/2 | primitive **6th** | **x²−x+1** | **+1** | **x²+xy+y²** |
| **ω** | e^{2πi/3} = (−1+√−3)/2 | primitive **3rd** | **x²+x+1** | **−1** | **x²−xy+y²** |

Bridge identities: **ω = q−1**, **q = −ω̄**, **q̄ = 1−q = −ω** (the m004 holonomy entry, B=[[1,0],[−ω,1]]).
ℤ[q] = ℤ[ω] = the Eisenstein integers. Both are correct; a claim that one's minpoly/norm "should"
be the other's is a basis confusion, not a mistake. (Sibling-frame hazard: B1143's B−L "vector
mismatch" was the same phenomenon one level up — a Cartan-frame difference, not an error.)

## The overloaded-symbol registry (B1176/R50-4; the E-class cure — say WHICH, every time)

Four live **C-namespaces**: (1) the genesis chain C1–C6 (THEOREM_LEDGER; C3 = the inexhaustible-description
axiom, C5 = the orientation axiom); (2) the gravity charter's C1–C6 (cloud; C3 = the dilaton claim, C5 = the
superseded definitional admission → the parity law; relabel to CH1–CH6 suggested, cloud's call); (3) chat-1's
refuted C3 (the entropy arrow — dead, cite only as history); (4) the Kashaev tower coefficients C₀–C₄
(B1120/B1133). — Three live **κ senses**: the conserved first integral κ=tr[a,b] (the Sütő invariant; the
atlas's 238×); the Möbius vector-field constant κ=2log(φ²)/√5 (P15); the Weil/affine stage level κ (κ=5
golden). — Four **P5 senses**: the portfolio's P5 = the laboratory paper; `papers/P5_monoid` (WITHDRAWN); the
protocol step P5 (COMPUTE_THE_PROGRAM); the meditation label P5. `papers/PORTFOLIO_2026-08-27.md` §2 is the
P/PC disambiguation. — **G1–G3** = the three roles of gravity (B1165 addendum: anomaly / sector / frame) —
distinct from any future charter G-labels. — **L110/L113** each name TWO leads (annotated in place in
OPEN_LEADS; no renumbering). Rule (B964's, generalized): every load-bearing overloaded symbol gets a row
here before its next use.

## Added 2026-09-06 (B1276) — **FACE**: the repo's most overloaded word, six live senses

**The registry's own rule (B1176) says every load-bearing overloaded symbol gets a row before its next
use. `face` never got one, and it carries at least SIX mutually incompatible senses.** Found by a
five-angle corpus sweep, each finding adversarially re-checked against the cited files.

1. **THE PRIMARY SENSE — a forced quadratic field.** `being` = **ℚ(√−3)** (Eisenstein, prime 3, 2T,
   E₆, the holonomy/geometry side, from the ideal-tetrahedron shape x²−x+1); `hearing` = **ℚ(√5)**
   (golden, prime 5, 2I, E₈, the **monodromy** side, from the Alexander polynomial t²−3t+1);
   `meeting` = **ℚ(√−15)**. **B730** proves these three are FORCED and are the three involutions of
   **Gal(ℚ(√−3,√5)/ℚ) = V₄**, with group law **being · hearing = meeting**. Gloss at lines 132–136.
   *"Two faces, golden and eisenstein" is the corpus's own shorthand and is incomplete by its own
   theorem — it names the two basis vectors and drops their product.*
2. **Face I–IV** — four **lenses** on the metallic object (character variety / geodesic / quasicrystal
   / quantum), `papers/metallic_one_object`. Not fields.
3. **"four faces of one κ"** — K020/B309/B518: existence / geometry / matter / quantum. A different
   four, unrelated to (2).
4. **the eleven faces plus the twelfth** — the kill-graph **anatomy taxonomy** (being, hearing,
   meeting, children, congruence-tower, sln-tower, coupled-double, mtc-overlay, emittance-×2,
   infinite-hecke, + the twelfth = the character-variety/trace-map substrate, B985). A corpus
   **indexing** scheme, which the repo itself disowns as descriptive (*"the eleven faces describe what
   the object is NOT"*, X16) and whose live instrument has drifted to fourteen keys.
5. **seven faces** — `P2_trinity`'s dictionary of invariant-types of the golden cat map (its table
   lists eight rows).
6. **the adelic "two faces"** — the **finite / archimedean** shadows (B1117), written being/BECOMING in
   `THE_FRAMEWORK.md` and algebra/MEASUREMENT in `HINT_LEDGER` H122. **A different pair from (1)**,
   and it also appears in this file at lines 573–575 — so *"the object's two faces"* is ambiguous
   **inside TERMINOLOGY.md itself**; only the qualifier *golden/eisenstein* pins it to sense (1).

**Rule: say WHICH.** *"the being face (ℚ(√−3))"*, *"Face III (quasicrystal lens)"*, *"the anatomy's
hearing face"* — never the bare word in a new file. **And E20's standing warning applies on top:** a
recurrence across faces that are **canonically linked** (McKay ↔ Lie ↔ CIZ are one ADE list) is **not
independent evidence** — the programme's own flagship three-face E₆ claim failed exactly that test.

**Not faces, per B730:** ℚ(√−7) is a **stage** (adjoining it explodes V₄ to (ℤ/2)³); the **observer**
is an **axis**; `physics-door` is a boundary label.

## Added 2026-09-02 (B1235, harvested from the physics seat's R3) — `RL` vs `LR` for the same matrix

**One matrix, two spellings, opposite reading conventions.** `[[2,1],[1,1]]` is written **A = LR** in
`UNIQUENESS_THEOREM` and the genesis prose, where the letters are a **word** read left-to-right (first L, then R),
and **A₁ = RL** in B1189 and the GC ledger, where the letters are a **matrix product** (R applied after L). The
matrix is the same; the string is reversed; a reader who takes one convention into the other's text gets the
mirror monodromy `[[1,1],[1,2]]`. **Rule: say which.** "LR (word)" or "RL (product)"; never the bare string in a
new file. (E23 territory — the class where a convention flips silently between files.)



## Added at Review 57 (2026-09-14) — four terms minted in the B1400–B1409 window

- **graded trace** (also **supertrace**) — for the θ-grading operator `C` and a word `W` in the
  modular data, `str(W) := tr(C·W) = tr_even(W) − tr_odd(W)`. A **trace, so it takes no vector
  argument**: it is the ear-free counterpart of the matrix elements the coupling rows read, and it
  is mirror-invariant (`str(m) = str(15−m)`). Banked at B1406; `str(0) = tr(C) = 2` is the grading's
  own index. *Not* the physics supertrace of a superalgebra — the name is borrowed for the
  ℤ/2-graded trace only.
- **parameter budget** — how many **continuous** parameters a structure attached to the object
  actually carries, counted as `dim_ℂ` and stated beside the field it is counted over (E73). B1406
  §3 opened it; B1409 closed the tower and rank rows (`k(n−1)`, verified `n = 2,3,4`). **A budget is
  ROOM, not parameters**: nothing in it is selected, and R11 would charge for a selection (L219).
- **end invariant** — in Minsky's classification of punctured-torus groups, the datum attached to
  each end of a doubly degenerate group; for the object's fibre group the two are the attracting and
  repelling fixed points of the monodromy on `∂ℍ²` (`φ` and `φ′` at `m = 1`). **Marking-dependent as
  numbers**: the invariant is their `SL(2,ℤ)` orbit, and every member is *noble* (continued fraction
  periodic part `[1]`). B1404. **Distinct from** the corpus's older hyphenated uses — *Eisenstein-end
  invariant* (B318), *E₈-end invariants* (L75) — which are a different word entirely (E78's homonym
  hazard; a bare grep for "end invariant" returns those and not this).

## Added at Review 58 (2026-10-02) — the terms minted in the B1432–B1447 window

- **word state, level** — a *word state* is a signed cyclic word (ε, w) in the letters L, R: the once-punctured-torus
  bundle whose monodromy is the product of the letters, composed with −I when ε = −. Its *level* k is the k-fold
  cyclic cover. `+LR` is the root (m004), `−LR` its sister (m003), `+LR 3` is s961. B1434.
- **the frame** (short for *the Standard-Model frame*) — the backgrounds of B1432: flat connections with holonomy in
  the image of SL(2)_β × U(1)_Y × U(1)_γ in E₆, given by three characters of a level's fibre torsion. **Not** "frame"
  in any geometric sense, and distinct from *face* (see above).
- **extension character** ℓ — the ratio α/β of the two diagonal characters of a sector's rank-two module; the
  character of its non-split extension class. One per background.
- **sector module, firing** — the non-split module V(ℓ, α) = [[α, cβ], [0, β]] attached to a Standard-Model sector. It
  *fires* when its class index is ±1; by B1438 that is a coincidence of slopes.
- **class index** I(V) = n(V) − n(V*) — main's index, n counting interior classes (those whose restriction to the cusp
  is a coboundary). B1297. **Not** an Atiyah–Singer index and not a generation count; on a module outside the
  reductive domain it carries no physical reading (the standing fence).
- **generation-shaped background** — a background whose five charged sectors all fire with one sign. B1432, B1434.
- **slope** s(χ) — for a character χ of a level, the value on the meridian of the class of H¹(M; χ) normalised to 1 on
  the longitude: the cusp shape of the affine representation of χ. B1438. **Distinct from** a Dehn-filling slope and
  from a boundary slope, though for integer values it is one (B1444 §6).
- **deck orbit** — the orbit of a background under the deck transformation of a cyclic cover; its *members* are the
  backgrounds in it. "Three generations" in this frame has only ever meant a deck orbit of three.
- **periodic curve** — a curve of solutions of T(p) = σ·p, T the level's trace map and σ a sign twist: the flat
  PSL(2) connections of the level that are irreducible on the fibre. B1444. Its *reducible end* is where it meets
  κ = 2, at the square root of an extension character.
- **filling type / open type** — a background is of *filling type* when the meridian equals ±(longitude)^±s along its
  whole periodic curve (the curve lies in a Dehn filling) and the matched sectors' torsion vanishes identically; of
  *open type* otherwise. B1444 §6.
- **complete cusp (point)** — a point of a periodic curve with κ = −2, where the peripheral holonomy is parabolic
  again; with the reducible end, the *boundary-parabolic points* of the curve. B1446.
- **bidoublet** — the rank-four module ρ_ℓ ⊗ ρ_η ⊗ a on the product of the periodic curves of an extension character
  and a Higgs character. B1445.
- **branch point, the branch** — a point of one member's Higgs curve where the sectors of the other two members have
  a class (B1446 §4); *the branch* is the family of irreducible rank-three representations leaving the curve there
  (B1447). *Family triplet*: a module R ⊗ χ on the branch, whose three characters at a totally reducible point are
  sector characters of different members.
- **torsion (of a sector)** — det(1 − Φ* | H¹(F; V)), the monodromy acting on the fibre's cohomology. It vanishes
  exactly where the sector has a class. **Not a mass**; no rule in the record turns it into one.

### Owed since Review 55 (R55-11), paid at Review 58

- **parity theorem** (B1291) — the fixed set of an orientation-preserving finite-order isometry of a hyperbolic
  3-manifold is a union of closed geodesics and properly embedded geodesic lines, two ends each; on a manifold with
  one cusp every end lands in that cusp, so the number of fixed points on the cusp torus is even. Hence a count of
  three is excluded on any one-cusped manifold and needs at least two cusps.
- **dividing set** (B1291 §5) — the curves on the cusp torus along which a decomposition of the boundary into a
  positive and a negative part is made; χ of the positive part is non-zero exactly when the dividing set has a
  null-homotopic component, and every canonical one (slopes, meridian, longitude, geodesic cores, horospherical
  curves) is essential.
- **listener map** (B1066, B1071) — the unconstructed assignment of a physical apparatus to a listener state u in
  the crossing cell: which measured quantity the object's tones are to be read against. The record has no such map;
  where it is named it is named as the residual.
- **founding ratio** — the SM seat's name (sm:B1268, the icosian construction) for the element g that supplies the
  order-three element of the E₈ family mechanism; quoted in B1275, where that step is marked *not checked on main*.
  Not a ratio of measured quantities.

## Added 2026-10-02 (B1454) — the GENESIS IDs, and the letters that collide

`GENESIS.md` is the one statement of the foundations; its IDs are the only unqualified names for them.

| ID | what it names |
|---|---|
| **PF1–PF3** | the three faces of the principle: what exists; the form the remainder takes; the method |
| **GM1–GM5d** | the grammar: two records, unit shears, aperiodicity, the once-punctured-torus carrier, and the four move questions (reversible, inverse, swap, positivity) |
| **SE1** | the selection criterion: torsion-free first homology. POSTULATED |
| **T-ROOT** | what SE1 selects: exactly m004 and the Gieseking manifold m000. DERIVED |
| **SE2** | orientation: of the two, the orientable one. CHOSEN |
| **F-FC, F-CI, F-HE, F-AP, F-MC** | the frames: free cusp (the SM seat), class index (main), harmonic E₈ (the SM seat and the audit lane), G₂ apex (the SM seat), McKay cascade (main). Each is a hypothesis |
| **FK1–FK11** | the open forks, each with what would settle it |
| **GAP1–GAP6** | the gaps to physics: the dictionary, the ends, the source, selection and coincidence, dynamics, and (v1.9) the flatness — every frame is flat and chirality needs curvature |
| **scope tag** | frame, object, reach (single, class, general), hypotheses — in every verdict file and kill-graph entry from B1454 |
| **thread** | one object the principle allows (m000, m003, m004, +LLLR …): one closed path of the moves through the shared fibre, the two records; "the object" is one thread, m004 (THE WEAVE, 2026-10-07) |
| **the weave** | the joint action of every allowed move on the two records and everything it forces; a weave result takes all threads under a stated rule, is defined by the joint action and claims about all at once; every arc from B1491 carries `weave_or_thread` in its verdict file (`docs/THE_WEAVE.md`; B1600) |
| **third opinion** | the rule that a positive value match is banked as more than a reading only after a second seat (or main, for a seat's result) re-runs it on its own code; e.g. B1742 for the web seat's TWO_HIGGS |
| **zero-free Higgs** | a weight-3/2 Higgs direction whose invariant has no zero on the upper half-plane; under PF1-W read on the Higgs every such direction is a theta power F_a = η^{3−a}(εθ₂^a, εθ₄^a, iθ₃^a), a ≡ 2 mod 4 (B1730) |
| **nearly null (Higgs)** | a Higgs direction h whose invariant h·h (the complex bilinear form) is small against ∣h∣²; ∂R, F₆, F₂₂ are nearly null at the band (B1739), the a < 0 zero-free forms are not (B1740); the up hierarchy's floor in the idealised channel is ∣h·h∣/4 (B1743) |
| **the Standard Model's reading** | in B1656's frame, the up sector sees the conjugate reading S̃ (the conjugate Higgs) and the down quarks and leptons see S (the Higgs), as the Standard Model's H̃ and H; with a nearly null Higgs it misaligns the light states (B1739) |
| **χ²_six, χ²_nine (the precision cells)** | χ² of the six charged-fermion ratios (and with the three CKM moduli, the nine) at M_Z with σ² = (the data's relative error)² + 0.10² (B1720's compare.py, P-341); the bars 16.75 and 21.67 |
| **the nine's target** | the Higgs direction one free Higgs read S in every sector needs to reach the nine (B1743, post hoc): nearly null with ∣h·h∣/∣h∣² ≈ 0.017 and an e₁ admixture ≈ 0.3; no form on record reaches it (P-357) |
| **the look ledger** | the joint count of every seat's searches of B1656's frame against the six or the nine (docs/LOOK_LEDGER.md; GENESIS v1.56 FK9): a sealed decisive cell, or a post hoc scan that informed a later test, is one look; THE_BAR's Bonferroni factor counts the looks before a result's seal across all seats; first full count at Review 70 |
| **main's plan** | main's own path beside the SM seat's, adopted at the owner's "i agree" (2026-10-27; P-393; docs/MAINS_PLAN.md): the inputs of the six's sector taken one at a time — the slope and offset, the lepton factor c, the reading, Im τ — each step asking whether the input can be removed; its ledger counts inputs removed, not fits improved |
| **a plan step** | one numbered step of main's plan (step 1 the slope, 2 the lepton factor, 3 the reading, 4 Im τ); an arc names its step in its verdict line ("main's plan, step 2") |
| **an input removed** | the plan's only score (the reduction-first mission, P-392): a free input disappears and does not return as a hidden metric, boundary, normalisation, measure, selection rule or fitted datum, shown by a sealed test where no record has looked; a fit improved or a selection confirmed is not one (B1786: the slope selected by the data, stable out of sample, no input removed) |
| **data-free** (a plan step data-free) | computed without reading any measured value: frame quantities only (exponents, ratios, symmetries); a comparison with data inside such an arc is labelled post hoc and counted in the look ledger |
| **five-ality** | a field's charge under SU(5)'s centre ℤ₅, read here as 6Y mod 5 (1 on the 10, 2 on the 5̄, 3 on the 5; B1728's law, P-296); on an order-5 line the frame's twist is a function of five-ality, so Y_e = Y_dᵀ there |
| **the strip** | where the six charged-fermion ratios are reached specifically in B1656's frame: Im τ 2.96–3.11 with Re τ loose, on the T-orbit of the order-10 lines (2/5, 1/10) and (2/5, 1/2) (B1749, B1753; P-373); Im τ there is a free number of the frame |

**The letters that collide, never to be used bare.** "A5" is the torsion-free closure in the uniqueness theorem and
the geometric carrier in P019. "A6" is minimality in the uniqueness theorem and orientability in P019 — B1234's "the
walls trace to A6" is P019's, the uniqueness theorem's A3, GENESIS SE2. "C1–C6" are links of the words route in the
theorem ledger and conditional claims in `CLAIMS.md`. Write "UNIQUENESS A6", "P019 A6", "ledger C5", or the GENESIS ID.

## Added at Review 60 (2026-10-07) — the terms minted in the B1465–B1487 window

- **the spin swap** — on an amphichiral manifold, the action of a mirror (an orientation-reversing isometry) on the
  set of spin structures, read through the SL(2,ℂ) lifts of the holonomy: a spin structure is *fixed* if some mirror
  carries its lift to its own conjugate, *swapped* if none does. At Chern–Simons class ¼ no spin structure survives the
  mirror (B1474–B1477). Not the "swap" of the genesis (the record swap P).
- **the swap phase, the hand** — θ_s(t) = arg R₁^{(s)}(t) ∈ ℝ/πℤ, the phase of the odd twisted Alexander function of
  a lift s (defined up to a real unit); a mirror negates it. On the − word states no spin structure has a trivial
  phase and mirror partners carry opposite ones: *the hand* of the state at s (B1481). A phase, not yet an observable.
- **the sign of a word state** — the ε of (ε, w): + or −, the composition of the monodromy with −I. On the
  amphichiral words + is rectangular at class 0 and − rhombic at ¼ (B1479). The *fermionic bit* of the spin-swap arcs.
- **the end curve** — at a cusp, the elliptic curve E_s = ℂ/ker σ_s that the frame space of a spin structure s ends in
  (B1483): the cusp's own curve where the sign character σ_s is trivial, a curve two-isogenous to it otherwise.
- **a count of ends** — the reading of the class index on a manifold with cusps forced by the identity
  I = h⁰(E) − h⁰(E*) + h⁰(∂; E*) − r¹(E): the count is boundary data but for two terms, and in the harmonic E₈ frame a
  generation is a cusp on which the character is trivial and the class dies (B1487, GENESIS GAP2, FK14).
- **the crossing plan** — `docs/THE_CROSSING_2026-10-07.md`: what is in hand, what blocks, the order of work, the kills
  named in advance; written after the re-read of the record (`docs/THE_REREAD_2026-10-06.md`).

## Added at Review 61 (2026-10-08) — the terms minted in the B1487–B1607 window

- **the common point** — the quaternion point of the fibre's characters, a ↦ i, b ↦ j: the one point every move fixes
  (W2). On every odd-trace thread to length eight the fibre's trace ideal at the geometric point is one prime of norm 3,
  so the holonomy reduces to the common point there and the thread's forced A₄ cover is its congruence cover at that
  prime (B1601, T-COMMON-POINT-MOD-3).
- **odd-trace thread** — a thread whose monodromy has odd trace; equivalently (the parity lemma, W1) its word acts on the
  three parities by a 3-cycle. Such words have even length (B1601). Even-trace threads act by a transposition or trivially.
- **the forced cover** — the cover of a thread given by the kernel of the map of its π₁ onto A₄ (odd trace), D₄ (the act
  fixes one parity) or V₄ (it fixes all three) whose restriction to the fibre is the parity map (W3, B1602); read from the
  base by a Reidemeister–Schreier presentation (B1605).
- **the seat's floor and ceiling** — the SM seat's lower and upper bounds on the class index at a sign character in
  terms of the count of ends k, the room m_A and b₀ — the floor I(W₁) ≥ k − m_A − b₀ (attained, +3, by the withdrawn
  third carrier); both held at all 442 readings of B1603.
- **the second supply** — the interior classes of the four twisted by a cube of the character (n(ν³ ⊗ four)), the
  supply of a count besides the room of the line (B1493).
- **the four's residual** — max |four(r) − I| over a cover's relators at the precision of a run; the validity condition of
  any stacked-index reading (below 10⁻²⁸ reliable, at or above 10⁻²⁴ unreliable; B1604, B1492 addendum, E85).
- **generation-shaped readings** — class-index readings (I(W₁), I(Λ²W₁)) = (−1, −1), the only kind with the rank-5
  index shape n(5̄) = n(10); an analogue of a generation, not an index (B1603, B1604).
- **the two hands** — the records' orientation (T against T̄; reversed by the rule a → ab, b → a and by the swap, kept by
  every move) and the McKay orientation (ω against ω²; kept by the rule, inverted by every move); the double tick keeps
  both; neither is derived on the weave (B1607, GENESIS v1.29).

## Added at Review 62 (2026-10-09) — the terms minted in the B1608–B1621 window

- **the parity grading** — the action of the inner automorphisms (conjugation by a and by b) on the weave's triplet T:
  diagonal in T's three parity lines, with the lines' characters (a, b) = (−, +), (+, −), (−, −) as entries. It fixes
  every τ with automorphy factor 1, so a coupling that depends on τ alone keeps it, and then every mixing matrix is a
  permutation (B1617, B1618, B1620).
- **the clock** — the parity class (A_n, B_n) mod 2 of the n-letter prefix of the rule's fixed-point word. It acts on T
  through the parity grading itself, so a coupling that reads it can split masses but never mix (B1620 part B, B1621).
- **the tick** — σ² = LR, the rule's double step, as it acts on T: eigenvalues {1, ω, ω²}, cycling the parity lines.
  It breaks the parity grading; its operator mean is the rank-one democratic matrix (B1621).
- **the mass tensor** — the representation a mass term's flavour indices live in: T̄ ⊗ T (a left-handed field in T
  paired with a right-handed one in T, B1615's reading), T ⊗ T (given Λ every left-handed field is in T, the SM seat's
  W39), or Sym² T (E₆'s cubic with one 27 Higgs). A flavour statement names its tensor (B1620).
- **the family dimension** — the real dimension of the set of mixing matrices a pair of residual subgroups allows: the
  rank of the map from the pair's free couplings to the nine |V_ij|² and the Jarlskog J, with an absolute floor (B1620;
  E85). The full mixing is 4.
- **a residual (subgroup)** — a subgroup of the weave's group that a sector's mass term is taken to keep. Three distinct
  masses need an abelian residual (B1620, A2).

## Added at Review 63 (2026-10-14) — the terms minted in the B1622–B1646 window

- **the ruled branch** — the frame in which the weave's moves act on the modulus τ through ⟨L, R⟩ ⊂ SL(2, ℤ) and the
  inner automorphisms are not moves (B1634): couplings are modular forms in τ for T's multiplier, and τ is the state that
  breaks the symmetry (B1635).
- **the golden coupling** — on the ruled branch, the lowest symmetric coupling for the record's hand: the three theta
  constants placed off the diagonal, whose masses on the tick's geodesic are (1, 1/φ, 1/φ²) exactly (B1636; the identity
  B1638–B1639). For the record's hand only (B1640).
- **the unit of end data (the cusp's unit)** — the one unit at the weave's cusp that makes the index of W45/W46 a chiral
  three; a tagged working postulate (GENESIS v1.39, FK10), so results that use it say "given the unit".
- **given Λ** — under the tagged postulate that every left-handed field transforms in the weave's triplet T (the SM
  seat's Λ); results that use it say so.
- **the multiplicity space M** — the three-dimensional space of the imaginary quaternion units i, j, k on which the fibre's
  zero modes F_p = C_p F are labelled; a Higgs in M is a Higgs in the adjoint of the quaternion structure (B1644).
- **the theta triplet R** — the vector of the zero modes' residues, R ∝ (−θ₂², −θ₄², iθ₃²); isotropic (R·R = 0) by
  Jacobi's θ₃⁴ = θ₂⁴ + θ₄⁴, so a Higgs in M leaves R massless (B1644, B1645).
- **the isotropic cone** — the complex directions a in M with a·a = 0; a Higgs there gives one massive generation, and
  the second-to-third mass ratio is the Higgs's distance from the cone (B1645, B1646).
- **the point register** — `docs/POINT_REGISTER.md`: every point raised (by the owner, a referee lens, a seat, or this
  seat) rowed the same day with a queue slot, and worked in queue order; the gate `point-debt` (E88).

## Added at Review 64 (2026-10-16) — the terms minted in the B1637–B1660 window

- **committed unread** — a sealed run's output is committed and pushed before anyone reads it. Only the exit code and
  the instrument's hash against the seal are checked first. The read-out comes in a later commit, so the record shows
  that the output was fixed before it was judged (B1656–B1660).
- **a scoreboard** — a sealed arc whose data were seen before the seal (in explorations, disclosed). It can exclude, but
  a fit it finds is not evidence until sealed blind on unseen quantities (B1658, B1660).
- **the canonical end condition (P4) and the end radius L** — each sector's matter carries its own defect:
  u_s = √(2πL + c_s)·R_s, with c_s the channel norms and L the radius at which the cusp is cut off. L is a datum, not
  derived (B1654, B1656).
- **the twisted frame; the per-field reading** — B1656's coupling, with each field's hypercharge twist applied to its
  own mode (q_L·w on the left, q_R·w on the right) and the residue the pair product. This is the reading the SM seat
  agreed (S134, its §137).
- **the joint law** — in the twisted frame, det Y = 4 det S det M tr(εSMᵀ) and adj Y = det S·A(M) + det M·P A(S),
  exactly, for every Higgs S and matter M. The masses are closed-form in the two defects and their pairing (B1659).
- **the arena** — the SM seat's reading (P-178, not adopted): the space of the records' placements, SL(2, ℝ)/SL(2, ℤ),
  is the trefoil's complement. The threads are its geodesic flow's closed orbits, and ω and i are its exceptional
  fibres.
- **the typical motion** (B1663, B1666): the value of a function along a typical geodesic of the modular surface, which
  is its average over the surface. For the defect f = ∣D∣/‖ρ‖² it is 0.31500491. Trace-layer averages approach it, by
  the equidistribution of closed geodesics. The forward walk's own average, 0.517, is not the typical motion's.
- **the cusp family** (B1664, B1666): the threads L^(4m+1)R. Their period phase is 1, and their normalised coherence
  climbs toward one along the family. The family runs into the cusp of the modular surface.
- **the end radius ℰ** (B1654, B1667): ℰ = log(1/ε) for a disc of radius ε removed at the fibre's puncture (written L
  in the arcs before the paper's draft 4). The fibre's canonical horocycles fix it at order one.
- **the common character, the common point** (B1677, B1679, B1680): a non-trivial common character, that is, a character of the weave of n records,
  in a target group, fixed up to conjugation by every move. It exists exactly when n = 2 (in SL(2, ℂ), B1679; in every
  finite target tested, B1680), and there it is a Heisenberg point (the quaternion point at p = 2).
- **the kept class** (B1682): a non-trivial conjugacy class of the free group on the records kept by every move. It
  exists exactly when n = 2, where the kept classes are the powers of [a, b].
- **characterise, not derive** (B1682, GENESIS v1.50): an input equivalent to an assumption is that assumption in
  another form. It characterises the assumption; it does not derive it from something weaker. The status stays
  POSTULATED, "in an equivalent form".
- **re-bank** (from B1671): main verifies a seat's result on its own bench and banks it under main's arc number, naming
  the seat's item ("main re-banks W110"). A seat's proof is re-derived by main before it is re-banked. Before that,
  the result is the seat's.
- **rule before script before run** (a seat's preregistration order): the rule is committed before the code that reads
  it, the code before its one run, and the output unread before the record.
- **REPRODUCED** (Review 66, P-125): a harvest disposition. Main re-ran the seat's own code and got the seat's output.
  It is weaker than VERIFIED, which needs main's own code or derivation.
- **the seat's, unverified** (Review 66, P-124): the tag a citation carries when main relies on a seat result that is
  not VERIFIED or REPRODUCED on main.
- **cites_seat** (Review 66): a verdict-file field listing the seat items an arc names without building on them (credit,
  a pointer, a comparison). An item it builds on goes in `rests_on_seat` and must be verified.

## Added at Review 67 (2026-10-22) — the terms minted in the B1685–B1704 window

- **H-cov, the covariant Higgs** (B1691): the tagged hypothesis that the Higgs's direction in M is a vector-valued
  modular form for the matter's representation ρ_R, in the module R generates (f₀R + f₁∂R + f₂∂²R, ∂ the Serre
  derivative). At weight 3/2 its only member is ∂R.
- **the end-data Higgs ∂R; the unit-free Higgs a₀** (B1697, B1700): ∂R carries one unit of end data at the cusp, on v₊
  alone — the coupling triplet R's own end condition — and gives the cusp hierarchy m₂/m₃ ~ ∣q∣^½; a₀ = ∂²R − E₄R/48
  (weight 7/2) is the unique section with none and gives no hierarchy. The unit is FK10's tagged one (B1700).
- **the calibration** (B1695 onward): a sealed comparison's specificity cell — the fraction of 4 000 random hierarchical
  target sets (log-uniform m₂/m₃ in [10⁻³, 10⁻¹] and m₁/m₃ in [10⁻⁶, 10^−2.5] per sector) that the same model rows fit at
  least as well as the data. A fit counts only below the fraction sealed (1% in B1696–B1702).
- **a line's order** (B1698, B1703): the order N of a flat hypercharge line w = ατ + b in (ℚ/ℤ)². On B1656's coupling two
  charged sectors coincide exactly when N divides 4 or 5 (d = e), 6 (u = d), or 2 or 7 (u = e); every N ≥ 8 splits all
  three.
- **protection** (B1703): on a line of order N, a sector's first generation is massless at leading order — its
  "1"-channel residue R₁ vanishes — exactly when N divides its q_L − q_R or 3. *[S185: in the full four-channel masses at B1667's canonical end order 9's
  leptons are lifted (B1711) and every order-12 line leaves the electron exactly massless, with no residue vanishing
  (B1712; P-268).]*
- **the line-tied Higgs** (B1701; the SM seat's W63): the Higgs whose direction is the unit C_{p*} whose parity copy the
  line leaves untwisted (p* ≡ −3w). On the line it gives every sector exactly 0 : 1 : 1.
- **the cusp coefficient of a content** (B1686, B1704): the y³ coefficient of a content's one-loop potential, in ζ(6)
  units per unit weight (2 untwisted, −31/16 twisted along the shrinking cycle, −31/512 the matter's comb). Positive runs
  τ to the cusp.
- **holds τ** (B1686, B1704): a content holds τ when its potential has a minimum inside the fundamental domain; it needs a
  negative cusp coefficient.
- **Λ, four meanings** (S185, P-275; the web seat's map §4.11). A sentence that uses the letter says which.
  - "**given Λ**": the SM seat's tagged postulate that every left-handed field transforms in the weave's triplet T
    (GENESIS I-31).
  - **Λ₊**: the boundary domain at the puncture, whose dimension sets the index dim Λ₊ − 3 (B1606, B1641; FK10).
  - **Λ, the cosmological constant**: in the record's 3d normalisation Λ = −1 (W120, B1708).
  - **the audit lane's Λ**: its domain in the six critical coefficients (P-184).
- **the hypercharge normalisation, two senses** (S185, P-271; the web seat's map §4.6).
  - **6Y, the charge lattice** (B1096; P9's dictionary; B1703's charges Q 1, u −4, d 2, L −3, e 6, H 3): the minimal
    integral labels, tied to the ℤ₆ quotient, 6Y ≡ 4·triality + 3·duality (mod 6). It is a lattice choice, not a coupling.
  - **k_Y, the coupling normalisation** (g′² = g₁²/k_Y at unification; sin²θ_W = 1/(1 + k_Y) there). No anomaly
    condition fixes it (B991), and an embedding sets it:
    - F-MC's SU(5) direction gives k_Y = 5/3 and sin²θ_W = 3/8 at tree level (B862, B919);
    - the audit lane's E₈ embedding used by the SM seat's W70 gives k_Y = 14/3 and sin²θ_W = 3/17, which SM running
      never reaches above M_Z.
  - "3/8" and "3/17" are two embeddings' values, neither derived.

## Added at Review 68 (2026-10-23) — the terms minted in the B1705–B1726 window

- **the completion map** (B1721, `docs/THE_COMPLETION_MAP.md`): the list of what stands between B1656's frame and the
  data, item by item (C1 the thread fixes the point, C2 which thread, C3 the golden valley, …; I0–I3 the law
  ingredients), each settled by a sealed test or a derivation. An item is closed by its arc, not by a reading.
- **the readings S, S̃, S*** (B1660, B1724): the three ways the frame reads the Higgs's flavour section S = a_i·i + a_j·j +
  a_k·k into a sector. S̃ = εS*εᵀ conjugates the components; S* also flips the i and k components. S and S̃ are
  SL(2, ℤ)-covariant; S* only under Γ⁰(2) (index 3), so a sealed test reads S and S̃ only.
- **the two ingredients; the lepton factor** (the web seat's sealed census, B1725): a structure put in by hand on top of the
  frame — the Georgi–Jarlskog factor c = 3 on the leptons (m_μ/m_τ × c, m_e/m_τ ÷ c) and one reading rule per sector.
  Neither is derived (P-294, P-295).
- **the menu** (B1725, B1726): the set of ingredient choices a calibration counts. A target is "as good" when its own best
  over the same rows and the same menu is at most the data's, so a larger menu raises the bar for specificity.

## Classical names — the referee lane's concordance (adopted 2026-10-24, the owner's ruling on P-195)

The referee lane's report 02 ("the ladder", 2026-10-17, `reports/referee_lane_2026-10-17/02_the_ladder.md` on its branch,
commit 11460fe5b) set the record's names beside the classical ones. "Verified" there means checked by computation in the
referee's session; the rest are classical and cited. Use the classical name beside the record's; it ends rediscoveries.

| The record's name | The classical name | Where it lives | Status |
| --- | --- | --- | --- |
| non-cancellation, κ ≠ 2 | the Fricke–Vogt invariant κ = tr[a,b]; κ = −2 is the parabolic commutator, the puncture | rung A | classical (Fricke, Goldman); I-20 earned |
| the weave | the modular group on the upper half-plane; the ruled weave ⟨L,R⟩ is the braid group B₃, Mp₂(ℤ)'s cover | A | classical |
| threads | closed geodesics of the modular surface = modular knots (Series 1985, Ghys 2006) | F | classical |
| the arena | SL(2,ℝ)/SL(2,ℤ) = the trefoil complement (Quillen, in Milnor's K-theory book) | F | classical |
| the seed LR, the root | the Cohn matrix of the golden ratio; the monodromy of the figure-eight; the first Markov number | E | classical |
| the common point and its surface x²+y²+z² = xyz | the Fricke surface at κ = −2 = Markov's surface x²+y²+z² = 3xyz after dividing by 3; (0,0,0) is the quaternion representation; the weave's generator pairs (LR, RL⁻¹), (LR, RL), (LR, LRRL), (LRRL, LRLRRL) have trace triples (3,3,3), (3,3,6), (3,6,15), (6,15,87) = 3 × the Markov triples (1,1,1), (1,1,2), (1,2,5), (2,5,29) | E | verified |
| the three parities, the clock | SL(2,𝔽₂) ≅ S₃ permuting the three even spin structures / theta characteristics | C | classical |
| the triplet T and its multiplier | the Γ(4) weight-1 triplet (θ₂², θ₃², θ₄²) twisted by χ_η²¹; and (θ₃², θ₂², θ₄²) = (p² + q², 2pq, p² − q²) for the weight-½ doublet (p, q) = (θ₃(2τ), θ₂(2τ)) — the flux-2 zero-mode doublet of a magnetized torus: T is the symmetric square of two generations, not three elementary ones | C | verified (the representation reconstructed from the formula; the Sym² identity is classical) |
| the hand | the choice of sheet of the orientation double cover (m004 over m000); ρ against ρ̄ | B/C | classical |
| 2T at the common point | SL(2,𝔽₃); McKay graph = affine E₆ (the whole E₆ era is this rung's McKay shadow, I-1 earned) | D | classical |
| the tick σ² = LR; the rule a → ab, b → a | the Fibonacci substitution; the golden matrix LP of determinant −1, (LP)² = LR; the Gieseking manifold m000 | E | classical |
| the isotropic triplet ρ·ρ = 0, the structural zero | Jacobi's θ₃⁴ = θ₂⁴ + θ₄⁴ | C | verified |
| Prop. 13, Σρ_r²℘(z_r) = 0 | the three half-period values of ℘ for the Legendre form; a two-line identity | C | verified, with proof |
| the defect D | (2/π)(θ₂²θ₄²/θ₃⁶)·L′(λ) on the imaginary axis, L the Rogers dilogarithm, λ the Γ(2) Hauptmodul; D(ω) = 0 because λ(ω) = e^{iπ/3} is the figure-eight's tetrahedral shape; D is not a Maass form | C/E | verified |
| the period phase i^{#L−#R} | #L − #R = Ψ(γ), the Rademacher function (checked on nine words); e^{iπΨ/2} is the multiplier of η⁶; Ψ = the linking number with the trefoil (Ghys) = the η-invariant / signature defect of the thread's torus bundle (Atiyah 1987) | B | verified + classical |
| the constant mode 0.31500491 | the identity term of the Selberg trace formula; Duke's equidistribution of closed geodesics | F | verified to eight digits |
| the escape rate 0.396 | the top Lyapunov exponent of the Bernoulli product of L and R; the p = 0 end law is Minkowski's ?(x) | A | verified |
| the weight-1 Yukawa (unique) | the Zee texture: zero-diagonal Majorana matrix, bimaximal mixing, inverted ordering; (φ⁻², φ⁻¹, 1) at τ = i | C/E | verified |
| the Higgs S ∈ M₂(ℂ) with S̃ = ϵS̄ϵᵀ; V = 1 ⊕ U(2) | the bidoublet of left–right symmetric models and its conjugate; the one-bidoublet degeneracy | identification | classical (physics) |
| the down–lepton miss, 3.14 | the Georgi–Jarlskog colour Clebsch 3 (a Higgs with a colour-charged component) | identification | classical (physics) |
| the metallic family L^mR^m, L^mP | period-one continued fractions [m; m, m, …], discriminants m² + 4 | E | classical |
| the E₆ 27 and trinification ℤ/3 | McKay + the stabiliser of ω | D | classical |
| the golden quasicrystal (B517), the Fibonacci anyon (Jones era) | ℤ[φ] in its icosahedral and TQFT dresses: the same rung-E unit | E | classical |

## Added 2026-10-29 (P-471) — the clock window's words

- **democratic** has two senses on record; say which.
  - **Equal weight per unit length** (the SM seat's § 320; Duke's equidistribution of closed geodesics by length).
  - **Equal weight per word** (B1813, P-413: every word of a given length counted once).
  - Ordered by moves, the per-word sum is not flat in length. The two senses are B1813's two clocks.
- **thread** is closed by definition (THE_WEAVE): a primitive cyclic word, a closed geodesic, a once-punctured-torus bundle.
  - ~~A sequence of letters read in order (B1813's counted or followed paths; B1815's walk) is a **history**, not a thread.~~ *[2026-12-26: struck. A history is a closed run of the moves, as said at Review 78 below. What B1813 and B1815 follow is an open run of letters.]*
  - ~~A history has an endpoint law; a thread has a trace.~~ *[2026-12-26: an open run has an endpoint law, a closed one a trace.]*
- **the clocks** (B1813, B1815, B1816): the measure on τ that makes 'typical' meaningful.
  - **the move clock** (Minkowski's measure; word length);
  - **area** (hyperbolic area, the Teichmüller metric's volume);
  - **Weil–Petersson** (the fibre's hyperbolic metric; the volume B1667's accessory parameter is a primitive of).
  - The last two are frame-native; none is FORCED.

## Added at Review 73 (2026-10-30) — the terms the window used without a gloss

- **refereed hostile** (the window's arcs, B1806–B1817): read by a referee instructed to refute and to change nothing; its
  verdict is PASS, PASS WITH CORRECTIONS or FAIL. Its checks are regenerated on main from the arc folder before landing
  (E84); a referee is the arc's own reader, not an independent opinion (the owner's rule: main is the final verifier).
- **data-free:** no measured number is read, set beside a frame value, or used to choose anything. A data-free
  computation is not a look (LOOK_LEDGER); exploration that is data-free is free under the two tiers (P-509).
- **PASS WITH CORRECTIONS** (a referee's verdict): the claim stands once the listed corrections are applied; the arc
  records each, applied or declined with its reason.


## Added at Review 74 (2026-11-04) — the window's load-bearing words without a gloss

*The review tool's detector reads only claim lines and named one ("step b's"); main swept the window's synthesis surfaces for
the rest. Each gloss points at its source; none adds content.*

- **Step A, Step B** (THE FINAL ATTACK, `docs/THE_FINAL_ATTACK_2026-10-29.md`; the owner's approved order, P-495): Step A is
  the data-free construction of a Higgs direction fixed by the interaction (B1823, NEGATIVE as a compression); Step B is the
  sealed test of the nine values from one address of the frame (B1825; its grade under THE_FINAL_ACTS_BAR is NOT FOUND, S298).
- **NOT FOUND** (a bar grade; THE_FINAL_ACTS_BAR, WORKING_RULES' rule of 2026-10-29 item 4): the search reached no support
  within its stated reach and resolution, without an exclusion. It is distinct from **NEGATIVE (EXCLUDED)**, which needs an
  exclusion claimed and shown (S EXCLUDED, X1 violated, T NEGATIVE under every clock, or a V cell NEGATIVE). An arc's verdict
  field may still read NEGATIVE as the kill graph's category; its bar grade is stated beside it (B1825's dated note).
- **CANDIDATE** (level 1 of the two-level bar, GENESIS v1.61, B1829): a fixed screen at p < 0.01 against the fully matched
  null, every within-arc choice priced, no joint factor. A candidate is never a result; only a confirmation by held-out
  prediction (level 2) makes one. **The two-level bar** is that pair.
- **EARNED BY PREDICTION within a frame F** (GENESIS v1.60, B1828): an identification earned when six conditions hold —
  fixed before, held out, passed, two at least, verified, scoped and revocable (GENESIS GAP1's v1.60 entry). A value matched
  through it is graded PREDICTED, not a READING.
- **the small-cut end, the exact end** (FR-FIB's end condition; the web seat's THE EXACT END, harvest row 1459; P-421): the
  small-cut end is the channel norm 2πL + c_s at L = L_max(Im τ), B1726's compute(), a chosen formula without geometric
  ground since S238; the exact end is the maximal horoball's exact norm, 35–38% lower there. "The canonical end" in the
  frame's law-map rows means the small-cut end at the canonical heights (LAW_MAP's scope note, S297). THE SIX ON THE STRIP
  is a candidate of the small-cut end; at the exact end the six fail.
- **[DEBT], [LEAD], [PROCESS]** (the register's types, the owner's ruling on P-587, B1830): a DEBT is a used result owed a
  check; a LEAD is an idea nothing rests on; a PROCESS row is bookkeeping. Only debts age; open debts are ranked under
  "The debts, by load" in `docs/POINT_REGISTER.md`.
- **the framing ledger** (`docs/FRAMING_LEDGER.md`, B1827): the inventory of what the programme excludes by how it is framed,
  each row FORCED, CHOSEN, READING, UNEARNED or UNSTATED, with its source.
- **ranges sealed** (`frontier/B1832_the_agy_lanes_digested/verification/SEALED_EXHIBITS.json`; P-679, P-684; Review 75's gloss): line ranges of a seat's files that carry held-out-class literals, pinned by the sha256 of their newline-joined lines at a stated revision so that main's mask never prints them and a change is detected; counted in LOOK_LEDGER when a reader saw them (160 at Review 75).

## Added at Review 78 (2026-11-11) — the window's load-bearing words without a gloss

*The review tool's detector reads claim lines and named six word pairs, none of them a term. Main swept the window's
arcs for words that carry weight and have no gloss here. Each gloss points at its source; none adds content.*

- **history** (the owner's word, in use since S306n; B1813, B1867, B1871): a closed sequence of the grammar's moves,
  read as a cyclic word. In the two-act grammar its letters are L and R. Its **runs** are the lengths of its blocks of
  one letter. A history is a thread; the weave is the joint action of all allowed histories. *[2026-12-26: since 2026-12-24 the exchange of the two records is a letter
  too, so that a history can be odd (P-893); and none is picked.]*
- **ground, golden ground** (B1853, B1869): the periodic history against which a departure is read; the golden ground
  is LR repeated. "A ground" in the advisor seat's draft of the principle is wider (any history taken as the reference),
  and that draft does not say which is meant (P-774).
- **departure** (B1853's definition; B1855, B1869): a stretch of runs of the ground replaced by other runs, written by
  those runs, as in "the run of 6" or (2,2,2). Its matrix against the ground is E.
- **the charge reading, the line reading** (B1853, B1856; the two readings of the level-5 premise): a departure is not
  detected at level 5 when E ≡ ±1 (charge), or when E commutes with the ground's period (line). The charge reading is
  itself two cases since B1862: E ≡ +1, invisible to every state, and E ≡ −1, invisible only under a parity
  superselection rule.
- **line, twin, eigenline, mark** (B1733, P-725; the web seat's relay of 2026-11-10; B1872 as corrected at Review 78):
  a line of order 5 is a point v of (ℤ/5)² up to sign; its twin is 2v; an eigenline is the group of order 5 that holds
  one pair of twins. The mark is the datum on the shared records that the allowed histories keep. Which twin is the
  mark is a convention; one twin or both is not.
- **allowed subweave** (the web seat's definition, B1872): the group that the allowed histories generate, acting on the
  shared records. "All allowed histories together" means its joint action.
- **apex, single** (B1857, B1875): in the flat-fibre model of the state, the apex is the greatest height a history's
  axis reaches above a run's own class; a history is single when one run attains it. Single is one history's own
  property and is not kept under composition (B1875).
- **back-edge, closed loop** (the advisor seat's statement of the claim, 2026-11-10; the owner's rulings R8 and R9,
  confirmed to main; P-761): a back-edge is a condition computed downstream that an input must satisfy; the closed
  loop is the claim that the inputs are fixed by such conditions. On main's map no edge returns from a value to a
  premise (B1867), so the loop is a claim and not a result.
- **the tick** as an act (B1871, B1876; P-771, the owner's to rule): F = L·P, the founding rule's single step, with
  F² = LR. With it the histories of an odd number of runs exist, each with no hand. (The older entries above use "the
  tick" for the same rule as it acts on the triplet.)
- **planted violation, planted control** (PRACTICES, "gate-controls"; B1865; P-757): a deliberate breach of a rule,
  committed in a scratch repository or made in memory, that a gate or a builder must refuse. A rule with no planted
  control is not known to be able to fail.
- **relayed sentence** (P-768; WORKING_RULES): a sentence of the owner reported by a seat. It is not a ruling for main
  until the owner confirms it to main.
- **settling rate** (B1876, P-775): the factor by which a departure's own invariants approach their limit for each
  period of the ground added; (5 + √21)/2 for the golden ground, observed and not proved.

## Added 2026-11-11 (the owner's ruling, register row P-797) — the sessions, and how a check is named

**AI is part of the method of this work and is the author of none of it.** The record was written by several AI
assistant sessions that one person directs. From this date the record names how a result was checked and not which
session checked it.

| term | meaning |
|---|---|
| **session** | one AI assistant session working on its own branch. The word from this date for what the record until now calls a **seat** or a **lane** |
| **seat, lane** *(the record before 2026-11-11)* | the same thing. A seat's name (the web seat, the SM seat, the advisor seat, the agy lane and the rest) is a working label for a session and its branch. It is not an author and not an authority. Where an older page says that a seat accepted, approved, ruled or gave a verdict, read: a second check by another session gave that result |
| **main** *(cc)* | the session that directs the others, recomputes what decides, and alone changes this branch. The coordinator |
| **the owner** | the person who directs the work. He sets goals, standards, the order of work and what he means; he is asked no question of fact |
| **builder, checker** | the two roles a session can have toward a piece of work. No session checks what it built |
| **computed once** | one computation, by whoever built it |
| **reproduced** | the same code run again on a clean checkout |
| **recomputed independently** | a second computation with code that shares none with the first |
| **recomputed on another family of model** | the same, by a session of another family of model than the builder's |
| **expectations committed first** | what was expected, and what would count as failure, was committed before the run |
| **tested against planted errors** | faults were planted on purpose and the count that was caught is given |
| **checked by a person**, **checked outside the project** | by a human being; by someone who is not part of the project. Neither has happened yet, and the labels exist so that this can be seen |
| **not independently checked** | none of the above |

**The rule.** In anything a reader outside the project opens — the light public repository, a paper, the front pages,
a result's one-line summary — no session is named, and a result carries the labels above, each naming its evidence. A
check has a result and not a verdict. The pages under `docs/seats/` keep the sessions' working names, because a piece
of work needs an address. What was written before this date stays as it was written.


## Added at Review 88 (2026-11-27; R87-5) — the listening line's load-bearing words

*Review 87's tool named six words that the listening arcs (B1983 onward) lean on and this page did not gloss. Each gloss
points at its source; none adds content.*

- **the cusp's leaf** (B1983): on the characters (x, y, z) of the fibre's two generators, mod N, the level set κ = −2 of
  the commutator trace κ = tr[a, b] = x² + y² + z² − xyz − 2, which every move preserves. It holds the common point
  (3, 3, 3). A **leaf** is any one level set of κ.
- **the neutral sector, the charged pair** (B2001): C, the cyclic exchange (x, y, z) → (y, z, x), commutes with the
  unfolding on an orbit, so the functions on the orbit split by C's eigenvalue: 1 is the neutral sector (q = 0); ω and
  ω² are the two charged sectors (q = 1, 2). The two have the same spectrum and are named together the charged pair.
- **the whole's prime** (B2001 to B2003): the prime 3, at which the cusp's leaf mod 3 is the common point alone (B1983),
  and on whose tower (mod 27, 81, 243) the halving holds.
- **the cube group** (B1984, B2006): S₄, the rotation group of the cube, as which the moves act at the common point at
  every prime; mod 9 the cusp's leaf is the cube. The whole's group at mod 3^k maps onto it by reduction mod 9.
- **the halving** (B2002, B2004): on the orbit of the common point at mod 27, 81 and 243, the identity
  p_neutral(2x) = 2^d (x² − 9) x S(x), where S is the polynomial of one charged sector: the charged pair is a half-scale
  copy of the neutral sector, with only the constant, the alternation and one null mode left out. Its mechanism: the
  unfolding acts as 6σ on the neutral sector and −3σ on each charged one (B2004).

## Added 2026-12-26 (main's M180 and M183) — the words of the closed histories and of the argument

*Each gloss points at its source; none adds content.*

- **closed history** (B2064, B2080; `docs/THE_ARGUMENT.md`): a closed run of the moves, read as a space: two records and the way round. It
  has three directions. It is **odd** if the exchange of the two records stands in it an odd number of times.
- **the turn** (B2064, B2083, B2091, B2098): the motion along which an odd history is closed. It takes the history's space over, and done twice it is nothing.
  On the letters: if a field of matter is its own opposite, it takes every letter over in four further dimensions. *Not* the turn of the cube that a run gives (B2053).
- **the sign on the records** (B2087): a sign that some of the letters carry round one of the two records. It parts the force, and no special point feels it.
- **special point** (B2064): one of the two places of a closed odd history that the turn leaves where they are. The net hand is counted there.
- **letter,** in two senses; say which. *Of a word:* a move, L, R or the exchange. *Of the charges* (B2085, B2095): one of N things that
  anticommute, in which the charges are written; the argument has five.
- **direction,** of matter (B2064; `docs/THE_ARGUMENT.md`, where it is weak, 1): the field of matter carries one of the three directions of the history, as a label with three values. The three
  families come with it, and so are put in.
- **way** (B2091, B2098): what the turn does to the letters, all over, nothing, or two over. The page takes the first since 2026-12-26; the last has no
  field behind it (B2098). *A way* in P-937 is another thing: a step from the history's own language to that of books.
