# The stale OPEN verdicts, O1 to O10, by arc (P-334)

<!-- doc-currency: frozen -->
> **RETIRED 2026-12-26, and kept as written:** main's reading of ten OPEN verdicts, of November 2026, for the changes that P-334 asks. Today: open points are in `docs/POINT_REGISTER.md`.

*Main's reading in the parked-items sweep of 2026-10-23 (P-313), carried here so the building session can build each
change (P-334; the sweep of 2026-11-14, S44). For each arc: ANSWERED (the verdict changes, a dated note citing where it is
answered), RETIRE (closed as a route, with its reason), MERGE (carried on by the named arc or lead), or kept OPEN with its
reason. Each verdict change edits the test that asserts OPEN, with a dated note, old words kept. Main checks each.*

**OPEN O1 (B1, B3, B4, B6, B7, B23, B25, B29, B38).** All answered or retired.
- **P-312's correct general form (the Smith lemma):** γ fixes a line of order N up to sign iff N divides the larger
  Smith invariant of γ ∓ I, so the fixed lines are the torsion of H₁ of the thread's two sign states (2000
  brute-force checks, 0 mismatches). **The trace rule tr ≡ ±2 mod N is only the squarefree case; it fails at prime
  powers (LLRR, N = 8).** B1720's best line generates ℤ/28. P-312's arc states this form, with the trace rule as its
  squarefree corollary.
- **RETIRE:**
  - B1: B1088, B1165; the ratio runs 2, −2, 0, −4/5 across LR's class.
  - B4: Gutzwiller weights depend only on length; 12 classes share trace 30; 15–67% by weight.
  - B7: the reaction term is A's own Möbius generator.
- **ANSWERED:**
  - B3: B716, B1104, B1708; the rest into C10.
  - B6: B1723; the force law is the distance to the golden locus.
  - B23: B1472, B97.
  - B25: B47; I = 1/4 is κ = 3, not κ = −2. A sharpen note.
  - B29: B47, B350; merge into P-312.
  - B38: B47, jointly with B43–B45.
- **Stale bookkeeping:** B47 settled B25, B29, B38 in June; six FINDINGS files say STALLED or CONDITIONAL while their
  verdicts say OPEN; the atlas disagrees with 8 of 9.

**OPEN O2 (B43, B44, B45, B49, B78, B86, B105, B115, B165).** Seven OPEN statuses are stale bookkeeping (B43, B44,
B45, B78, B86, B115, B165) and B49's is stale paper bookkeeping; only B105 holds a real problem.
- **B44's identity proves P-312:** ∣det(A ∓ I)∣ = ∣2 ∓ tr A∣ (0 mismatches over 8 166 words), a fourth derivation.
- **ANSWERED:**
  - B43: UNIQUENESS A6, redundant given SE1. RETIRE its λ/h = 1 reading (the root's fibre is κ = −2).
  - B44: SE1; −LR tested as the vacuum, B1698, P-165.
  - B45: (λ/h)² = L_{2k} − 2 is the k-fold cover's H₁ torsion.
  - B78: B95, B153.
  - B165: as far as computable, B186.
- **RETIRE:** B49 ("Theorem 4" must be cited as an exact check for m ≤ 120 only); B115 (genus 2 lies outside GM1,
  B1679–B1682).
- **MERGE:** B86 into H2/PC17; B105 into B522's sharpened problem (probe later).
- **Instrument flags (B165):** B163's largest-gap test sees disconnection, not a Cantor set; B186's box-count control
  reads 0.94/0.88 on a set of dimension 1; γ > 0 is necessary, not sufficient. A scale test: the gap count at κ = −2
  grows like ε^−1.2 to −1.5, not converged.

**OPEN O3 (B171, B232, B278, B297, B456, B477, B491, B499, B507).**
- **B171:** ANSWERED (B172, B173), with three corrections, then RETIRE the lane:
  - the (−1, −1) gap reaches its label within 2e-7 (B172 missed it at its 0.05 width cut);
  - phase-averaging disfavours B172's (3, −3) label (the IDS sits 1.4–2.2e-4 above it; four controls within 2e-6);
  - B173's "product-free" holds only for continuous sampling (its own indicator potential has a rank-4 label module
    containing α_gα_s, hence √10).
