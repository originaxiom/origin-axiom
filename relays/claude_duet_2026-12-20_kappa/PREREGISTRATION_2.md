# Pre-registration, part 2 — three generations and the hand (Claude Duet relay, 2026-12-20)

Committed before the scripts below were run. The owner's question (relayed 2026-12-20): does OA's structure FORCE exactly
three generations and a left-handed weak sector with no choice, or only ALLOW them from a menu? Getting three by picking a
shape, as string models do, does not count as a win. Every choice is counted against what comes out.

**Disclosed before the seal.** While reading the record I worked out by hand, from Eichler–Shimura, that the principal
27 of E₆ gives −χ(SL(2,ℤ); 27) = 3 + 1 − 1 = 3, and guessed a few other menu values. The script below recomputes every value
by a different route (Brown's formula over the finite-order classes of SL(2,ℤ)) and cross-checks against Eichler–Shimura.
The menu was fixed from the literature's standard choices, not from those values.

## K4 — is three forced?

The record (B1606, GENESIS FK14) says: the flavour three is derived on the weave (three parities; an index of a non-flat
bundle equal to 3 on the weave's surface, W20; the puncture index ±3 with the parity grading kept, W22); the gauge three
is a selection. K4 tests whether each "three" survives the choices beneath it.

**K4a, the parity three.** Three = 2^r − 1, the nonzero characters of ℤ^r mod 2, with r = 2 records.
Forced only if r = 2 is DERIVED in GENESIS. Otherwise it is forced *given one postulate*, and that postulate is counted.
Also checked: whether the same three is an existing mechanism in the literature (the ℤ₂ × ℤ₂ orbifold's three twisted
sectors; the three even spin structures of a torus).

**K4b, the index three.** −χ(SL(2,ℤ); V) for V a module pulled back along an sl₂ → g embedding. Declared menu, 16 cells:
- under each group's principal sl₂: E₆ 27, E₆ 78, E₇ 56, E₈ 248, SO(10) 16, SO(10) 10, SU(5) 5, SU(5) 10, SU(3) 3, SU(3) 8;
- the 27 of E₆ under six sl₂ embeddings: principal E₆; principal SO(10) ⊂ E₆ (27 = 16 + 10 + 1); principal SU(6) in
  SU(6) × SU(2) (27 = (6̄,2) + (15,1)); the diagonal principal of SU(6) × SU(2); the diagonal principal of trinification
  SU(3)³ (27 = (3,3̄,1) + (1,3,3̄) + (3̄,1,3)); the minimal A₁ (the SU(2) factor of SU(2) × SU(6)).
**Kill criterion.** "Three is forced" SURVIVES only if −χ = 3 on every cell of the menu, or the choices that select the
cell (the group, the module, the embedding) all carry DERIVED in GENESIS / EARNED in the identification ledger.
Otherwise the verdict is ALLOWED FROM A MENU, reported with the menu's distribution and the share of cells at 3.

## K5 — is the hand forced?

**Claim under test.** A left-handed (chiral) weak sector follows from the structure without a choice of orientation.
**Instrument.** (i) the root word LR under the mirror (reverse the word, swap L ↔ R), up to cyclic rotation; (ii) every
positive cyclic word of length ≤ 14: is the set closed under the mirror, is the mirror an involution, and how many classes
are chiral pairs vs fixed (amphichiral, by the record's P35 criterion); (iii) the root's shape equation z² − z + 1 = 0:
are its roots a complex-conjugate pair exchanged by the orientation reversal.
**Kill criterion.** "The hand is forced" is REFUTED if (i) LR is mirror-fixed, (ii) the word set and its uniform measure
are mirror-invariant at every length (so every weave-level statement is mirror-even), and (iii) the two roots are a
conjugate pair. Then the hand is one input bit, wherever it is supplied.

## The count

Every choice met is tabulated with its GENESIS status, against what comes out (the integer 3, and one bit of hand).
