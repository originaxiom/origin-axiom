# B2106 — What happens when two histories meet, and who says what they agree on?

**Verdict: PROVED.** The algebra is known (Fricke, Vogt) and has short proofs here; where two histories cross is read off their letters by a rule that is known for such surfaces, and is tried on every pair of rings of up to seven letters. *What is this record's is only where it is put.* Data-free; no history is picked, and **no angle here is laid beside a measured one.**

*The question is the web seat's (A173, row 2363): "What happens when two of them meet, and who says what they agree on?" On every page before this one a history stands alone.*

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /Rickards|crossing angle|cross at an angle|angle at which .{0,40}cross/: 0 of 1843 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /intersection number|Gross.?Zagier|joint invariant/: 0 of 1843 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /two (closed )?(histories|geodesics) (cross|meet)|meeting of two histories/: 0 of 1843 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /Fricke|Vogt|Procesi|traces of products/: 27 of 1843 arcs on main match (NEGATIVE 3, OPEN 3, PROVED 21); 3 register rows match (DONE 1, QUEUED 2)` (the traces of the two records themselves, and not of two histories).
- **Literature** (searched on the web, 2026-12-26; abstracts and extracts): how often closed ways of the surface of all shapes cross, and at which angles, has been counted (Rickards, arXiv:1909.04103; Jung and Sardari, arXiv:2101.08768; Darmon and Vonk). *The rule in letters* (Birman and Series; Cohen and Lustig), and that all that can be said of acts on two counts is made of traces of at most three of them (Fricke, Vogt, Procesi): from memory.
- *Disclosed:* that an angle is there, exact and unasked for, as soon as there are two, is the web seat's, with the formula. Main wrote down what it expected before the first run, and nobody else has looked.

## 1. The question

A history acts on two counts. Take from the act M what it has in common with doing nothing: A = 2 M - tr M. Then A done twice is a whole number and nothing else, D(A) = (tr M)^2 - 4 det M: *what a history has by itself is one whole number,* if the records may be renamed by any numbers. The tick has 5. *(They can be renamed by whole ones only, and then it has more: l l r r and l l l l r both have 32 and are unlike, since the first less nothing is twice a whole thing and the second is not; the closed line, M17, and main by hand.)*

Two histories that act on the same two counts are two such things, A and B. *What is there of the two that is there of neither?*

## 2. One after the other

**Theorem 1.** *A B = n + C and B A = n - C, where n is a whole number and C a thing of the same sort as A and B; and n n - C C = D(A) D(B).*

*Proof.* A thing is what has no trace; done twice each is a number, so is the sum of two, and what is left over, A B + B A, is a number too, 2 n. The rest of A B changes its sign with the order, and has no trace. Last, (A B)(B A) = A D(B) A = D(A) D(B). QED

> **Do the one, then the other. What does not mind the order is a whole number. What minds it is a thing, and turns round with it.**

*And what does the whole number count?* If the second can be undone without an exchange, n = tr(M N) - tr(M N^-1), and tr(M N) + tr(M N^-1) = tr M tr N. *(Proof: N + N^-1 = tr N.)* A closed history has as many things as its trace (B2092). **So n is what is left if the second is done, less what is left if it is undone; and the two together are the product of what each leaves by itself.** [2026-12-26]

## 3. Do they meet?

A history that stretches has a line in the plane of all shapes, along which it moves everything.

**Theorem 2.** *If n n is less than D(A) D(B), the two lines cross at one place, at an angle whose cosine is n over the root of D(A) D(B); and this place is the one place that C leaves where it is. If n n is more, they do not cross. Then C has a line of its own, the one that meets both at right angles; and if D(C) is no square it is the line of a third history.*

*Proof.* C has nothing in common with A nor with B (the number of A C is nought, for A C = - C A), so its line, or its place, is at right angles to both, or on both. By theorem 1 its own number is n n - D(A) D(B). Below nought it turns the plane about one place, above it has a line. That a line of whole numbers whose own number is no square closes on itself is known. QED (`verification/one_two_three.py`: 849 of 849 pairs that cross do it where C stays; six thirds, written out as rings, five of them different, each at a right angle with both somewhere.)

So where they meet there are two shares, *what does not mind the order, and what does,* n n and - C C over D(A) D(B), and **they add up to one.**

*And who says what they agree on?* **Where they cross, the order says where:** what is left when the one order is taken from the other is the place where both stand. **Where they do not, it names a third that is square to both,** on which neither stands *(the closed line, M17: of 300 pairs 58 cross; here stood* the order does*).*

## 4. Where, in the letters

Write both as rings of l and r.

**Theorem 3.** *Two histories cross just where the one reads a W b and the other b W a: before and after are exchanged, and what lies between is the same. (Or so, if the other is read against its direction, last letter first and l for r.)*

*Proof.* The plane of all shapes is laid out in triangles, and a line that goes through them cuts off one corner of each, on its left or on its right: these are its letters. Any two lines through one triangle share a side of it; follow both, there and back, for as long as they pass the same sides: that is W. Where they part before W the one comes from the left and the other from the right, and where they part after W likewise. They cross if the one that came from the left leaves to the right. QED (`verification/two_meet.py`: 39 rings of up to seven letters, 105,340 pairs of places, 27,068 crossings; letters and acts never disagree.)

> **ab is not ba is where this record began. It is also where two histories meet: here the one says ab, and there, around the same, the other says ba.** *[The same figure and not the same thing: there a and b are the two records, here l and r are two moves; the closed line.]*

The web seat had come to it from the other side on the same morning (A174, row 2367): write one row before the other, and the other before the one. *They agree on everything but on who was first.*

## 5. Three, and no fourth

**Theorem 4.** *Of three, A B C is again a number t and a thing. The number changes its sign when the ring of three is read the other way round, and its square is given by the pairs. Of four nothing can be said that is not said by threes and pairs,* if the threes are given as things and not by their numbers alone.

*Proof.* Let t be the number of A B C. By theorem 1 that of A C B is - t, since B C + C B is a number and A has none. The things without trace have three dimensions, so any three of them have the volume t, whose square is the determinant of the pairs, up to a sign that is the same for all; and any four hang together. QED (4,000 threes and fours tried, none against it.) *That all that can be said, however the records are named, is made of these, is known* (the first theorem on what does not change; from memory).

| | what is there that was not there before |
|---|---|
| **one** | a whole number of its own |
| **two** | how much they have to do with each other, a whole number; and where |
| **three** | *which way round,* a sign and nothing more |
| **four** | nothing |

*Why just three?* Because two records make three products, the first with itself, the second with itself, and the one with the other. A thing that acts on them is one of three dimensions, and no more.

## 6. What main hears in it

*This is a reading.*

1. *How much is not a thing that something has; it is said of two* (the web seat). **And there it is a whole number beside two others.** In the words of B2105 it is locked: it cannot be made a little larger.
2. An angle needs no unit. It is the first *how much* in this line that nobody had to put a length in for.
3. *Alone, two and three* is not *one, two, many.* It stops by itself.

## What stands against it

1. All of it is known.
2. *There are endlessly many pairs, and somebody will have to say why these two* (A173). Nothing here says it. The sign for three is there for every three.
3. **That two histories act on the same two counts is put in:** somebody has to say how the records of the one are the records of the other. Two rings mostly meet at more than one place and at more than one angle; l r and l l r r meet at eight.
4. That three stops there is a matter of two records. With three records it would be another number.
5. *Three* is the number that this record would like to see, and it saw it.

## Not claimed

That an angle between two histories is an angle of anything that has been measured; that the three here is the three of the families; that a reader has gone through it: none has.
