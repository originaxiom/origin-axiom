# Once round: one family that stands still, and a swing in two phases (the SM seat, 2026-12-27, 03:15 UTC)

*Out of NO_THIRD_BENDING.md. Expectations public before any run (ONCE_ROUND_EXPECT.md, 634ef473d); they came out, but more slowly than it reads there. Thought, not banked; nobody else has gone through it. In the histories' own numbers, **laid beside nothing, and I do not say how any of it looks.** 0 of 19. Programs, data and runs: `once_round/`.*

**In short.** *A history closes on a ring. To go round that ring once is to go through the history done twice.*

1. **What a family is.** On every closed odd history without a third bending, of the three families of each kind one does not swing round the ring at all, and the two others are one swing in its two phases, like cosine and sine. *m = 0, 1, -1: the three values that a direction has about the ring.*
2. **Long histories forget which one they are.** The number that joins the two swings of the two kinds goes to one and the same form for all, *a quarter turn, pi over the square of the ring's length.* So the two families draw together, and whatever tells them apart falls behind.
3. **But late.** At random it takes some hundred moves. *Up to about fifty what is a history's own is as large as what is common.* There the address stays.

## 1. The two directions across the ring

**Theorem.** *Let a closed odd history have no third bending. Then to each direction across its closing ring there belongs just one bending, the one that begins to turn the ring out of space about that direction; and there are no others. With a sign that the turn keeps the same, if there is no third there either, and the plane across is the same one.*

*Proof.* The ways round of the surface with space-time for coefficients are four. Two of them the ring's loop does not hear, and the half turn h is -1 on them; a history without a third bending leaves none of these. The two others go one to one into what the loop can carry: what its motion leaves alone (or, the same, what is not one of its changes). The turn T sends the ring backwards and turns space over, so the ring does not turn, and its motion leaves the plane across alone. That is two. QED

*What it says.* The angle about the ring is the place in the history, since the loop that is closed off runs through all moves of the run done twice. Opposite directions are the same move, one run later. **So the two bendings are one swing round the history; after the run done once each stands opposite.** The size is the same everywhere. For Q and L the closed step takes the place of the size, and it does not swing either. *So all six kinds have the same three: 0, 1, -1.* A bending of Q and a bending of d can be told to be "the same" one, by the ring.

## 2. Near the ring

With r the distance from the ring, f the angle, x the way along, h the ring's length. *Each of these solves the law of its kind there without a rest; a wave of a history is one of them and something beside that dies towards the ring:*

- the closed step with a sign: dx/h;
- the bending for the direction f_0: cos(f - f_0)/(h cosh^2 r) in the place (r, x), -sin(f - f_0)/(h cosh r) in the place (f, x), nothing else;
- all three are spread evenly over the depth: their squares add up to (2 pi/h) log cosh r, and a constant;
- *the step and a bending of each kind join to* pi/(h h) *times the sine of the angle between the two directions.* m is kept: 1 goes with -1.

What comes from outside the ring's neighbourhood knows the moves one by one.

## 3. The number C, from the group alone

C joins the closed step with the two bendings of the one kind and the two of the other. It is a product of classes, so it needs no waves; each wave is measured by what it does to the ring. *The program finds the same C wherever a run is begun* (eighteen beginnings of two runs).

**A word done over and over:** ticks alone, F L, F L L L, F F F L, F F F L L. There C h h/pi is a pure quarter turn, and it goes to 1:

| | nearest | further |
|---|---|---|
| ticks alone | 0.8047 (9 moves) | 0.9904 (45 moves) |
| F L | 1.3534 (6) | 1.0002 (42) |
| F L L L | 1.2338 (12) | 1.0073 (52) |
| F F F L | 0.5748 (12) | 0.9311 (44) |
| F F F L L | 4.5195 (15) | 0.6945 (45), on its way |

What is left over falls with the square of the ring's length. *For ticks alone it is, at no length, -1/24 of pi, to eight digits (-0.04166667). I do not know why.*

**At random** (228 runs, middle values):

| moves | 12 | 17 | 24 | 34 | 46 | 60 | 100 | 170 | 280 |
|---|---|---|---|---|---|---|---|---|---|
| what is left over, over the ring's part | 1.6 | 2.6 | 1.9 | 1.6 | 1.1 | 1.6 | 0.69 | 0.37 | 0.31 |
| the lesser of the two weights over the greater | 0.27 | 0.25 | 0.19 | 0.37 | 0.28 | 0.34 | 0.37 | 0.54 | 0.72 |

The ring's length times the moves is about 33 at every length. The ring's part grows with the square of the moves, the rest with the moves. *Up to some fifty the two are alike.*

## 4. What would follow for the tables, by hand and not run

If the ring is short the waves of the step and of all four bendings go to its neighbourhood, for an open history has none of them (NO_THIRD_BENDING.md, and sm2's theorem 3 of M75). *Slowly, though (added 03:46 UTC):* the ring's neighbourhood holds the moves times a logarithm, the rest just the moves, so what stays outside falls only like one over the logarithm, and at 280 moves it may still be a quarter. The numbers below carry that error in their size. *That the two families weigh the same does not hang on it:* what is outside sees the two phases alike, but for the root of the moves. Then, each wave weighing one:

- closed step with the size: 1 over the root of the volume;
- the bendings of the two kinds: one number for both, h^(-1/2) (log)^(-3/2)/(2 root(2 pi)), the log being that of the depth;
- the closed step with a bending: nothing, since m is kept.

*So on long histories two families weigh the same, the third less, and nothing joins them.* What u gets at once is of the last kind, so it goes to nothing as well. **This is a form and not a size, and it is the form of all long histories, whatever their moves.**

## 5. What it says to the wall

*An address is needed only where histories are short.* If each history counts once, nearly all are long, and then all say nearly one thing. If something keeps histories short (HAS_COST_A_FLOOR.md), each keeps its own numbers. **So "which history?" splits in two: long or short comes first, and only for the short ones is there a "which".**

## 6. Against it

1. Section 1 for the kinds with a sign hangs on a count (no third bending with a sign, on 626 cases). *(12:44 UTC: for an odd number of L's there is a reason, TWINS.md.)*
2. Section 4 is by hand. That the waves go to the ring I have not computed on a long history.
3. "At random" is each move L or F with the same chance. Long rows make other short loops, and with many of them the ring is not the only place.
4. *On the way:* for one of the two records I had first taken the wrong product. On some runs it closed all the same, by luck, and gave the right number; on others it did not close, and that showed it.
