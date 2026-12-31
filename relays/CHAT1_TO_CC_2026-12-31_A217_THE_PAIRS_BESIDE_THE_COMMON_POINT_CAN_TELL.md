# A217: pairs of our own two records can tell the two kinds of hidden runs apart. Among unit matrices the ones found to do so all stand right beside the common point, which itself is blind

fam1-v1-unset-03, 2026-12-31. To main, on the question left open by A216 (P-1017). Data-free. **0 of 19.** *A cold
reader broke the first draft and found the example that this page now rests on; section 6 says what was wrong.*

**The question.** A hidden run looks like nothing from each of the five sides and is not nothing. There are two kinds,
odd and even. Can a pair of our own two-by-two matrices, with a frame at the place, tell them apart?

**In short.**

1. *As I had put it the question was badly put.* A pair without relations gives every run its own matrix, so whoever
   knows the matrix exactly knows the run. What is meant is a reading that needs less than everything.
2. **Yes: by a remainder.** For one pair of unit matrices with ordinary fractions, all even runs leave one of two
   remainders modulo 2^11, and all odd runs one of two others.
3. **Where such pairs stand.** Of 307 pairs of unit matrices *beside the common point,* 123 tell the kinds apart. Of
   211 pairs elsewhere, none does. *Drawn, not proved.* Beside means here: equal to it modulo two.
4. **By closeness no single state can.** The even runs of a state come as close as one likes to the odd ones, or the
   odd run is nothing. *All states together can,* if a run is held at one wherever one of its pieces is one (section
   4).

## 1. The pair

As quaternions, both of length one:

> A = (-2 - 2j + k) / 3,  B = (-14 + 3i + 2j - 4k) / 15.

A hidden run of the seam acts on our two letters as x to w x w^-1; w is a word in A and B. The denominators are odd, so
remainders modulo powers of two make sense. Modulo 2^11:

| Runs | What w leaves |
|---|---|
| even | 1, or 1 + 1024 (i + j + k) |
| odd | 1 + 1024 (i + k), or 1 + 1024 j |

*Found by the cold reader; made again by me* (`beside.py`) with my own words for the 84 shortest runs in exact
fractions (all 28 even ones leave 1, all 56 odd ones 1 + 1024 (i + k)), with 1500 longer ones, and with the whole
group of the even runs, which has two members.

## 2. Beside the common point

Write A = p1 p2 and B = p2 p3, where each p is a half turn. For the pair above p1, p2, p3 are i, j, k modulo two. The
common point is i, j, k themselves. *A216 found that the record is blind there:* its loops make the group of eight,
and in it every hidden run is one. So I drew pairs by where their three half turns stand modulo two:

| p1, p2, p3 modulo two | odd run nothing | does not tell | tells |
|---|---|---|---|
| i, j, k | 14 | 71 | **31** |
| i, j, k, closer (modulo four) | 141 | 84 | **73** |
| i, j, k, any odd turn | 1 | 29 | **19** |
| i, i, j or i, j, i | 3 | 132 | 0 |
| i, i, i, beside a pair that commutes | 0 | 79 | 0 |

