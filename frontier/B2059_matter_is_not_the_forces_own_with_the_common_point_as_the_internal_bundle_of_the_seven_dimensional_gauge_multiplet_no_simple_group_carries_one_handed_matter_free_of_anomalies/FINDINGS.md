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

**Not touched by it:** an axis of an order that three divides (there agy-002 finds three at one point; B2069 has one 27, with an open end) *[the axis is asked in the next section]*, and states put at the points by hand. The theorem above stands beside it and says that none of the numbers is free of anomalies as long as the turn's circle is a force. *Main's lines have been read hostilely by agy-002 (M180, row 2460): they hold for all phases, and the last had lacked the word on the squares.*

## With an axis as well, if the history is closed *(main, 2026-12-31; read by nobody, asked hostile of sm3, M137)*

An axis of an order that three divides was the door that stood open. *At one point, and by a rule that lets a field with the phase a third or a sixth stand, three are there (agy-002, M175).* Does a closed odd history have that rule?

> **No. On a closed odd history closed with an axis of any order, the force's own matter in E8 leaves with SU(5) whole, or parted into the known three, one whole family, two or four, and never three.**

*Proof.* **The rule first.** The hand is heard by the odd powers of the turn alone. The k-th leaves a special point where it is and is there minus a turn round the axis; on the forms of all degrees, which is what the force's own matter is here, its trace over what it leaves is det(1 - g)/|det(1 - g)|, and that is 1 *whatever the angle.* So the axis is not heard, and a field with the phase x gives the mean of one and the same wave over all odd powers: nothing, but for x a quarter or three quarters. *A third and a sixth give nothing.*

**Then the two points.** They have T and T l, and T l T^-1 is the inverse of l; so T l done twice is T done twice, axis or none. *These two are all that the proof above needs:* the quarters less the three quarters at each point, and one square at both. So it goes through as it stands. QED

*For SO(10) whole it is shorter.* The sixteens stand beside a four whose phases a1 to a4 add up to nothing. Three quarters of one kind make the fourth one too; so a point gives four, or two at the most. Three in all asks for four at the one and two at the other. Four at the one make all the squares a half; then the other has quarters and three quarters only, three of the one sort and one of the other, and those add up to a half and not to nothing.

*By count* (`verification/never_three_with_an_axis.py`): the rule for the orders one to six, all phases; the families for one to three, all phases in steps of 1/4n, the one of the parting among them. *The plant:* if the two points need not have one square, three come.

**What it does not say.** A direction beside, as line 10 of the argument has it, is not the force's own, and hears the axis (B2094). An open end is another matter (B2069). States put at the points by hand are what they are put.
