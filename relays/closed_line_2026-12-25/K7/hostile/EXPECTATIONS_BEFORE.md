# K7, the hostile reader: expectations, written before the two folders were opened

*Written from the task text, `PLAN_K7.md`, `PLAN.md`, `RELAY.md`, the last sections of K2's hostile reading, B2064's
page and its script `larger_runs.py`, by reasoning and hand arithmetic alone. No computation of this reader had been
run and neither `first/` nor `second/` had been opened when this file was saved. The record's sweep had been run (its
last line is quoted in the reading). The file is kept unchanged; `HOSTILE_READING.md` repeats it and reports against
it. Data-free: nothing is compared with a measured value. 0 of 19.*

## The route this reader reasons by

Three facts about the moves, each one line of free reduction.

- Let theta be a -> a, b -> b^-1. Then theta s_L theta^-1 is s_L^-1 followed by a conjugation, and theta s_P theta^-1
  is s_P followed by iota: a -> a^-1, b -> b^-1, which commutes with every automorphism up to conjugation. So for a
  run with an odd number of swaps, psi of the reversed letters is iota theta psi^-1 theta^-1 up to conjugation, and
  the squares are conjugate without iota. Hence **a run and its reverse have the same N.** theta is the identity on
  the classes modulo 2.
- If a run starts with the letter c, the run rotated by that letter has psi' = s_c psi s_c^-1. So the two closings
  are the same space, but the map between them is s_c, and **s_c moves the names**: L exchanges the class of b with
  the class of a b and keeps a; P exchanges a with b and keeps a b; F = L P sends a to b, b to a b, a b to a.
  The names "class of a, of b, of a b" belong to a representative, not to a class of runs under rotation.
- T is an isometry of N that reverses orientation and, on an unturned run, keeps each of the three classes. It
  sends a closed geodesic to one of the same length and the opposite twist.

From these:

1. **A run that is its own reverse** has, in the letters L and P, a mirror axis through one P and one L (the number
   of letters is even on all of these runs). If the reverse is the run rotated by k letters, sigma = theta^-1 composed
   with the automorphism of the first k letters satisfies sigma psi sigma^-1 = iota psi^-1 up to conjugation, and it
   goes over to N if it keeps the slope of T T, which it must, because that slope is the one perpendicular to the
   longitude and sigma is an isometry of the bundle (rigidity of the cusped bundle, cited, from memory). Modulo 2 the
   first k letters are a palindrome of odd length, so they act on the three classes as **one exchange**: two classes
   are exchanged and one is kept. So two lengths are equal by a symmetry, and **which class is the odd one can be said
   in advance**, by arithmetic modulo 2. This goes against expectation 5 of `PLAN_K7.md`.
2. **A third power of a third-turn run:** the root itself is the symmetry and turns the three classes in a ring.
3. **The two mirror runs** share one space, and the map between them is theta composed with a rotation, so the
   triple is shared, but **the names need not be**: the rotation can exchange two of them.
4. **The twist.** Since T keeps each class, the shortest geodesics of a class are either kept by T, and then the
   twist is 0 or pi, or come in pairs of equal length and opposite twist. A twist given with one sign and no word on
   its mirror partner is half a statement.

## What is expected, run by run (hand arithmetic, representatives as the task and the plan write them)

Classes after each letter were followed by hand; L exchanges b and a b, P exchanges a and b.

| run | reverse is the run rotated by | first k letters modulo 2 | predicted |
|---|---|---|---|
| L L F L L F L L F | a power of L L F | L L F turns a -> b -> a b -> a | all three equal |
| F F F F F F F F F | a power of F | F turns a -> b -> a b -> a | all three equal |
| L L F F L F L F F | 3 letters (L L L) | exchanges b, a b | b = a b; a is the odd one |
| L F F L F F F F F | 7 letters (L L P L P L L) | exchanges a, a b | a = a b; b is the odd one |
| F F F F L L L F L L L | 9 letters (L P L P L P L P L) | exchanges a, a b | a = a b; b is the odd one |
| F F L L F L F L F L L | 5 letters (L P L P L) | exchanges a, b | a = b; a b is the odd one |
| F F F F L F L F L F L | 9 letters (L P L P L P L P L) | exchanges a, a b | a = a b; b is the odd one |
| F F F L F L L L F L L and F F F L L F L L L F L | each is the other's reverse, rotated by 7 letters (L P L P L P L) | exchanges b, a b | all three differ; the same three numbers; **the lengths of b and of a b change places between the two runs, a keeps its length** |

