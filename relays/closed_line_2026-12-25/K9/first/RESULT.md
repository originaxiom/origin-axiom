# K9, first computation: five does not need the history's own level

*cld-fermat, 2026-12-25. Expectations in `PLAN_K9.md`, committed first. The second computation is made blind to this one.
Data-free. 0 of 19.*

## The claim

With nothing else there and no field along the history:

1. **The run's own motion of its own places can stand in four dimensions exactly from seventeen places on.** At five and at
   thirteen it cannot, whatever root of one goes with it.
2. **Of all whole numbers N, not only of the levels of histories, five is the only one for which matter of N things stands
   in exactly one number of further dimensions, and it is four; and the only one for which exactly one field stands along a
   history with no axis in four dimensions, and it is none.**
3. Matter of five things stands, one whole generation of one hand and nothing else, on each of K7's nine rigid spaces, whose
   own levels are 325 to 4901.

*[Corrected the same day, after the hostile reading.]* In claim 1: the motion has order four, so it stands from seventeen on **only on axes
of even order**; and that it cannot stand at five is main's (B2065, section 1; B2074, section 3). In claims 2 and 3, "field" means a
flat field **along the run only**: on the two records others stand beside it, on every history but the tick, so "nothing else" in
claim 3 is too much. `RELAY_K9.md` has the statements as they should read.

## Words

As in the plan. T has the numbers t_i on the things, product 1, T^(2n) = 1. A state S, an even set of things, has
z_S = the product of its t_i, and one wave of the one hand if z_S = 1, of the other if z_S = -1, no net hand else. x_i are the
charges, with sum 0. *Stands:* the parts of degree D/2 + 1, D/2 - 1, ... of the sum of hand times e^(charge) vanish, and a
charged state has a hand. Local anomalies only; matter there once.

## The formula

The hand of z is the mean of z^m over the odd m below 2n. The sum over the even sets is half of a product with + and one with
-. So

> A(x) = (1/2n) x the sum over odd m of [ prod (1 + t_i^m e^(x_i)) + prod (1 - t_i^m e^(x_i)) ].

A factor 1 + t e^x vanishes at x = 0 just if t = -1. So the first product begins in a degree as high as the number of i with
t_i^m = -1, the second as the number with t_i^m = 1.

## Proofs

**Claim 2, no field.** A = 2^(N-1) [ prod cosh(x_i/2) + prod sinh(x_i/2) ] (B2075). The first product has even degrees only, each
with one sign throughout, so no part of it vanishes. So D/2 + 1 is odd: D is a multiple of four. The second begins in degree
N, with x_1 ... x_N / 2^N, and has the degrees N, N + 2, ... only. *N even:* no odd degree, nothing vanishes wrongly, and every multiple
of four stands (for N = 2 nothing is charged). *N odd:* the odd degrees up to D/2 + 1 vanish just if D/2 + 1 is at most N - 2: D
is at most 2 N - 6, as B2075 has it. The multiples of four up to 2 N - 6 are none for N = 1 and 3, one for N = 5, and two or more from N = 7 on. So
exactly one happens at N = 5 alone. QED *(This is all in B2075's theorem, which speaks of every N. It is drawn there for odd
N and then for the levels of histories; here it is drawn for every whole number, and then no list of levels is needed.)*

**Claim 2, fields.** With no axis T T = 1 and T has k minus signs, k even. A is, up to signs, 2^(N-1) times
[ prod sinh over the k, cosh over the others ] + [ cosh over the k, sinh over the N - k others ]. In four dimensions the parts of
degree three and one are asked. The first has even degrees only. The second begins in degree N - k and has the parity of N - k. *N
even:* nothing odd, every k stands. *N odd:* it stands just if N - k is at least 5: k = 0, 2, ..., N - 5. For N = 5 that is k = 0 and nothing
else; for N = 3 nothing; from N = 7 on two or more; for even N from 4 on three or more. QED

**Claim 1.** r r = -1 modulo N, N odd, so j to r j leaves 0 and moves every other place in a ring of four. With c = (N - 1)/4 rings
the numbers of the motion are 1, c + 1 times, and i, -1, -i, c times each. Its determinant is (-1)^c. Take for the root the sign itself: T
has 1 and -1 at c + 1 and c places, or the other way round, and so has its cube. So both products, for m = 1 and m = 3, begin in degree c
at the least. *From N = 17 on c is four or more, and A has no part of degree three or less: it stands.* Something charged has a
hand (two places with the same sign, their product is 1). *For N = 5 and 13* c is 1 and 3, and all N roots were tried: the part
of degree three (or one) has a value that is not 0 modulo a prime, so it is not 0. QED

**Claim 3.** B2071's theorem for the five makes no use of the level, and its one wave needs only that the trace is not 0. The script goes
through the three fields that close on each of the nine.

## What to be careful with

- *What stands from seventeen on is no generation of one hand.* A begins in degree four, so the bare number of hands is 0 as
  well: as many waves of the one as of the other.
- *Claim 1 is about moving the places.* The run can also act on functions of the five by its Weil representation; B2074 has that
  another way, and it was not looked at here.
- Even N has matter that is its own opposite, state for state.

## Decisive

`decisive.py` (`b1e5ec4aa2ea5b7d`, output `ae83c76130ec87c6`), the standard library, under a second: N to 16 without a level, own levels to
41, D to 2 N + 6. `control.py` (`5aee66ce6496971a`) plants the hand wrong and exits 1.