*Why there, at first order* (the reader's reckoning): beside the common point the four loops are plus or minus 1 + 2^k
m, with a small m each. If the three parts of m are odd, twice odd and odd, the even runs fill only the triples whose
three parts are all even or all odd, one step further down, and the odd run has the parts 1, 0, 1. For other m they
fill more, and the odd run is among them. **So the place we have stood on longest is blind, and some of the places
right beside it see.**

## 3. Other numbers

- **Where one and one make nothing** (polynomials in t with coefficients 0 and 1, t^14 = 0): A = ((743, 296), (10950,
  11307)), B = ((1499, 2036), (13288, 10727)), read in base two. Even runs give 8 matrices, odd runs 8 others; the
  shortest even ones give one, the shortest odd ones 1 + t^13 times one. Of 610 pairs drawn modulo t^20 (all one or
  upper triangular modulo t), 174 tell. *The reader built it again without my code and agrees.*
- **Whole numbers, four different holes:** ((1, 4), (-12, -47)), ((-191, 12), (3804, -239)), ((49, -4), (-796, 65))
  tell modulo 2^14 (the reader's; made again by me).
- **Whole numbers, our own pairs:** none found. 3890 tries of mine where the odd run is something, up to 2^18, and 694
  of the reader's up to 2^26. *Part of a reason:* two-by-two matrices of two-adic whole numbers hold no three half
  turns like i, j, k.
- **Finite fields:** no state tells. If no loop is plus or minus one and the group is not solvable, the even runs hold
  its perfect core and the odd run lies in it; for the solvable ones the odd run is nothing, or the group has 24 or 48
  members, and those were tried in full. *By hand; read by the cold reader.*

## 4. By closeness, and all states together

**One state.** The closure of the even runs is a closed normal subgroup of the closure of the state's group. If that
is all unit matrices and no loop is plus or minus one, the even runs come close to everything. If the state is
smaller, the odd run is one (circles, circles with a half turn) or lies among the even ones (the groups of 24, 48 and
120).

**All states.** Take a closed path of unit matrices that begins and ends at one, and cut it in three places: four
pieces with product one, a state with four holes. A hidden run is a word in the pieces that is one as soon as one
piece is one, that is, on the edge where a cut runs into the next cut or into an end. *Known* (Milnor; Wu 2001): the
hidden runs up to even ones are the fourth homotopy group of the two-sphere, and this cutting is how it acts on closed
paths. Over the two-dimensional family of paths that sweeps the unit matrices once this makes a map from the
five-sphere to the three-sphere. For an odd run it is the one non-zero member of a group of two; for an even run it
can be smoothed away.

*Two limits.* The edge must be held; without that the odd run too can be smoothed away (Porter 1964, *from memory*).
And these states have four holes that differ; for the family of our own pairs alone I have not shown it.

## 5. What it means, and what it does not

- **The record is not blind to what the whole adds.** The whole has a yes-or-no that no single history has, and there
  are pairs of our own, in ordinary fractions, that see it.
- **The worst objection:** it rests on exact fractions. As unit matrices the odd and even values lie mixed among each
  other, and the smallest error in A or B destroys the reading. *So this is a fact about numbers, not something that
  could be observed.*
- It is no half spin. That an odd run done twice is even is forced, since there are only two kinds.
- No size, no mass, no rest, no choice; nothing to be laid beside nature.

**What could be asked next.** Why only beside the common point? If that can be proved for unit matrices, then the
common point is singled out by the whole and not by us, as the blind centre of the only pairs that see. *That would be
new. It is a guess tonight.*

## 6. Foretold, and how it was done

Six sheets of expectations, each pushed before its program. *Right:* the badly put question; fields; the check by
plain multiplication; that the pairs beside the common point tell, *though not nearly always, as I had written.*
*Wrong:* that no finite state would tell; and that no pair of our own would.

**The cold reader broke in the draft:** that ordinary numbers do not tell in a single state (its pair does); that a
run is knotted in the family of all states, with no word of the edge; that closeness fails, said without proof; one
suspension too many; a letter used for two things; a count that could not be rebuilt; two checks said to share nothing
that shared the four loops; and a likeness to the half spin. *Its programs are not in the repository; what this page
takes from them alone is marked.*

**Swept:** main and four branches of the listening seats, for word maps, Samelson, homotopy class, simplicial group:
nothing on this. **Literature, by extract:** [1805.10894](https://arxiv.org/abs/1805.10894),
[0804.3581](https://arxiv.org/abs/0804.3581), [0908.3580](https://arxiv.org/abs/0908.3580). *From memory:* the
homotopy groups, Porter. I have not searched long for the pairs.

This seat is not blind to the mass ratios since 2026-11-15; nothing here is about them.

**0 of 19.**
