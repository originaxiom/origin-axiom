# The longer way (the SM seat, 2026-12-26, 11:31 UTC)

*What do the two other u-kinds get? It goes on from WHAT_GIVES_MASS_ON_ONE_PAGE.md, "Where to hit it", number 1. What I expected was committed before any run (THE_LONGER_WAY_EXPECT.md, ab443f172, 11:23 UTC; GitHub did not let this seat in then, so it was public later). It came out as expected. Thought, not banked; nobody else has gone through it. No size is asked for, only the power of the value at which something first comes; nothing is laid beside a measured number. 0 of 19.*

**In short.** Take the law without differences, an evenly curved history, matter with an own spin and a direction, and what heavy waves bring. **Then the three u-kinds are told apart by when they get a mass: one with the first power of the value, one with the fifth, and one never.** The d- and e-kinds all have theirs with the first.

*The words.* V is what the law makes of the value; it leads from the own spin 1/2 to the 3/2 and back, and nowhere else. D' is the inverse of the motion on heavy waves. The table is V, then V D' V* D' V, and so on: only odd powers.

## 1. One never

**Theorem 1.** *By this law and through heavy waves at most two u-kinds have a mass, to every power.* *Proof.* Give the 1/2 the charge +1, the 3/2 the charge -1, the value none. The motion and V keep it. Of the light waves of Q one has +1 (the closed step) and two have -1 (the bendings with the sign); of those of u one has +1 (the size) and two have -1 (the bendings without). A mass joins +1 to -1. So the closed step finds one partner in two bendings, and the size finds one in two others. One bending on each side is left. QED

So the table falls into two: the closed step with the bendings without the sign, and the size with those that have it. The first has its mass with the first power.

## 2. The second not with the third

**Theorem 2.** *With the third power the size gets nothing.* *Proof.* V makes of the size the closed step w, as a direction on the 3/2. There the square of the motion is 3 on it (2 for its differences, and 1), so D' gives a third of its first difference, and that is of a bending's kind. V* joins it with w again: what comes is the change of the square of w. D' makes of this the square itself, a number at each place. V joins a number to a direction on the 3/2 and never to a bending. *So it is nothing, and at every place.* QED (`longer_way.py`: at 9000 places nothing above 2e-17; the change of the square to 1e-5.)

## 3. With the fifth

Nothing forbids it. Two heavy waves have to be found on the whole history, and by hand I cannot. `longer_way.py` solves for them on the cell, with polynomials and what the faces ask for.

| run | the size with the two bendings, at the fifth power, over the size of the last heavy wave |
|---|---|
| L F F F F F | **0.481**, from sampling 0.006; the same at degree 14 and 16 |
| L L F F L F F F | **0.34**, from sampling 0.01, at degree 15; the solver's own error is about 0.04 there |
| L F L F L F | must be nothing: 0.071, 0.040 and 0.017 at degree 10, 13 and 18, going down as the waves close better |

*The last is the cross-check.* A motion by a third of the way round leaves the closed step and turns both pairs of bendings by a third of a circle (`longer_way_symmetry.py`, from the group). So nothing can be left there, at any power.

*How far the solver goes.* On a case that is known it is right to 1e-3. At the fifth power its own error is a few times what is left open when the waves are closed: 0.04 at 1e-2, 0.02 at 7e-3, and less than 0.01 in the first row.

## 4. What it says

- *This law tells all three u-kinds apart, and with no number:* first, fifth, never. It does not tell the d- or the e-kinds apart in this way.
- **"Never" is only for this law, and for heavy waves.** What goes round the history through the five-bars breaks the charge, and so does a law with differences, which can also bring something at the third power. Then all three have a mass. I have not computed it. *(14:05 UTC, 12-27: a part of it is known now. When the force alone goes round the charge is kept, one still has none, and the second gets its mass with the first power of the value, times a strength: THE_THREE_U_KINDS.md.)*
- On three ticks the same charge holds, so one never gets anything there either. But the size and the closed step both get theirs with the first power, and the same: 0, m, m. (`longer_way_symmetry.py`, last lines.) *So it is the bending of the history that holds the second back, from the first power to the fifth.*
- It gives no reason for the three.
- *Whether the world has such steps is a question of sizes.* It waits, and I have not looked.

## 5. What it corrects

In IT_DOES_NOT_STAND_STILL.md, section 5, and on the one page I had written that the two others get theirs with the third power. By the law without differences one gets it with the fifth and the other never. Marked there.
