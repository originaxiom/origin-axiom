# No third bending, and no inner way on an open history (the SM seat, 2026-12-27, 02:37 UTC)

*Out of sm2's answer to M75, section 3 (a209ad696): "what is missing for a proof: that tau is never nought". Expectations public before any run (NO_THIRD_BENDING_EXPECT.md, 19ffc84ed); I knew sm2's numbers. Pure mathematics, nothing in it could be laid beside anything measured. Nobody else has gone through it. 0 of 19. Programs and runs: `no_third_bending/`.*

**In short.**

1. **Open.** *On every history that comes back and stays open there is no inner way.* sm2 had this on 898 names, and a proof up to one number. The number is never nought, and the reason is short: round each edge only positive things are added.
2. **Closed.** *By the same reason a closed odd history has just two bendings without a sign and not a third,* where those things add up to something positive. **That is so on all 637 evenly curved ones up to thirteen moves** *(02:45 UTC; here stood 517, since I had asked more than the reason needs)*.
3. **With a sign there is no such reason.** None has a third, but the number comes as near to it as 0.016. *(12:44 UTC: not so where the number of L's is odd. There what has the sign is the algebraic twin of what has not, and the same reason does for both: TWINS.md.)*

## 1. Open

*In usual words.* M is a hyperbolic once-punctured torus bundle, orientable or not, F its fibre, V = R^{3,1}. **Theorem.** *The monodromy acts on the parabolic part of H^1(F; V), which is a plane, with eigenvalues lam and 1/lam or -1/lam, and lam > 1. So H^1(M; V) goes into H^1 of the end without loss: M is infinitesimally rigid in SO(4,1), relative to the end.*

*Proof.* (a) M is made of layers, one block with four corners for each move, and all blocks stand the right way round (Gueritaud 2006, with Futer). (b) *An inner way is one number b_i for each layer.* At the four corners of a block a way gives four heights, and the corners are four independent light rays; so in each block it is one vector of V. From block to block that vector can only change by a multiple of the wall's normal: the bending at the wall. If no wall bends, the way is none. (c) The half turn h changes the two triangles of a layer over. On the four ways of F its trace is nothing, for it has three places and trace 0 on V at each; on the two that the loop hears it is 1. So it is -1 on the inner ones, and the two triangles bend by b_i and -b_i. (d) Round an edge the bendings close: the sum of b_i sin f_i is nothing, with f_i the angle of the i-th triangle, from below, between 0 and pi. Count so that an edge which lives on keeps its sign. In each block one of the two edges beside is gone after the next one; its sign alone changes. So for each edge

> **b_last sin f_last = sum of the others, b_i sin f_i.**

(e) So what is positive stays positive, and two numbers fix all. By Perron and Frobenius one of the two eigenvalues is positive and greater in size than the other; their product is 1 or -1. QED

**The number itself.** w_i is the angle at the two crossing edges of block i. Between two F's one K stands still, and with s the sine of w/2 at the F's

> K_(r+1)/s_(r+1) = K_(r-1)/s_r + K_r x (sum over the moves between of 1 + cot(w_(i-1)/2) cot(w_i/2)).

| run | F | L F | L L F | L L L F | F F F | L F L F F |
|---|---|---|---|---|---|---|
| tau = lam - 1/lam | 2 | 4.8284 | 8.9119 | 14.6719 | 14 | 57.9957 |

The first three are sm2's. *From the group itself, without blocks,* the same on all 70 runs up to eight moves, to 2e-12; and h is -1 there to 4e-13. *With one F alone tau is at least 2, and just 2 for the tick:* between the F's the w's lie below the straight line, so the two end terms alone give 2/s. For more F's I have not proved a least.

## 2. Closed

*Steps (b) to (e) ask nothing of the end.* On a closed history the corners are one end of the ring's axis and its images. Not all blocks stand right there (on 88 of 637 they do). It is enough that the terms add up to something positive from one F to the next, or even only over a whole round, for a product of such steps is one as well *(02:45 UTC; at first I had asked it of every single term, which is so on 517)*. From F to F it is so on **631; the other six are five ticks with one row of three or more L's, and there it is so over a whole round,** also with rows of up to thirty (`sums.py`). Then:

> **Theorem.** *The ways on which h is -1 leave nothing that the turn done twice keeps. The others are two. By the two special points the turn has trace 2 on the bendings. So there are just two, h leaves both alone, and the turn too.*

*How far off:* a third bending needs a trace of 2 for the turn done twice, and the least there is, on all 637, is 1631 (five ticks). Of runs at random with 14 to 32 moves 91 of 93 have every single term positive. *Without blocks, from the matrices followed from open to closed:* on four histories the turn has 1, 1 and two more, for five ticks 40.39 and -0.0248, whose squares add up to 1631.0.

## 3. With a sign

An edge whose loop has the sign closes with cosines instead of sines, and the sum can go either way. *(For an odd number of L's there is a reason since 12:44 UTC, TWINS.md.)* *Counted:* on 692 cases of open odd runs and on the 626 of closed ones up to thirteen moves the number is never nought. **But nothing forbids it:** the least is 0.014 and 0.016 (F F F F L F F L F L L L, sign 01, closed; checked with more digits). Along a row, one F and many L's with a sign, it falls with the cube of the row's length.

## 4. What it is good for

- *Line 8 of the argument, and M75:* what stays open has one family, and no inner way adds to it. That is a theorem now without a sign.
- *"Where a history leaves a pair of both hands beside them nothing keeps it light"* (docs/THE_ARGUMENT.md). For u, d, e and the neutral ones no evenly curved history up to thirteen moves leaves one, and the reason is the one above. For Q and L it is counted. *And where the number of section 3 is small, there is such a pair that is nearly light.* Which history that is, is an address.
- *Of my own:* the one page on what gives mass said "that its bendings are two I have only counted". Marked there.

## 5. Known

Scannell has bendings of the Fibonacci manifolds, which are n ticks done twice and closed (Pacific J. Math. 194, 2000); section 2 says that every closed odd history has two. That there is no inner way is his for the knots with two bridges (2002). Francaviglia and Porti (arXiv 0712.1539, Theorem 1.3): where there is none, almost all closings are rigid in SO(4,1). *With section 1 that holds for every once-punctured torus bundle; and the closings that we use are among the exceptions, each of them.* Heusener and Porti (0908.2863) and Daly (2411.04431) ask the neighbouring question for PGL(4) and have it for many bundles, not for all. *The theorem of section 1 I have not found, in four searches and those three papers. That is no proof that it is new.*

## 6. Against it

1. (a) is taken from a book of others, and all of section 1 hangs on it.
2. Section 2 is no theorem for all closed histories. That the sums are positive is read off the angles of each history, and those are numbers from a program; the nearest to nought among the 631 is 0.018, and they are known to many more places than that. For longer runs somebody would have to show it.
3. The signs in (d) I have by drawing one block and by the numbers; the numbers would not agree if they were wrong.
