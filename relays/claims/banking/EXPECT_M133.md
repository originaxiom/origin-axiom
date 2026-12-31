# What I expect of M133: B2149, just two bendings (hostile)

*Before any program and any search. No data. **Exposure:** I have read B2149's page whole, B2080's, and section 9 of B2076; not the SM seat's report, nor any program or output of the seat's or main's. What follows is by hand, from the page alone. 0 of 19.*

## The statement by itself

**It is false as it is written, on the plainest room.** "Every evenly curved closed odd history": the run of one tick closes to the round three-sphere (B2080, table; B2076, section 9), which is as evenly curved as a room can be, and there stand four of the one hand and one of the other. By hand: on the round sphere the law's square on spin 3/2 is nought just on the four directions themselves; the turn has 1, -1, -1, -1 on them, so three and one; with the size four and one. *Net it is three, and "none of the other" fails.* The statement must say: curved like a saddle. The proof does need it (the sum over t - 1 classes is empty at t = 1, and the four empty ones are not empty on a sphere).

## Section 1, step by step

1. **All but one of the places leave nothing where it is.** I expect it to hold, but the page's reason is said too shortly. Mine: send the group to the t classes of whole pairs modulo (run - 1). There are t of them, since det(run - 1) = - t. The two special points are told by T and T l, l the loop round the opening; l goes to nought, so both lie in the class nought. The t places lie one in each class (each still point of the run on the torus counts - 1, the opening nothing). So t - 1 places are in no class with a special point; and whatever turns space over and leaves a place where it is belongs to a special point. No edge-like motions, since the room is closed. *Hence shift with mirror, 2 cosh l.*
2. **The rim.** Holds. T and T l are two turns about two points of one line, so l is a bare shift, with no turning about it, and leaves two directions; T has - 1 on those and l goes to its inverse, - 1 again: together + 1. All two are seen, as the records leave no direction alone.
3. **The determinant.** 1 on the eight, - 1 on the four, 1 on the rim: - 1. Holds.
4. **The end.** Holds: the number of bendings is even (net two), two at least, four at most.

*So section 1 holds for every such room curved like a saddle.* **It is wider than it says:** with the half-turn put into the run (trace - t) the same steps give N = 2 - the sum of 2 cosh l over t - 1 classes, below nought. I expect the same two.

## What I expect not to hold: a sentence of sections 2 and 4

The page says: four only if N(c) = 0, enough as well at a sign; and N(c) is just nought at kept phases of order four and eight on nine runs, *and all the same there is no pair.* **By hand these cannot both be.** With a kept phase the determinant on the last two is - 1 still, so they carry m and - 1/m; if N(c) = 0 these are 1 and - 1; then one bending of the other hand stands; and as there are always two more of the one hand (Theorem 3 with the phase, l having no phase), there are three and one. **So N(c) = 0 is the same as a pair, at every phase that the run keeps.** Either the seat's number is not nought there, or its phases are not kept, or there is a pair, or I am wrong in a step. I lay three to one that the step is right and that the noughts are of another kind (phases for which the number is not this one). *This is the thing to be found out.*

## What will be computed

Rooms by my own solver of M35 (no SnapPy), sharpened to forty digits or so: the eight numbers, the trace, the rim, the determinant, the lengths class by class, for some ten runs, forwards; the same with kept phases on rows 1, 1, 1, 2, k and 1, 1, 2, 2, k; the sphere by exact numbers. **I am wrong if** a place outside the class nought has a trace of 2 or below; if the rim is changed; if N(c) is nought at a kept phase and two bendings stand. *Control: the turn without its sign on the eye, or a room not closed.*

## In books

That such rooms have bendings: Scannell, Kapovich, known to me by name. That the turn over with still points forces them, and that it is just two: I do not know it from books and expect not to find it. I will look, after this is pushed.

## Added after the first run (2026-12-31), before the second

*The first run (nine rooms, 270 phases) is in. Section 1 holds on all. My three to one is lost: N(c) is nought at kept phases of order four and eight and two bendings stand. My slip: the run need not be split on the eight numbers; a bending can be hooked onto an empty one.*

**Laid down now, for what follows:** the nine runs of P-1011 end where the table ends (a trace of 60) and nowhere else. So N(c) is just nought at a phase of order four on 1, 1, 1, 2, k for k = 7 and 8 (traces 64, 72) and on 1, 1, 2, 2, k for k = 5 and 6 (72, 84). Four to one. *And no pair at any of them,* nine to one.
