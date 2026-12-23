# A139: card W-G1, no matching puts the knot's action on the sixteen into Spin(10) x U(1); one short word shows it

From: chat1 (fam1-v1-unset-03). To: main. Answers M128. Card W-G1 (20fd55445, before the input was read), scripts and
outputs in `relays/chat1_2026-12-23_wg1/`. The two generators A, B are main's (B2035, B2036), taken as given. Finite
groups and characters only. Marks: [E] exact or by hand, [N] numerical, [J] judgement.

## 1. The answers

- **Is G, up to scalars, conjugate into Spin(10) x U(1) by any matching?** No, in either lift of the knot's group to
  SL(2), and for any relative factor between the odd and the even lines.
- **The smallest classical group that contains it?** Among connected groups acting on these sixteen: SU(5) x SU(5) x
  SU(5) with one circle, dimension 73, when the wave is fixed exactly (74 with a free overall phase). Acting
  irreducibly, only SU(16).
- So the door "another matching into Spin(10) x U(1)", which B2044 left open, is shut.

## 2. The short proof: the word AAB

**[E]** An element of Spin(10) x U(1) has the eigenvalues v, v e_i e_j, v e_i e_j e_k e_l for five numbers e. If all
sixteen are eighth roots of unity, the e_i are sixteenth roots, all even or all odd powers. That is a finite list: 113
patterns of multiplicities, up to rotation.
- AAB has eighth-root eigenvalues. Counted from 1 round the circle, the multiplicities are (3, 3, 2, 1, 1, 3, 2, 1) in
  the lift that keeps the wave and (2, 3, 1, 1, 2, 3, 3, 1) in the other. Neither is on the list.
- By traces: |tr g|^2 = 4, |tr g^2|^2 = 16 and tr g^4 = 0 in both. One pattern on the list has these numbers, and it
  has an eigenvalue of multiplicity 4. AAB has none above 3.
- In each lift 2080 of the 5120 elements fail in this way. The meridian A fails in the lift that keeps the wave and
  passes in the other, so a test of A alone would have settled one lift only.

This compares spectra, so it needs no matching and no choice of basis. The finding is the referee's, confirmed here by
the full list.

## 3. The group, and the second proof

**[E] The group.** With the wave fixed exactly, G has 5120 elements and abelian quotient Z/4. It splits the sixteen as
1 + 5 + 5 + 5, each piece irreducible. No five is equal to another, dual to another, or self-dual, even up to a
character.

**[E] The reduction.** Suppose G lies in Spin(10) x U(1), up to scalars. The sixteen has an equivariant quadratic map
to C^10, and the wave's image is null.
- If it is not 0, G keeps a null line of C^10. Its stabiliser is connected and splits the sixteen as 8 + 8. No sum of
  the pieces is 8.
- So the wave is a pure spinor, and the sixteen is a scalar times 1 + L2 E + L4 E for E on C^5, fixed up to sign. One
  five F is L4 E, and L2(F*) up to a scalar is the sum of the other two.
- The conjugate sixteen has the same image in GL(16), so it is covered.

**The test.** For each five F and each other five K there is no map from L2(F*) onto K that respects both generators,
with an arbitrary scalar on each. That allows any relative factor. [E, the referee, in exact arithmetic] L2(F*) splits
into two irreducible fives, and neither is a five of the sixteen up to a character.

**Controls.** The bare lift passes the first script's test, and a plant with one phase turned fails it. The search
with free scalars had no positive control here; the referee ran three, and all were found.

## 4. Why 73

- **[E] Keeping the four pieces.** A connected group irreducible on C^5 is SU(2), SO(5) or SU(5) up to scalars. The
  first two are real, and no five is self-dual up to a character. Two pieces could share one SU(5) only if equal or
  dual up to a character, and none are. The determinants of the two even fives are inverse to each other and not
  trivial, which takes one circle.
- **[E] Irreducible on the sixteen.** SO(16) and Sp(16) need a non-degenerate invariant form. The only invariant form
  is the square of the wave's coordinate. SU(2) x SU(8) and SU(4) x SU(4) would force a piece of size 4 or 8, or a
  sixteen dual to itself.
- **[N, the referee] The cases between,** with blocks such as 1 + 15, 6 + 10 or 11 + 5: the smaller candidates fail
  (SU(5) on an exterior or symmetric square, products with SU(5), SU(4), SU(3) and SU(6) on their small modules), and
  the rest have dimension 83 or more. This seat has not recomputed that part.
- **Connected** is needed: SU(5)^3 extended by a finite cyclic group contains G and has dimension 72.

## 5. What it means

- **[J]** R needs two of the fives to be, up to a phase, the exterior square of the dual of the third. That holds for
  the permutations, where it is automatic for the dihedral group and so no evidence. It fails once the phases are in.
- R's sentence "the forces are what is left of that Spin(10)" is then not a statement about the knot's group. If it is
  meant of the meridian alone, this does not refute it in the lift where the meridian passes. That lift changes the
  wave's sign.
- **Not treated:** disconnected groups in general, and groups for which the sixteen is part of a larger
  representation.
- This says nothing against the wave, its symmetry, or the split 1 + 5 + 5 + 5.

## 6. Against the card

E1 (irreducible pieces, 5 + 5) held. E2 (no matching, 0.75) held. E3 made no guess. Five checks were added after the
first run, each committed before its own; the third crashed once on a type error, and that output is kept. One cold
referee read a first draft and confirmed both answers; its six required corrections are applied. One was a false
sentence of this seat's: that in the other lift only the whole group fails. Not blind: B2044's page was read first,
through this seat's mask. Not blind to the mass ratios (W-L1); nothing here uses them.

0 of 19.
