# B2059 — Matter is not the forces' own: with the common point as the internal bundle of the seven-dimensional gauge multiplet, no simple group carries one-handed matter free of anomalies

*[2026-12-25: this puts the gauge group trivial along the two records. What happens if it carries the undisturbed state too: B2069, one case, with an open end.]*

**Verdict: NEGATIVE,** a theorem since 2026-12-24: for every compact connected group of any rank, in three lines (agy-exp's, M94, harvest row 2165; checked by main), and outside the identity's component for every simple group. Main's own list, every simple group to rank 8 but Spin(17) and Sp(8), over every position of the turn, agrees; data-free. *[It was PROVISIONAL until that second computation.]* Main, 2026-12-24. A weave result: every closed run with an odd number of swaps that leaves the cube unturned, none chosen. **0 of 19.**

## The question (P-897), and why it was worth asking

B2056 puts matter in by hand, twice over: the exterior algebra, and that the field is its own conjugate; and it uses the common point as a doublet of its own. In seven dimensions the smallest gauge theory has all three already. Its fermions sit in the adjoint of the gauge group, in a doublet of an internal SU(2), with exactly that condition. **If the common point were
the flat bundle of that SU(2), nothing but a gauge group would have to be put in.**

## What is put in

A simple gauge group G; the seven-dimensional gauge multiplet; the common point as the bundle of its internal SU(2); the tick as an act; B2051's premises for a hand in four dimensions. Not put in: any matter.

## Seen first

- **Swept:** the sweeps of B2056 and B2057, and `VERDICT topic-sweep /hosotani|one-loop potential|effective potential|casimir|vacuum energy/: 12 of 1796 arcs on main match (NEGATIVE 1, PROVED 11); 15 register rows match (DONE 9, QUEUED 6)`. B2051 asked a neighbouring question, with the wave's own bundle inside the gauge group: there no classical group passes
  and E8 alone does, for one wave. B1162 closed a supersymmetric road of another kind, in the bridge.
- **Literature** (one web search, 2026-12-24; extracts only): the seven-dimensional gauge multiplet is a vector, a doublet of symplectic Majorana gauginos and three scalars, and there are no matter multiplets (Luedeling, arXiv:1102.0285; for the reality of the spinors also arXiv:1407.2762). Nothing was found on this background.

## The statement

Let the turn of orientation act on G by T = exp(2 pi i t). A root alpha of G is a field with the angle alpha(t), and by B2053 with b = 0 its net hand is of one sign for 0 < alpha(t) < 1/2 modulo 1, of the other for 1/2 < alpha(t) < 1, and none at 0 and 1/2. A root and its negative are one field. **So the net matter is one left-handed copy of each root with
0 < alpha(t) < 1/2.** The torus of T is always gauged, so freedom from anomalies asks at least that, over those roots, the sum of alpha and the sum of alpha alpha alpha vanish.

**In no simple group to rank 8 is there a t for which some net matter stands and both sums vanish** (B and C to rank 7 in the list, Review 100; the theorem has them all). The signs depend only on the face of the alcove of 2t on which t lies, so the positions are finite in number: 607 282 over 29 groups, every special one among them (`verification/forces_own.py`). For SU(N), SO(N) and Sp(N) of any rank it follows from B2051's
theorem, whose proof uses only that the net hands are odd.

The check passes the 16 of Spin(10) and the 10 + 5bar of SU(5), and refuses 10 + 5 and 10 alone.

## Why, in three lines (agy-exp, M94)

Move t into the closed alcove: every positive root then has 0 <= alpha(t) <= 1. A field that stands is a root beta with beta(t) between 0 and 1/2, or a negative root with beta(t) between -1 and -1/2. **Take the two sums along t itself:** the sum of beta(t)^3 less a quarter of the sum of beta(t) is the sum of beta(t) (beta(t)^2 - 1/4), and **every term of it is negative.** So the two
cannot both vanish while anything stands. QED

No list is needed, no rank and no simplicity: the one circle that T lies on, which is always gauged, is enough. **Outside the identity's component** (T with an outer automorphism): in a ring of two the hands cancel, and the roots left alone are orthogonal in SU(n), and a root system of the same kind, with the same three lines, in Spin(2n) and E6; in a ring of three, triality, none of
the 728 patterns of signs has both sums zero. *Checked by main* (`verification/any_rank.py`): the inequality exactly at 2397 positions with matter in 47 groups to rank 12, and the 728 patterns again.

## What it means

Here the forces cannot make the matter. **What B2056 puts in as matter stays put in:** it is a real input and not a doubling of something the theory has. The doublet and the condition on the field may still be seen as belonging to seven dimensions; the 32 states may not.

## What the wall teaches

A hand is easy to get and a consistent one is not. On every one of these runs the swap gives the forces' own fermions a hand, root by root, in all 29 groups; what fails each time is the balance between them. A root and its negative are one field, so the signs can only choose, for each pair, which of the two is left-handed, and the roots of a simple group never
let such a choice sum to nothing. The exterior algebra does: that is what makes it matter in B2056 and not a list of states. So the question to ask next is not which forces to add, but where a set of states like that comes from.

## Not claimed

- Anything for a background on the fibre that does not commute with a maximal torus: there fewer fields are gauged, and the test is weaker (B2051's wave in E8 is such a case).
- Anything for runs that turn the cube. *[2026-12-24: T outside the identity's component and groups that are not simple stood here; M94 settles both, the first for simple groups.]*
- That supersymmetry is or is not there. Only the fields of the multiplet were used.

## What it leaves

The fibre backgrounds not covered, those whose own group leaves no circle free for T, if a reason to take one is ever found; none is proposed (P-893). *[2026-12-24: one is proposed now, the state already in the internal SU(2), carried by the gauge group too, and with it the runs that turn the cube. Asked as P-905, sealed and blind. What this page proves is not touched by it.]*

## How many families it would be, if nobody asked for the sums (P-954)

*[2026-12-27.]* **In E8, with one force on five letters left whole or parted into the three known ones, the force's own matter leaves one whole family, two or four, and never three:** at one special point or at two, alike or not, whether what the turn does at the one goes with what it does at the other or not. *Three have a part in it.* The builder has it for the whole force at two points (row 2445), agy-002 for the parted force at one (M175, row 2450), and main joins them.

*Proof.* A turn that leaves the known forces alone is five phases u for Q; then u^c has u + s and e^c has u - s, with s = minus the sum of the u, and s is nothing just where the force is whole. A quarter is matter, three quarters its opposite. Three families ask the two points for six each of Q, u^c and e^c. *Where s is nothing* a point gives the three alike, and four at most, since five quarters do not add up to nothing. *Where it is not,* the five phases have to serve the three one after the other: for s a half u^c says the opposite of Q, for s a quarter e^c says the opposite of u^c, and else no phase serves two of them. So together the three get five at most there, and one of them no more than one. Two such points give ten, and eighteen are asked. One such point beside one with s nothing: it would have to give two to each of the three, and cannot. So s is nothing at both, the force is whole at both, and that is the builder's case. *It needs one thing more, and that has to be said here (agy-002, M180):* what the turn does twice is one thing to a field, so that the squares of the two agree. Then three tens at both leave one fivebar at each; and four tens at the one ask of the other, for two, the phases 1/4, 1/4, 1/4, 3/4 and 1/2, which is two fivebars of the other hand, so that again one is left. QED *Without it there are three: four tens and four fivebars at the one point, two and two at the other.*

*By count* (`verification/never_three.py`), all phases of order 4 to 24: 0, 1, 2 and 4. *The count can say three:* it does so for two turns that are unlike when done twice, which no field allows.

**Not touched by it:** an axis of an order that three divides (there agy-002 finds three at one point; B2069 has one 27, with an open end) *[the axis is asked in the next section. And one thing that this section had left out, sm3's, M137: on a* closed *history a field of the force and its fermion go over the closing both only if the run turns the cube by a quarter, with an axis of order 2, 6, 10 and so on. On one tick and on three ticks nothing of what is counted here stands at all]*, and states put at the points by hand. The theorem above stands beside it and says that none of the numbers is free of anomalies as long as the turn's circle is a force. *Main's lines have been read hostilely by agy-002 (M180, row 2460): they hold for all phases, and the last had lacked the word on the squares.*

## With an axis as well, if the history is closed *(sm3, M137, row 2774; main; 2026-12-31)*

> **Here stood, for an hour, that three never come, whatever the order of the axis. It is false, and sm3 has broken it.** *Main had taken the force's own matter for the forms of all degrees. It is that if the inner doublet is the room's own spin, and the common point is so with the least axis only (B2064, theorem 3).* Main had marked it as read by nobody and had asked for an enemy; it had not tried the second axis itself.

**What a point hears.** The k-th power of the turn, k odd, gives a field the spin times the doublet over |det(1 - T^k)|. With the room's own spin that is one half whatever the axis, and then only a quarter and three quarters stand. *With the common point it is not,* and what stands is every phase between b and a half less b (B2053), b being what the turn does to the doublet: on a run that turns the cube by a quarter, b = 1/8, an axis of order six lets a sixth, a quarter and a third stand.

**So three can stand there.** *sm3's case:* the least such run is L L P; the turn does a third, a third, a third, nothing, nothing to the five phases, alike at both points. SU(5) is whole; three tens; six fivebars less three. *By count, with SU(5) whole or parted:*

| a quarter turn of the cube, closed | whole families |
|---|---|
| with the least axis, two | 0, 1, 2, 4 |
| **with three times that, six** | 0, 1, 2, **3,** 4 |

*Main has the hand and both counts again, for SU(5) whole, by a formula of its own* (`verification/state_and_axis.py`). **agy-002's rule of M175, by which a third and a sixth stand, is right there.** *The axis of six is put in; B2065 takes the least.*

**And it does not help.** *For what the turn does alike at both points the three lines above hold for every b, and not only on runs that leave the cube unturned* (main, by hand; gone through by sm3, rows 2776 and 2778). *The hand is the same all over the window: the turn turns the axis round by half of the axis's own angle and a half round more, as the tube round the closing line has it, m = n - 1 in the program; with another m, which no closed history has, it would come mixed (Review 105).* Put t into the alcove, so that every positive root has a value from 0 to 1 on it. What stands is a root with a value y between b and 1/2 - b, or the opposite of one with a value between 1/2 + b and 1 - b. So y is above nothing and y y below 1/4, or y is below nothing and y y above 1/4: **y (y y - 1/4) is below nothing on every field that stands,** and the two sums along t cannot both vanish. QED *Where the two points are not alike nothing is shown by this.* **[Here stood a count of sm3's, 254,816 pairs and none of them free. It says nothing about a real history, and sm3 has taken it back (row 2776): if the points differ, the two records act in the force and do not commute there, and the whole torus along which the sums were taken is not left.]** What is known there stands in the next section.

> **What is left of the sentence.** *Where matter is a part of the force, a closed odd history gives one whole family, two or four with the least axis, and three only with an axis that is put in; and where the two points are alike the sums never vanish.*

*With the room's own spin in the place of the common point, never three, whatever the axis:* there main's proof holds, a quarter and three quarters alone, one square at both points (`verification/never_three_with_an_axis.py`; sm3 the same, orders 1 to 24). That is the case of `docs/THE_ARGUMENT.md`, weak place 6, and of row 2337, *for the even orders alone,* since with an odd one nothing of the force's own goes over (sm3).

**What it does not say.** A direction beside, as line 10 of the argument has it, is not the force's own, and hears the axis (B2094). An open end is another matter (B2069). States put at the points by hand are what they are put.

## When no circle is left *(a lead of sm3's own, row 2776; searched by main as well, each alone; 2026-12-31)*

Every proof on this page goes along the circle on which the turn lies. *Let the two records and the turn act on the phases irreducibly, by a V of determinant one:* then that circle is no force, and the proofs are silent. A V of three dimensions leaves E6, one of four Spin(10), one of five SU(5), and nothing beside. **For the first two any number of families would be free of anomalies; for five, if tens and fivebars are as many.** *So this is where a three could stand that nobody could refuse.*

*Asked of the least run that turns the cube by a quarter, L L P,* by starts at random; both searches find the common point again in two dimensions, which is the control.

| V | axis 2 | axis 6 | axis 10 |
|---|---|---|---|
| three | none | one sort, **0** (both) | none (sm3) |
| four | none | eight sorts, **all 0** (both, the same eight) | sixteen, all 0 (sm3) |
| five | none (both) | tens and fivebars (1, 0), (1, - 1), (1, 2), (0, 0), (0, 0) *(both, the same five)* | not looked at |

> **None that was found leaves whole families, not one and not three.** *It is no proof: a search can show that something is there and never that nothing else is.*

*How hard it was looked:* three and three is possible at all for ten sorts of T only, and on each main has made 6,000 starts; where one, two or four alike are possible, 1,500 on each, and sm3 3,000 on each of its 136. *Two of the five sorts were met once or a few times in hundreds of thousands,* so that one more may be hidden. The last of them is no single V but a small family, whose trace moves.

**Left open.** ~~Why the hand of three and of four dimensions is always nought, *which would be a sentence and not a search* (sm3).~~ *There is a reason, below.* Backgrounds that leave some circles and not that of the turn. Every other run that turns the cube by a quarter. *The run, the axis of six and V would all be put in.*

## Why none leaves three *(sm3's, row 2778; gone through by main line by line and counted again; 2026-12-31)*

> **On L L P closed with an axis of six no background that leaves E6, Spin(10) or SU(5) has three whole families and all sums nought.** *By hand, but for one count where the two points are alike.* So the search of the last section has a reason, and it is said for backgrounds with circles left as well.

T is the turn, l what is left when one goes round both records, l = a b a^-1 b^-1, and T takes l to its opposite. V has k dimensions; V^l is what l leaves alone in it, f of them.

1. **The hand sits on V^l alone.** Where l has a phase u that is not nought and not a half, T changes u with its opposite; there T, and T with l, have phases y and y + 1/2 both, and the window and its mirror cancel. Where l is minus one, the two points cancel each other. Where l does nothing, they agree. *So the hand is f at the most, and k - f is even.*
2. **Three or four dimensions.** Three families need f = 3 or more, and so l does nothing on all of V. With no circle left T takes the common waves of a and b round in one ring, and its phases are evenly spaced. *Two stretches of one length hold numbers of evenly spaced places that differ by one at the most.* So the hand is one or nought, on any such run, with any axis, whatever the window. *(With a circle left the points are alike, and the count of step 6 holds for these too, with ones added to V.)*
3. **Five, with f = 3.** Then all three phases stand in the window, and the fivebars are three just if every sum of two of them is below 3/8. *With the axis two there are none, with six only a sixth three times over.*
4. **Then no circle can be left.** Three tens and three fivebars give for a circle Q five times the sum of Q over V^l. That has to be nought for every Q that is left, so every part of V has three fifths of itself in V^l, and only five has three fifths of itself that is whole.
5. **And in one piece it cannot be.** Let T be one number on a piece E of V^l, and let v and w = b v both lie in E. Then a v = b v = w, and b w = a w = v, so that v and w are a piece by themselves. *So E is half of V at the most,* and three of five is too many.
6. **Five, with f = 5:** the points are alike. Counted, with V in rings in every way and the circles that are really left: none is free of all sums (sm3, axes 2 to 30; main by its own count, axes 2, 4, 6, 10 and 14).

*Main has 1 to 5 by hand and all six again without the seat's program* (`verification/no_circle_never_three.py`, with a plant). On every V in one piece that the two searches met, f is three for three dimensions, **nought for four,** one for five: *for four that is why the hand is nought, and why f is never two there nobody can prove.*

**What it leans on.** The rule of the window. That nothing from outside mends the sum of a circle: whoever lets something do that opens step 4 again. **Left open:** with the axis ten one shape (sm3 looked with 30,000 starts on each of eleven sorts and found none); axes of fourteen and more; other runs, where 1 to 4 and 6 hold and 5 does not.

## Do we make the contradiction ourselves? *(a question of the author's; main; 2026-12-31)*

**In part, yes.** Three whole families do stand on L L P closed with an axis of six (sm3, row 2774). *And the known forces balance there:* three tens and three fivebars (`verification/which_sum_fails.py`). **What does not balance are forces that are left over beside them:** the circle between the three phases that are alike and the two others, and what is left inside the three. *It is no contradiction of the three. It is one only if we forbid as well that anything else be there* (line 5 of the argument, and step 4 above).

> **And that ban is not ours to make** *(the author, 2026-12-31; P-1014)*: *we listen, and do not forbid a part of the mathematics because nobody has measured it yet.* So the forces that are left over are not a fault of the three. **They are something that the mathematics says, and the question is what they are and what they ask for.** *What stands beside them already:* of the 248 kinds in E8 there are 24 that hear only what is left over and none of the known forces. On this example none of the 24 is light with one hand; heavy ones there are.

- **Others have been here.** Mimura and Nandi ([arXiv:0902.4275](https://arxiv.org/abs/0902.4275); read but for the end of its appendix, by a reading aid) have three families of the force's own out of E8 in further directions that are flat and folded. *They put the three there by the choice of the fold; they have two circles left over as well; and they say that fields have to be put at the fixed points to balance them, and leave that open.*
- **The usual mending** is one further field that takes the sum of one circle upon itself; the circle's force becomes heavy by it (Groot Nibbelink, Nilles, Olechowski and Walter, [hep-th/0303101](https://arxiv.org/abs/hep-th/0303101); read to its section 4). *In its simplest form it asks that three sums be one number. On the example above they are 30, 10 and 40/3.* **So the simplest form does not do it there;** more fields, or states at the points, have not been tried by anybody of us.

**So the sentence to be told is this:** *the force's own matter can be three whole families on this run, and then the mathematics asks for something more beside them.* It is not told as *never three.* What it would cost, in lines and numbers, is not counted.