- **B232:** MERGE into B522 (OPEN_LEADS:253 stale).
- **B278:** RETIRE (superseded; still states the withdrawn "122-order gap").
- **B297:** MERGE. The CRUX into P-302; walls 3 and 4 into C9 and C10; wall 5 withdrawn.
- **B456:** ANSWERED (B457; the freeze hash re-verifies).
- **B477:** RETIRE by the math (a single-triangulation census).
- **B491:** R1, R3 ANSWERED; R2 into specialist queue Q3 per pair (the naive CRT mechanism fails at 112 of 240
  points).
- **B499:** ANSWERED/NEGATIVE. W3 killed (FFMM has an S₃ cubic); W5 = B502's parity conjecture killed (an S₅ quintic
  with odd d_K = −1751131). Flag: B500's resultant-path factors are uncertified.
- **B507:** ANSWERED in closed form, g_M(κ) = Cl₂(2θ)/(π − θ) with κ = 2cos θ, zero exactly at κ = 0. Main checks the
  Duistermaat–Heckman step.

**OPEN O4 (B615, B616, B707, B758, B768, B800, B834, B835, B836).** All nine OPEN labels are stale or break B834's rule.
- **PROBE NOW (needs a seal): B1726 at the unification scale.** B1726's seal names no scale (Input-Completeness
  item 2), and the Georgi–Jarlskog 3 belongs at the GUT scale. Re-run its comparison on its existing census against
  GUT-scale running ratios as well as M_Z. One transcription (a published GUT-scale table) and a short run; before
  P-294. Note B1718: within-sector ratios run by at most 12%, so the effect may be modest; the seal says so in
  advance.
- **Calibration flag (B616):** on pure noise its sealed verdict table gave "specificity" 18–24% of the time. Fix:
  CROSSING_REQUIREMENTS R6 should state each verdict's probability under the null at the seal.
- **Lapsed rule (B758):** "every new positive enters the chain"; no arc after B1454 is in it (the chain gap; R68's
  910).
- **ANSWERED:**
  - B615: B633; suggested superseded_by.
  - B616: B617, B627/B628, B633.
  - B707: B708, B905, B776, B1198, B1209; retire as a lead.
  - B758: P-276.
  - B800: B776 and B839; B776's instrument re-run, both gates pass. Kill-graph B685 `fact_computed: false` is stale.
  - B834; the panel's power to catch a wrong label is probe later. 39 directories have no findings document (B614,
    B627, B628, B648 cited).
  - B835: lock passes; retire.
- **B768:** RETIRE as posed; a refresh of P021's math column merges into B1169 (owner-gated).
- **B836:** MERGE into P-239 (the 167 negatives unclassified, 41 cited on live surfaces; read those first).

**OPEN O5.** Seven OPEN statuses are stale; B841's is justified for another reason.
- **B841: PROBE NOW** (into P-291). Its 167 per-arc judgements never reached main: the kill-graph rows are still
  "unrouted-unclassified", UNTRIAGED, fact_computed None, a test holds them there, and the reflog commit eafbe954 is
  gone, so the 118/49 split cannot be re-checked. Re-run the sealed rubric on the 167, store the output, and tag each
  weave/thread and by member scope (data-free, about 2 h): the thread-scope kills asserted rather than computed.
- **B837:** ANSWERED (B840, B982). Debt to P-291: B501–B503 have no disposition; B473's cells C2–C5 were sealed and
  never reported; the lock has no planted control and cannot see B648.
