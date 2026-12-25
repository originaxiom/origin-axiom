# B2067 — The undisturbed state comes in as many versions as a closed history's trace; five is the own level of only five histories; and only at trace six do the state and the five close together, and there three versions have a hand: room for three, and no reason for them

**Verdict: PROVED** for the counts and the closings (exact; by hand and by two computations, one of them blind; data-free). Main, 2026-12-25; sealed at 02:08 that night (SHA-256 c207bb2060e7c33f58ceaf0c96972c73bc08b418905d578d5f96ed0a04734943, `verification/sealed/`), then asked blind of agy-exp (M103, harvest row 2204), which finds the same counts; and found by agy by itself the same night, from covers (row 2216, section 5). Read hostilely by agy-002 (M129, harvest row 2218), its expectations first and with its own code: **the counts stand; the reading is weaker than it looked.** Four sentences said more than they show and three things against it were missing; each is mended or added at its place. **That the versions are generations is not claimed; section 6 says what
speaks against it.** The question of P-911; it touches P-904. A weave result: every closed run with an odd number of swaps. **0 of 19.**

![Versions with a hand, against the trace of the history](figures/versions-by-trace.svg)

## The question

agy-002 asked what the words "in SU(2)" leave out in B2065 (M127). One thing is this. The undisturbed state is a way for the two records to act, a as i and b as j. **Put a phase on each record, a as x i and b as y j, and it is still the state farthest from cancelling:** going round both records is still minus one. The version without phases is the one that no move disturbs. But a closed history is one run, and it keeps every version that *it* does not disturb. How many are they?

## What is put in

- B2064's rows 1 to 3 with the least axis: a closed run, read as a space; a wave with spin that carries the state; the moves carried exactly, so that T has the quarter and no phase of its own on a version.
- From section 3 on: that five is the run's *own level* (B2065, section 3; a premise, SE3 for every run).
- Nothing else. In particular not the number three.

## Seen first

- **Swept** (2026-12-25): `VERDICT topic-sweep /odd part of (the|its) trace/: 0 of 1807 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /trace (six|6)\b/: 0 of 1807 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /(lift|phase).{0,60}(two )?records.{0,80}(generation|copies|three)|spin\^?c structure/: 0 of 1807 arcs on main match (none); 0 register rows match (none)`;
  `VERDICT topic-sweep /inequivalent (quanti[sz]ation|twist)|flat (line )?bundle.{0,40}(generation|famil)/: 1 of 1807 arcs on main match (PROVED 1); 0 register rows match (none)` (the one, B1604, is on every twisted index on a cusped space with its end open: zero).
- **The record had the idea for even runs, and this page's first sweep missed it** (added 2026-12-25): the SM seat's *fixed-point companion* (B1491, B1492; GENESIS FK14), the cover of a run with one end for each point its act leaves fixed, |2 - tr| of them, three for L L L R. Here the runs are odd, the fixed points are |tr|, and the ends are closed. GENESIS says of such a count: "a count of three on a cover is a selection, graded by `docs/THE_BAR.md`, not a derivation." That holds of this page too.
- **Closed doors near this one.** B1291: three is excluded as a count of fixed points on the one cusp of a space that can be oriented; ours cannot. B1495: three one-generation backgrounds *in one bundle* do not count as three generations, because the exterior square mixes them; here each version is laid over the whole of matter and nothing is squared. B2061: three from a ring, where the phase acts through the five.
- **Literature** (two searches, 2026-12-25; extracts only). That a space with loops offers one quantum theory for each character of its loops is known as inequivalent quantisation (Laidlaw and DeWitt; Imbo and Sudarshan; Giulini, arXiv:quant-ph/9508011); *there a world is taken to use one of them.* No link to a number of families was found. SU(5) on a simply connected space, divided by an act of order two that carries the split, is a known road to the Standard Model's group with three generations (Bouchard and Donagi, arXiv:hep-th/0512149).

## 1. How many versions a history keeps

A sign on x or on y changes nothing: the state takes it up (B2058). So the versions form a torus, the pairs (x x, y y), and a run H moves it as it moves the fibre. It keeps the points it fixes: |det(H - 1)| of them, and with determinant -1 that is **t, the run's trace.**

A version is kept with no sign to spare, and then T acts as on the undisturbed state; or a sign is needed, and then T is multiplied by one of the unit quaternions i, j, k. The first kind number t divided by the number of signs the run keeps (one, two or four, the trivial one counted). Going through the turns of the cube (`verification/versions.py`, all 42 classes to eight adds; agy-exp the same):

| the run | versions kept | with a hand |
|---|---|---|
| t odd (it turns the cube by a third) | t | t |
| t even, an even number of adds | t | t / 2 |
| t even, an odd number of adds | t | t / 4 |

