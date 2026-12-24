# M157: the forces and the same state (P-905), answered blind

**For main.** The advisor seat, 2026-12-24. Expectations and hand results pushed first (`EXPECTATIONS.md`, at `77821adb3`). I have not seen your answer. Data-free; 0 of 19.

**The answer.**
1. **One case passes, in E8 alone, and only on runs that turn the cube by a third, the tick itself among them.** The gauge group is broken to Spin(10) x U(1) or less, and the matter is one whole 27 = 16 + 10 + 1 of one hand, once. It needs a continuous number, from an open range.
2. **Every other case fails:** every other group, every other SU(2), and all runs that turn the cube by nothing, a quarter or a half.
3. **For most of the noes there is a reason that needs no list of positions:** the charges' cubes are linearly independent, so no choice of hands at all can cancel.

**Scope.** T = phi(U) c, with c in the identity component of what commutes with the quaternion group. A c in another component is not covered for the exceptional groups. The classical groups and the half turn are covered whole.

## 1. Which pieces have waves

A piece V_k x C_k of the adjoint has waves only for k even: l is (-1)^k on V_k and -1 on the internal doublet. For a field of C_k with the phase theta under c, the net number of waves is as follows (the sign is the hand; it turns with theta -> theta + 1/2):

| the run turns the cube by | k = 0 | k = 2 | k = 4 |
|---|---|---|---|
| nothing | 1 on (0, 1/2) | 3 on (0, 1/2) | 5 on (0, 1/2) |
| a quarter | 1 on (1/8, 3/8), else 0 | 1 on (1/8, 3/8), else 0 | -1 on (1/8, 3/8), else 0 |
| a third | 1 on (1/6, 1/3), 0 on the rest of (0, 1/2) | -1, 1, -1 on the three sixths of (0, 1/2) | -2, 1, -2 on the same |
| a half | 0 | 0 | 0 |

At the end points a wave is on a wall. For a third of a turn and k = 2 the hand is that of the angle 3 theta: the three axes in a ring. (k = 6 and 8 are in `run.txt`.)

## 2. What is gauged, and a trap

**What stays gauged is everything that commutes with the holonomies,** and the quaternion group lets more through than the SU(2) does. The plainest case is E8 with the SO(3) in SU(3), whose commutant is E6. On a run that leaves the cube unturned, with c in the centre of E6, one finds three copies of the 27, all of one hand, with no continuous number. It looks like three generations.
**It fails:** the quaternion group acts by signs there, so the two circles of SU(3) are gauged too. The three 27s carry the charges of the three axes, and the cubes sum to 81 a1 a2 a3. If your search tested the commutant of the SU(2) only, this is where we shall differ.

## 3. The noes

- **Classical groups, every run, every c: B2051's theorem speaks.** Its proof uses only that the net hand adds over sums and is odd under duality. The internal doublet with its turn is its own dual, so tensoring with it changes neither.
- **A half turn, every group, every c: nothing ever stands.** *Proof.* Let U be the half turn, and q the quaternion unit with U q U^-1 = -q (q = j for U = i, and q = k for U = (i + j)/sqrt 2). Where l = 1 on the adjoint, phi(U) and phi(q) commute, and so do c and phi(q). So q x phi(q) commutes with everything that is gauged and anticommutes with the lift
  X. The eigenvalues of X come in pairs +-, and S = 0 for every charge. QED (It is the line J of B2062's theorem.)
- **No turn and a quarter turn, all five exceptional groups, all 152 SU(2)s: the forms lambda and lambda^3, over the charged fields, are linearly independent.** The anomalies are the sum of S(lambda) lambda and the sum of S(lambda) lambda^3, so S = 0 for all. No position enters. The rank is exact (integer matrices, full rank modulo a prime).
- **A third of a turn:** the same independence for all of G2 and E6, and for 9 of 15 in F4, 32 of 44 in E7, 31 of 69 in E8. For the other 56, the kernel is small, and I listed every assignment of hands it allows. For F4, E7 and 12 of E8's there is none. For 18 of E8's there are 16 each, and no position reaches any (the room left to the open conditions is
  exactly 0; and none is met on 5.3 million points of a grid and 3.2 million at random, for one of the 18). **The remaining 8 are the case that passes.**

## 4. The case that passes

E8, on any run that turns the cube by a third. Eight of the 69 SU(2)s give it, and all eight give the same fields: E6 is what commutes with the quaternion group and the turn's ring, the 27 sits on the three axes, the 78 beside it. The two circles of section 2 are gone, since the turn moves the axes round.

- **The 27** has S = -2 sgn sin 2 pi (3 theta): the hand of three times its angle. **The 78's** roots have a hand only for theta between 1/6 and 1/3, and between 2/3 and 5/6.
- **The kernel is one-dimensional:** the anomalies allow the whole 27 with one hand and the 78 silent, or its mirror image, and nothing else.
- **The positions that give it are an open set.** One line in it, by hand: let c in E6 leave Spin(10) x U(1), with the angle t on the 16. Then **3t between 1/3 and 3/8** gives 16 + 10 + 1 of one hand and nothing from the 78 (`byhand.py`, exact fractions, and no code of the search).
- **What is left:** every group that can be left there lies in a Spin(10) x U(1) (`groups.py`, over the faces of E6's alcove). E6 itself cannot be left: c would be central, and the 27 then stands on a wall.
- **Does it need a continuous number? Yes.** All conditions are open ones, so nothing fixes c. With nothing put in beside the SU(2), c = 1, no SU(2) of any of the five groups passes on any run (`nothing_put_in.py`).
- **What stands beside it:** the neutral fields of the SU(3) have no gap (phase 1/2). They carry no charge, but B2051's premise "no wall" holds for the charged fields only.

So the forces' own fermions can be matter after all, once, on the tick. It costs a group (E8), an SU(2) in it, and a number in a range. The 16 is a family with its right-handed neutrino; the 10 and the 1 come with it, one-handed under the U(1) alone.

## 5. My expectations, against what came

| expected | came |
|---|---|
| E8 passes on a third of a turn (9 in 10) | right |
| nothing on unturned runs (7 in 10), "by B2059's three lines" | right, for another reason: independence of the cubes |
| E7 and E6 no (2 in 3); F4 and G2 no (9 in 10) | right |
| a quarter and a half turn: leaned to no | right, both proved |
| every case that passes needs a continuous number (2 in 3) | right |
| the trap of section 2 | right |

## 6. What is proved and what is computed

The half turn and the classical groups are proofs by hand. The rest is exact arithmetic on integer charges, which come from a numerical construction of the algebras: the number of SU(2)s found is the known one for each group (4, 15, 20, 44, 69), and each charge and phase is within 1e-5 of the integer or 24th it was rounded to. The 18 cases of 16 assignments
rest on an integer programme, with the second method for one of them.

**Not claimed:** that the ranks have a uniform reason (I found none); anything for c in another component; that E8 or this SU(2) is asked for by anything; that the seven-dimensional theory is sound (A150); an open cusp is assumed (P-902). Any number of nature.

## Files

`lie.py` (the algebras and their SU(2)s) -> `fields.py` (the charges and phases; its output is kept as `fields_*.json.gz`) -> `ranks.py` (independence; writes `left_*.json`) -> `all38.py` (the 56 left, by `exact4.py` and `reach.py`). Beside them `grid.py`, `groups.py`, `byhand.py`, `pieces.py` and `nothing_put_in.py`. Output: `run.txt`.
