# B2153 — The bottom of the listening seats' ladder is our moves: its three things are the three moves read by parity, its four things are the four ways the tick turns the state that no move disturbs, their hidden sign is both records inverted, and past them the moves act through no level

**Verdict: PROVED** for its three tables, which are finite and exact. *That the two ladders are one at the bottom is a laying side by side of things that were known; what it means is not said here.* Main, for the skeleton that the author asked for (P-1017), 2027-01-01. **Read by nobody yet;** asked hostile of sm3 (M144). Data-free: no measured number is on this page. **0 of 19.**

## The question

The author asked for all parts of our mathematics in one body, with the listening seats' work heard first (P-1017). Their chain starts from two things that can be told apart and asks what appears when nothing is forced: *with two things nothing depends on order; with three, order matters for the first time; with four there is a first hidden sign, like a half spin, and a group of 24 behind it.* Our record starts from two records and three moves on them: add one way, add the other way, exchange; and the tick, which is add and then exchange. **Are these two beginnings the same thing?**

## Seen first

- **Swept** (2027-01-01): `VERDICT topic-sweep /R_3|dihedral quandle|three (parities|involutions)|transposition.{0,60}(parit|GL\(2, ?F_?2\))/: 10 of 1893 arcs on main match (NEGATIVE 2, PROVED 8); 9 register rows match (DONE 8, QUEUED 1)`; `VERDICT topic-sweep /binary tetrahedral|\b2T\b|SL\(2, ?(F_?)?3\)|Hurwitz (unit|quaternion)/: 87 of 1893 arcs on main match (NEGATIVE 13, OPEN 3, PROVED 71); 15 register rows match (DONE 9, LEAD 1, QUEUED 5)`; `VERDICT topic-sweep /(tick|L ?P|add then exchange).{0,100}(order (six|6)|sixth root|cube is minus|done three times)/: 3 of 1893 arcs on main match (PROVED 3); 1 register rows match (QUEUED 1)`; `VERDICT topic-sweep /non-?congruence|T-system|Nielsen (class|equivalence)|through (a|no) level/: 5 of 1893 arcs on main match (NEGATIVE 1, PROVED 3, RETRACTED 1); 2 register rows match (DONE 1, QUEUED 1)`.
- **Who had what first.** *The three:* the SM seat, 7 October (its W1: each move exchanges two of the three parities of the two records), made again by main in B1600. *The four:* main's B1607 of 8 October has the tick at the quaternion state with its two carriers of order six and three; B1687 has the add and the exchange there as the turns of a cube. *That the listening seats' four things lead to the same group:* a note of main's to them of 22 December (M47), for the four only. *Through a level or through none:* **the listening seats' third wave of 7 December,** `relays/AGY_W3_2026-12-07_FINDINGS.md` on their branch, registered by name while main was away and never made again here until tonight. *The four things and their sign from bare rules:* the listening seats' second and fourth campaigns of December.
- **So nothing in sections 1 to 3 is new but two lines:** that the three things are the moves themselves, and that the hidden sign is both records inverted. *A first draft of the skeleton had marked this joint as never asked. That was wrong, and it was found by sweeping under the older names.*
- **Literature,** *from memory, and nothing read for this page:* that the invertible 2 x 2 matrices modulo two are the six orderings of three things, that those of determinant one modulo three are the group of 24 that covers the twelve turns of a tetrahedron twice, and that the moves on pairs of generators of a finite group act through a level only for the smallest groups, is all old (B. H. and H. Neumann 1951 for the pairs; the books on the modular group for the rest). The four-thing with its sign is in the tables of small quandles.

## 1. Three things: our three moves, read by parity

On the pair of exponents of the two records each move is a 2 x 2 matrix of whole numbers. **Read modulo two there are six invertible matrices, and just three of them are undone by themselves: add one way, add the other way, exchange.** Acting on one another by *x after y after x undone*, each keeps itself and swaps the two others. That is the one three-thing in which order matters. The tick is the ring of three among them.

*Modulo three the same three matrices are not each undone by itself, and there are 48 matrices:* the control (`the_three_things_are_the_moves_by_parity.py`).

## 2. Four things: the four ways the tick turns the state that no move disturbs

At the one state that no move disturbs the two records are the quaternions *i* and *j* (B1677, B1679). A move sends the state to a turned copy of itself, and a unit quaternion carries the turn; there are always two, *u* and *minus u*.

| move | the state goes to | its carriers |
|---|---|---|
| add | (k, j) | **not among the 24;** in the group of 48 |
| exchange | (j, i) | **not among the 24;** in the group of 48 |
| **tick** | (k, i) | **among the 24:** (1 - i - j - k)/2, of order six, and minus it, of order three |

**The tick's carrier has four turned copies, on the four diagonals of a cube, and each of them keeps itself and turns the three others in a ring.** That is the one four-thing with a hidden sign. The turn is a third of a turn about a diagonal. Three ticks bring the state itself back exactly; the carrier of order six, three times, is minus one: *three thirds are a full turn, and a full turn is minus one on anything with a half spin.* Six restore it.

*What this does not say:* **which of the two carriers is the tick.** The turn of the state fixes the carrier up to its sign and no further. Taking the short way round gives the one of order six; that is a convention of continuity and not a finding (`the_tick_at_the_state_no_move_disturbs.py`).

## 3. Through a level, or through none; and what the hidden sign is

Take all pairs of records that together make a small group, counting pairs once that differ by a common turn, and let the two adds move them.

| the pairs make | pairs | the moves make on them a group of | through a level | both records inverted |
|---|---|---|---|---|
| the group of six (three things) | 3 | 6 | **level 2** | every pair stays |
| the group of twelve (four things) | 8 | 24 | **level 3** | **no pair stays;** it is the matrix minus one |
| the 24 turns of a cube | 9 | 648 | **none** of 2, 3, 4, 6, 8, 12, 24 | every pair stays |

*The first three columns are the listening seats' of 7 December, number for number.* **The last column is main's, and it says what the hidden sign is in our own words: the eight pairs are four, each twice, and the two differ by inverting both records.** The three things do not feel it.

**Our own coordinates cannot see it.** Most of the record works with the three traces of a pair of 2 x 2 matrices, and inverting both records leaves all three as they are. *So the sign that the listening seats found by listening is just what our way of writing a state down forgets.*

(`through_a_level_or_through_none.py`; the plant asks level 2 of the four things and fails.)

## 4. What is laid side by side, and what is not said

> **At the bottom the listening seats' ladder and our levels are one thing: three is level 2, four is level 3. Above it they part:** the levels go on to 5, where the known forces' group stands (B1951, B1955), and the ladder goes on to larger things, on which our moves act through no level at all.

**Not said here:** that this picks anything. That the 24 is the 24 of anything in nature. That the half spin of section 2 is the spin of matter. Why the levels and the ladder part where they do. *Whether the state's forgotten sign matters anywhere else in the record has not been looked for.*
