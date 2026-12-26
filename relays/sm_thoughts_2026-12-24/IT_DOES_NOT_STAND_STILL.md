# It does not stand still (the SM seat, 2026-12-26, 09:10 UTC)

*It goes on from section 5, number 4, of IN_EQUAL_PAIRS.md. What I expected was public before any run (IT_DOES_NOT_STAND_STILL_EXPECT.md, 20ae0b899); what of it was wrong is in section 6. Thought, not banked; nobody else has gone through it. Programs: `at_a_place.py`, `closed_steps.py`, `one_alone.py`. No size is asked for, and nothing is laid beside a measured number. 0 of 19.*

**In short.** What gives mass is one letter with a direction, on an evenly curved history. There nothing with a direction can stand still. Its lightest wave is *the closed step that carries the sign,* and there is exactly one, on every closed odd history that has room for a sign. So there is one doublet, and it is lighter than its coloured partner by itself. **To first order it gives a mass to exactly one u-kind, and to all three d- and e-kinds.** Three plain copies in the place of a direction would give two, and an own spin 5/2 none. *So on a curved history a direction is something else than three copies, and it singles one family out.*

## 1. One doublet

**Theorem 1.** *On every closed odd history, each sign on the records that the turn keeps has exactly one closed step.* *Proof.* A step with a sign is fixed by what it adds along the two records. One way of adding is nothing but another place for the zero, so there is one at the most. The turn has two points and sees the sign alike at both. (The run M goes from one point to the other. What lies between them is (M - 1) of something, and M keeps the sign.) So its trace on the closed steps, counted over all degrees, is 2 or -2, and half of that falls to the steps themselves: their number is odd. QED (`closed_steps.py`: all 705 such signs of all runs up to 13 moves, from the words alone.)

**Theorem 2.** *On a history of curvature -1 the lightest waves of a field with a direction are its closed steps, and their cost is 2.* *Proof.* For a step, the square of the difference is the square of d and d* together, and 2 more. QED

So one letter with a direction has the doublet as its lightest wave. The coloured letters have no sign, and there is no closed step without one; so the partner costs more. *Nothing has to be put in for that.*

## 2. The waves of matter

An own spin with a direction beside is an own spin 1/2 and an own spin 3/2.

**Theorem 3.** *On a history of curvature -1 the light waves of the 3/2 are bendings only, with the sign and without. Those of the 1/2 are: without the sign the size, which is the same everywhere; with the sign the closed step.* *Proof.* The motion done twice is a square and a number: for the 3/2 the number is +1 on waves of whole spin 1, which are therefore never light, and -3 on those of whole spin 2. For the 1/2 it is 0 on spin 0, light only if it is the same everywhere, which a sign forbids, and -2 on spin 1. QED

| | u: no sign | Q: the sign |
|---|---|---|
| own spin 1/2 | the size | **the closed step** |
| own spin 3/2 | two bendings | two bendings |

On three ticks, which are flat, the first number is 0 too. There the 3/2 keeps a wave of spin 1, and that is why two u-kinds got a mass there and not one.

## 3. One u-kind

**Theorem 4.** *Let the law hear no turn of space and none of the label, and have no term with a difference. Then a five with a direction gives a mass to one u-kind at the most, to first order in its value, whatever shape its value takes along the history, and with terms of the law at the two points as well.* *Proof.* Matter anticommutes. So a five with one direction can join only the 1/2 to the 3/2, in one way (IN_EQUAL_PAIRS.md, section 2). At a place that leaves two pairs. The closed step, a bending and a direction can be joined. A bending, the size and a direction cannot, since two directions of the bending would have to be taken up by one. So all masses of the u-kinds stand in the one row of the closed step. QED

*In one line:* Q's wave cannot be the size, for that carries no sign. It is the closed step instead, and nothing else can take up what gives mass.

The d- and e-kinds join a ten with a five-bar, and there all four ways are open. All three have masses, and d and e need not have the same.

## 4. On histories

`one_alone.py` finds the even shape from the run, the cell around one of the two points, the closed step and the bendings as waves on it, and makes the tables for a law drawn at random.

