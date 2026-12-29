# B2122 — Cost and the history: with phases free one loop has no floor among histories; with the argument's sign on two letters it has one; and the curving of space counts before either

**Verdict: PROVED** to leading order for one closed way (section 2) and, by the SM seat, that all others stay bounded (section 3); **computed** on fifteen histories of three kinds. **Read hostilely by the SM seat the same night (M136, row 2441), and made smaller:** in its first hour this page said that among histories there is no cheapest, if a letter may carry *a sign or a phase.* That is so for free phases and for a sign on four letters. *For a sign on two, which is what the argument has, it is the other way round,* since what goes round twice counts too. And between histories of unlike volume the curving of space itself counts first (section 5). *(The folder keeps the name of the first hour.)* One loop; data-free. **0 of 19.**

## The question

With phases let in, which parting of the force is the cheapest is a property of the history, and *whoever picks the history picks the remainder* (sm3; B2120). *And if cost may choose the history as well?*

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /(no|the) cheapest (history|run)|cost .{0,60}(choose|pick)s? .{0,30}(history|run)/: 0 of 1862 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /long(er)? rows? of/: 0 of 1862 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /shrinks? to nothing|pulled shut|way of no length/: 0 of 1862 arcs on main match (none); 0 register rows match (none)`.
- *On record:* B2068 and B2080 (what the law of lengths asks of a history), B2111 (a crowd in which a meeting counts shrinks a ring to nothing), B2113 and B2120 (what a way costs), P-893 (no history is picked).
- **Literature** (from memory): that filling an end along ever longer ways gives closed spaces that come back to the open one, with a closed way that shrinks (Thurston's notes), and how fast (Neumann and Zagier, 1985). That what goes round at one loop has no bottom as a circle shrinks is as old as Casimir's force.

## 1. A long row

Let a history do the same add many times over, k times, and then something else, always the same. Nothing of that costs volume: the closed spaces come nearer and nearer to one space with an open end, and their volumes stay below its volume. *But one closed way gets ever shorter,* the ring that the add leaves alone. Its length goes to nothing like 1/k^2, and it turns by 1/k of a round, nearly: one whole turn is k steps and two or so more.

## 2. What that way is worth

**Theorem.** *At one loop and at a fixed size, a way of length l that turns by x, both small and l much smaller than x, with all that it does over and over, is worth 12/(l^4 x^2) times the sum over n of [5 (|t_n|^2 - 1) - 24 Re P_n]/n^7,* t_n the sum of the five letters' phases taken n times, P_n the product of (1 + phase). So it goes like k to the tenth power. *Proof.* B2113's count, all times together, is 6/(l^4 (cosh l - cos x)) times f (|t|^2 - 1) - 2 m Re P, and f and m go to 5 and 12. Gone round n times it is as large in l and x, and smaller by n^7. With l like 1/k^2 and x like 1/k that is k^8 k^2. QED

| the five letters on that way | the first round | **all rounds** | so |
|---|---|---|---|
| no phase | - 648 | - 653.4 | dear without end |
| **a sign on two of them** | 0 | **- 5.10** | **dear without end** |
| a sign on four of them | 40 | 34.9 | cheap without end |
| each nearly a fifth of a turn | 386.2 | 387.2 | cheap without end |

*Why the second row is not nothing* (the SM seat): **gone round twice, a sign is no sign any more, and what has no phase is dear.** The first form of this page had only the first round in its table, and read the 0 as *nothing.*

> **If phases are free, or a sign may sit on four letters, one loop has no floor among histories with ever longer rows. With the argument's sign, on two letters, it has one: cost keeps away from long rows.** *[2026-12-29: for force and matter alone. With gravity's own waves, 14 on every round, the second row is + 9.0 and not - 5.10, and there is no floor with the argument's sign either; only with none (sm3, M104, row 2583). They drop out between two partings on one history and not between two histories, as the curving in section 5.]*

*And whether the row feels the sign or not:* with an even number of adds in the row the ring carries no sign that the turn keeps, so that there it has none at all.

## 3. Seen

SnapPy's shortest ways, and what they are worth (`verification/longer_rows.py`; the row, and what follows it):

| history | volume | shortest way | turns by | no phase | a sign on two | the best phases |
|---|---|---|---|---|---|---|
| L, F L F F F F | 8.261 | 0.651 | 109 | 9.3 x 10^2 | 14 | 1.0 x 10^3 |
| L L, the same | 9.081 | 0.357 | 85 | - 2.7 x 10^4 | *none is kept* | 4.05 x 10^4 |
| three L | 9.465 | 0.225 | 70 | - 6.8 x 10^5 | **1,900** | 6.5 x 10^5 |
| five | 9.800 | 0.113 | 51 | - 3.7 x 10^7 | 1,200 | 2.6 x 10^7 |
| eleven | 10.048 | 0.0324 | 28 | - 2.7 x 10^10 | - 1.3 x 10^8 | 1.7 x 10^10 |
| fifteen | 10.090 | 0.0189 | 21 | - 4.2 x 10^11 | - 2.5 x 10^9 | **2.5 x 10^11** |

*(In the last column stood 1.2 x 10^3 and 4.7 x 10^4 in the first two rows: they shared as many steps as the trace has, and that way has fewer of its own, 6 and 8 for 24 and 32; `verification/own_steps.py`; a reader of Review 103. The longer rows of the table change by three in a hundred or less.)*

*So with the argument's sign the best row in this family has three L's* (the SM seat; main again). The same with F F F F F and with F L F L F after the row, for the first and the last column. The first two rows are on the SM seat's lists as well.

**The others do not keep pace.** *Proof (the SM seat).* Outside the thin tubes the spaces come to that of the open limit. A closed way that is no power of a ring has to leave the tube, so it passes the thick part, whose size and whose shortest loops are bounded for all k at once; so there are at most a constant times e^(2R) of them up to the length R, with one constant for all k, and up to any fixed time that adds up to something bounded. *And of the ways that turn space over none gets short,* for the double run has two rings, and every motion that turns space over changes them over. QED *(Main, `verification/the_others.py`: up to the length 1.6 they are worth 1,350 at the very most, with two L as with six, 4,300 for the first kind up to 1.3; the seat has them up to 2.8, with those that turn space over, 710 to 800.)*

## 4. Where it runs, if phases are free

In the end the way has no length, and the space is open there. *Round the opening each letter turns by nearly a fifth of a turn,* and the force is whole. *[Here stood* a closed history would rather be open. *That reads as if something moved, and as if the curving cost nothing.]*

## 5. The curving counts first

*(The SM seat, M136, section 3.)* What a place costs by itself drops out between two partings on one history, and so it was right to leave it out in B2113 and B2120. **It does not drop out between two histories.** At a fixed volume the space's own curving costs, before any loop, in proportion to vol^(2/3): what is curved like a ball costs less than nothing, what is flat costs nothing, what is curved the other way costs, the more the larger its volume. *And the ring outweighs the curving just where it is about as short as the shortest length of which the theory speaks.* So where the count can be trusted the curving decides, and where one loop runs to the end it can no longer be trusted.

**Taken by its word cost would choose the single tick,** which closes to the round three-sphere; then the two flat histories; then those that are curved evenly the other way, from the smallest volume upwards. *Only that the round one has no room for a sign, since its trace is odd (line 13 of the argument), and that of the two flat ones one has an axis (line 8).* What is left first is **three ticks.**

**That is not new, and it had been forgotten on the list of those who were asked** (P-972). The law of lengths had been asked on the 25th: if the whole is empty space and the four dimensions are flat, the history is flat, and there is just one without an axis, three ticks (B2068, section 3; B2080). *It costs two lines, a law of lengths and no constant in it. It is classical, and at one loop it does not hold still* (sm3, M67; read strictly by agy-002, M174; B2080): its three lengths run, and the step on which that hangs is the mirror, which gives matter its hand.

## 6. What may be told of it

- *May* (the SM seat): at one loop, with phases free or a sign on four, the worth of a closed history has no floor along ever longer rows: it grows like the tenth power of the row. With the argument's sign on two letters it has one.
- *May not:* that there is no cheapest history, without the words before; that a closed history would rather be open; that cost has nothing to say.
- *And between histories one loop is not what counts first.*

## What stands against it

1. **One loop.** Where the way is shorter than what a force in seven dimensions needs behind it the count means nothing. *(What section 2 says of line 14 of the argument nobody had drawn from it for three days: B2131.)*
2. The size is held by hand. Along a row it makes no difference whether the curving or the volume is held; between histories it does.
3. *That one history could turn into another is said by nobody.* It is a comparison, and not something that happens.
4. Longer rows only. That there is a cheapest one for the argument's sign, or for none, is not shown: long histories without long rows are not looked at.

*[Point 4 has an answer (the SM seat, row 2470; not made again by main): for the argument's sign there is a floor among all odd histories closed without an axis, by the ring where the hole was closed, and so there is a cheapest one, at a fixed size. The curving still counts first.]*

## Not claimed

That anything in nature is chosen by cost.
