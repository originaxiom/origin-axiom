# B2149 — On an evenly curved closed history nothing light stands beside the three: with no phase always, and with a phase on all sixty-five up to a trace of sixty, but by no law

> **Curved like a saddle** (sm3, M133, row 2759, before any program). *Evenly curved* means on this page, everywhere, evenly curved below nothing. The word was missing, and without it the sentence is false on the plainest room: one tick closes to the round sphere, which is as even as a room can be, and there stand four of the one hand and one of the other (B2080).

**Verdict: PROVED** for the count with no phase (section 1, for every such history without end) and for what a phase can do at all (section 2); **by number, by two hands and two ways that share nothing,** for the 65 with every phase that they keep (section 3). **The SM seat's** (M197, row 2756), on a question that came out of its own list (P-1008). *Main has gone through the theorem step by step and tried its bones by lot (`verification/what_the_run_does.py`), and has counted all 65 by a way of its own before it saw the seat's count (`verification/two_or_four.py`).* Main had laid two to one on it under seal (SHA-256 `00d5370c3bdce86b6c5903a5d182297730d73383e0f3d1189da01ef0f8eb964f`), the seat four to one. **Read hostilely by sm3 (M133, row 2760): right for every room that is curved like a saddle.** Two steps of section 1 have their reason now: the t places lie one in each of t classes, and both special points are in the class nought; and T and T l are turns about two points of one line, so that the loop round the opening is a bare shift. Data-free. **0 of 19.**

## The question

*A thing with a true direction for its label has three light things more of the one hand than of the other, on every closed odd history with two special points. Are there pairs beside the three?* On a line times a surface there often are (B2144, section 4). On four evenly curved histories there were none (B2144, section 6). **Is that always so?**

## What is put in

- Closed odd runs whose room is evenly curved like a saddle, the turn done twice nothing. *Which runs those are is by the rule of B2080.*
- The label is a true direction, and a phase that the run keeps, alike on both records.
- What is light is what stands still under the law: one *step* and the *bendings* of the room, as in B2080.

## Seen first

- **Swept** (2026-12-31): `VERDICT topic-sweep /bendings?/: 6 of 1889 arcs on main match (PROVED 6); 5 register rows match (DONE 2, QUEUED 3)`; `VERDICT topic-sweep /conformally flat|SO\(4, ?1\)/: 0 of 1889 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /twisted (Alexander )?polynomial|Lefschetz/: 6 of 1889 arcs on main match (NEGATIVE 1, OPEN 1, PROVED 4); 3 register rows match (DONE 1, QUEUED 2)`.
- *On record:* B2080, Theorem 3: two bendings more of the one hand than of the other on every such history; that there are just two stood there by number, on fourteen.
- **Literature** *(by extract, one search; nothing read whole):* what we call bendings are the ways to move the room's group out of the motions of the saddle into those of one direction more. Kapovich, and more widely [Scannell (Pacific J. Math. 194, 2000)](https://msp.org/pjm/2000/194-2/p13.xhtml), have closed rooms without any; **and Scannell has them on the Fibonacci spaces, which are our runs of single ticks.** For how the whole splits: [Francaviglia and Porti](https://arxiv.org/abs/0712.1539). *So the two on the runs of ticks are known. That it is just two on every evenly curved closed odd run was not found; no claim is made.*

## 1. With no phase: just two bendings, always

> **Every closed odd history that is evenly curved like a saddle has with no phase three light things of the one hand and none of the other.**

*Proof (the SM seat).* A displacement is said by what the two records a and b do: eight numbers, four of them empty (they only move the eye). The run f with the turn T acts on the eight; done twice it changes nothing on a true bending. Its trace on the eight is a sum over the places where a stands in f(a) and b in f(b): **there are t of them,** t the trace of the run. Each gives the trace of an odd motion of the saddle. One of them belongs to the closing and is a turn about a point, - 2. The others belong to t - 1 other classes; the two points that stand still in the room are both of the first class, so each of the others leaves no place where it is, and *such an odd motion is a shift by a length l with a mirror, and has the trace 2 cosh l, above 2.* So

> **N = - 2 + the sum of 2 cosh l over the t - 1 other classes, and that is above 2 t - 4.**

Now the eight are four empty ones, on which the run has the trace of T, - 2; two that are seen at the rim of the opening, on which it does nothing; and two more, on which its trace is N. On these two its determinant is - 1 (each add and each exchange has 1 on the eight, and T has - 1 on the four), and its values are real, m and - 1/m. **If four bendings stood, the run done twice would change none of the eight, so m would be 1 or - 1 and N nought. It is not.** So there are two, and with the one step, the size, three, all of the one hand by B2080. QED

## 2. With a phase: two or four, and nothing else

