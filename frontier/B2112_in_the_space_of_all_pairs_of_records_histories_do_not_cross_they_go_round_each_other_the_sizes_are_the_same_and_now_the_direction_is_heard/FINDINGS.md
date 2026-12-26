# B2112 — They do not cross, they go round each other

**Verdict: PROVED** for closed evenly curved surfaces, to first order, for what is given back of a stroke (section 3; what it borrows is said); **computed** for the rings of l and r, where two notes that crossing cannot hear stand just where they had been written down (section 4). **Found blind by agy-002,** by hand before any code, on every point (M173, row 2407). **Read hostilely by sm2** (M65, row 2411): the theorem stands, by a third way; three sentences beside it did not, and are mended. *Its parts are known.* Data-free. No history is picked.

*Why it was asked.* B2107 lets a size be how often one is crossed. That is said in the plane, where two ways must cross. But a history knows at every place in which direction it goes. **Count the direction as well, and there is room to pass.** Then they never meet. They go round each other.

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /trefoil|modular knot|Lorenz|Ghys/: 3 of 1852 arcs on main match (OPEN 1, PROVED 1, RETRACTED 1); 3 register rows match (DONE 2, QUEUED 1)`; `VERDICT topic-sweep /go(es)? round (one|each) other|linking number|template/: 10 of 1852 arcs on main match (OPEN 1, PROVED 9); 8 register rows match (DONE 1, QUEUED 7)`.
- *On record:* that the space of all pairs of records, up to scale, is the space round a trefoil, that histories are closed ways in it, and that they go round the trefoil as often as l stands in them more than r (P-178, from the SM seat in October, after Milnor and Ghys). *Nobody had made sizes of it.*
- **Literature** (from the searches for B2109, and from memory): Milnor; Ghys 2006, that these ways are the ways on the template of Lorenz and all go round each other the same way round; Birman and Williams. *The rule, and what it gives back, was not found.*
- *Disclosed:* main wrote the answer down by hand and under seal (`verification/sealed/THEY_GO_ROUND_EACH_OTHER.md`, SHA-256 d3ea8b65600d737de81b67e5a4cd0f6ff8bf3824b526782f26e4bb54496ba08d) before the run of section 4; what had been run before it is said there.

## 1. Where they live, and how often they go round each other

Two records, up to their common scale, are a point of a space with three directions. It is known: it is the space round a trefoil, and on the trefoil itself the two records are no longer two. *Nobody has chosen this knot. It is there with the records.* A history that closes is a closed way in that space, and two of them never meet.

**How often two rings go round each other is read off from the letters:** count the places where the one reads l W r and the other r W l, with W the same in both, empty or not (`verification/go_round.py`). It is always at least one, and all of them go round one another the same way.

**Two things that agy-002 has found with it, and main has tried:**
- *Crossing is going round, counted for both directions:* two rings cross in the plane 2 times as often as they go round each other, plus 2 times as often as the one goes round the other gone backwards.
- *A long run of l goes round a ring as often as l stands in it,* and a long run of r as often as r does.

## 2. The same sizes

**Let the size of a ring be how much all the others go round it,** another counting by e to the minus its size, the whole just at the edge. *The lengths on the evenly curved surface of all shapes agree with themselves here as well.* *(That there is no other set is not shown; Review 102.)* *Proof.* A ring and the same gone backwards have the same length; so the crowd holds both alike, and for such a crowd going round is a quarter of crossing (section 1). QED

## 3. What is given back

**Theorem.** *On a closed surface that is curved the same everywhere and has no handles, so that it has points where it is folded, every stroke comes back as - 2/L of itself, if one counts by going round, whether it hears the direction or not. For a form of weight 2k that is 2/(k (k - 1)), for k odd as well as even, from three on.* *(It had been said for every closed surface. But on one with handles most rings are the edge of nothing, and then there is no number for how often one goes round another; and there are forms with k = 1, for which L is nought. The proof holds there for rings that are the edge of something and strokes without such a part. The surface of all shapes has no handles, and a hole: it is computed in section 4. Review 102 and sm2.)*

*Proof.* As in B2109, section 3: the crowd answers by minus the time for which the stroke goes with itself, along what a line hears of it, a(m) for m turns. *Only the weighing is another.* One has to find a form b with d b = D times the volume that the way cuts out, and to add b up along the ring. Write b by its three parts, along the way, across it, and by the turning. For even numbers of turns the part along the way is a(m)/(1 - m m): the same as for crossing. For odd numbers from three on as well. For one turn 1 - m m is nought, and there the turning's part has to help; it gives a(1) (L + 2)/(4 L). Now the sum folds up as it did, from three on, to A/(2 L) - a(1) (L + 2)/(4 L), *and what is over at one turn is just what is missing.* So for a wave it is A/L, odd or even, and for a form A/(2 L). With the time, 2/A and 4/A, it is - 2/L. QED (`verification/both_kinds.py`)

**What going round hears and crossing does not is the turning** *(sm2, M65).* The part of the stroke at one turn no weight along the way can carry; the only thing that can is the turning itself, alone and at no turns. sm2 has solved for b outright, in letters and for every L, up to seven turns: with the turning's part everything fits, and without it, or with a quarter in the place of (L + 2)/(4 L), nothing does.

*(agy-002 has it by a weight for each angle, (1 - |t|/pi) |sin t|, which gives the forms at once. For the odd half of the waves that weight alone is not enough: the ways' insides have to be counted too, and that is the L + 2.)*

## 4. The rings of l and r

What tells l from r, with the same sign (runs of up to 7, 9, 11 letters):

| | 1/15 | 1/28 | **1/36** | 1/45 | **1/55** | 1/66 |
|---|---|---|---|---|---|---|
| the formula | 0.0667 | 0.0357 | **0.0278** | 0.0222 | **0.0182** | 0.0152 |
| 7 | 0.0641 | 0.0309 | **0.0254** | 0.0176 | **0.0148** | 0.0117 |
| 9 | 0.0658 | 0.0342 | **0.0270** | 0.0203 | **0.0173** | 0.0143 |
| 11 | 0.0663 | 0.0351 | **0.0275** | 0.0213 | **0.0177** | 0.0149 |

**The two in the middle are the forms of weight eighteen and twenty-two.** A crossing does not hear them (B2109, section 4), and main's old sealed list had the first of them in it: *it was wrong for that rule, and right for this one.* agy-002 has a third, 1/78 of weight twenty-six, and the shares that single rings take in them.

**Make l dearer and r cheaper.** Crossing did not hear it. Here it comes back with the other sign: *made dearer by one it comes back on the ring l l r as - 1.73, - 2.09 and - 2.40 for runs of up to 7, 9 and 11* (`verification/tilt.py`), and the greatest tone of this side stands at - 1.27, - 1.52 and - 1.71; the more the longer the runs that are let in, without end *[here stood the tones as if they were the tilt itself; Review 102]*; agy-002 says how: as one over what is left to the edge. **So the balance between l and r is a condition here, and no pull** *(sm2, M65).* At rest no tilt can stay. But whoever goes towards the rest by steps, however small, lets a tilt grow as soon as the runs that are let in are long enough: no step is small enough for the whole crowd.

## 5. What main hears in it

*This is a reading.*

1. **A meeting does not hear in which direction one goes. Going round does.** What this crowd knows of a direction it knows in this way.
2. *Every two histories go round each other the same way round; and the crowd as a whole leans to neither side.* These are two things, and the one does not pull against the other: the first is about two rings and a sign, the second is so because a ring and the same gone backwards are equally long and were let in alike (sm2). *Here stood an* and yet *between the two, as if something had to be overcome.*
3. The author had asked not to choose knots. *Here is one that nobody chooses:* it stands where two records stop being two, and it is the one place where no history can be. *(Here stood that all histories go round it. By this page's own count that is untrue: one goes round it as often as it has more l than r, and the tick, done twice, not at all; sm2.)*
4. The law of rest of B2111 can be said for this counting too, with a price for going round. sm2 expects that it breaks a bend just as a price for crossings does, for on a crowd that holds both directions alike it is the same thing with another price; and has not run it. One thing more can happen there: that the crowd takes a side between a ring and the same gone backwards. On a surface with a handle one has to say first what is counted, since there a ring need not be the edge of anything.

## What stands against it

1. First order, and closed surfaces; section 4 is computed with runs that are cut off, and stand to within five in a hundred.
2. How the crowd answers is a theorem of others, for smooth strokes; that going round is given by such a form b is known (Arnold), and here the surface is closed and L is not nought.
3. The price that one pays for going round is put in, as that for a crossing was.
4. The two that found it had the same books in their heads. The hostile reader came by a third way, and has not run the crowd of section 4 again.
5. It is mathematics of ways in one space. That anything in nature goes round anything in this way is not said.

## Not claimed

That the trefoil is anything in nature.