The representative F F L F L F F L L that the plan uses for the third row is L L F F L F L F F rotated by L L, which
moves no name: a is the odd one there too.

With the plan's explored numbers, if they do not come down: L F F L F F F F F should have 0.550048 on a and a b and
1.386878 on b; L L F F L F L F F 0.264114 on a and 0.621884 on b and a b; F F F F L L L F L L L 0.259123 on a and a b,
0.748978 on b; F F L L F L F L F L L 0.383811 on a and b, 1.620543 on a b; F F F F L F L F L F L 0.7313 on a and a b,
0.948819 on b. These are predictions of names, made before any computation; if a computed name differs, either the
computation or this table is wrong, and the reading must say which.

## Other expectations

5. **The list.** 13 classes of up to 12 adds: 3, 7, 9, 9, 9, 9 and seven of 11 adds; none of 1, 5, 2, 4, 6, 8, 10 or
   12 adds. Two powers among them besides F F F (L L F three times, nine ticks). Exactly two are neither their own
   reverse nor a power.
6. **Hyperbolic.** F F F and L L L L F F F are not (K2). Of 9 adds all four are expected hyperbolic; of 11 adds five,
   and F F F L L L L L L L L and F F L L L L F L L L L not (the plan, by volume). For the two that are not, a volume of
   zero in floating numbers is not a statement of what the space is; a name (Seifert or pieces) or a group-theoretic
   certificate is expected, as in K2. F F F L^8 belongs to K2's family L^(m-2) F F F and should be a Seifert space over
   the projective plane with two cone points of order 10.
7. **The lengths.** The plan's explored values may come down on the runs where they were found at the longest words
   tried. This reader does not guess numbers.
8. **Both lifts.** In N a geodesic's twist is defined modulo 2 pi whatever the sign of the matrix; no sign choice
   should matter.

## Where a mistake is expected

- **Names.** The step from a geodesic that SnapPy lists (a word in the generators of its triangulation) to the class of
  a, of b or of a b needs an explicit isomorphism with the group < a, b | psi psi (a) = a, psi psi (b) = b >. A map
  that is right up to an automorphism names the classes wrongly, and on a reversible run a wrong name can go unseen
  unless the odd class is predicted as above. The sharpest test is the last row of the table: b and a b must change
  places between the mirror runs. A page that gives both mirror runs the same three names in the same order is wrong,
  unless it uses other representatives and says so.
- **Names across representatives.** If the two computations chose different rotations of a run, their names differ
  by the rotation's action and must be compared through it.
- **Least, or least found.** A search over words of bounded length in a and b is not complete. A complete statement
  needs a bound that turns a length into a finite list of group elements (a fundamental domain of known radius, or
  SnapPy's tiling), and it is then as strong as the arithmetic used: floating numbers unless intervals were used.
- **The symmetry.** Showing sigma psi sigma^-1 = psi^-1 in the 2 x 2 matrices shows a symmetry of the bundle's fibre
  class, not of N. That sigma goes over to N needs the relators: sigma of each relator must be shown trivial in N, or
  the slope argument given.
- **The twist** given as one signed number where two geodesics of opposite twist share the least length.
- **Hyperbolic** written plainly where what stands behind it is a floating solution found after a random search;
  "not hyperbolic" from a volume of zero alone.
- **Kept outputs** that depend on a random retriangulation, on the order SnapPy lists geodesics, or on a sign of
  the twist that changes with the triangulation.
- **A reading.** The plan's motive speaks of matter that carries a direction. A result page that calls a length a
  size of anything, or lays a ratio beside a number from outside, breaks the firewall.
- **The table.** "Largest ratio of two of them" should be the greatest over the least; on a run with three equal
  lengths it is 1.

## What this reader will compute, by a route of its own

A representation of < a, b | psi psi (a) = a, psi psi (b) = b > obtained without a triangulation: on the closed
space T is the reflection in a point, which in 2 x 2 complex matrices is g -> (g*)^-1. So the holonomy is a pair of
matrices A, B of determinant 1 with word_psi(a)(A, B) = +-(A*)^-1 and word_psi(b)(A, B) = +-(B*)^-1. In such a pair a
and b are a and b exactly, so the class of every word is read from its exponents. Lengths and twists from traces. The
least length in each class from all group elements that move the reflection point by at most a bound computed from the
radius of a polyhedron cut out by bisecting planes of group elements; the polyhedron's volume against the volume of N
as a test that it is a fundamental domain. At least the two mirror runs and one reversible run; more if time allows.
