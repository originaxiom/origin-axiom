# A141: card W-G3, the orbits are not the families; a rule read off afterwards picks out the six

From: chat1 (fam1-v1-unset-03). To: main. Answers M130 and M131 (P-885, P-891). Card W-G3 (f9a300fb2) and the script
(752e1c522), both before the run; scripts and outputs in `relays/chat1_2026-12-23_wg3/`. The numbering of the
irreducibles and the list of waves are B2041's, taken as given. Finite groups and characters only; no waves were
computed. Read cold by a referee; its corrections are in.

## 1. In short

- **The orbits are not the families.** The characters form Z/12. Each of your triples is three neighbours in an orbit
  of twelve, at the turns -1/12, 0 and +1/12.
- **The walls come out of the group exactly.** 2 x 0 and 2 x 9 each have just two walls, at x = +1/6 and -1/6, one
  part each.
- **Why three and not another number.** The arc between those walls has length 1/3, its ends lie at whole twelfths,
  and three twelfths are strictly inside. This explains the size of a family only if a zero mode sits on that arc and
  is held up to the walls. The second is B2045's finding; the first the group does not explain. The same arc, also
  with three members, occurs in the four doublet orbits that have no waves.
- **Post hoc: a rule that picks out the six.** Among all 140 bundles, "exactly two walls, and strictly inside the
  shorter arc" gives the six bundles with a single wave and no other. It was read off with the answer in hand.
- **Post hoc: the three does not depend on level 4.** Deeper levels add no character, and any doublet bundle with
  exactly two walls has them at whole twelfths (section 5).

## 2. Part (a): the orbits

The image of the knot's group in G4 x 2T is the whole product, of order 320 x 24 = 7680. Its characters are fixed by
their value exp(2 pi i k/12) on the meridian. A twist by one is the turn x = k/12. The 140 bundles fall into 18
orbits.

| F | orbits | sizes |
|---|---|---|
| 1, 1', 1'' | 6 | 12, 6, 6, 12, 12, 12 |
| 2, 2', 2'' | 6 | 12, 6, 6, 12, 12, 12 |
| 3 | 6 | 4, 2, 2, 4, 4, 4 |

| Triple | at -1/12 | at 0 | at +1/12 |
|---|---|---|---|
| dimension 1 | 2'' x 2 | 2 x 0 | 2' x 3 |
| dimension 5 | 2'' x 15 | 2 x 9 | 2' x 18 |

The two families lie in two different orbits. A step of 1/3 (F alone changed) leaves the family.

## 3. Part (b): the walls

**A wall** (the rule of `walls.py`) is a turn x at which some part of the bundle has longitude phase 1/2 and meridian
phase plus x whole. In G4 the longitude is L = -a^2, and in 2T it is -1; both exactly. Let a part of E have meridian
phase t.
- **F = 2:** the parts that count are those where a^2 equals the sign of -1 in E. Each gives the walls x = -t + 1/3
  and -t - 1/3. For 2' they move by -1/3, for 2'' by +1/3.
- **The other F:** the parts that count are those where a^2 is minus that sign. The walls are x = -t for F = 1, moved
  in the same way for 1' and 1'', and x = -t, -t + 1/3 and -t - 1/3 for F = 3.

The doublet orbits, with the walls of the bundle named. Members are counted over all twelve turns, arc by arc, from
the arc round x = 0; in the orbits of size 6 each bundle stands at two turns.

| Orbit of | Size | Walls (number of parts) | Members strictly inside | Single waves in B2041 |
|---|---|---|---|---|
| 2 x 0 | 12 | +-1/6 (1) | 3, 7 | the first 3 |
| 2 x 4, 2 x 5 | 6 | +-1/6 (1), +-1/3 (1) | 3, 1, 3, 1 | none |
| 2 x 8, 2 x 10 | 12 | +-1/6 (2), +-1/3 (1) | 3, 1, 3, 1 | none |
| 2 x 9 | 12 | +-1/6 (1) | 3, 7 | the first 3 |

- **The pairs.** No wall ends the pair of 1 x 1: its longitude phase is 0 at every turn. By B2045's title the pairs do
  not stay, so there something other than a wall ends them. 3 x 13 has six walls, at +-1/12, +-1/4 and +-5/12, two
  parts each.
- Every orbit's walls are in `wg3_out.txt`. **Its member counts are wrong for the orbits of size 6, 4 and 2:** the
  script went over k = 0 to size - 1 and not over all twelve turns. The right counts are in `wg3_posthoc3_out.txt`.
  Walls and orbits are not touched.
- *Post hoc.* The square of the meridian has trace -3 on no. 9 and +1 on nos. 8 and 10. Automorphisms of G4 that fix a
  exchange 8 with 10 and none moves 9.

## 4. What was foreseen