- **B842:** MERGE into P-239 (its second panel never ran; B296/B523 carry old faces).
- **B845:** ANSWERED (B878). **B972:** ANSWERED (B978, refuted); recommend NEGATIVE like B971.
- **B958:** ANSWERED mod p (B961, B973 via B978); char 0 is probe later. A reading into P-302: W134's family SU(3)
  commutes with e₆, so it cannot permute M₁₂'s three orbits (two different threes).
- **B1060:** ANSWERED (B1173, closed-partial); its 13 open rows into L185; the memory line "B1060 digest open" is
  stale.
- **B1074:** ANSWERED (B1076, NEGATIVE); RETIRE the E₆ mass lane; its lesson into P-295.
- **B1099:** the orbit side into L176; the counting side is probe later (OPEN justified).

**OPEN O6 (B1121, B1130, B1155, B1156, B1158, B1159, B1161, B1162, B1163).** All nine OPEN verdicts are stale.
- **TOP STRUCTURAL CANDIDATE, P-312's bit is the hand (K3, to verify on main in P-312's arc).** Proved by the
  reader: λ² ≡ e·det g (mod 5), so orientation-reversing thread symmetries swap the order-5 pair v ↔ 2v and
  orientation-preserving ones fix it (512/512).
  - With the frame's ratios orientation-independent (L249's R3), the line bit and the hand are one bit for the six
    ratios.
  - Under the owner's ruling that the hand is a naming convention, (τ, line) reduces to the thread alone (its apex τ,
    its line up to the convention): "which τ" and "which line" collapse into "which thread", with no free bit.
  - K4 gives a uniform rule to declare the bit at the seal.
  - Main checks: whether the mirror maps (A, v, τ) to (Ā, 2v, −τ̄) with equal ratios, so that the bit at a fixed τ is
    the hand convention and not a physical choice.
- **B1121: PROBE NOW (verification).** An explicit G = B₁(o₁)∘B₂(a)B₂(a′)B₂(a) from B1121's own generators sends the
  canonical pair to seed D (a Jordan automorphism on all 378 basis pairs); independent of and agreeing with the L176
  reader. Transitivity follows by a lattice argument once two steps are checked.
- **B1130:** ANSWERED (B1133; B755 had r₃–r₅ before B1130, a missed record). RETIRE the tower route on the math:
  level-N values lie in ℚ(ζ_N)⁺ for any knot (J₅ = 46 + 2√5, J₆ = 89).
- **B1155, B1156:** RETIRE (B1156 as a crossing: every bridge found is a limit or a regulator).
- **B1158, B1159, B1162:** ANSWERED (B1162); anomaly identity, link B and D4 into P-302; D3 into C11.
- **B1161:** ANSWERED; the free-orbit lesson into P-312. Flag: its "ONE generation" is an m004 statement written
  universally.
