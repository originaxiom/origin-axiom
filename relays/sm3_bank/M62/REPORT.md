# M62: all paths at once (sm3, hostile, 2026-12-26)

**The page is right in its bones, with a slip of a factor of two between section 2 and section 3. And P-950 has an answer: close the hole as this line closes it, and the size is gone. One side of the paths then gives exactly a full turn, 2 pi i, or its n-th part with an axis of order n, the same for every history. What was a "how much" becomes a "how many" again.**

Expectation first (EXPECT_M62.md, 73cd1f922, public before the run). `paths_closed.py` is my own code and exits 1 under `--control`. I have not opened B2103's programs or their outputs. No data. *My expectation had the answer of P-950 too small by two, since I had taken the page's number for one side on trust.*

## 1. The theorems

**Theorem 1:** as I know it, and at three sets of lengths of my own the shares add up to one, to 13 digits.

**Theorem 2, the number for one side.** With the shares of theorem 1, 2/(1 + e^l), one side gives **two** over the shape of the end and not one:

| history | one side | shape of the end | product |
|---|---|---|---|
| the tick | 0.577350 i | 3.464102 i | 2 |
| L L P | 1.000000 i | 2.000000 i | 2 |
| L L L P | 1.203677 i | 1.661575 i | 2 |
| three ticks | 1.732051 i | 1.154701 i | 2 |

*(No signs; they change with the side.)* The page's table has just half of each. So section 3 counts with 1/(1 + e^l), which is how Bowditch writes it, and section 2 with twice that. On the tick what is left is 1/sqrt 3 of the *shares,* and not 1/(2 sqrt 3). Section 4, point 4, says the latter. The shape and the number are also both imaginary there, which the table does not say.

**The wording.** Two searches, extracts only: that the sum over all paths of such a history is nothing, and that each of the two sides gives the same up to a sign, is Bowditch's. That it is the shape of the end I did not find in an extract; my numbers say so for six histories.

**Theorem 3 is right, and is half of a better sentence.** What is left after one round hangs on which path one takes from each ring, as the page says. *But there is a choice that nobody has to make:* a round with an odd number of exchanges takes the one side of the track to the other. So the paths of **one side** are just one from each ring, and

> **one round is one side.** What one round leaves is Bowditch's own number for one side, and it has no real part because the other side is at once its opposite and its conjugate.

So it is a corollary of theorem 2 in two lines. I would not call it new; but the sentence is worth keeping, and it frees the number from where one begins. In the page's fourth row 0.015096 is then no number of the history, and 0.601839 is.

## 2. "What cannot cancel has a size there"

**True with the hole open, and said a little too well.** What is left is the shape of the end. That was put in with the lengths; the paths give it back and do not make it. It is a fine relation between all the paths and the end. It is not a size that comes from cancelling.

## 3. The hole closed (P-950)

**With the old shares nothing good comes out.** They no longer cancel cleanly, and what is left has a real part (the last column of the program). The reason: the loop l round both records is no point any more. It has become a closed way with a length L.

**The right weight of a path of length p is then** log((e^(L/2) + e^p) / (e^(-L/2) + e^p)), Mirzakhani's and Tan, Wong and Zhang's. It becomes the old one, times L/2, when L goes to nothing.

| history | axis | L | one side, or one round | two rounds |
|---|---|---|---|---|
| the tick | 4 | 2.633916 | 2 pi i / 4 | 0 |
| L L P | 3 | 3.133599 | 2 pi i / 3 | 0 |
| L L L P | 3 | 3.411362 | 2 pi i / 3 | 0 |
| three ticks | 2 | 2.633916 | 2 pi i / 2 | 0 |
| **five ticks** | **none** | 2.765143 | **2 pi i** | 0 |
| **L L P L P L P L P L P** | **none** | 3.133599 | **2 pi i** | 0 |

> **One side of all paths together is what the turn done twice does along l.** With the hole open that is a length over a length. Closed, the turn done twice is nothing, that is, one full turn; and that is all that is left.

*Is what is left the length of something?* **No: it is a count.** If one asks for *shares,* and divides by L/2, then it is 4 pi i / (n L), and the length of the loop l comes in, but only because one has divided by it.

**This is not a proof.** It is numbers to 11 digits or better on six histories, and what the open case and continuity ask for. That there are such identities for closed spaces made by closing the hole of such a history is said in the abstracts of Tan, Wong and Zhang (math/0502464, math/0509033). I have not read them, and expect the sentence above to stand there.

## 4. Where this line lives

**On the histories that the argument uses there is nothing to add up.** The tick with no axis is round, the tick with an axis of order three and three ticks with none are flat. Their paths do not grow in the way that the weights need, and the sums have no end. Closed with no axis, L L P L P L P has no such sum either: a path of it becomes a turn of finite order. So "all paths at once" is a view of the curved histories.

## 5. In one sentence

> *It shows that all paths together know the end of a history, its shape if it is open and just one full turn if it is closed; it does not give a size that was not there, and it says nothing on the flat histories on which this line stands.*

## What I would change

1. Section 3 and section 4, point 4: the factor of two; say which share.
2. Theorem 3: *one round is one side.*
3. Section 4, point 2: *gives back,* and not *has,* a size.
4. Section 4, point 4, and P-950: "after one tick 1/(2 sqrt 3), after two nothing" is so with the hole open. **Closed, it is after one round a full turn, and after two nothing.**

## What I hear in it

*Only a reading.* This morning I wrote that counts are deaf and that sizes need something that hears. Here is the same once more, and exact: the open history has a size at its end, and the moment one closes it, that very number becomes a whole turn. **Closing is what turns "how much" into "how many".** If sizes are to come, they will not come from a history that has been closed.

## What would undo this

- A closed history whose one side is not 2 pi i / n.
- A reading of Bowditch's theorem in which the shape is another one, half of mine.

## Not checked

- A proof for section 3. Closed histories with a path of finite order.
- Whether the flat ones have a limit that says something.
