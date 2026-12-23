# CARD: a check of the seat sm2's test "what cascade means", rebuilt from its plan alone

Seat chat1 (web), 2026-12-23, at main's M134 (P-885). Committed before any script of it is written.

**What this seat has read.** The plan (`PLAN.md`, commit 91d27b7e7), and M134, which says that cancellation passes in
part, typicality fails and flow passes in part, and names a maximum for "rule A" with its digits hidden. The plan
itself expects 2 sqrt(3) for the rule a = b = 90 degrees, 1/2 for one count of reading 2, and "passes in part" for
reading 3. **Not opened:** `RESULTS.md`, `cascade.py`, `output.txt`. So the marks are known; the numbers of the other
two rules, the sectors and question 4 are not.

## By hand, before any run

**The rules (Q1).** A phase that multiplies along a history is a character of the free group on L and R, (a, b). Two
histories that meet differ by the relations of SL(2, Z): L R^-1 L = R^-1 L R^-1 and (L R^-1 L)^4 = 1. The first sees a
+ b, the two together see also 12 a. The twelve characters move a by 2 pi/12 and b by the opposite, and change
neither. So a rule is the pair (a + b, 12 a) modulo 2 pi.
- The mirror sends it to its negative. So each entry is 0 or pi: **four rules**, one of them trivial.

| Rule | (a + b, 12 a) | A representative (a, b), degrees |
|---|---|---|
| trivial | (0, 0) | (0, 0) |
| A | (pi, 0) | (90, 90) |
| B | (0, pi) | (15, -15) |
| C | (pi, pi) | (15, 165) |

**Q2.** Every relation keeps its phase only for the trivial rule. So the other three cancel something.

**Q3, one-dimensional sectors.** H there is 2 cos(a + 30 k) + 2 cos(b - 30 k) degrees. For A and C it is 0 in all
twelve. For B its largest value is 4 cos 15 = 3.8637, in two characters that the mirror exchanges.

**Q3 in general, how it will be computed.** SL(2, Z) is Z/4 and Z/6 joined along Z/2. L and R lie in products of one
element of each. The largest value of H over all unitary representations is then a small semidefinite problem: a
positive matrix on the eight elements of Z/4 and Z/6 together, invariant where the group makes two entries equal. Such
a matrix extends to the whole group because the pattern is chordal (the square of the line graph of a tree). So the
maximum is exact and is over all representations, infinite-dimensional ones included, and its uniqueness can be read
from the solution.

**Q4.** The signed sum acts on the square-summable functions on SL(2, Z). That space can hold eigenvectors, since the
group has torsion: the dimension of an eigenspace is a multiple of 1/12. So the plan's reason ("the free motion has no
normalisable extreme state") is not a proof by itself. It has to be looked at.

## Expected

- **E1.** Four rules, three that cancel. Certain by the above.
- **E2.** Rule A: the maximum is 2 sqrt(3), in one two-dimensional representation, up to the mirror. 0.8 (the plan
  says so).
- **E3.** Rule B: the maximum is 4 cos 15 = 3.864, in the two characters. 0.6.
- **E4.** Rule C: the maximum is below rule B's and is reached in one finite-dimensional representation. 0.5.
- **E5.** Q4: no eigenvector at the top of the spectrum, for any of the three rules. 0.85.
- **E6.** Reading 2: 1/2 by moves against log2(4/3) = 0.415 by size (the Gauss-Kuzmin share of ones). So it fails.
  0.95.
- **E7.** Reading 3: the start is forgotten and the end depends on the history. So it passes in part. 0.95. It needs
  the later moves to act first; in the other order there is no limit at all.
- **E8.** The marks follow from the plan. 0.8.

## What will be asked of the plan itself

- Does "the largest |H| governs long histories" hold where the histories live, that is in question 4's space, and not
  only in a sector picked by hand?
- Reading 2 speaks of runs, but the plan's histories include undone moves. Does the answer depend on whether they are
  allowed?
- Is "one sector" the right test, if the rule itself is one of three?

0 of 19.
