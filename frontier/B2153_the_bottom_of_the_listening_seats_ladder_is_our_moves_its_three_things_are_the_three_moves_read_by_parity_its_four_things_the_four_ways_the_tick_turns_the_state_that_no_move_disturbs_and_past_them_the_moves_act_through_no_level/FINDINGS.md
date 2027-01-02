# B2153 — The bottom of the listening seats' ladder is our moves: its three things are the three moves read by parity, its four things are the four ways the tick turns the state that no move disturbs, their hidden sign is both records inverted, and past them the moves act through no level

> **[2027-01-01, CORRECTED after sm3's hostile reading (M144, row 2793): the last clause of the title is false.** Past the six and the twelve some groups are moved through a level (the quaternions through 2, the twenty moves of five things through 4, the 21 of seven things through 3) and some through none (the cube's turns, the sixty). **The tables stand. In sm3's words: sections 1 and 3 are three facts from books under our names, and section 2 is section 1 again with the records' own turns added.** Three more sentences said more than the tables and are marked where they stand. *What sm3 leaves standing, and says holds better than the page said it, is the hidden sign.* Section 6.

**Verdict: PROVED** for its three tables, which are finite and exact. *That the two ladders are one at the bottom is a laying side by side of things that were known; what it means is not said here.* Main, for the skeleton that the author asked for (P-1017), 2027-01-01. **Attacked by sm3 within the hour (M144; in, row 2793): the tables stand, the title does not** (section 6). *And corrected by main itself before that: the sign of section 3 has a name on our pages since 25 December, the half-turn (section 5).* Data-free: no measured number is on this page. **0 of 19.**

## The question

The author asked for all parts of our mathematics in one body, with the listening seats' work heard first (P-1017). Their chain starts from two things that can be told apart and asks what appears when nothing is forced: *with two things nothing depends on order; with three, order matters for the first time; with four there is a first hidden sign, like a half spin, and a group of 24 behind it.* Our record starts from two records and three moves on them: add one way, add the other way, exchange; and the tick, which is add and then exchange. **Are these two beginnings the same thing?**

## Seen first

