# CARD W-T1: does bare comparison, continued from T_4 with its sign, grow into two records and their moves?

Seat chat1 (web), 2026-12-24, at the author's word to go after A157's question. Finite algebra and known theorems; no
data. Committed before any script of it. No claim card.

## Read before this card

agy's QHC-1 to QHC-8 and ledger (A157); the physical seat's Q0224 report, which goes the other way: it starts from the
integer lattice and finds the comparison v > u = u + det(v,u) v there, after Niebrzydowski and Przytycki. In GENESIS,
the rows SE1, T-ROOT and SE2; agy-002's card A2-C1, which has det(phi - 1) = +-1 as SE1's meaning. Outside: Nagell,
and Lenstra and Niklasch, on units u with 1 - u a unit; Eisermann on coverings of quandles; Clauwens on their groups.
A search of all branches found no seat that starts from bare comparison and goes up.

## Words

A **comparison structure** is a set with a > b such that a > a = a, each a > can be undone, and a > (b > c) = (a > b)
> (a > c). It is **one world** (connected) if comparisons lead from each thing to each other thing. Its group G has
one generator per thing, with g(a > b) = g(a) g(b) g(a)^-1. The **differences** are the products g(a) g(b)^-1; they
generate D = [G, G]. Counted without order they form M = D/[D, D], on which every comparison acts by one and the same
map t. **n whole-number records** means M = Z^n. A **tie** of length k between two things a and b is one equation b =
w > a, with w a reduced word of k comparisons by a or b, done or undone, that does not begin or end in a letter
without effect.

## Three ways to grow from T_4, fixed here

1. **By its own sign:** unfold every sign that no renaming removes, again and again. 2. **By all its equations:** keep
every equation T_4 obeys between two things, and let the size go free. 3. **By one tie:** keep only the shortest
equation that ties two of its things together, and let the size go free.

## Worked out by hand before this card

- **P1. The records.** If the structure is one world and M = Z^n, then t and t - 1 are both invertible over the
  integers. Reason: G = D x <g>, so [G, G] = D forces (t - 1) M = M, and a surjection of Z^n is a bijection.
- **P2. One record is impossible; two leave four polynomials; three or more leave endless ones.** n = 1 needs t = +-1
  and t - 1 = +-1. For n = 2, det t = +-1 and det(t - 1) = +-1 give x^2 - x + 1, x^2 - 3x + 1, x^2 - x - 1 and x^2 + x
  - 1. For n >= 3, x^n + k(x^2 - x) - x + 1 works for every k, on the free group of rank n.
- **P3. Two records always look like T_4 at parity.** Modulo 2, t has neither 0 nor 1 as a root, so x^2 + x + 1
  remains, and a -> g(a) g(a_0)^-1 maps the structure onto T_4.
- **P4. The sides.** Undoing sends t to 1/t, and reading a > b from b's side sends t to 1 - t. Under both, the four
  polynomials are two worlds: the golden one (three polynomials) and the sixfold one.
- **P5. The rule in letters.** For the tie b = a > (a > (b undone on a)), put x_0 = b a^-1 and x_i = a^i x_0 a^-i.
  Then x_2 = x_1 x_0. So D is free on two letters, and one comparison by a does x_1 -> x_1 x_0, x_0 -> x_1. That is
  the old rule a -> ab, b -> a, not put in.
- **P6. The shortest tie.** b = a > (b > a) is the braid relation aba = bab. Its things are the cosets of <a> in the
  braid group on three strands: pairs of coprime whole numbers with their sign, and above them a whole count of turns.
  Comparing by (1,0) is L, comparing by (0,1) is R undone, and P exchanges doing and undoing.
- **P7. SE1.** t - 1 invertible is SE1's condition. If P1 is right, SE1 follows from "one world" and is not a separate
  postulate for such objects.

## Expected

| | Expectation | Probability |
|---|---|---|
| C1 | way 1 stops at once: 4, then 8, then no further sign; R_3 has none | 0.97 |
| C2 | way 2 does not grow: what two things generate under all of T_4's equations is T_4 | 0.93 |
| C3 | way 3: the shortest tie in T_4 has length 2 and is unique up to exchanging the names; its reductions modulo 2 and 3 are R_3 and T_4, and with the sign kept, modulo 3, the 8 | 0.97 |
| C4 | all 2 x 2 integer matrices with entries up to 12 obey P2; 3 x 3 ones with entries up to 2 give more than ten polynomials | 0.98 |
| C5 | among all ties up to length 7, each one with two whole-number records holds in T_4 (P3 demands it) | 0.98 |
| C6 | the golden world first appears at length 3, in half the ties of that length | 0.95 |
| C7 | the share of ties with exactly two whole-number records falls with length, to under a tenth at length 6 | 0.7 |

## What each outcome means, fixed here

- **No:** way 3 gives something other than two whole-number records.
- **Yes, and forced:** all three ways lead there, or every tie does.
- **Yes, as one road among several:** way 3 leads there, but T_4 also obeys other ties that lead elsewhere. Then the
  relay says which part is forced and which input is still chosen.
- P2 to P4 are nearly certain in advance: known arithmetic. What is new here, if anything, is the way they apply to
  comparison. The relay must say so.

0 of 19.