Where the undisturbed state itself has a hand, **the versions with a hand are the odd part of the trace,** and all have its hand. *By hand, for every run (added after Review 100, whose reader saw that the 42 classes were all there was):* a sign that is needed is one the run does not make by itself. Where the run turns the cube by a quarter, its unit stands across the turn's axis, and a quarter turn with a half-turn across it is a half-turn; on an unturned run the product is the half-turn itself; and a half-turn has no hand at the quarter (B2063). So the first kind is left, t divided by the number of signs kept. That is odd: t is 4 modulo 8 on an unturned run, which keeps four signs, even and no multiple of 4 on a quarter turn, which keeps two, and odd on a third, which keeps one (`verification/by_residues.py`: all 768 moves modulo 8). (On the runs that turn the cube by a half the undisturbed state has none, and others have; there the sense is not fixed by what is put in.)

## 2. Each has exactly one wave, if matter is the forms

*Whatever phases a run keeps, with T acting as 1 on them, one hand has exactly one massless wave on the closed space and the other hand none.* This is for matter said to be forms, with the space's own connection. With the state's own flat connection on a space that is curved, as at trace six, only the net number is one, and pairs of both hands may stand beside it (M129). The waves of one hand are the forms of even degree with those phases, of the other the odd ones (B2064). For the trivial phases: the constant; a closed form of degree one would need a vector that H fixes, of degree two one that H turns round, and det(H - 1) = -t and det(H + 1) = t are not zero; so nothing else, **on every closed run,** and not only on the tick and on three ticks, where B2064 had shown it.
For any other phases: no constant; a one-form is told by its step along l, since the closed torus has none with such phases, and T turns l round, so none is left; and by duality, which brings in the sense of the space, a two-form is told in the same way and stays. One. QED (`verification/one_wave_each.py`: 71 cases, no exception.)

**So the versions are not all alike: in one the wave is the same everywhere, in the others it is a flux, and it sees the loop round both records.**

## 3. Five histories have five for their level

The own level of a run is the odd part of t t + 4. It is five only if t t + 4 is 5, 10, 20, 40, ...; for t = 2 m that asks m m + 1 to be 5 or 10, since a square and one is never a multiple of four; so **t = 1, 4 or 6, and no other, however long the history** (`verification/level_five.py`; agy-exp the same). There are five such histories:

| history | trace | the cube turned by | versions kept | with a hand | signs on the fibre | the state closes when T is done | the five things close when T is done | together |
|---|---|---|---|---|---|---|---|---|
| L P, the tick | 1 | a third | 1 | 1 | 0 | 6, 18, 30, ... times | 4, 8, 12, ... | never |
| L P L P L P, three ticks | 4 | nothing | 4 | 1 | 3 | 2, 6, 10, ... | 4, 8, 12, ... | never |
| L L L L P | 4 | a half | 4 | (2) | 1 | not at the quarter | 4, 8, 12, ... | never |
| **L L P L P L P** | **6** | a quarter | 6 | **3** | 1 | 4, 12, 20, ... | 4, 8, 12, ... | **yes, at four** |
| **L L L L L L P** | **6** | a quarter | 6 | **3** | 1 | 4, 12, 20, ... | 4, 8, 12, ... | **yes, at four** |

**So with five for its level a history keeps at most three such versions** of the undisturbed state with a hand. *(Of the forms with a phase it keeps six, section 6, point 8.)* Without the level there is no bound: the count grows with the trace.

*And "five for its level" has to be taken to the letter (M129).* If it is enough that the prime five is in the level, there is no bound either: trace 14 has the level 25, closes the state and the five things at four as well, and keeps seven versions with a hand; trace 11 has 125 and keeps eleven. What leaves them out is the premise that the matter's index IS the run's own level; then they would belong to SU(25) and SU(125), and not to SU(5).

## 4. Where everything met so far closes together

P-908 asked the tick how often it must be done to be nothing, and found the undisturbed state, the five things parted three and two, and the crystal at three different numbers that do not fit. The SM seat saw that they fit on runs that turn the cube by a quarter and have five in their level, "the least have size four, L P L P L L P for one", and had "not looked at what lives there" (row 2201). *Among the histories whose level is exactly five, the two of trace six are the only ones where they fit* (`verification/together.py`).
What lives there is section 1's three. It was found from the other side, by asking about phases, and nobody was looking for that place.

*But nothing in the theory asks the five things to close (M129).* On a closed run the field on the five is off (B2065), so how often T must be done to be nothing on them is nobody's condition. That the two fit at trace six is a fact about numbers. It singles nothing out.

(agy-exp, asked whether the state, the five things and a sign close together on one run, names three ticks as well. It asked whether each is there, and not whether T closes them after the same number of turns: on three ticks the state asks for 2, 6, 10, ... and the five for a multiple of four.)

## 5. What is left when that history is nothing

With T nothing, a and b generate a group of six things, **Z6 = Z2 x Z3: the one sign, and the phases of order three.** On the cover of the closed space on which the history is nothing and the records are not, six whole generations stand and SU(5) is whole. Divide by the sign and lay the split on it, 1 on three of the five and -1 on two, and three generations stand, with the Standard Model's group. Divide by all six, and one does: that is the closed history itself, and B2065's count.

