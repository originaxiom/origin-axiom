# S032 — The no-forced-choice forward program: the theorem-version + the two-seed internal-fork question

> **[2026-12-26]** Target A is false as it is put here, "no invariant whatsoever": `TOMBSTONES.md` has the case (B562, 2026-07-13). Open is only the sharper form, on classes that depend on the representation.

**Status: `Target B ANSWERED (B131) · Target A OPEN` — tier: MATH (genuine mathematics targets, EXPLICITLY NOT a
physics bridge).** Recorded as the forward program of B130, not a physics reading. Nothing promotes to
`../CLAIMS.md`; P1–P16 untouched. *(Filed in `speculations/` alongside `S031` as a MATH-only entry — it carries no
firewalled physics overlay.)*

B130 (`../knowledge/K013`) proved, in the **trace-ring / character-variety invariants**, that the metallic structure
has **no forced choice**: the Fricke–Vogt invariant `κ` is free on the fixed locus (κ-elimination ideal empty, m=2–5),
the substitution word is the unique deterministic fixed point, and the only discrete unsymmetric fork is the **external
seed** `m`. Two natural targets followed; **Target B is now answered (B131/V120, YES — heterogeneity makes a choice)**;
Target A (the full theorem-version) remains open.

## Target A — the theorem-version (no invariant *whatsoever* is forced)

> **Prove that no invariant of the metallic structure — not only the trace-ring/κ invariants, but any higher cohomology
> class, torsion refinement, or quantum/Chern–Simons-level invariant — is *both* discretely multivalued *and*
> unsymmetrizable on the fixed locus.**