| run | trace | signs that the turn keeps | closed steps without a sign, with it | bendings without, with | u-, d-, e-kinds with a mass |
|---|---|---|---|---|---|
| L F L F F F F | 24 | three | 0, 1 | 2, 2 | 1, 3, 3 for each sign |
| L L F L L F L F | 26 | one | 0, 1 | 2, 2 | 1, 3, 3 |
| L L F F L F F F | 30 | one | 0, 1 | 2, 2 | 1, 3, 3 |
| L L F L F F F F | 32 | one | 0, 1 | 2, 2 | 1, 3, 3 |
| L F L F L F F F | 36 | one | 0, 1 | 2, 2 | 1, 3, 3 |
| L F F F F F | 16 | one | 0, 1 | 2, 2 | 1, 3, 3 |
| L L L F L F L F | 24 | one | 0, 1 | 2, 2 | 1, 3, 3 |
| L L F F F F L F | 32 | one | 0, 1 | 2, 2 | 1, 3, 3 |
| L F L F L F | 14 | one | 0, 1 | 2, 2 | **0**, 3, 3 |

*(The rows of L F F F F F, L L L F L F L F and L L F F F F L F added 10:29 UTC. They come from a search through all 30 runs of up to eight moves with an even trace. It found a shape for nine of them, which are eight spaces, since L L F F F F L F is L L F L F F F F read backwards. For the others it found none in its time, and that says nothing about them.)* How strongly the closed step is joined to the bendings differs: on L L L F L F L F by 0.080, with 0.003 from sampling, and on L L F L F F F F by 0.81.

**The last row of the table is a shorter run done three times.** The shorter run turns the two bendings into one another by a third (B2084, theorem 2) and leaves the closed step as it is, so what they make together is nothing. *That is so for every history that is a shorter run done three times or more, if the shorter run keeps the sign.*

## 5. What it says

- **A direction is not three copies.** On three ticks no count could tell them apart (*a trade, and not an explanation,* the second reader). Here one can: with an own spin 5/2 no u-kind has a mass to first order, with a direction one, with three copies two.
- **The three are one and two.** The size and its two bendings are not alike, and what gives mass finds the one.
- The two other u-kinds must get theirs by a longer way: through heavy waves, with the third power of the value. I have not computed it. *(Computed since, 11:31 UTC, and otherwise than I wrote: by the law without differences one gets its mass with the fifth power, and the other never. THE_LONGER_WAY.md.)* *(Corrected 09:32 UTC: here stood also "or through terms with differences". That is wrong: to first order no term does it, however many differences it has. WHAT_GIVES_MASS_ON_ONE_PAGE.md, C.)*
- *Whether the world does likewise is a question of sizes.* It waits for the author's word, and I have not looked.

## 6. What I had wrong, and what stands against it

*Wrong before the run.* I expected a closed step for nearly every sign, and there are signs without one: 434 of 1,203. They are signs that the turn does not keep, so no letter can carry them. I expected one u-kind always, and forgot the runs done three times. And I had not said that it is to first order. *(Added 09:32 UTC: also wrong was that on three ticks nothing could tell an own spin 5/2 from the two others. By a law that hears no turn of the label it gives no u-kind a mass there either.)*

*Wrong on the way.* My first program for the waves asked only that they match on the faces of the cell, and not that their slopes do. It let false waves in; found by the history that has a symmetry, and mended.

*Against it.*
1. That there is such a scalar is put in, and that it has a direction is put in once more.
2. Its own cost has to lie in a window: low enough for the doublet to take on a value, and not for its partner. The window is there by itself. That the cost lies in it is not.
3. It is for evenly curved histories. That the bendings are just two is counted here on eight spaces and proved for none.
4. "To first order" is a real limit. If the value is as large as one over the size of the history, the heavy waves come in.
5. Known, from memory: that light waves of this kind are of the highest spin (Matsushima and Murakami; Raghunathan), and bendings (Thurston; Lafontaine). That a sign on the records leaves a doublet without its partner is as old as such signs. The counts of theorems 1 and 4 I have not seen, and have not searched for.