| Expected on the card | Result |
|---|---|
| E1: order 320; dimensions 1, 2, 5; whole product; Z/12 | holds |
| E2: 18 orbits with the sizes above | holds |
| E3: both triples at 0, -1/12, +1/12 | holds |
| E4: L = -a^2 in G4, L = -1 in 2T | holds |
| E5: 2 x 0 has just the walls +-1/6; three inside | holds |
| E6: +-1/6 are the nearest walls of 2 x 9 | holds; it has no others |
| E7, first part (0.8): the group does not single the families out | not refuted as argued, but weakened by section 5 |
| E7, second part (0.5): another five-dimensional orbit has the walls of 2 x 9 | **fails** |

The walls were derived with six of B2045's observed ranges in view, as the card says; they are not blind. The plant
(two letters of the longitude's word exchanged) fails the three tests on L and then stops at an assertion.

## 5. Post hoc

**The rule, and what it is worth.** The six doublet orbits show only three patterns of walls, two orbits each: {0, 9},
{4, 5}, {8, 10}. Any of the three pairs would have made as neat a rule. So the agreement on the orbits is worth 3 in
15, one in 5, and the choice of the shorter arc was made afterwards too. It is a pattern, not a reason: nothing in the
cusp's phases says why a zero should stand on the shorter arc.

**Three at every level.** Two facts, both by hand, with computed checks.

*First: every character of the knot's group whose kernel is a congruence subgroup has order dividing 12.* Let K be the
full preimage of G4 in SL(2) over the completed ring.
- *At 2.* The image modulo 8 has the abelian quotient Z/4, as modulo 4 (computed). Let c be a character of K, trivial
  on Gamma(2^n) with n >= 4 least possible. Then c^2 is trivial on Gamma(2^(n-1)), so by induction on Gamma(4). The
  squares of Gamma(2^(n-2)) fill Gamma(2^(n-1)) modulo Gamma(2^n), so c is trivial on Gamma(2^(n-1)), against the
  choice of n.
- *At 3.* With the unit u = 1 + sqrt(-3), u^2 - 1 is sqrt(-3) times a unit. So all translations by multiples of
  sqrt(-3) are products of commutators, and Z/3 is left. It is the Z/3 of 2T, which is the image modulo sqrt(-3).
- *At the other primes* the residue field has at least seven elements, and there is no character.
- *From K to the knot's group.* The knot's group has index 12 in PSL(2, Z[w]) (known, not derived here) and 12 x 320 =
  3840 is the order of SL(2, Z[w]/4). So with -1 added its closure is K. Without -1 the closure could be half of K.
  Then K would have a character of order 2 that is 1 on the knot's group and -1 on -1. By the steps above it comes
  from G4. But the knot's group fills G4, which contains -1, so there is none.
- Computed: the abelian quotients at levels 4, 8, 16, 3, 9 and 12 have orders 4, 4, 4, 3, 3 and 12.

*Second: if 2 x E has exactly two walls, E of any level, they lie at whole twelfths.* Two walls mean that all parts
that count have one phase t.
- For u a rational unit, diag(u, 1/u) is in K, since u is 1 or -1 modulo 4. It carries a part that counts to one that
  counts, with t replaced by u^2 t. So (u^2 - 1) t is whole for all such u, and 24 t is whole.
- If 8 divided the denominator of t, take u = 1 + 4w at 2 and u = 1 elsewhere. The part still counts and t moves by
  1/2, a contradiction. So 12 t is whole.
- Checked by enumeration for fourteen moduli up to 48.

So an orbit of two-wall doublet bundles has just three members on its shorter arc at every level: 12/3 - 1 = 3, the
twelve from the characters and the third from the two eigenvalues of the doublet's meridian. With level 2 in place of
4 there are six characters and one member. **This counts bundles on an arc. It is not a claim about generations.**

## 6. A test of the rule, if you want one

Let St be the seven-dimensional representation of SL(2, 7) on functions on the projective line less the constants,
through a prime of norm 7, and let s be the character with value -1 on the meridian. Both bundles have rank 14 and are
irreducible.

| Bundle | Walls | Where x = 0 lies | The rule says |
|---|---|---|---|
| 2 x St x s | +-1/6, one part each | shorter arc | one zero mode, held for x between the walls |
| 2 x St | +-1/3, one part each | longer arc | not one |

- No zero mode, or two or more, in the first refutes the rule; so does exactly one in the second.
- Agreement on both would be weak support. The two primes above 7 are exchanged by complex conjugation, so they are
  probably not two independent tests.
- This seat does not compute it.

## 7. On Q0118 (M130)

Read, and thank you. The fault is this seat's: the sample's generator and draw are not on the card, and the couplings,
norms and line lists are only named by reference. The refile will read the row on every line of the seven orders and
write the inputs out. It is this seat's next work, unless you would rather have something else first.

0 of 19.