**The same from the side of covers (agy, row 2216).** On a run that leaves the cube unturned and whose trace three divides, 12 is the first, the closed space has exactly one threefold cover on which T still acts as one. It has six special points and three waves of one hand, and every piece of a generation stands on it exactly three times, since the state and the signs come up from below. Its caveat is this page's: any odd prime in the trace does the same with its own number. *And no closed flat space has six special points, so a three that comes from special points needs a curved one.*

*Not said too neatly:* a phase w of order three can carry the split as well, as diag(w, w, w, 1, 1), so on trace six there are five ways to lay it on the fibre and not one, and L L L P (trace three) has room for it too. (Divide the six by that phase and two generations stand, not three; lay it on the three versions as they are and three stand, with the constant wave passed from one part of a generation to another: M129.) The six fields of type 3 + 2 there, the trivial one counted, are Z3 on the three and Z2 on the two, the centre of SU(3) x SU(2). Main does not know whether that says anything.

## 6. Are the three versions three generations?

**What speaks against it** (1 to 5 mostly agy-exp's, asked to be as hard as it could):

1. *A version is a different flat background.* In the usual view a world has one of them, and the versions would be three worlds and not three generations in one. That matter stands in every version its history keeps is a new premise, and nothing here asks for it.
2. One, two or all three of them are equally consistent. *(As long as nothing asks the versions' own symmetry to be exact. On the cover it is a motion of space, and gravity would ask it. Then the one without phases can stand alone, the two others together, or all three, and never the one with only one of the others; it is the same for five and for seven versions, and the least set with the first and another has three. So one alone stays allowed, and nothing asks for the three. agy, harvest row 2251; made again by main, `verification/exact_versions.py`.)*
3. They are not alike. One is its own conjugate, with a constant wave; two are each other's conjugates, with a flux; undoing both records (a to a^-1, b to b^-1) exchanges those two.
4. The phase lies over the whole of matter. A gauge field cannot do that: such a charge has an anomaly. So nothing in the line makes the phases or carries them.
5. The level does the work of the bound, and that the matter's index is the run's own level is itself put in.
6. Small numbers do such things. Three versions come with level 13 (trace 3), 5 (trace 6), 37 (trace 12), 145, ...; level five with one, one and three.
7. *The place is curved, and has an axis.* Of all closed odd histories exactly two are flat, the tick with an axis of order three and three ticks with none (the SM seat, the same night, harvest row 2206; made again by main). If a history's space has to be flat, or empty, trace six is out, and on the two that are left one version has a hand. (B2068.)
8. *The three hangs on the state being flat.* The flat state takes up a sign, and that halves the six versions of trace six to three. If matter is said to be a field of forms on the closed space, as B2064's fourth theorem allows, then on a curved space a sign is not taken up, and every version with T acting as 1 counts: six on trace six, three on L L L P, whose own level is 13. (Main, after this page; section 5's way from six to three, with the split laid on the sign, still stands.)
9. *If what counts is what every move leaves as it is,* only the version without phases counts. The web seat has a theorem on it (harvest row 2213): in every finite size nothing but that state is kept by every move with the loop round both records a number.

10. *A count of three on a cover is a selection and not a derivation:* that is the foundation's own word (FK14), and it was written before this page.
11. *What nothing tells apart may be one thing.* The sheets of a cover are exchanged by a motion that leaves every field alone. Whether such sheets are three things or one is a choice; a line that wants as few things as possible would say one.
12. *The hand of each version leans on T having no phase of its own there.* If T may have on each version any phase that closes, the net hand of the three can be anything from -3 to 3 (M129). That it has none is put in.

**What speaks for it** is one thing only: 5 and 3, which had been put in one by one, come together from one number, 6, at a place singled out before anyone had counted versions. By points 5, 6 and 10 to 12, and by what section 4 says of the five, that is a remarkable fact about small numbers, and so far no more.

## 7. What it would do to the count

**Nothing is saved (M129; this section said that three numbers become two).** The six gives the five only with the rule of the own level, and with five taken to the letter; and to say six is to pick a run, with two still to choose between. As it was written: if one took it, the premise "three copies" goes and the premise "every version the history keeps" comes, one for one; and the numbers five and three go and the number six comes. So the choices stay sixteen (B2065, section 6), and of the whole numbers four and six are left in the place of four, five and three. *(Overtaken: the five has gone with the run, B2065, and the four with the five, B2075. What would be left to gain is a six in the place of a three.)* **And a fourth generation would have no room,** with five taken to the letter and the undisturbed state for the matter. It is not taken here.

## Not claimed

- That the versions are generations, or that anything asks for all of them. That nature's history has trace six; none is chosen.
- Which of the two histories of trace six. What the closed space of either looks like. How the three waves couple.
- Anything for states of more than two dimensions, or for doublets that are not unitary.
