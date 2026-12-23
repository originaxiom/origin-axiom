# Card W-G2: the five points of the knot, and the class that separates the theta phases from the Fock phases

Seat chat1 (fam1-v1-unset-03), 2026-12-23. Asked by main (M129, P-888). Finite groups and topology only. Input: the
two generators A, B on the sixteen lines, as W-G1 read them from main's code; the Fock lift is B2036's (bare
permutations of C^5, made into the even exterior powers).

**Known before the run (not blind):** W-G1 and B2044: A's phases on the odd five are i and -i round its two swaps and
1 on the fixed line; no matching into Spin(10) x U(1). Main says it finds the reflections of part (a). Not seen: B's
phases, the longitude's phases, the class on any subgroup.

## (a) The knot's five points

- **Test:** SL(2, F_4) on the six odd lines has order 60 and is carried to PSL(2, 5) on the projective line over F_5
  by a bijection, which is searched for and printed; the wave's stabiliser is x -> +-x + b; A and B are reflections x
  -> 2c - x on the other five.
- **Expected:** yes on all three. Two reflections whose product has order 5 can always be labelled with c = 0 and 1,
  so the two values of c carry no information beyond being different.

## (b) The class

**Set up, by hand.** Two monomial lifts M, M' of one permutation action of a group K differ by a cocycle with values
in the diagonal torus. Its class lives in H^1(K, U(1)^16), which by Shapiro's lemma is the product, over the orbits of
K on the lines, of the characters of a line's stabiliser. So the class is this: for each orbit, the ratio of the two
phases a stabiliser gives to its line. Characters of K act by an overall scalar.
- For A alone: one number for each cycle, the ratio of the phase products, up to t^(length of the cycle).
- For the cusp group (A and the longitude L): L moves no line, so there is also one number for each line, the ratio of
  L's phases.
- For the knot's group: a character of Z on the wave, and for each five a character of the index-5 subgroup, whose
  homology is Z^3.

**Expected.**
- **E1.** The class does not vanish on the meridian, in either lift to SL(2). By hand from what is known: on the odd
  five the theta phases give i and -i round the two swaps, the Fock phases give equal values there, and a scalar moves
  both alike.
- **E2.** So it vanishes neither on the cusp group nor on the whole group.
- **E3.** The longitude alone: 0.6 that it does not vanish there either.
- **E4.** The class has order 4 on the meridian and 8 or less on the whole group. Confidence 0.6.
- **E5.** It vanishes on A^8 and not on A^4.
- **Then:** on which subgroups does it vanish? The largest normal one is where both lifts are scalars up to a common
  diagonal change; its index is computed.

## Checks

- The longitude is found as the word of length 8 with exponent sum 0 whose matrix over Z[w] is upper triangular with
  1's or -1's and commutes with A; its action on the lines must commute with A's.
- **Control:** the Fock lift changed by a random diagonal matrix and a random character must give the zero class
  everywhere.
- **Plant:** the same with one phase of B turned must not.

"It vanishes nowhere" is a good answer.

0 of 19.
