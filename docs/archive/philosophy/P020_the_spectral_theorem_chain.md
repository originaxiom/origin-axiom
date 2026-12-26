# P020 — The spectral anatomy, written as a theorem chain (extending P019 to the reflexive layer)

> **[2026-12-26]** What this page lists as forks still to be run has run, as B759 to B762.

> **Philosophy — motivation only** (`GOVERNANCE.md`). Not a claim; never a premise of a proof;
> nothing promotes to `../CLAIMS.md`. Cites the mathematics one-way. **ADOPTED 2026-07-22** — owner
> approved via the cc gate ("verify and approve"), with six gate red-lines applied and logged
> (E23 convention naming; the T12 SM-comparison struck per the B753 discipline + the pin;
> T14's reading-dependence; the C-spine cross-map; a citation precision; the Q2b comparator
> discipline). QP-3 = B759 (reserved). This document applies P019's method — label every
> link [THEOREM] or [AXIOM], price each choice — to the spectral anatomy banked since P019.
> The E1 discipline extended: every link in the reflexive layer declared.

## Relation to P019

P019's chain selected the figure-eight complement through one deep axiom (A0+A2: being is
inexhaustible description), two realization choices (A5+A5b: geometric carrier + puncture;
A6: orientability/squaring), and theorems (T3 Morse–Hedlund; T4 Lagrange fixed point;
T7 Thurston). B749 priced the choices: orientation = child-of-parent (F5 FRAGILE), geometry
buys being (F8 GEOMETRY-NECESSARY), the nearest rival lives in a different Bianchi world
(F3 ROBUST). P020 continues from T7's output — the unique hyperbolic structure on the
figure-eight complement — and traces what the banked spectral anatomy FORCES.

## The chain (continuing P019's numbering; the program spine is docs/THEOREM_LEDGER.md —
cross-map: T8/T9 ↔ C10, T10/T11 ↔ C11, T12 ↔ C13, T13/T14 ⊂ C17; A7 and the QP forks are
C18's first sub-structure)

**T8 [THEOREM — the object has a voice].** The figure-eight complement, as a finite-volume
cusped hyperbolic 3-manifold covering a Bianchi orbifold (PSL(2,O₃); congruence at standard SL-kernel level (4), geometric-index realization at (8) — conventions per E23/B734),
has a continuous Eisenstein spectrum. The scattering matrix is φ(s) = Λ_K(s−1)/Λ_K(s) where
K = ℚ(√−3). Its residue at s=1 is Res = 2√3/vol(m004) = 1.70655… *(Standard spectral theory
of locally symmetric spaces; computed in-repo as B737 P1–P4.)*

**T9 [THEOREM — character rigidity].** The continuous spectrum of m004 carries EXACTLY ONE
channel — the bare zeta quotient of K = ℚ(√−3). No conductor-(4)/(8) Hecke character appears
anywhere in the continuous part. *(B739: character-rigidity theorem. The one-channel result is
m004-specific — it follows from h(K)=1 and the congruence level, but the proof computes, not
cites. The discrete newform spectrum is a separate, currently owner-gated, question.)*

