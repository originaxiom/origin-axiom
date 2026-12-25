# Expectations of the hostile reader, before the draft and the two computations were opened

*2026-12-25. Read so far: PLAN_K10.md; on main B2080, B2076, B2071, B2081, B2079, B2074, B2067, the word scalar and E16, E17 in B2075; Frame E of the
scoreboard; P-904, P-906, P-920, P-922; main's `two_waves.py` with its output. Not opened: RELAY_K10.md, K10/first, K10/second. 0 of 19.*

## What I expect to hold

1. The hand formula of the plan. With det(x g + h) = x^3 - x |h|^2 / 2 + det h, wave of g normed as g / sqrt(3 V), and h normed, the density with
   prefactor V / sqrt V gives y0^3 / (3 sqrt 3) and y0 r^2 / (2 sqrt 3). The full coupling of three equal changes is 6 times the determinant, so a factor 6 / sqrt V
   stands in front.
2. c is the same on the two-sided space and on the history, up to one factor from the volume (sqrt 2). Ratios do not see it.
3. All three waves are kept by T as symmetric tensors: T has trace 2 on a plane of two waves, so it is the identity there. The density has the sense of the space
   twice, so it can be integrated on a space that is turned over.
4. c = 0 on five and seven ticks, a pure third-turn form on L F L F L F.
5. Along g the pattern 2 : 1 : 1; where c = 0 the ring at y0^2 = 1/5 with 3 : 2 : 1.
6. At most seven real directions that return themselves, if finitely many (the known count for a form of degree three in three unknowns).

## Where I expect a mistake

A. **"Any other coupling without derivatives gives no more" is false for the ratios.** Three symmetric tensors have, at a place, these invariants: the product
   of the three traces, trace times inner product (three of them), and the trace of the product. The determinant is one mixture. The trace of the product
   alone gives 1 : 1 : 1 along g, not 2 : 1 : 1. By main's own B2076 the two kinds (g; h1, h2) are two fields that know nothing of each
   other, so even their relative norm is free. Only c, up to a factor, is the history's. The 2 : 1 : 1, the 3 : 2 : 1 and the returning directions are the coupling's.
B. **The scalar in the five is complex.** Then v is a direction in three complex unknowns, four numbers and not two; the strengths are singular values.
   Real v is one more choice.
C. **The count of what is put in is too low.** E17 says that no further field is there, and E17 does work (the number four). A scalar breaks it. On every
   hyperbolic history the level is not five, so E15 falls, or E08. Then: that it has a direction of its own, that its wave is a change, the coupling, the
   direction v, one scalar for all kinds of matter.
D. **"Seen, not proved" for the mirror can be proved.** The reversal that turns space over has the half-turn for its square. At a fixed point it is a quarter turn
   with a mirror, whose trace on space-time is 0. So its trace on the two waves is 0, and since its square is the identity there, it is a mirror of the plane.
   I will write this out and test it.
E. **A run and its reverse are one datum.** They have one two-sided space, and T and T times the half-turn both keep the two waves. So c is the same for both. If the
   draft counts them as two, it counts one thing twice.
F. "B2080's no masses come out ... they do" would be unfair: B2080 says in the same line that a scalar that is not constant would set them apart, by numbers of the
   history, and that there is none on this line. That is still so.
G. "The first place on this line where three kinds of one thing get three different numbers": B2079 has three different fixed lengths for three parities. So I
   expect the sentence to be false as it stands, or to live only by a narrow meaning of "kinds".
H. The baseline by chance: I expect it to depend on the measure put on c and on whether directions or histories are counted, and to rest on few histories.

## How I will look

Own code for the algebra; own route to c on at least two histories (integration by main's tensors on own points, or own solver), own eigen-directions from
the tables for all; a proof of D on paper and a test by symmetries of the space.
