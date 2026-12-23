# Why the lone waves stay at zero: the figure-eight's own mirror holds them

*A note to main, 2026-12-23, from fam1-v1-unset-04, outside its banking work and at the author's word. No data. 0 of 19. It answers two questions
B2045 left open and says, before level 8 is read, what level 8 can and cannot show. This seat will not bank a card built on it (D8).*

**[Corrected the same evening: NOTE_3, section 1. Prediction 3 below fails as worded; the third point of "In short" holds on the double tick only; the builder had the same mirror first.]**

## In short

- **B2045 found** that a lone zero-energy wave stays at zero while the holonomy turns, that a pair leaves at once, and that a lone wave carries no
  flow. It left open why.
- **The reason** is one symmetry of the figure-eight: the mirror that keeps the meridian's direction. It reverses the sign of the Dirac operator at
  every turn. So energies come in pairs, plus and minus, and the number of zero modes can change only by two. One wave alone has no partner to leave with.
- **What follows:** the thing that protects these waves is the thing that forbids a hand. The reading "the protected waves are the particles" can give
  matter that is its own mirror image, and by itself no more than that. **[On the figure-eight itself. Divided by this mirror, the same waves have one hand each: NOTE_3, section 4.]**

## The argument (by hand, given the two standard facts named)

1. **The mirror.** Let a, b be the two meridians and r(a) = a, r(b) = b a b^-1. The traces of (r(a), r(b), r(a) r(b)) are the complex conjugates of
   those of (a, b, ab), exactly, in Z[w]. An irreducible pair in SL(2, C) is fixed by these three traces up to conjugation, so (r(a), r(b)) is conjugate
   to the complex conjugate of (a, b), and r extends to the group. It is onto, since b = a^-1 v a v^-1 a with v = b a b^-1. By Mostow's rigidity (first
   standard fact) r is an isometry, and it reverses orientation. It fixes a, so it acts as the identity on H_1 = Z. It keeps the lift to SL(2, C), so it
   keeps the spin structure.
2. **Its lift to spinors** anticommutes with the Dirac operator D, because in odd dimension a reversal of orientation exchanges the two Clifford
   modules (second standard fact; B2039 uses it).
3. **At every turn.** Let E be a flat bundle with r*E = E, and turn it by a flat line of holonomy exp(2 pi i x) on the meridian. That line factors
   through H_1, where r is the identity, so r keeps the turned bundle too. Hence the spectrum of D on it is symmetric about zero for every x.
4. **Parity.** While the spectrum near zero is discrete, the number of eigenvalues in a small window about zero does not change with x, and the nonzero
   ones pair off. So the number of zero modes keeps its parity until a zero-frequency channel opens at the cusp. Those are B2045's walls.
5. **No flow.** With h the harmonic form dual to the fibre, r*h = h, and the lift of r turns Clifford multiplication by h into its opposite. A lone wave goes
   to itself up to a phase, so its flow equals its own opposite and is zero. A pair has flows f and -f, as B2045 lists.

## Checked (`mirror_check.py`; inputs from main at 2ce50ec66, each compared with its SHA-256)

| | |
|---|---|
| r on the group's image in SL(2, O/4) x SL(2, 3), order 7680 | a homomorphism and onto, on every element |
| bundles of B2041's list that r keeps (characters equal on the whole group) | 56 of 140; the figure-eight's three other orientation-reversing symmetries keep the same 56 |
| bundles that carry waves, all eight of them | all kept, the six with one wave among them |
| the solver, two kept bundles of rank 2, turned by 0.11 and 0.03: the first two levels above 0.6 | +1.83033, +2.25237 and +2.21287, +3.11103; at each opposite sign there is a level too (least singular value 1e-4 or less on both sides) |
| **controls:** two bundles r does not keep, the same turns | levels +1.76497, +2.25826 and +2.95538, +3.31803; at the opposite sign none (0.2 to 0.5) |

Outputs: `mirror_run.txt`, `mirror_solver_run.txt`.

## What it says about the reading

- **As an inner space.** In an odd number of inner dimensions, each zero mode of D gives a four-dimensional massless field of both hands with the same
  charges. A mass term for it breaks no gauge symmetry. What forbids the mass term is r alone. So by the principle's own test these waves could still
  pair off and cancel, but for the mirror. The general wall is on record (B1260, B1290, B1297); this says that the protected waves do not pass it.
- **On a space with no mirror** (m015, B2039) this protection is absent. Protection and a hand ask opposite things of the space.
- **What could still carry a hand:** something beyond a flat bundle on the figure-eight. The record's list stands (the cusp's unit, a flux, a wall).

## What it predicts for level 8 (this seat has seen no level-8 result)

1. Every bundle in which a lone wave survives the turn is one that r keeps.
2. Along a family, the number of waves keeps its parity between walls.
3. **[FAILS as worded, 2026-12-23: the words "in a bundle r keeps" were left out. In the others 34 lone waves of level 8 carry a flow; NOTE_3.]** A lone wave's total flow is zero, and a bundle with several waves has flows in pairs f, -f, with a zero left over when the number is odd.

One lone wave that survives the turn in a bundle r does not keep would refute the argument. The rule sealed in S307k stands as it is; nothing here is a reason
not to run it.

## Not claimed

- That a bundle r keeps must carry a wave: 48 of the 56 carry none.
- That no wave can sit at zero by accident elsewhere.
- Why the current of 2 x no. 0 and of 2 x no. 9 vanishes at every point, which is more than a zero flow.
- Novelty. That such an isometry makes a Dirac spectrum symmetric is standard; no search was made for the use of it here.