B130 establishes this for the *primary* (trace-ring) invariants by computation; the full statement ("no forced choice,
period") is a **proof project**, analogous to the `S031` SL(n)-sealing capstone — pen-and-paper, not a computation.
Candidate route: classify the invariant ring of the metallic mapping class on the relative character variety and show
every generator is either MCG-determined (single-valued) or moves in a positive-dimensional family; combine with the
`K012`/S031 vertical-sealing to argue no *new* discrete invariant appears up the SL(n) tower either.

## Target B — is choice an emergent property of multiplicity? (the two-seed question) — **ANSWERED: YES (B131)**

> **Resolved by B131/V120 — and the answer is YES, with a sharpening: it is *heterogeneity*, not multiplicity, that
> makes a choice.** Gluing two metallic bundles along their boundary tori matches their A-polynomial curves in the
> 2-dim boundary-torus character space; **two distinct seeds = two distinct curves → a 0-dimensional (discrete)
> intersection** → the previously-free `κ` collapses to a **finite set** (a fork). The **same seed** glued to itself =
> the **same curve** → a continuum (no fork). So the minimal multiplicity for an internal discrete fork is **two
> distinct seeds**. The (1,2) fork is **exact**: `κ ∈ {−4, −2}` (both irreducible, κ≠2), from `(trT²−2)(trT²−4)=0`,
> built on A-polynomials validated against B67 (m=1) and B69/V33 (m=2). Pairs (1,3),(2,3) give larger discrete forks
> (numerical). This is emergent aperiodic-order / 3-manifold mathematics — **not** a physics bridge (the honest
> expectation held). See `../frontier/B131_two_seed_fork/`. *(Target A — the full theorem-version — remains open.)*

B130 located the question precisely: a single seed is **internally fork-free**, and the only fork is external
seed-selection. The sharper next form:

> **Does combining two distinct seeds `m₁ ≠ m₂` create an *internal* discrete fork that neither had alone — a finite set
> of inequivalent gluings, with no symmetry relating them, that the composite must resolve from inside?**
> If **yes**: the minimal multiplicity for an *internal* forced choice is **two** (a real structural discovery about
> emergence). If the gluings are again unique (determined) or symmetry-related (not forced): the internal-fork-free
> property **survives composition** (a strong closure).

**Proposed construction + detector (named before computing).** Glue the bundles `M_{m₁}, M_{m₂}` **along their cusp
tori** (the JSJ/amalgam — where the 3d-3d `T[M]` composition and the `S029` one-form-polarization choice actually
live). **Detector:** the **0-dimensional part of the gluing character variety** — the fiber product of the two relative
character varieties over the shared boundary-torus character — tested by **κ-elimination on the combined fixed ideal +
Jacobian rank** (the robust B130 method, avoiding the `K-G` `sp.solve` trap), then checked against the full
mapping-class-group action for unsymmetrizability.

**Caveat (the wrong construction).** Simple **word concatenation** (B128's `R^{m₁}L^{m₁}R^{m₂}L^{m₂}`) is *not* the
right gluing: its only discrete invariant is chirality, which the `Z₂` mirror symmetrizes (B128/`K011`) → no internal
fork. The **boundary gluing** is where a genuine non-orbit discrete set could appear.

**Honest expectation (stated to not over-reach).** Even a "yes" would be a forced *internal* choice in **aperiodic-order
mathematics** — the minimal multiplicity for an internal fork to exist — **not** the Standard Model's vacuum selection.
A real discovery about emergence, not a physics bridge. This question is **unrun**; recorded only.

## Chirality of interactions (B144 — interaction injects contingency, not chirality-breaking)

A companion question to Target B: does *interaction* (gluing distinct seeds) break the **chirality** symmetry the way
it creates a discrete κ-fork? **No — and structurally so (B144).** The wall is *preferred vs convention* handedness
(the invariant-based formulations are vacuous, MB12). For amphichiral pieces the family is **mirror-closed**
(`M̄(m1,m2,φ) ≅⁺ M(m1,m2, h₂φh₁⁻¹)` — the mirror is just the mirrored-gluing composite of the same pieces), so
seed-heterogeneity gives **no preferred handedness**: the firewall extends from single objects to interactions.
**Contingency (the κ-fork, Target B) and chirality-breaking are different axes** — multiplicity moves the first, not
the second. The only route to preferred handedness is **breaking the construction's `R↔L` mirror symmetry** (a
chirally-asymmetric input, not more seeds; `../docs/OPEN_LEADS.md` Campaign 1′). See `../frontier/B144_interaction_chirality/`.

**And that input cannot be forced (B145/`K017`).** Canonicity (minimal volume / arithmeticity / simplest substitution /
palindromic period) **coincides with the self-mirror (amphichiral) condition** — the canonical o-p-t family *is* the
metallic `RᵐLᵐ` (self-mirror) family; ~~no arithmetic chiral o-p-t bundle exists (catalog n=39)~~. So **preferred
handedness (parity) is irreducibly contingent**: ~~*forced ⟹ self-mirror ⟹ no parity*~~. This closes the chirality axis

> **REFUTED IN PART, 2026-06-10 (B147); this document was never swept — corrected 2026-09-17, S15.** Arithmetic
> **chiral** once-punctured-torus bundles **do exist**: the mirror pair `RRL/RLL` over ℚ(√−7), arithmetic by both
> Maclachlan–Reid conditions and cross-checked by the Humbert volume ratio. So **"arithmetic ⟹ amphichiral" is FALSE**
> (`knowledge/K017` carries the correction; this file did not). What survives, in B146's own words, is the weaker and
> still-useful statement: chirality is forced and generic, but a canonical *single* is always self-mirror and a
> composite is mirror-paired, so **no handedness is ever preferred** — and the surviving "no single canonical object is
> chiral" rests on the volume-minimality and palindromic-period arms, **not** on arithmeticity. The chirality axis is
> not closed by this argument —
parity lives strictly on the contingent side, the deepest statement of the firewall. See `../frontier/B145_forced_chirality/`.

## Why this matters (the framing it sharpens)

B130's reading is that single-seed self-reference produces a **moduli space** (continuous κ × discrete seed-label), and
*a moduli space parametrizes, it does not choose*. Target B asks whether *interaction* (gluing) is what first creates a
genuine internal choice — i.e. whether "becoming more" requires multiplicity. Target A asks whether the no-choice
property is a theorem, not just a computation. Both are the natural closure of the firewall arc, on the math side.

**Anchors:** B130/V119 (`../knowledge/K013`; the no-forced-choice result + the located external seed-fork), B128
(`K011` — the chirality `Z₂`, the wrong construction), B129 (`S031`/`K012` — the rigidity sibling; the proof-project
template), `S029` (the one-form-polarization / cusp-gluing structure), `../knowledge/K010` (κ = the Fricke–Vogt
invariant). External: Fricke trace coordinates; JSJ / character-variety gluing.