- **B1163:** ANSWERED as a framing (GENESIS: the orientation is the observer's); into P-312 and P-035; its family-wide
  addendum needs scoping to the 38 amphichiral members.

**OPEN O7 (B1164, B1166–B1173).**
- **CONFIRMED ON MAIN: a live false pass.** B1172's reproduce.sh prints 5 of its 6 OK lines, silently omits
  "OK MC1 row (O3)" (the row was declined at Review 66 and re-registered as P-233), and still prints REPRODUCES with
  rc = 0. The live test passes it. Pins are `grep … && echo OK` and REPRODUCES is unconditional. **First integrity
  repair of phase 2:**
  - hard pins on every text-pin runner;
  - MC1's pin updated to its true state;
  - a ratchet test that fails when any pin fails.
  B1167's runner likewise prints a retracted claim, then REPRODUCES.
- **B1168: PROBE NOW** (about 1 h). Its completeness question (C6) is closed by a short lemma: odd invariants of an
  amphichiral member are 2-torsion (B1227). This closes C6 for B1168 and B1169 (both GENESIS-cited) and shows B1225
  mis-types the CS bit (B1226 is right). Its runner cannot fail; repair it.
- **ANSWERED:**
  - B1164: B1174, B1182, B1165, B1083/B1662; its census into L217 (d). A note on B1182: B1083 called "reversal =
    arrow" a mislabel ten days earlier.
  - B1166: B1175, B1182. C3's reason needs a note: CS = 0 is contingent (B1224, B1226).
  - B1167: B1180, B1696, B1702; retire.
  - B1169: B1174, B1183, B1184, B1614.
  - B1170: B1175, B1416; its enumerator passes a planted control; the arena into C11/P-302.
  - B1171: B1182, B1185. Its "no R018 anywhere" was wrong (R018 is the codex map, row 219); the escape-pair argument
    into P-312.
  - B1172: B1187, B1235, P-233. E51 was reversed by B1235 but §3 has no note.
  - B1173: by the L182 reader's table; its pins are soft.
- Every one of the nine has a test asserting OPEN, so a verdict change edits that test in the same commit. B1167 and
  B1171–B1173 are OPEN by a "record/harvest class" convention, not an open question.

**OPEN O8 (B1175–B1180, B1198, B1206, B1207).** Seven OPEN statuses are stale.
- **B1207: PROBE NOW.** The slow lane (OA_SLOW) has not run in 12 reviews and no gate checks it: the clean-tree fix
  plus a review gate.
- **B1175:** ANSWERED (B1182 for C4′; B1476 §3 for R021 in substance); one Pin-sign convention check is owed (about
  1 h, data-free; it names the lift and scopes B1141's "ASSIGNED, not free" to Pin⁺, which bears on FK12). Merge into
  L198 (1). Its FINDINGS says REPRODUCES while its runner prints RECORD.
- **B1176:** RETIRE the OPEN (a process arc); its runner is fixed in phase 2 (soft pins); two small doc fixes.
- **B1177:** the 21-arc debt and scanner into L198 (all 21 still have no code). PROBE NOW: repoint four dangling B792
  paths. RETIRE the CLAIMS.md promotion pass. Its "first-ever slow run" is contradicted by a 2026-07-23 run.
- **B1178:** ANSWERED; into L184.
- **B1179:** RETIRE the OPEN; its send queue's Q2 rests on B1137's insensitive PSLQ.
- **B1180:** ANSWERED (B1186, B1235, FK13, T-ROOT). A note: it still says "83/83" and "112/112" amphichiral from the
  orientation-blind check B1235 retracted.
- **B1198:** ANSWERED (B1201, B1209); both residues retire by the math (the eigenvalue swap is on every knot and keeps
  traces; the normalisation is Humbert's formula × 12, to 50 digits).
- **B1206:** ANSWERED (B1208, B1220); into P-235/P-234. B1208's promised addendum was never written, and its runner
  cannot fail.

**OPEN O9 (B1208, B1210–B1217).** B1208, B1212, B1215 and B1216 can close (B1325 precedent); B1214 and B1217 have
real debts.
- **B1214: PROBE NOW.** The five registry laws have no lock and no committed script.
- **B1217: PROBE NOW.** V-NEG re-graded with B1137's insensitivity; the cosmology typing (COSMOLOGY_LEDGER rows 2, 4, 7,
  8 stale).
- **B1208:**
  - The ℙ³ fork merges into P-294/P-303 (its outcome (a) derived by B1728).
  - D2 ANSWERED (B1212 Addendum 1). R020 ANSWERED (B1175, B1201; B1208 leg 8 contradicts them).
  - R021's image: probe later, with a lead. The Gieseking is the tick's own mapping torus (B1607), σ = h·r, so the
    image is −(positive-definite lift of LR) if Pin⁻ reflection lifts have order 4; one framing count remains.
    Data-free, one arc, into FK4 and B1479–B1482.
  - Dark matter: the census is extended to every order and U(1); the ledger edit is PROBE NOW.
- **B1210, B1213:** RETIRE the disposition column; locks live. **B1211:** ANSWERED (B1214). **B1212:** ANSWERED.
  **B1215:** ANSWERED; retire the cc3 carry.
- **B1216:** routed cell by cell (B1248, B1220, B1232). σ is probe later (B1722's W2 holds only at c = 6). R3, R4
  RETIRE (H₁(m004) is torsion-free). R5 into L250 (ii).
- **Weak instruments:**
  - B1217's V-NEG rests on B1137.
  - B1306's harvest grader counts "NOT YET VERIFIED" as verification.
  - B1211's lock has recall 3 of 6.
  - B1208's census criterion excludes matter parity by definition.
- **VERIFIED on main: the frame's mirror covariance.** ratios(τ, α, b) = ratios(−τ̄, −α, b) to 1e-12 (4 random points
  and lines; the unchanged line at −τ̄ differs by 1.2–2.4). So the bit-is-hand claim predicts: for amphichiral threads
  (an orientation-reversing g with gAg⁻¹ = A^{±1}, which by K3 swaps v ↔ 2v) the ratios at the apex are identical for
  v and 2v; for chiral threads (A, v) mirrors to (Ā, Jv). P-312's arc tests this on B1720's stored apexes.

**OPEN O10 (B1228–B1230, B1240, B1241, B1243, B1327, B1329, B1331, B1332, B1664, B1665).**
- **B1243: PROBE NOW (another vacuous check).** Its citation gate finds zero links in GENESIS.md, so it passes the
  foundation document vacuously; a hand check finds one live hit (GENESIS FK3). Point the gate at GENESIS.md with FK3
  as the planted positive (data-free, 1–2 h).
- **B1228: correction now + MERGE into P-137.** Its "σ = 1 picks E₆ uniquely" is still locked by a test whose list
  omits A₆ and D₆; B1230 fixed it only inside its own arc. A census of all simple affine algebras finds seven at
  c = 6, and E₆ level 1 is the only one with three primaries (the correct uniqueness statement).
- **B1229:** the method into FK9/P-139; RETIRE "σ ∈ {1/3, 1}" (three unestablished conditions).
- **B1230:** C-5 into P-137; RETIRE the cells that never ran (stale status column).
- **B1240:** into L197 (b)/L198; its 139/52/8 are the seat's interim counts, the final 189/70/13 of 398.
- **B1241:** partly ANSWERED (L199 by B1242, I-14 by B1264). Part 2 of the seat's Phase E sits on the retired tag
  546483426 and was never harvested. The I-33 declaration stopped after B1660: all ten sealed data-contact arcs
  declare no identification.
- **B1327:** into FK3/FK12/L241 (answered NO by B1248, but GENESIS FK3 still asks it).
- **B1329, B1331, B1332:** ANSWERED on every once-punctured-torus bundle (B1459); retire the rest (off the weave;
  B1604).
- **B1664, B1665:** ANSWERED by B1666; set superseded_by B1666.
- **VERIFIED on main: K3, arithmetically.** Over B1720's classes with exactly one order-5 pair, in the row convention
  (lines (α, b) acted on by right multiplication, the one in which B1720's lines are A's fixed lines):
  - every symmetry reversing the mapping torus's orientation (e·det g = −1, with gAg⁻¹ = A^e) swaps v ↔ 2v (28/28);
  - every orientation-preserving one fixes the pair (188/188).
  So the line bit is the 3-manifold's orientation. The LEADREG 1–9 reader's "no symmetry of the tick exchanges them"
  is wrong (LR has such symmetries).
  - A naive test at B1720's stored apex failed (amphichiral v vs 2v differ by up to 8.65 in log) because the
    orientation-reversing symmetry moves that apex.
  - P-312's arc must compare v and 2v at the symmetry's fixed points on the axis, using the frame's mirror covariance
    (verified) and SL(2, ℤ) covariance (B1724).
