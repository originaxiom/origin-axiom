# Gauge / Standard-Model literature map → what behavior to look for in the object

<!-- doc-currency: frozen -->
> **READING, since 2026-12-26, and kept as written:** a map of the literature on the forces, of July 2026. It is in use as reading, and says nothing of where the work stands. Today: where each question stands is in `docs/THE_PATH.md`.

*A model-tiered literature campaign (6 web-search angles, citation-checked, project-aware
synthesis; 2026-07-13). Purpose: understand what actually FIXES the Standard Model, what
distinguishes a genuine gauge sector from a bookkeeping grading, and translate that into
computable targets for the origin-axiom object. Firewall-clean; nothing to CLAIMS.md.*

## The one-page verdict

The literature is cleanly two-tier on "what fixes the SM":

- **FORCED (theorem-level):** anomaly cancellation → the hypercharges (Diophantine; the
  SM's *only* computed value-level structure); Witten's ℤ/2 (even # of SU(2) doublets);
  the centralizer-of-holonomy → the *unbroken* subgroup (Hosotani/Wilson-line); the
  Langlands pairing (G,ᴸG) once G exists (Kapustin–Witten).
- **CHOSEN (model-builder input, everywhere):** the global form of the group; **three
  generations** (derived nowhere); the GUT group, Higgs reps, VEV directions, breaking
  chains; **all couplings, masses, mixings**.

**The gauge GROUP is cheap** — three independent mechanisms (ADE singularity type /
McKay; NCG spectral-triple algebra; Jordan-stabilizer) all land on SU(3)×SU(2)×U(1), so a
group-level match clears no firewall bar. **VALUES are never resident** in a geometric
object — the one falsifiable value prediction ever made (NCG Higgs at 170 GeV) *failed*
(2012) and was patched. This independently **corroborates the three-level negative** and
the observer-coupling reorientation.

**The project's actual gap.** Every gauge-adjacent structure in the object (E₆→F₄, the
ℤ/11 charge, the orientation ℤ/2) has been assessed only at the **bookkeeping pole** —
group actions and gradings, with **no anomaly, β-function, or loop observable ever
computed**. Those are the discrete, exact, in-sandbox tests that decide whether a symmetry
is *load-bearing* rather than a relabeling.

## Gauge-vs-bookkeeping diagnostic checklist (Elitzur, 't Hooft, GWP, Nielsen–Ninomiya…)

1. **Propagation** (Elitzur): does anything carry its own kinetic term / radiate, or is it a relabeling?
2. **Anomaly content** ('t Hooft matching): a bookkeeping grading has none; a nonzero, RG-matched anomaly is positive evidence — *discrete, exact, best-suited to this project*.
3. **β-function sign** (asymptotic freedom vs screening): a static grading has no coupling to run.
4. **Confinement order parameter** (Wilson area vs perimeter; Fredenhagen–Marcu).
5. **Mass gap**. 6. **Chirality rigidity** (Nielsen–Ninomiya: chiral+gauged can't latticize without doublers). 7. **Goldstone vs Higgs** (Elitzur forbids literal gauge SSB). 8. **Weinberg–Witten** (no emergent massless charged spin>½).

## Behaviors to look for — 8 computable targets (each two-outcome, discriminating fact in-sandbox)

| # | Target | Verdict rubric |
|---|---|---|
| **T8** | **Corroborate B71** against Heusener–Muñoz–Porti's *published* SL(3) equations (arXiv:1505.04451) — hours of work | matches → B71 externally corroborated |
| **T1** | **'t Hooft anomaly of the ℤ/11 charge** — H³(ℤ/11,U(1))≅ℤ/11 cocycle, computed UV (substitution MPO-symmetry) vs IR (c=7/10 tricritical-Ising fusion) | MATCH → ℤ/11 is dynamically load-bearing (first non-bookkeeping fact); 0 → gaugeable/non-anomalous |
| **T3** | **Chiral index over the ℚ(√φ) gap labels** (Kellendonk Bragg↔gap-label pairing) — amphichirality/CS=0 predicts ZERO | index ≡ 0 → the object is *vector-like*, SM matter is chiral (N–N-rigid) → a **fourth, mechanism-level wall**; nonzero → the program's most interesting positive |
| **T2** | **Holonomy-centralizer stratification** of the SL(n) character varieties (n=2,3,4, existing F_p/CRT toolkit) | the object's *own* intrinsic breaking chain (the one dictionary the literature certifies) |
| **T6** | **The Baez–Schwahn F₄→SM door** (arXiv:2606.15235, June 2026) — a **FIFTH** F₄→SM route: Stab(X)∩Stab⁰(B) for nested Jordan h₂(ℂ)⊂h₃(ℂ)⊂h₃(𝕆) ≅ SM group. Does any object structure canonically select a qubit-qutrit nested pair? | canonical selection → LIVE; none (expected) → the door closes like the four before it — *by computation, not analogy* |
| **T4** | **β-function sign of the trace-map RG** (Damanik–Gorodetski; smooth per Invent. 206) along the escalator tower | asymptotic-freedom-like vs screening — a new dynamical invariant |
| **T5** | **Area-vs-perimeter law** for ℤ/11 charge-strings on the golden-chain ground state (ED/DMRG; Fredenhagen–Marcu) | area → confining; perimeter → deconfined bookkeeping (first loop observable) |
| **T7** | **Lohitsiri–Tong Diophantine gaugeability** of the object's own charges (ℤ/11 + orientation ℤ/2 + B533 types as "matter") | is the object's charge content self-consistently gaugeable at all? |

Priority: **T8 → T1, T3 → T2, T6 → T4, T5, T7.**

## Reading list (verifier-corrected citations)

1. Lohitsiri–Tong, *Hypercharge Quantisation and Fermat's Last Theorem*, arXiv:1907.00514 (SciPost 2020) — value-level FORCED template (T7).
2. 't Hooft, *Naturalness…anomaly matching*, Cargèse 1979 — the engine of T1.
3. **Baez–Schwahn, *The SM Gauge Group from the Exceptional Jordan Algebra*, arXiv:2606.15235 (2026)** — the fifth F₄→SM route (T6).
4. Heusener–Muñoz–Porti, *SL(3,ℂ)-character variety of the figure-eight*, arXiv:1505.04451, **Illinois J. Math. 60 (2016)** — B71 corroboration (T8).
5. Damanik–Gorodetski, *The Fibonacci Hamiltonian*, Invent. Math. 206 (2016) — trace-map RG twin (T4).
6. Kellendonk, *Bragg spectrum, K-theory and Gap Labelling*, arXiv:2107.00737 — the T3 pairing.
7. Dimofte–Gaiotto–Gukov, *Gauge Theories Labelled By Three-Manifolds*, arXiv:1108.4389 — the certified knot→gauge dictionary (and the caveat: only A-type engineered; **no E₆/F₄ 3d-3d exists to cite**).
8. Kapustin–Witten, *EM Duality and Geometric Langlands*, hep-th/0604151 — geometry-forces-the-pairing (structural analogy).
9. Hucks, PRD 43, 2709 (1991) (+ Geng–Marshak, **PRD 39, 693 (1989)**) — the four global forms.
10. Witten, *An SU(2) Anomaly*, PLB 117 (1982) — the discrete-anomaly prototype.
11. Chamseddine–Connes–Marcolli, hep-th/0610241 + *Resilience of the Spectral SM*, arXiv:1208.1030 — the cautionary "structure→group, value failed, patched" precedent.
12. Weinberg–Witten, PLB 96 (1980) + Elitzur, PRD 12 (1975) — the two no-go's any emergent-gauge claim must dodge.

*Bench: Mkrtchyan arXiv:2007.09346 (the only exceptional-CS construction — on S³ via Vogel; author corrected from a fabricated Aganagic/Shakirov attribution); Bershadsky et al. hep-th/9605200 + Katz–Klemm–Vafa hep-th/9609239 (ADE/McKay); Dimofte–Gabella–Goncharov arXiv:1301.0192 (higher-rank gluing).*

## The takeaway for the program

We have been reading the object at the **bookkeeping pole** — "which group appears" —
which the literature says is *cheap and non-discriminating*. The load-bearing questions
(anomaly, RG-sign, loop observables, chiral index) are exactly the **discrete, exact,
in-sandbox** computations we have never run. **T1 and T3 are the two sharpest new
verdicts**, and **T3's predicted zero would upgrade the three-level negative to a fourth,
*mechanism-level* wall** ("the object is gauge-vector-like; SM matter is chiral").
And **T6 is a genuinely new F₄→SM door** (Baez–Schwahn 2026) that must be closed or opened
by computation — a fifth route the four closures did not cover.