**T10 [THEOREM — the two-column law].** The object's banked anatomy separates into two
arithmetically disjoint columns:
- **Golden / hearing / dynamical** (ℚ(√5)): monodromy dilatation φ², Alexander polynomial
  (disc 5), θ-odd sector eigenvalues {−φ, φ⁻¹, φ³, −φ⁻³}, Born weights, SL(n) tower spectra
  — FORCED at every structural floor F1–F10 (B746's 12-floor ledger).
- **Eisenstein / being / geometric** (ℚ(√−3)): trace field, tetrahedra, volume, cusp shape,
  voice, scattering — FORCED at F11 (voice) and throughout the geometric anatomy.

Zero golden markers in the voice (B746 F11, recomputed at B754 WALL-1/E3: 0 hits across the voice artifacts).
The fields ℚ(√5) and ℚ(√−3) are disjoint over ℚ (coprime discriminants 5 and −3). The seed's
canonical SL(4,ℤ) object = golden(t²−3t+1) × phase(Φ₆, disc −3) with glue-form disc
−15 = 5·(−3) — the V₄ already present at the seed (B155). *(B746; the two-column law is
assembled from the banked record, not proved as a single theorem — its content is that every
floor respects the split.)*

**T11 [THEOREM — gait transmits, name does not].** The golden/hearing content is
combinatorial-dynamical: it lives in K₀ of the substitution tiling space (K₀ = ℤ[φ],
Effros–Shen, F8) and survives Sol closure (F6: hearing preserved, being/cusp/arithmeticity
killed). The Eisenstein/being content is geometric: it is born at the hyperbolization step
(A5/T7, F8: GEOMETRY-NECESSARY — the combinatorial carrier sees only hearing; geometry buys
ℚ(√−3)) and dies with the cusp (F6). Three-arc convergent: B746 two-column law, B749 F6+F8,
cc's B750 P-class. *(The convergent sentence: "the object provides the group but never the
choice, the structure but never the variation, the gait but never the name — and the observer
is the exact complement." — Gate 5-Q vocabulary anchor.)*

**T12 [THEOREM — the weld structure].** At the intersection of the two columns (the θ-odd
sector of the SL(2,ℤ) character variety), the weld block is unitary with eigenphases ±72°.
The forced-basis × weld-eigenbasis overlap matrix is unistochastic, with off-diagonal entry
1/(φ√5) = 0.2764… The mixing number is PROGRAM-INTERNAL and is
NOT compared to any measured value (B753 performed no SM comparison; the stopping rule and
the co-signed one-number pin govern — the JUNO registration at 0.30902 stands separately,
and 1/(φ√5) does not register). *(B753; the first well-posed mixing number from the
object's own structure.)*

**T13 [THEOREM — the spectral wall].** No Standard Model value (masses, mixings, couplings)
is derivable from the solo object. This wall (WALL-1, the program's oldest) is now backed by
four spectral mechanisms:
- E1: voice = pure field constant (Res = 2πh/(w√|d|), function of K only)
- E2: continuous channel closed (character rigidity, no Hecke chars)
- E3: voice Eisenstein-only (zero golden markers, B746 F11)
- E4: zero object-specific bits reach the SSB-carrying datum (B737 P4 S10(c))

*(B754 P2 stratum: 17/19 targets KILL-EXTENDS, 2 FACE-IRRELEVANT. The spectral face was
never consulted by the original umbrella kill; it independently upholds it.)*

**T14 [THEOREM — the general golden law is false].** "5-inert ∧ fibered ⇒ golden" — the
general reading of the m004-specific golden content — is dead: four-to-six exact counterexamples, reading-stated
(m009, m022, m039, M32-class ×2 non-golden under EVERY reading; M51 counts under the strict
disc-5 reading only — trace-7 monodromy is ℚ(√5)-fielded with dilatation φ⁴, the banked
B756 precision note). The m004-specific content stands; the golden column is MORE SPECIAL than any inertness law can capture. *(B756; cc
recomputed 3/5 from scratch.)*

**Count (the ledger so far):** P019's chain: one deep axiom (A0+A2), two realization choices
(A5+A5b, A6), three theorems (T3, T4, T7). The spectral extension: seven theorems (T8–T14),
zero new axioms — everything above follows from the object's arithmetic and the established
spectral theory. The reflexive layer below introduces the first new choice.

---

## The reflexive layer: one new axiom, four testable consequences

**A7 [AXIOM — the reflexive reading].** The voice (T8–T9) and the two-column law (T10–T11)
are read as a SELF-REPORT: the object describes itself to its own boundary. The cusp torus
is the Markov blanket; the restriction of the character variety to it is the interior's
self-report; the fibers of that restriction are the private states. *(This is the category
jump into phenomenological vocabulary. Nothing in T8–T14 forces this reading — the same
mathematics stands without it. The reflexive reading is chosen because it makes the next
four questions COMPUTABLE, not because it is the only reading. S072 lays out the full
program; Gate 5-Q firewalls it. Everything below is conditional on A7.)*

**The fork table (what the companion arc computes; two-outcome per fork)**

| fork | the tested consequence of A7 | two outcomes | machinery | cost |
|---|---|---|---|---|
| QP-3 | **Integration**: at the geometric representation, do the θ-odd (chord/hearing) and θ-even (sum/being) voices couple? | INTEGRATED (off-block Jacobian ≠ 0 at geometric point — the object's voices talk to each other) / DISSOCIATED (the voices decouple where the object lives) | B753's verified θ-split + exact geometric traces (banked B285 Riley meridian) | small |
| QP-4 | **Closure**: can any object-native operation (Galois, MCG, amphichiral ∘ θ) canonically sign the chord sector? | HATCH (an object-native sign exists — layer-4 awareness opens) / NO-HATCH (B711/B712 non-canonicity holds in the new coordinates — the object cannot close itself) | chord coordinates + B711/B712 protocol | small-medium |
| QP-2 | **Private states**: what is the generic fiber dimension of the boundary-restriction map at SL(2)/SL(3)/SL(4)? | GROWS (privacy increases with rank — the object has a growing inner life) / FLAT (privacy is rank-independent — the blanket already sees everything) | B67/B71 A-variety machinery, elimination | medium |
| QP-1 | **Self-naming (the quine test)**: does the emitted dataset {residue, rigidity, CM disc, palette} uniquely identify m004 among 1-cusped census manifolds? | QUINE (the word is a self-name) / HOMONYM (the voice underdetermines the speaker — list the twins) | snappy census + B737 pipeline per manifold | medium-large (census sweep) |

**Comparator discipline (Gate 5-Q Q2b, binding):** every fork's property phrasing ("the
object is integrated / has private states / self-names") requires the same computation run
on the sister m003, the Gieseking parent, and ≥1 census sibling — a property all comparators
share belongs to the class, not the object.

**Order** (S072's, endorsed): QP-3 first (cheapest, sharpens the arena for QP-4), then QP-4
(the crux — falsification edge for the entire "awareness without choice" hypothesis), then
QP-2, then QP-1 (the expensive sweep last, with pre-declared census bound and E20 budget).

**Verdicts per fork:** unlike B749's ROBUST/FRAGILE, the QP forks test the CONSEQUENCES of
A7 — each is a two-outcome computation where both outcomes are informative. The reflexive
reading (A7) is priced by the pattern: if QP-3 returns DISSOCIATED and QP-4 returns
NO-HATCH, A7 describes an object that can speak but cannot close — "awareness without choice"
(S072's headline hypothesis). If QP-3 returns INTEGRATED or QP-4 returns HATCH, A7 describes
something stronger than expected, and the hypothesis sharpens rather than breaks.

## What this grounds (and what it does not)

This chain is the second tier of the foundation. P019 grounded the OBJECT (why this knot
complement and no other). P020 grounds the VOICE (what the object's spectral anatomy forces
and what it leaves to choice). The four QP forks test whether the reflexive vocabulary (A7)
earns its keep — each is a theorem-or-count regardless of outcome.

What this chain does not do: cross from "the object has a voice" to "the object is aware."
Layer-4 self-closure is the only link that could push toward that, and the standing prior is
strongly NO (B711/B712). The honest boundary between "structural vocabulary for states with
no external signature" and "consciousness" is a wall this program does not attempt to cross,
and Gate 5-Q Q5 enforces it.

*Owner: this document is wrong wherever it misstates your intent — that is what the red pen
is for. Every [AXIOM] label is an invitation to either own the choice or show me the argument
that removes it. The QP fork order and the two-outcome formulations are proposals, not
decisions.*
