# B2103 — All paths at once, and none chosen

**Verdict: PROVED,** by others: McShane (thesis 1991; 1998), Birman and Series (1985), Bowditch (1996; 1997), Mirzakhani (2007). Made again here from the geometry, by programs that use none of their formulas but the shares themselves. *New, as far as main knows, is one small thing (theorem 3) and that this record has never used the rest.* Data-free. **No history is chosen: all of them stand in it together.**

*Why it was asked.* On 2026-12-24 the author asked whether it is a mistake to think that nature chooses one, and not to let it come out of all of them (P-893). On 2026-12-26 the author said to go on with the questions put in other words (P-947).

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /McShane|Birman.Series/: 0 of 1841 arcs on main match (none); 0 register rows match (none)` (one file of B1816 names the identity as somebody else's step); `VERDICT topic-sweep /all (closed )?(runs|histories|paths).{0,40}(together|by (its|their) own length)/: 2 of 1841 arcs on main match (PROVED 2); 2 register rows match (DONE 2)` (B2054 and B2055, which add up all closed runs for a wave with spin; that is another sum).
- **Literature** (searched on the web, 2026-12-26; extracts): theorem 1 as others give it; that Bowditch has a variation for closed histories, in which the sum is nothing and each of two sides alone gives the same up to a sign, but not his exact wording. Theorem 3, on one round of a history that closes with the two exchanged, main has not found in print and has searched little.
- *Disclosed:* main knew McShane's identity and Bowditch's from memory before it asked, and asked because of them.

## 1. What is put in, beside two things that can be told apart

**Lengths.** The two records are the two ways round a surface with one hole (GM4). The loop round both, which no move changes, is closed to a point; that point is the hole. The surface is given lengths, of the kind that has the same curving everywhere. There are three, for a, for b and for both together, and any will do that keep the loop at a point: x x + y y + z z = x y z for the traces. *So two are free.*

A **path** below is a closed way that never crosses its own track. These are just what histories write (B2102, theorem 7): one for every fraction.

## 2. Set out from the hole

Go straight ahead from the hole, no direction preferred. What becomes of it?

**Theorem 1 (McShane; Birman and Series).** *Nearly every way from the hole crosses its own track. The loop that it has drawn when it does so first is a path, and the directions that end in the path of length l are the share 2/(1 + e^l) of all. So*

> **the shares of all paths add up to one, whatever the lengths are.**

*The directions that never cross their own track have no share at all.*

| lengths of a, of b, of both | paths taken | their shares together |
|---|---|---|
| 1.925, 1.925, 1.925 | the 132 shortest | 1.0000000 |
| 2.094, 2.691, 1.466 | 132 | 1.0000000 |
| 1.628, 3.525, 2.229 | 132 | 1.0000000 |

(`verification/path_shares.py`: the share is also the part of the directions between the ends of the two lines of a path that are nearest to the hole.) *And with no theorem:* 1500 directions followed one by one until each crosses its own track, the way round of the loop read off. a, b and both: 0.253 each, with the share 0.255; at other lengths, both, a and b, 0.376, 0.219 and 0.127 with 0.375, 0.219 and 0.127 (`verification/set_out.py`; 13 of the 1500 in the one run and 28 in the other go on for longer than it follows them, with loops of up to eleven steps; and one of the second is given a loop that no history writes, twice the way (2, 1), because it was not followed far enough: with loops of thirteen steps it is (3, 2)) *[the last two said since Review 102]*.

**If the three simplest are equally long,** a, b and both have 25.46 per cent each, together 3 - sqrt 5, and all the endless rest has sqrt 5 - 2. *Short paths take nearly everything.*

## 3. Close the history on itself

Then nothing is free any more. The lengths are the history's own, and each has an angle beside, since going round also turns. The shares are complex numbers. Each path is counted once for each round.

**Theorem 2 (Bowditch, 1997).** *On a history that closes on itself with its hole left open the shares of all paths add up to nothing. The track of the history has two sides. The paths of one side alone give two over the shape of the end:* the shift of the loop round both, over the shift that the round makes at the hole. *[2026-12-26, sm3, M62 (row 2368): here stood one and not two. The table below counts with half the share, 1/(1 + e^l), as Bowditch writes it, and the page had not said so.]*

**Theorem 3.** *If the history closes with the two records exchanged, the shares of one round add up to a number that has no real part, and the next round takes it back.* *Proof.* Such a round turns the orientation round, so that a path and what the round makes of it have lengths with opposite angles. So the sum over the next round is the first one with its angle turned round, s and its conjugate, and both together are nothing by theorem 2. QED *[sm3, M62: it is theorem 2's in two lines. A round with an odd number of exchanges takes the one side of the track to the other, so the paths of one side are just one from each ring:* **one round is one side.** *Taken so, the number no longer hangs on where one begins, and it has no real part because the other side is at once its opposite and its conjugate.]*

*(In half shares.)*

| the choices of one round | left after one round | after two | one side after two | shape of the end | the one times the other |
|---|---|---|---|---|---|
| **a, the tick** | 0.288675 i | 0 | 0.288675 | 3.464102 | 1.000000 |
| a a | 0.500000 i | 0 | 0.500000 | 2.000000 | 1.000000 |
| a a a | 0.601839 i | 0 | 0.601839 | 1.661575 | 1.000000 |
| a b b, the same history begun elsewhere | 0.015096 i | 0 | 0.601839 | 1.661575 | 1.000000 |
| a a a a | 0.624811 i | 0 | 0.624811 | 1.600485 | 1.000000 |

(`verification/closed_rounds.py`; the shape is made from the motions themselves. SnapPy, a program that knows nothing of this, has the same shapes for these four spaces, the third row and the fourth being one; it reads them the other way, one over them. And with their sign: the one side is - i and the shape + i times the numbers of the table, and the one times the other is 1.) *What is left after one round hangs on where one begins; that it has no real part, and what one side gives, do not.* On the tick it is 1/(2 sqrt 3) in half shares, and 1/sqrt 3 of all in whole ones.

## 4. What main hears in it

*This is a reading.*

1. **There is a weight for every path with nothing chosen.** This record has sorted its histories by hand, by rules, by the least, or has taken them all alike. Here is one that nobody picks: what a straight way becomes if no direction is preferred. It hangs on the length alone.
2. **What cannot cancel has a size here.** *A history says how many and never how much* (the web seat) is true of what stands on one closed history. Of all paths together it is not. They cancel, and one side of them, or one round, does not; and what is left then is no count. It is a length over a length, the shape of the end. *[sm3, M62: the shape was put in with the lengths; the paths give it back and do not make it.* **And when the hole is closed as this line closes it the size is gone:** *with the weight that is right there one round leaves a full turn, or its n-th part with an axis of order n, the same for all six histories that sm3 tried, and two rounds nothing. Closing is what turns how much into how many (P-950; numbers, and no proof).]* **[2026-12-26, scoped: of the histories that this line looks at it is so, and of others it is not.** A history with an odd number of exchanges turns the loop round both records round, so that it can be closed along that loop or along the turn done twice and in no other way (B2064, section 1). One with an even number can be closed so that the turn done twice and k times the loop together are nothing; then one side of the paths gives 2 pi i less k times the length of the loop, and that has a real part (`verification/other_closings.py`: seven closings of three histories, and three of this line's with the numbers of sm3; agy-002 has the general case in work). *What has a hand keeps no size here when it is closed, and where one is kept there is no hand.*]
3. *It is a relation among all the sizes that holds whatever they are, and gives none of them.* That is what the closed line and the SM seat had asked for on the same morning, each alone, with the same picture, Kepler's (rows 2348 and 2351).
4. The founding sentence, that what is there is what remains when a cancelling cannot be completed, is a statement about numbers here: after one tick 1/sqrt 3 of the shares, after two nothing. *With the hole closed, after one round a full turn or its n-th part, and after two nothing.*

## What stands against it

1. It is known. What is this record's is the reading.
2. **Lengths are put in,** and a surface with a hole. The words alone (B2102) know nothing of shares.
3. A *path* is a closed way on the surface, one for each fraction, and so a history that has been stopped. The closed histories of this line, the runs done over and over, stand on the other side of it, as the thing on which the paths are counted.
4. *It fixes nothing.* The sum is one for all lengths. It says of no length what it is.
5. **The hole is left open here.** This line closes it, along the turn done twice (B2064); what the sum is then stands in section 4, at 2 (P-950, sm3). There is a like identity for other ways of closing (Tan, Wong and Zhang, from extracts).
6. The share has the form of the number of fermions at a given energy, 1/(1 + e^l). That is a likeness of two formulas, and nothing is built on it.

## Not claimed

That nature sets out from a hole; that the shares are probabilities of anything in the world; any number beside a measured one.

## Sources

G. McShane, *Simple geodesics and a series constant over Teichmueller space* (Invent. Math. 132, 1998), and his identity as others give it (arXiv:2001.05557, extracts). J. Birman and C. Series, *Geodesics with bounded intersection number on surfaces are sparsely distributed* (1985); B. Bowditch, *A proof of McShane's identity via Markoff triples* (1996) and *A variation of McShane's identity for once-punctured torus bundles* (1997); M. Mirzakhani, *Simple geodesics and Weil-Petersson volumes* (2007); S. P. Tan, Y. L. Wong and Y. Zhang (arXiv:math/0411184, math/0502464), read as extracts: the rest from memory, and theorem 2 in its exact wording as well. *Its numbers are made again here.*

*No seat has found any of this blind: main wrote it down for itself, and no hash of it was public before.*