- **Swept** (2027-01-01): `VERDICT topic-sweep /R_3|dihedral quandle|three (parities|involutions)|transposition.{0,60}(parit|GL\(2, ?F_?2\))/: 10 of 1893 arcs on main match (NEGATIVE 2, PROVED 8); 9 register rows match (DONE 8, QUEUED 1)`; `VERDICT topic-sweep /binary tetrahedral|\b2T\b|SL\(2, ?(F_?)?3\)|Hurwitz (unit|quaternion)/: 87 of 1893 arcs on main match (NEGATIVE 13, OPEN 3, PROVED 71); 15 register rows match (DONE 9, LEAD 1, QUEUED 5)`; `VERDICT topic-sweep /(tick|L ?P|add then exchange).{0,100}(order (six|6)|sixth root|cube is minus|done three times)/: 3 of 1893 arcs on main match (PROVED 3); 1 register rows match (QUEUED 1)`; `VERDICT topic-sweep /non-?congruence|T-system|Nielsen (class|equivalence)|through (a|no) level/: 5 of 1893 arcs on main match (NEGATIVE 1, PROVED 3, RETRACTED 1); 2 register rows match (DONE 1, QUEUED 1)`.
- **Who had what first.** *The three:* the SM seat, 7 October (its W1: each move exchanges two of the three parities of the two records), made again by main in B1600. *The four:* main's B1607 of 8 October has the tick at the quaternion state with its two carriers of order six and three; B1687 has the add and the exchange there as the turns of a cube. *That the listening seats' four things lead to the same group:* a note of main's to them of 22 December (M47), for the four only. *Through a level or through none:* **the listening seats' third wave of 7 December,** `relays/AGY_W3_2026-12-07_FINDINGS.md` on their branch, registered by name while main was away and never made again here until tonight. *The four things and their sign from bare rules:* the listening seats' second and fourth campaigns of December.
- **So nothing in sections 1 to 3 is new but two lines:** that the three things are the moves themselves, and that the hidden sign is both records inverted. **[2027-01-01, an hour after this page went out: the second line is not new either. *Both records inverted* is the half-turn of B2074 (25 December; the SM seat's rule, found blind by agy-exp too), and the web seat's opposite (A202, row 2682). What is left as main's is one sentence: that the listening seats' hidden sign is that half-turn. Section 5.]** *A first draft of the skeleton had marked this joint as never asked. That was wrong, and it was found by sweeping under the older names.*
- **Literature,** *from memory, and nothing read for this page:* that the invertible 2 x 2 matrices modulo two are the six orderings of three things, that those of determinant one modulo three are the group of 24 that covers the twelve turns of a tetrahedron twice, and that the moves on pairs of generators of a finite group act through a level only for the smallest groups, is all old (B. H. and H. Neumann 1951 for the pairs; the books on the modular group for the rest). The four-thing with its sign is in the tables of small quandles.

## 1. Three things: our three moves, read by parity

On the pair of exponents of the two records each move is a 2 x 2 matrix of whole numbers. **Read modulo two there are six invertible matrices, and just three of them are undone by themselves: add one way, add the other way, exchange.** Acting on one another by *x after y after x undone*, each keeps itself and swaps the two others. That is the one three-thing in which order matters *[2027-01-01: in one piece; there is another, in which one thing swaps two idle ones (sm3)]*. The tick is the ring of three among them.

*Modulo three the same three matrices are not each undone by itself, and there are 48 matrices:* the control (`the_three_things_are_the_moves_by_parity.py`).

## 2. Four things: the four ways the tick turns the state that no move disturbs

At the one state that no move disturbs the two records are the quaternions *i* and *j* (B1677, B1679). A move sends the state to a turned copy of itself, and a unit quaternion carries the turn; there are always two, *u* and *minus u*.

| move | the state goes to | its carriers |
|---|---|---|
| add | (k, j) | **not among the 24;** in the group of 48 |
| exchange | (j, i) | **not among the 24;** in the group of 48 |
| **tick** | (k, i) | **among the 24:** (1 - i - j - k)/2, of order six, and minus it, of order three |

**The tick's carrier has four turned copies, on the four diagonals of a cube, and each of them keeps itself and turns the three others in a ring.** That is the one four-thing with a hidden sign *[2027-01-01: in one piece; there is another with a sign, two pairs that turn each other over (sm3)]*. The turn is a third of a turn about a diagonal. Three ticks bring the state itself back exactly; the carrier of order six, three times, is minus one: *three thirds are a full turn, and a full turn is minus one on anything with a half spin.* Six restore it.

> **[2027-01-01, sm3 (M144): two things that this section says too strongly.** *It is no statement about the tick:* every run of moves whose parity goes round in a ring of three has carriers of order three and six and meets the same four turns, one add after the other as well. Of the tick there is only its parity in it, and that is section 1. *And the full turn is weaker than it looks:* the exchange done twice is nothing, and both its carriers squared are minus one, so that no choice of signs makes the carriers follow the moves. **If a minus one is to be told, it is that one.**

*What this does not say:* **which of the two carriers is the tick.** The turn of the state fixes the carrier up to its sign and no further. Taking the short way round gives the one of order six; that is a convention of continuity and not a finding (`the_tick_at_the_state_no_move_disturbs.py`).

## 3. Through a level, or through none; and what the hidden sign is

Take all pairs of records that together make a small group, counting pairs once that differ by a common turn, and let the two adds move them.

| the pairs make | pairs | the moves make on them a group of | through a level | both records inverted |
|---|---|---|---|---|
| the group of six (three things) | 3 | 6 | **level 2** | every pair stays |
| the group of twelve (four things) | 8 | 24 | **level 3** | **no pair stays;** it is the matrix minus one |
| the 24 turns of a cube | 9 | 648 | **none** of 2, 3, 4, 6, 8, 12, 24 | every pair stays |
| *the quaternions, 8* | 6 | 6 | **level 2** | every pair stays |
| *five things, 20* | 12 | 48 | **level 4** | no pair stays |
| *seven things, 21* | 16 | 24 | **level 3** | no pair stays |

*The three rows in slanted letters were added on 2027-01-01 after sm3's reading; they are sm3's, made again here. sm3 has more, not made again: the square's eight, the pentagon's ten and the heptagon's fourteen through level 2, seven things with 42 through level 6, and none at all for the double of the twelve, the sixty and its double. For the cube's turns* none *holds of every level and not only of those tried (from a book, by sm3's memory).*

*The first three columns are the listening seats' of 7 December, number for number.* **The last column is main's, and it says what the hidden sign is in our own words: the eight pairs are four, each twice, and the two differ by inverting both records.** The three things do not feel it.

**Our own coordinates cannot see it.** Most of the record works with the three traces of a pair of 2 x 2 matrices, and inverting both records leaves all three as they are. *So the sign that the listening seats found by listening is just what our way of writing a state down forgets.* **[2027-01-01, sm3: this last sentence should go.** That the traces stay is true of every pair of 2 x 2 matrices of determinant one, and only of those. *But there nothing is forgotten:* ab - ba is a half turn that takes both records to their inverses, so that both records inverted is the same state seen from another side. The eight pairs are eight only for one who counts turns from inside the twelve. **The sign is what one sees from inside the twelve and not from outside.]**

(`through_a_level_or_through_none.py`; the plant asks level 2 of the four things and fails.)

## 4. What is laid side by side, and what is not said

> **At the bottom the listening seats' ladder and our levels are one thing: three is level 2, four is level 3. Above it they part:** the levels go on to 5, where the known forces' group stands (B1951, B1955), and the ladder goes on to larger things, on which our moves act through no level at all.
>
> **[2027-01-01: the second half is false as a general sentence (sm3, M144).** Five things and seven things are moved through the levels 4 and 3; the cube's turns and the sixty through none. *And the level 5 gives the known forces' group with one assumption that is counted (B1951).*]

## 5. Added an hour later: the sign has a name, and two more strands meet here

*Main had called the last column of section 3 its own. It had not swept for it under the older names. It was on our pages three times over.*

**The hidden sign is the half-turn.** B2074 (25 December): the half-turn undoes both records, *a* to 1/*a* and *b* to 1/*b*; every move leaves it as it is; **no state of two records of size two can tell it** (the SM seat's reason), which is why the three traces cannot see it; and it parts the five letters three and two on every closed odd history. A202 (the web seat, 30 December): all moves can be made of three mirrors, no two of them fit, **and what stands in the place of nothing when two of them take turns is both records turned into their opposites.** B347 and B353 (June): on the simplest space it grades the six lines and is the turning-over of the diagram.

> **So one move is all of these: the listening seats' hidden sign, what every move leaves as it is, what our coordinates cannot see, what the mirrors make in place of nothing, and what parts the five three and two.** *The first is this page's; the others stood on our pages, each under a name of its own.* *[2027-01-01, later: and under three names more, in October, which this list does not carry: section 7.]* *[2027-01-01, later still: and under one of November's: the centre of the representation on the places of a level, which is the mirror there, "ρ(−I) = ρ(S)² is the parity P: f(x) ↦ f(−x), with eigenvalues +1 three times and −1 twice" at level five (B1951, with the web seat's W-A1; B1934). It parts the letters of a level into two halves, two and one at three, three and two at five, four and three at seven. B2074 says of the SM seat's rule that it is B1951's in space.]*

*How the four things can feel what no state of size two can tell:* in the group of twelve there is nothing that carries a pair to its inverse; in the cube's 24 turns there is. Section 3's last column says just that.

**The physical seat sorts all odd histories by the same two levels** (its page `relays/physical_assembly/SIX.md`, row 2784): by how many of the three parities a history keeps, which is its kind modulo two, and by whether it keeps a row modulo three. It proposes that none of the six kinds ever drops out of the whole. *Its finite steps are made again here* (`six_finite_steps.py`: the six matrices modulo two keep 3, 1, 1, 1, 0, 0 rows; of the 24 of determinant minus one modulo three, twelve keep just two rows and twelve none; all six kinds occur; every matrix of determinant one modulo six is a product of four digits, and two digits do not suffice). **Its estimates were read by sm2 within the hour (M117; in, row 2794): all six hold, and none hides a constant. And six plays no part:** the proof uses only that four digits reach every matrix of determinant one modulo six, and that is so modulo every number (made again here for every number from 2 to 16, `four_digits_reach_every_remainder.py`). *So every kind of history that can be told by a remainder, modulo any number, keeps a positive share. That the physical seat sorts by the levels 2 and 3 is its choice of what to ask; the theorem does not know of it, and this page had made a strand of it.* What it is good for, by sm2: **as a no.** Nobody can hope that this crowd picks the histories that are needed by letting the others die out.

**And the pairs that can tell the two kinds of hidden runs apart stand beside the state that no move disturbs,** where *beside* means equal to it modulo two (the web seat, A217, row 2792; *drawn, not proved*). Its map lives on the two records read up to the half-turn. *[2027-01-01: its A218 (row 2796) has one law in the three traces that fits every pair tried, and is not proved. By it the pairs that see crowd upon that state alone, and the state does not see. **It says of this page's eight pairs that they have nothing to do with the two kinds:** they make the group of twelve, their records have halves, and no such pair sees. One of its statements is made again here: no pair of 2 x 2 matrices of whole numbers and determinant one has all three traces divisible by four (`no_whole_number_pair_near_the_undisturbed_state.py`, all 2304 pairs modulo four).]*

*[2027-01-02: **the half-turn of this section has a count, and main had it on 26 December without its name.** B2121, section 6: "Do l, undo r, do l, and nothing has grown: it is a quarter turn, and has cost three adds. Twice that is a half turn, which up to a sign is nothing." That sign is the opposite of this section, and the count is six. *The advisor seat has laid the two together (row 2830), and more:* in the space of pairs round the trefoil the six moves that make the opposite go six times round the knot, and on all runs of up to nine moves those that end at the opposite go round six more than a whole number of dozens, which main has counted with its own code. Read hostile by nobody, and so entered here as a laying side by side and not as a result.]*

## 6. sm3's hostile reading (M144, row 2793): the tables stand, the title does not

**In its words: sections 1 and 3 are three facts from books under our names, and section 2 is section 1 again with the records' own turns added. Four sentences said more than the tables, and one of them was false.** They are marked where they stand: the last clause of the title; *the one* three-thing and *the one* four-thing; that section 2 is about the tick; and what our coordinates forget.

**Why two and three, by sm3:** the group of six has a parity and the group of twelve has a third, and a pair is known, up to a common turn, by the parities or the thirds of its two records, not both nought: 4 - 1 = 3 and 9 - 1 = 8. *The moves act on those as on exponents, so that the level comes in with the group.* Five things and seven things go the same way.

**What it leaves standing, and says holds better than this page said it:** *the eight pairs of thirds, each moving the others, are themselves a thing in one piece, and minus one folds them two to one onto the four things. That is the hidden sign, exactly.*

*Its worst objection to itself:* the listening seats may mean by their ladder only things whose group is a group of turns of a room. Then the title's clause may stand for the cube's turns and the sixty, and should say so. *Its one lost bet:* it had expected the double of the twelve to go through a level.

**Not said here:** that this picks anything. That the 24 is the 24 of anything in nature. That the half spin of section 2 is the spin of matter. Why the levels and the ladder part where they do. *[2027-01-01: it has been looked for, and it does: section 5.]*

## 7. The sign in October, and a fork that was not one (after the web seat's A222, row 2804)

*Main had told the author, and written into the skeleton's row, that the opposite and the arrow are the two sides of one choice: where nothing is taken back there is an arrow and no opposite, and where things may be undone there is the opposite and no arrow. It named B1482 and B1662 as its ground and had not opened them again. They say otherwise. The web seat, which had the same sentence from main's note, opened them and said so.*

| what is allowed | the move that negates both records | the arrow | where it stands |
|---|---|---|---|
| to add only | never made | no add can be undone | B1482, S1; B1662, F3 |
| **to add, and to negate both** | **there at one step, as one move more** | **no add can be undone** | B1482, S3 and S4 (7 October) |
| **to add and to take back, all four alike** | **made by the moves themselves** | **gone as a rule, there as a drift** | B1662, F2, W1 and W3 (16 October, the author's ruling by the mathematics) |

In their own words: "Adding the single central move −I to the grammar gives every state its sign-twin and uses no inverse letter." (B1482). "A full turn round a balance point negates the records (F2), and no forward word reaches them (F3)." "It is a positive rate with no preference (W3, Furstenberg), not non-invertibility." (B1662).

**So the half-turn of section 5 had three names more, and older ones:** the sign of a word state (B1479, 6 October), the cancelling move (B1482) and what a turn about a balance point makes (B1662). *Main's sweep for section 5 had B1479 among its hits and did not follow it.* No page from B1900 on names B1479, B1481 or B1482.

**Made again here** (`three_settings_for_arrow_and_opposite.py`, in whole numbers):

- *To add only:* of the 8191 products of up to twelve moves none is the move that negates both, and none has an entry below nought.
- *To add, and to negate both:* the products of up to n moves are 3 x 2^n - 2 in number (4, 10, 22; 1534 at nine, which is the web seat's count; 12286 at twelve); every one is of one sign; **and the only ones whose undoing is among them are one and minus one.** The sign goes along with everything and meets nothing.
- *To add and to take back:* the move that negates both is first made by six moves; it is the turn about the one balance point three times over and the turn about the other twice over. With the four steps equally likely the chance to be at the start again after 2, 4, .. 22 steps is the web seat's in every digit, and it is reckoned here to 26 steps. **The chance ever to be back is at least 0.353,** and about 0.36 if the rest goes on as it has.
- *Beside it:* the same four steps where order does not matter come back with a chance of 0.46 within 22 steps and 0.64 within 400, and in the end with certainty.

**Two things against the reading, and one against an older page.**

- The web seat's *at most about 0.358* should read *at least about.* *[2027-01-01, later: the seat has made it again and corrected its page (row 2805). The ratios can never fall, since the chances are moments of a measure that is nowhere negative; with the walk stopped further and further out the chance settles at 0.361.]* The chance to be back after two more steps, over the chance before, rises all the way (0.44, 0.54, .. 0.83), so that a remainder reckoned at the last rate is too small. *That the chance is less than one is the theorem's (Kesten) and no count's.*
- **That a walk gets away does not by itself show that order matters.** Six steps in three directions in which order does not matter get away as well, and with nearly the same chance: 0.30 within 60 steps, 0.34 in all (Polya; made again here). What differs is the speed: ours goes away in proportion to the number of steps (B1662, W3), that one like its square root. *The web seat says itself that this drift is every such set of moves' and no finding about our two records.*
- B1662's seeded figure for the mean number of returns, 0.477, is low: exactly, the mean within 26 steps is 0.5455 already. Six hundred walks put it about two of their own errors below. *What its W1 tests, that the returns stop growing, is untouched.*

**What October has on the hand, and December never laid beside its own.** B1481: on every word state to length twelve that is its own mirror image and carries the sign, each way of putting spin on it carries a phase and its mirror partner the opposite one; on every such state without the sign at least two carry none (a census; one of its four predictions failed and is reported there). December's hand comes with the exchange, on closed runs with an odd number of them (B2053 to B2059). *No page of December names B1481.* **It is named here as a joint that nobody has tried, and it is not tried here.** *[2027-01-01, later: laid side by side by reading in section 8; tried on the drift by the web seat, section 9.]*

**Not said here:** which of the three settings is nature's. What a step is, how long it is, or why the four should be alike. That the drift is time. *The author ruled for the third setting on 16 October, and nothing here touches that ruling.*

## 8. The two hands side by side: by reading, with one small count, and attacked by nobody

> **Corrected 2027-01-01 after sm3's hostile reading (M146, row 2807; section 10). The table's rows stand, but for two that say too much; the sentence drawn from them is false.** December's wave stands on a run done twice with the opposite applied as well, the same wave with the same hand; and October's own table has thirteen histories without the opposite that are runs done twice, on eight of which four ways of putting spin out of eight carry October's hand. *The row "does it carry the opposite? never" is true of the run done twice, but the hand sits on the run, and the run with the opposite applied is one of December's too. The row "it makes the hand" says too much: with the opposite every way of putting spin has a hand; without it some may.* **What is left: the opposite decides whether a mirror keeps the way of putting spin. It does not decide whether December's wave is there.** This section was not told to the author as a result.

*Section 7 named a joint that nobody has tried: October's hand and December's. Here the pages are laid side by side. It says on which histories each hand sits and what each is made of. It does not try the joint.*

| | October (B1479, B1481) | December (B2053 to B2058) |
|---|---|---|
| the history | a word in the two adds that is its own mirror image, **with the opposite applied** | a closed run with **an odd number of exchanges, taken twice** |
| does it carry the opposite? | yes | **never** |
| a way of putting spin on it that a mirror keeps | **none** | **always one,** and the theorem starts from it |
| what the hand is | a phase of each way of putting spin, never nought and never a quarter turn, which the mirror carries to the way with the opposite phase | the sign of the mirror on the waves that stay, in the bundle of the state that no move disturbs, with a free phase |
| what is put in beside the history | nothing | that bundle and that phase |
| what the opposite does | **it makes the hand:** without it at least two ways of putting spin have none | it is what the run does twice to its five letters, and parts them three and two (B2074) |

*In the pages' own words.* December: "the net hand of the square-integrable Dirac zero modes on N's oriented double cover, in the common point's bundle"; and "a spin lift that T keeps, always exists" (B2053). "What it does twice is j to -j, and that is what the half-turn does. It leaves three combinations of the five as they are and turns two: 3 + 2." (B2074). October: "the orientation double cover — "act plus register" — is always a + state." (B1482); "no spin structure is fixed by any mirror" (B1479); "on the − states of the generated state space, choosing a spin structure is choosing a hand, and the mirror exchanges the two choices." and "a mirror-invariant s has θ_s ∈ {0, π/2}" (B1481).

**The one count** (`an_odd_run_twice_never_carries_the_sign.py`): all 1023 runs of up to ten moves with an odd number of exchanges, in December's family, taken twice, have no entry below nought, are words in the two adds with both letters, and are their own mirror images; and a run and its opposite, taken twice, are one and the same history. *B1482 had it in one line.* *[2027-01-01: and that a tick taken twice is its own mirror image stood in B1479, section 3, in answer to an open cell of the web seat's: "an orientable tick is an orientation double cover, its deck is a free mirror".]*

**So, by reading:** the two hands sit on histories that never overlap, and the opposite is what parts them. *[FALSE: section 10.]* Where December's theorem can start, October's instrument reads no hand on the very way of putting spin that December starts from, since a way that a mirror keeps has phase nought or a quarter turn. Where October's hand is on every way of putting spin, December's theorem has nothing to start from. *[Not so: the theorem starts from spin and bundle together, and a mirror keeps that product also where it keeps no way of putting spin: section 10.]* *The one hand comes from the way of putting spin alone; the other from something put beside the history.*

**Never asked, and not asked here:** whether a history with the opposite applied has a hand of December's kind at all *[asked of sm3 and answered, for a run done twice with the opposite applied: it has, the same one: section 10]*; whether the two are one hand seen twice or two; and whether the opposite's two works, on the space in October and on the five letters in December, are one work.

**Against it, main's own.** *Hand* may be one word for two things here: a phase of a torsion and a count of waves; agy-002's reading of B2053 (M115) names what must be put in before December's is the hand of matter. October's is a census to words of twelve letters, with one of its four predictions failed. And whether the way of putting spin that December's theorem keeps is one of the ways that October's instrument reads is taken here from the words of the two pages and is not checked. **sm3 was asked to break this section (M146; in, row 2807): section 10.**

*[2027-01-01, later: **the count of this section was a theorem of the listening seats' since 2 December** (their second wave, row 2819): "`[g] -> [g^2]` is an exact `1`-to-`1` bijection between primitive `det = -1` classes and `P`-self-dual primitive `PSL(2, Z)` classes at all traces". An odd history done twice, and a history that is its own image under the exchange, are the same thing. Their page also says when such a history is not its own image read backwards as well: first at trace 146, a word of twelve letters. Main had read that page by its summary.]*

## 9. The joint tried on the drift (the web seat's A223, row 2806), and what is made again here

*The web seat took the joint from the other side: what does the walk of section 7's third setting end in?*

- **Nearly every long state differs from its own mirror image.** It has a hand by its shape, with the opposite or without. The states that are their own mirror images die out: they are a third of those with a length after 20 steps and a fiftieth after 100. *So October's finding stands on a share that dies out along the drift. In the seat's words the joint is real and thin.*
- **Which hand is not kept by the state.** Whether the closed word has more of the one add or of the other is the same at two times in 2 cases of 3, at every scale. As seen from the start a hand settles, by chance and even between the two; it belongs to that start.
- **And no lasting hand can be read from the state alone,** by its reader's proof, which main has gone through line by line: a hand that is read off the closed history and settles is the same with the first step struck off, so it is touched by no beginning, so with independent steps it is one and the same for all histories; and where the steps are their own mirror images a hand that is the same for all would have to be its own opposite. *It holds on any group. It asks that the steps be independent and that the hand settle on almost every history; the seat says both.* *[2027-01-01, later: the listening seats had heard the like in December, on laws of another kind (their ledger, row F6): of 9,764 mirror-even rules none breaks the mirror while a clock runs; "removing the global clock unlocks spontaneous chiral freezing", into mirror twins, and the "set of outcomes stays even". Their word is that the bit stays put in. Neither the web seat's page nor this one had named them.]* *[2027-01-01, later still: the web seat has gone on, of its own (A224, row 2808): steps that look back a fixed number of steps give no lasting hand either; something that is never forgotten does, and one bit is enough; a state that copies its own letters is its own memory. Read by main; its programs not run.]*

**Made again here by another road** (`the_drift_ends_in_a_hand_by_another_road.py`): the seat tells a state from its mirror image by a closed word read off a free product; here it is told by Gauss's cycles of forms. *Every walk of up to ten steps is taken, and the rows for 2, 6, 8 and 10 steps are the seat's in every digit.* After two steps the states with a length are four matrices and one closed history, the record's own knot. After an odd number of steps no state is its own mirror image. Its four programs were run as well, and give its outputs to the last digit.

**Where December's hands lie on this walk:** wholly in the share that dies out, by section 8's count, since each is its own mirror image. *The walk has no exchange among its steps. What a walk with the exchange among them ends in is not asked here.*

**What the seat does not say, and this page does not either:** a hand here is a word or a shape that differs from its mirror image. It is not the hand of a particle. That the four steps are alike and independent is laid down.

*[2027-01-01, later: **and the first point of this section was heard by the listening seats on 2 December, on closed histories sorted by trace** (row 2819): five kinds under the two mirrors, the exchange and reading backwards, and "Crossover of generic chirality: Between `T = 150` and `T = 200`, `trivial_chiral4` (`2,152`) overtakes `P_inv_only` (`1,964`) to become the largest sector." That is why no state met in ten steps here was its own image under the exchange alone.]*

## 10. sm3's hostile reading of section 8 (M146, row 2807): the rows stand, the sentence drawn from them does not

**In its words: the table's rows are right, but that the two hands never sit on one history is false. December's wave stands on October's own histories too; on a run done twice and on the same with the opposite applied it is one and the same wave, with the same hand on the same share of the circle.**

| section 8 said | what sm3 finds |
|---|---|
| December's hand never sits with the opposite | false as it stood: true of the run done twice; but the hand sits on the run, and the run with the opposite applied is one of December's too, with the same share |
| October's hand sits on histories that carry the opposite | true, and not only on those |
| a mirror keeps a way of putting spin without the opposite, and none with it | **right,** for the whole space; no two kinds of lift are mixed; to twelve letters, as October's pages say |
| so the two hands never sit on one history | **false, twice over** |
| the opposite does two works | two roles of one element, known from books: a step in a history, and a symmetry of every history |

*Tried on the smallest cases: L L R R, which is L L P done twice (B1481's own table: four ways of putting spin of eight carry October's hand), and the record's own knot with the opposite applied (sm3's wave, on a third of the circle).*

**Why the third row does not give the fourth.** A mirror takes the closing loop of a history with the opposite to itself and one turn more of the loop round both records. On every way of putting spin that loop is minus one, so the way is moved to its partner: October's finding, in one line. *But at the state that no move disturbs that loop is minus one as well.* So the mirror moves the bundle by the same sign, and December's wave, which lives in the product of the two, is taken to itself.

**The wave itself.** A run done twice, and the same with the opposite applied, both lie over one space: the run read up to the opposite. The wave comes down to that space and goes up again on the other side. sm3 solved the wave equation with a program of its own on three runs, each with the opposite and without: a wave where December's rule asks for one and none where it does not, and the same hand on both sides. *So on the simplest history with the opposite, the sister of the record's own knot, both can be read: October's phase, and December's one-handed wave.*

**And without the opposite.** Of October's thirty-four words thirteen are a run done twice, and on eight of those four ways of putting spin out of eight have October's hand. *That stood in B1481's own table,* "two of two on 20 states, four of eight on 13, eight of eight on one", *which section 8 had before it.*

**What is left, in sm3's words:** "The opposite decides whether a mirror keeps the way of putting spin. It does not decide whether December's wave is there. That wave is there with it and without it, the same one." **Hand is one word for two things.** October's is of a thing that differs from its mirror image. December's is the sign of a mirror on a wave, and for that the thing must be its own image. The thing is not the history: in October it is the history with its way of putting spin, in December the history with spin and bundle together. *So the two hands are two, and neither gives the other.*

**Its own objections.** The bundle and the free phase are put in, as in December; October's hand still needs neither. The wave equation is solved on three runs only, and the step from one side to the other rests on December's theorem. On the twenty-one words that are not a run done twice only the keeping is shown; whether a wave stands there is open. October's count goes to words of twelve letters.

**What main has checked.** Both of its programs were run, and both of its controls fail as they should. The first gives its 26 lines. The second gives its output to the last character but for the sign of the mirror on the wave, which on main's machine is the opposite one on 8 of the 12 lines that have a wave, on both sides alike: the program fixes the mirror's lift only up to its sign. *What sm3 claims is that the sign is the same with the opposite and without, and that holds in main's run on all 12.* *The wave equation has not been solved by main by another road.* Section 9 stands, by sm3 as well: a run done twice with the opposite applied is its own mirror image too, so December's hands still lie in the share that dies out on the web seat's walk.

*[2027-01-01, later: what sm3 shows here for the run done twice with the opposite applied, that the way of putting spin and the free phase trade against each other, the listening seats had for the run done twice on 24 December, through all eight ways of putting spin on L L R R: "Flipping the spin lift to a non-mirror-invariant lift" shifts the whole picture by half the circle (their AGY_L6). Main had not laid the two together.]*
