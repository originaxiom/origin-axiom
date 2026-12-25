# K10: do the three waves on a rigid history couple differently? A plan, before any number is computed

*cld-fermat, 2026-12-25, on main at `be6d4c8e`. At the author's word. Data-free: nothing is compared with a measured value,
and no number of nature is computed. 0 of 19.*

## The question

B2080: if matter carries a direction, a closed curved history with no axis has three waves of one hand: the measure of distance
g, the same everywhere, and two bendings h1, h2, which are not. It ends: "No masses come out. A scalar that is constant gives
all three the same. One that is not would set them apart, and by numbers of the history; there is none on this line."
**Suppose one, of the least new kind: a scalar whose wave on the history is itself one of the ways in which the history can
change. Which strengths does each rigid history then give the three, and is anything left to turn?**

## What is put in, beyond the board

1. Matter carries a direction (B2076, B2080: a trade, charged there), and there is no axis.
2. A scalar whose wave is a change of the history as well. *There is none on the board.* Its place in the five is left aside here.
3. The coupling: of three rods-changes a, b, c the density e_ijk e_lmn a_il b_jm c_kn, the volume that three changes span
   together. It uses the forms' own product and nothing of a metric but the space's sense, which enters twice.

## By hand, before any run

Write a change as a = x g + h with h without trace. The density for a = b = c is 6 det a, and det(x g + h) = x^3 - x |h|^2 / 2 + det h. With V the
volume and the waves normed, y0 for g and (y1, y2) for the bendings, r r = y1 y1 + y2 y2,

> C = (1/sqrt V) [ y0^3 / (3 sqrt 3) - y0 r^2 / (2 sqrt 3) + c(y1, y2) ],   c = sqrt V x the integral of det(y1 h1 + y2 h2).

**So all that a history can say in this coupling is one form of degree three in two unknowns, c.** For three ticks, where C is x y z, c is
r^3 cos(3 angle) / (3 sqrt 6).

## Expected

1. The same first two terms on every history. A scalar along g gives strengths 2 : 1 : 1 on every one, whatever c is.
2. c = 0 on five ticks and on seven ticks: a symmetry turns the two bendings by a fifth and a seventh of a turn, and no form of degree
   three is kept. On L F L F L F, turned by a third, c = A r^3 cos(3 angle) with one number A.
3. On the others c is not 0 and has no symmetry but what the run's reversal gives.
4. *Directions that return themselves:* v with C(v, v, .) along v. There are finitely many, or a ring of them where c = 0. For c = 0 beside
   the one along g there is a ring with y0 y0 = 1/5, and there the strengths are 3 : 2 : 1.
5. Every strength is of order one: no history on the list gives a ratio beyond ten along such a direction, unless one strength is 0.

## Fails if

- c is not 0 on five or seven ticks beyond the error of the method, or the third-turn rule fails on L F L F L F;
- the two waves are not two, or their integrals do not settle as the order of the method goes up;
- a ratio beyond ten turns up: then expectation 5 is wrong, and that is the more interesting outcome.

## What would make it worth nothing

A scalar's direction v is a choice of two numbers. **If nothing picks v, there are two dials again,** and the history gives only a form. The
directions of point 4 are a way to have none; that a scalar should lie along one is a further choice.

## Explored before this page

The hand work above. No number has been computed. Main's `two_waves.py` (B2080) was read and will be used for the first computation;
the second is to be made by other code, blind to this page and to the first.