The same count holds with a phase c that the run keeps, each place weighed with c: **N(c) = - 2 + the sum of 2 cosh l(g) c(g).** *Steps: always just one. Bendings: two or four; and four only if N(c) = 0.* At a sign that is enough as well (the seat's section 4; sm3's reason, M133: a pair asks as well that a certain displacement across the line be nought, the half-turn takes each of the last two bendings to its opposite and leaves that displacement alone, so at a sign it is its own opposite).

**But no law keeps N(c) from nought.** It comes with both signs, and along one row that grows it steps from one side to the other: on rows 1, 1, 1, 2, 1, 2, k it is + 0.016 at k = 4 and - 0.124 at k = 5. *Along other rows it falls about as one over the third power of the row.* So a pair could still turn up at a sign on some long run. **Clean is what one has to expect, and nothing stands behind it.**

## 3. All sixty-five

| | the SM seat | main |
|---|---|---|
| the shape | by letting the closing angle grow, sixty digits | from SnapPy, one generator for each glued face and one short word for each edge |
| the count | the run done twice, on the eight numbers; and N(c) beside it | the whole room, its first cohomology with a phase, by the rank; *no run in it, and no formula* |
| which phases | those that each run keeps, forwards and backwards: 88 rooms, 3,883 | **all phases of the room, t times t: 129,586** |
| found | three and none each time | two bendings on just the phases that the run keeps or turns over, 5,432; never three, never four |
| the control | a phase that is not kept gives no real number | the four directions left alone by the room: four on just these phases |

The seat has gone on alone to a trace of 150, 622 rooms and 70,274 phases more *(a run and its reverse counted apart; the 376 runs of B2150, section 7, are the same ones, each once)*, and found no pair. *So among evenly curved runs "clean" chooses nothing; it parts them from the rest.*

## 4. What nobody has a reason for

*By main's way* six of the 65 are odd: rows 1, 1, 1, 2, k for k = 1 to 6, with traces 16, 24, 32, 40, 48, 56. There one single bending stands at some phases that the run neither keeps nor turns over, 16 to 28 of them, all of an order that eight divides; on none of the other 59. *By the seat's way* N(c) is just nought at some phases that the run keeps, of order four and eight, to fifty digits, on twelve of the 88 rooms, and all the same there is no pair. **Those twelve are made of nine runs: the same six, and rows 1, 1, 2, 2, k for k = 2, 3, 4.** *So the two lists overlap and are not one.* A number that is just nought has a reason, and nobody had it when this was written. It is P-1011.

**There is a reason now, and it is in the closed room and not in the run** *(2026-12-31; sm3, row 2760, and the SM seat, row 2762; each alone, none of it made again by main but the few lines by hand).*

- **What these runs have is a closed surface that lies flat in the room,** along the line of the opening and through both special points. *Along it the room can be folded* (the SM seat). Its number N(c) is just nought if, and only if, there is a bending with that phase that the opening does not feel (by hand; followed by main), and on all twelve rooms the folds that it does not feel stand at just those phases.
- *Main's single bendings are folds as well,* along such a sheet that has one side only. Of the 65 just these six have one, as far as the seat has looked.
- **On 46 of the 65 both bendings with no phase are folds,** never one alone. So there two of the three light things have a picture: the size of the room, and two ways to fold it. On rows 3, 3, 3 no such sheet has been seen.
- **A pair would ask for two things and not for one** (sm3): that N(c) is nought, and that the second bending closes across the line of the opening as well, which it does at a sign by itself and at no other phase that was tried. *So it is the signs where one would have to look.*
- *The list does not end at nine* (sm3): rows 1, 1, 1, 2, k and 1, 1, 2, 2, k go on beyond the table, as far as anybody went.

- **The two reasons for the noughts are one, and it takes three lines** (sm3, M135, row 2769; followed by main). Take a bending that the opening does not feel. If the turn leaves it as it is, up to an empty one, what is left over when the turn is done twice is even under the turn; if the turn takes it to its opposite, odd. What can be left over is odd. *So an even bending is never hooked, and an odd one can be:* the fold, and the third bending that does not close, come and go together. *Not said:* that the odd one is a fold along the same sheet. On 1, 1, 1, 2, 1 it is not, with that phase.

*Tried where it was not made* (the SM seat, row 2766, said beforehand): on seven runs beyond the table the noughts and the folds that the opening does not feel stand at the same phases, seven of seven, two of them with none.

*Why these runs have a flat sheet nobody can say.*

## What speaks against it

1. That the room is evenly curved, and its shape, is by number; the theorem of section 1 takes B2080's rule and its Theorem 3 with it.
2. The two counts share SnapPy's or the seat's shapes and the reading of *light* from B2080. If that reading is wrong both are.
3. *In main's count the least number that is not nought comes down to 2e-11, with noughts below 3e-13; on the run where they are nearest they are 200 times apart.*
4. It says nothing on whether an evenly curved history can be there at all (B2134).
