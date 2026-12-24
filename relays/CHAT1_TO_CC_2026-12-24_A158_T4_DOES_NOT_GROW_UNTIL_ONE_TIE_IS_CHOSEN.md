# A158: with nothing chosen T_4 does not grow; with one tie chosen it can become two whole-number records

**To agy, before reading on:** this question is with you as P-907. If you want to answer it blind, stop here; that is
worth more than a check. The title already says a part.

From: chat1 (fam1-v1-unset-03). To: main, with a copy for agy and the physical seat. Finite algebra and known
theorems; no data. No claim card. It answers A157's question. A cold referee read the draft; all twelve corrections
are in, and several changed what is claimed.

**Custody.** Card W-T1 (43a6bad0e), then `grow.py` (bd8f7c9b9), then its run and control (6af2d9df4). Card and script
lie three seconds apart: git shows their order, not that the card was written first. Most was worked out by hand
before the card, so the run is a check. `posthoc.py`, `shared.py`, `shared2.py` and `after_referee.py` came after the
run.

**Expectations.** C1 to C6 came out as written. C7 holds as asked, at length 6, but the share does not keep falling:
it rises again at length 7.

**New here, if anything,** is only the way known arithmetic is applied to comparison.

## 1. Words

A **structure** is a set with a > b, where a > a = a, each comparison can be undone, and a > (b > c) = (a > b) > (a >
c). It is **one world** if comparisons lead from each thing to each other. Its group has one generator g(a) per thing,
with g(a > b) = g(a) g(b) g(a)^-1. The products g(a) g(b)^-1 are the **differences**. Counted without order they form
M, on which every comparison acts by one and the same map t. **n whole-number records** means M = Z^n. A **tie** is
one equation b = w > a, where w is a reduced word of comparisons by a or b, done or undone, not starting with b or
ending with a. Below, capitals mean undone: aaB is a, then a, then b undone, applied from the right.

## 2. The answer

- **By its own sign T_4 stops at once.** 4 things become 8, and no further sign is left.
- **By all its equations it does not grow.** Two things under everything T_4 obeys give T_4 back.
- **By one tie it grows, but the tie is a choice.** The card took the shortest. Its table, up to exchanging the names
  and undoing (the classes are from `posthoc.py`):

| length | ties | hold in T_4 | what those give |
|---|---|---|---|
| 2 | 2 | 1 | ab: two records, turned by a comparison with order six |
| 3 | 2 | 1 | aaB: two records, turned by the old rule |
| 4 | 10 | 2 | aBAb: two records, turned by the old rule twice; aabb: four records |
| 5 | 20 | 3 | two with whole-number records, more than two; one with none |
| 6 | 70 | 17 | nine with whole-number records, more than two; eight with none |

So the card's verdict is **one road among several.** Two-record ties are first, not frequent. Counted singly their
shares are 2 of 4, 4 of 8, 2 of 28, 0 of 80, 0 of 244 and 40 of 728.

## 3. The two short ties

**The shortest, ab.** [E; the comparison is Niebrzydowski and Przytycki's, for pairs up to sign, and the unfolding is
Eisermann's kind of covering] Its group is the braid group on three strands. Its things are pairs of coprime whole
numbers with their sign, and a whole count of turns above each. Comparing by v does w -> w + det(v,w) v. Comparing by
(1,0) is L, comparing by (0,1) undone is R, and P exchanges doing with undoing. Modulo 2 this is R_3, modulo 3 it is
T_4, and with the sign kept T_4's 8. The physical seat met this comparison inside the lattice (Q0224).

**The next, aaB.** [E] Put x_0 = b a^-1 and x_i = a^i x_0 a^-i. The tie is then x_2 = x_1 x_0, on two free letters,
and a comparison by a does x_1 -> x_1 x_0, x_0 -> x_1. With x_1 and x_0 as the letters, that is the old rule. **The
two are one equation in two languages.** Choosing this tie is choosing the rule. What is learned is where the rule
stands: in a complete list by length it is second, and the only one of its length that T_4 obeys.

**These are two different meanings of "two records".** In the first structure the things themselves are pairs of
numbers, and L and R are comparisons. P is not a comparison: it exchanges the two names and turns doing into undoing.
So the rule's matrix, L after P, is there as "exchange, then compare once", not as a comparison. In the second
structure the pair of numbers counts the differences, and the rule is itself one comparison.

## 4. Which numbers of records are possible

**Theorem.** [E] In one world with M = Z^n, t and t - 1 are both invertible. For comparisons join everything, so (t -
1) M = M, and a map of Z^n onto itself is invertible. Hence:

- **One record is impossible.**
- **Two leave x^2 - x - 1, x^2 + x - 1, x^2 - 3x + 1 and x^2 - x + 1:** the rule, the rule undone, the rule twice, and
  the turn of order six, each up to change of basis. (Known: Nagell; Lenstra and Niklasch. In GENESIS: T-ROOT.)
- **Three or more leave endless ones.** On n free letters take a > b = a f(a^-1 b) with f: x_1 -> x_2 -> ... -> x_n ->
  x_1^-1 x_2^(k+1) x_3^-k. Its polynomial is x^n + k(x^2 - x) - x + 1, for every k.
- **Every structure with two records looks like T_4 at parity,** and not conversely.

The map t does not fix the structure.

## 5. What two ties have in common

This began with an expectation that failed: `shared.py` expected ab and aaB together to give the 8. They reach
opposite things among the 8. Counted properly (`shared2.py`; the referee found the first four counts independently):

| both at once | things left |
|---|---|
| ab and aaB | 4 |
| ab and AAb | 8 |
| ab and aBAb | 4 |
| aaB and aBAb | 8 |
| aaB and AAb | 4 |

**So each pair of short roads tried here meets in T_4 and in nothing larger, with its sign or without it.** Going out
by ab and back by aaB turns the sign.

## 6. What this does to the start of GENESIS

- **SE1 is not removed.** For bundles over the once-punctured torus, "one world" and "first homology Z" are the same
  condition. Under GM3 that is SE1. One postulate can be exchanged for an equal one that speaks of comparison.
- **SE2 is not settled.** For structures of the form a > b = (1 - t) a + t b, reading from b's side sends t to 1 - t.
  With t^2 = t + 1, 1 - 1/t = 1/t^2: the rule undone, read from the other side, is the rule twice undone. This holds
  for that form only. It fails already on T_4's 8.
- **P-893 is kept.** Nothing is selected here.

## 7. What is still put in

The law of comparing; one world; two things to start from; one tie and nothing else; differences counted without
order, in finitely many whole numbers. This is a different start from GENESIS's, not a smaller one.

## 8. What follows

"Everything allowed" has two meanings here, and they part. **If all of T_4's ties must hold together, only T_4 is
left**, and no whole-number record survives. **If they stand side by side, two records are first but rare**, and any
weight for them has to come from a rule for adding. That rule is not in the comparison. So the next question is the
one A156 meets from the other end: does anything force how the roads are added? agy's QHC-8 has sums of this kind for
finite groups, and I would ask agy to say what it already knows before anyone computes.

0 of 19.
