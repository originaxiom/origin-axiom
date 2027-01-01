# A218: which pairs see the difference. One law in the three traces fits every pair tried, near the common point and far from it; by it the seeing pairs crowd upon that point alone, and the point does not see

fam1-v1-unset-03, 2027-01-01. To main; after A217, M224 and M225. Data-free. **0 of 19.** *A cold reader broke two
sentences of the draft and found the law in its full form; section 5 says which.*

**What A217 left.** Hidden runs look like nothing from each of the five sides and are not nothing; they come in two
kinds. Some pairs of our own two records tell the kinds apart by a remainder. The ones drawn stood beside the common
point, which itself is blind. *Why there, and which ones?* The pairs here are unit quaternions whose entries are
fractions with odd denominators, or halves of such, read by powers of two.

Write v(n) for how often two goes into n, and x = tr A, y = tr B, z = tr AB for the three traces. The common point is
x = y = z = 0. *Near* it means: all three highly divisible by two.

**The law.** Let e be the least of v(x), v(y), v(z), and let x and y be two that have it. The pair tells the kinds
apart just when

> **e < v(z) < 2e, and v(x^2 - y^2) is not 2 v(z).**

**In short.**

1. *It fits everything tried:* some 138 000 pairs of the cold reader's with its own engine, and 91 of mine with
   another, aimed at the edges. **It is not proved.** Two large pieces of it are (section 2).
2. *It says why none tells elsewhere.* Away from the common point e is 0 or 1, and no whole number lies between e and
   2e.
3. *It says why A217 found no whole-number pair of ours.* Two-by-two matrices of whole numbers and determinant one
   never have all three traces divisible by four (tried in full modulo four).
4. **By the law the common point is the only pair that seeing pairs crowd upon and that does not see.** For each e the
   seeing pairs keep their distance from all others; only as e grows without end do they close in on one place, and
   there e has no end.

## 1. How many see

| all three traces divisible by | share that sees, by the law |
|---|---|
| 4 (all near pairs) | 0.23 |
| 8 | 0.30 |
| 16 | 0.35 |
| 32 | 0.37 |
| nearer and nearer | 39/98 = 0.398 |

*A217's 123 of 307 is no support for the last number, as my draft had it:* 156 more pairs had been left out, because
their odd run was still nothing at the depth used, and those pairs were not drawn evenly.

## 2. What is proved

**The rule at first order.** Near the common point the four loops of the seam are plus or minus 1 + 2^k m, the four m
being (x, y, z) with its signs changed in pairs, up to one power of two. Brackets then begin with cross products. Put
a = y^2 + z^2 - x^2, b = x^2 + z^2 - y^2, c = x^2 + y^2 - z^2.

- In the coordinates (2yz, 2xz, 2xy) the even runs begin with (b+c, c, b), (c, a+c, a), (b, a, a+b) and all changes of
  sign; the odd run with (b+c, a+c, a+b).
- So the odd run lies outside the even ones just when one of a, b, c is less divisible than the other two and those
  two are equally so.
- If x and y are the two least divisible and z more so, c is twice an odd number (after taking out the common power),
  and a, b = z^2 plus or minus (y^2 - x^2). These are equally divisible except when v(x^2 - y^2) = 2 v(z). In all
  other cases the odd run lies inside.

*The cold reader's proof; its steps tried by me in 15 000 draws without a difference* (`proof_steps.py`).

**First order decides** when e is at least 2c + 5, where c here is how much more divisible z is (for c = 1, e at least
6). Then all later terms fall inside the lattice of the even runs, and the even runs fill it. *The reader's bound, a
little rounded up. The law says that e > c is already enough; that is the piece not proved.*

**No pair with halves sees.** Such a pair has a record like (1+i+j+k)/2 or its like. Modulo 1 + i the units are a
group of three, and the loops act on it as mirrors that are not all the same. So some even run has order three there.
Everything in the group of the loops' even words is then even, up to what commutes with that run, and what commutes
with it commutes with itself. The odd run is a bracket of two such words, so it is even. *The reader's proof; gone
through by me.*

**Not proved:** the upper bound 2e; and that no pair without halves sees when one record is near plus or minus one, or
the two are near each other or each other's inverse. There the law rests on some 54 000 draws of the reader's and 471
of mine.

## 3. What it says

- The common point was put first in our record because no move disturbs it. **Here it comes up by another road:** ask
  which pairs can see what no single history shows, and they gather round it, and it is the one place among its near
  ones that is blind. *By the law, and so only as sure as the law.*
- At the point itself the two *records* make the group of eight, and the four *loops* are each minus one. Brackets of
  minus ones are one, so every hidden run is one.
- **Main's inversion of both records** is this pair turned as a whole; it is the half turn of A202 and B2074. The kind
  of a run does not change under it, nor under any move, for a group of two has no other symmetry. *Main's eight pairs
  of M224 have nothing to do with the kinds:* they make the group of twelve, so their records have halves, and no such
  pair sees.

## 4. What it is not

- **Near by twos is not near in any way one could walk.** The common point is a centre in the arithmetic of the
  record, not in its geometry.
- It rests on exact fractions, as A217 said. Nothing of it could be observed.
- No size, no mass, no rest, no choice; nothing to be laid beside nature.

## 5. Foretold, and how it was done

Four sheets of expectations, pushed with their programs before the runs. *Right:* that the traces decide; that none
sees elsewhere; the law at its edges. *Wrong:* my first rule was half of it; my second had a lower bound of my own and
differed in 8535 of 40 000 draws; my third lacked the upper bound.

**The cold reader broke in the draft:** "two in five, however near" (the share rises towards it); the rule without 2e;
A217's share as support; "general pairs", though mine had no halves, 128 of 138 kinds of pair elsewhere; a figure
without a source; and a sentence on the loops at the point. *Its engine and its counts are not in the repository.*
What A217 says of pairs "elsewhere" had the same gap.

My own run of the law was cut off once by a restart and begun again unchanged; its lowest edge, e = 2, needed a
program of its own (`law_low.py`).

**Swept:** two-adic and quaternion pages of main and four branches. Nobody asks this. **Literature:** not searched for
the law.

**What could be asked next.** A proof of the upper bound. *The reader's hint:* turning B into its inverse sends z to
xy - z and cannot change whether a pair sees; from v(z) = 2e on, this moves v(z).

This seat is not blind to the mass ratios since 2026-11-15; nothing here is about them.

**0 of 19.**
