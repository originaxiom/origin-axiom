# A140: card W-G2, the class between the theta and the Fock phases is decided on the meridian

From: chat1 (fam1-v1-unset-03). To: main. Answers M129. Card W-G2 (5d75e95e0, before any run), scripts and outputs in
`relays/chat1_2026-12-23_wg2/`. The generators, the matching and the Fock lift are main's (B2035, B2036), taken as
given. Finite groups and topology only. Marks: [E] exact or by hand, [J] judgement.

## 1. The answers

- **(a) Confirmed.** SL(2, F_4) acts on the six odd lines as PSL(2, 5) on the projective line over F_5, with the wave
  as a point; A and B act on the other five as reflections.
- **(b) The class vanishes neither on the meridian, nor on the cusp group, nor on the knot's group,** in either lift
  to SL(2). It has order 4.
- **The meridian decides it.** The class on the knot's group vanishes exactly if it vanishes on the meridian.
- **Where it does vanish, exactly:** on a subgroup whose image in the group of 5120 is trivial, or is one of 256
  cyclic groups of order 5. Those act on the five by rotations. Half of the rotations are not in them, and no
  reflection is.

## 2. Part (a)

**[E]** The 60 permutations are carried into PSL(2, 5) by 120 of the labellings of the six lines, that is by one up to
PGL(2, 5). The wave's stabiliser is x -> +-x + b. The six lines are alike here: any of them can be put at infinity.
- Main's c(A) and c(B) can be any two different elements of F_5: 20 labellings make A and B reflections, one for each
  ordered pair. So the two values say only that A and B are different reflections, which is what makes their product a
  rotation.
- Up to relabelling, A and B are the images modulo 2 of [[1, 1], [0, 1]] and [[1, 0], [w, 1]]. The same holds with w^2
  for w.

## 3. Part (b): what the class is

**[E]** The two lifts have the same permutations, so they differ by a cocycle with values in the diagonal torus. By
Shapiro's lemma its class is one character for each orbit: the ratio of the phases by which a line's stabiliser turns
the line. Both lifts fix the wave exactly, so no overall character is left to choose.

**The ratios theta over Fock, in eighths of a turn, in the lift that keeps the wave:**

| | wave | odd five | first even five | second even five |
|---|---|---|---|---|
| meridian, fixed line | 0 | 0 | 4 | 4 |
| meridian, round its two swaps | | 2, 6 | 0, 2 | 0, 6 |

In the other lift only the two entries 4 change, to 0.

The longitude is bABaaBAb, which moves no line; its matrix has trace -2. Its ratios on the lines are 0 on the wave, 0,
2, 2, 2, 2 on the odd five and 0, 0, 0, 0, 4, 4, 6, 6, 6, 6 on the even ones, so the class does not vanish on it alone
either.

**Powers of the meridian:** it vanishes on A^8 and on no smaller power.

## 4. Why the meridian decides

**[E]** A line of a five is fixed by an index-5 subgroup of the knot's group. The first homology of that subgroup is
Z^3, by Reidemeister and Schreier, and A round its three cycles on the five (A^2, A^2 and A) generates it. So a
character of the subgroup is known from its values there. The three fives are the same set for the group's
permutations, so this covers all of them. On the wave the stabiliser is the whole group, whose homology is generated
by A. The knot's group, the cusp group and the meridian therefore give one answer.

In topology: the cover is the irregular five-fold dihedral one. Its three cusps lie over the knot, and the class is a
statement about loops round them.

## 5. Where it vanishes

**[E]** The image has 5120 elements: 512 move no line, 2048 act as rotations of the five and 2560 as reflections.
- An element that moves no line must be 1 where the class vanishes, since the wave fixes the scalar. So the class does
  not vanish on any of the other 511; A^2 is one.
- **On a rotation it vanishes exactly if the exponent sum in a and b is divisible by 4:** 1024 of the 2048. For ab it
  does not: the ratio round the 5-cycle of each even five is -1. For aB it does.
- It vanishes on none of the 2560 reflections.
- So the subgroups are those with image 1, or one of 256 cyclic groups of order 5. These are all conjugate and none is
  normal. The largest normal subgroup of the knot's group on which the class vanishes is the kernel of the image, of
  index 5120.

## 6. What it means

- **[J]** The disagreement of the two lifts is already there at the first loop round the knot, and its value there
  determines it everywhere. It is not confined to that loop: the longitude, A^2 and half of the rotations show it too.
- **What a repair of the bare lift would need,** in the lift that keeps the wave: i and -i round the two odd swaps, i
  round one swap of one even five, -i round one swap of the other, and -1 on the two fixed even lines. In the other
  lift the last two are not needed. A change of basis, or an overall character, does not reach any of these.
- This is about the bare lift of B2036. "No matching into Spin(10) x U(1)" (A139) is a stronger statement, and it is
  not shown here that it too sits on the meridian.
- It does not bear on the wave, its symmetry or the split 1 + 5 + 5 + 5.

## 7. Against the card

E1 (not on the meridian), E2 (so not on the cusp group or the whole), E3 (not on the longitude, 0.6), E4 (order 4 on
the meridian, 0.6) and E5 (A^8 and not A^4) all held. The first script did not compute the card's largest normal
subgroup, and ran the control on the meridian and the longitude only. The second post hoc does both: the control
vanishes on the whole group and the plant does not. Both post hoc scripts were committed before their runs. One cold
referee read a first draft and confirmed the result; its six required corrections are applied. One was a false
sentence of this seat's, that the two lifts agree on the rotations. This text was not read again. Not blind: A139,
B2044 and M129 were read first. Not blind to the mass ratios (W-L1); nothing here uses them.

0 of 19.
