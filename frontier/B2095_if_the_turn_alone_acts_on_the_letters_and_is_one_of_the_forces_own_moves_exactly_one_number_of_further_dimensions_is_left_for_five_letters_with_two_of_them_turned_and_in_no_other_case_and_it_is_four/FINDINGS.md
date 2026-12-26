# B2095 — If the turn alone acts on the letters, and is one of the force's own moves, exactly one number of further dimensions is left for five letters with two of them turned, and in no other case; that number is four, and what there is then is the force of the Standard Model with three whole families, each state once; for a turn of any other kind, or if something else runs along the history, there are more cases; strictly counted it is the shortest list that this line has had to the fuller end, fifteen choices and no number beside the plain theory's twelve and three

**Verdict: PROVED** for its theorem (by hand, and by machine; data-free), given B2085 and B2091. **It is agy-002's,** found while counting strictly what B2091 costs (M159, harvest row 2320; its expectations first, with its own code to nine letters). Main has made it again by a program of its own, with the short proof below. *And has looked for holes before anybody else did, and found two:* the turn has to be one of the force's own moves (section 1), and nothing else may act on the letters along the history (section 1a). *The second puts a line back that the count had let go.* sm3 had seen the case and called it the nicest thing in its table, and would not take it as a gift, since two of five had to be chosen (M51). **By this line it need not be chosen.** A hostile reading is asked of sm3 (M55). It bears on P-936, where three and two come from. No run is picked. **0 of 19.**

![How many numbers of dimensions are left?](figures/exactly-one.svg)

## The question

The board and `docs/THE_ARGUMENT.md` have a line that says: there are as many letters as leave exactly one number of further dimensions. With a turn that leaves the letters alone that gives five, and four dimensions (B2082). Two more lines then part the five into three and two. *What does the same line give if the turn does something to the letters?*

## What is put in

- B2085's algebra with N letters; a closed odd history with no axis on which just three waves with a direction stand; matter is what is odd and stands among the changes of places (B2091).
- The turn done twice is nothing, since the history closes so. Then it takes a number m of the letters to their opposites and leaves the others.
- **There are as many letters, and as many of them turned, as leave exactly one number of further dimensions without an anomaly.**
- **The turn does something to the letters, and it is one of the force's own moves,** an element of SU(N): m is even and is not nothing.
- **Nothing else acts on the letters along the history,** so that the turn does the same at both of its special points. *(Something on the two records changes nothing here; no special point feels it, B2087.)*
- *Not put in:* five; two; four; three and two; that something parts the letters.

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /exactly one number of (further )?dimensions|one number of (further )?dimensions/: 2 of 1834 arcs on main match (PROVED 2); 1 register rows match (DONE 1)` (B2075 and B2082, with a turn that leaves the letters).
- **B2082** (the same line with nothing turned: five and four), **B2091** (the table for five letters), **B2074** (the half-turn that parts two from three, put in by hand, with matter doubled), **B2075** (with matter as things, a field along the history leaves two dimensions and not four).
- **Literature** (from memory): anomalies in D dimensions, Frampton and Kephart, Alvarez-Gaume and Witten (1983).

## 1. Exactly one

**Theorem. If N and m are both odd or both even, there is no end to the numbers of further dimensions in which nothing has an anomaly. If N is odd and m is even there are (N - 3)/2 of them, and m/2 - 1 more once m is above two (agy-002). If N is even and m is odd there are (N - 2)/2, and (m - 3)/2 more once m is above three. So exactly one is left in four cases: five letters with none or two turned, and it is four; four letters with one or three turned, and it is two.**

*Proof.* What stands has the sum of charges (B2091) half of a product over all letters of (1 - e^x) and a product of (1 - e^x) over the letters turned and (1 + e^x) over the others. As the charges add up to nothing, these are products of sinh and cosh of x/2: the first has the parity of N and begins with degree N, the second has the parity of m and begins with degree m. In D dimensions the parts of degree D/2 + 1, D/2 - 1 and so on have to vanish; they are odd if four divides D, and even if not. If N and m have the same parity, parts of the other parity are never there, and every second even D will do. If not, each product stands alone against its own kind of D, and that will do just as long as D/2 + 1 is smaller than the degree with which it begins. Count: for the degrees 3, 5 and so on below an odd N there are (N - 3)/2, for 2, 4 and so on below an even N (N - 2)/2, and the same with m. For one in all, N is five and m at the most two, or N is four and m at the most three. QED (`verification/one_number.py`, every turn of three to nine letters.)

| the one number | letters | turned | one of the force's own moves | does something | the measure stands |
|---|---|---|---|---|---|
| 4 | 5 | none | yes | no | up to a sign |
| **4** | **5** | **2** | **yes** | **yes** | up to a sign |
| 2 | 4 | 1 or 3 | no | yes | **on the history itself** |

*So the line that gave five letters and four dimensions gives the parting into three and two as well.* **Four and one is shut out by the same line,** since with four turned two numbers are left, two and four.

## 1a. If something else runs along the history

Then the turn does different things at its two special points, and the line has other answers (`verification/two_points.py`, three to eight letters, the turn one of the force's own moves at both points).

| letters | turned at both points; at the first alone; at the second alone | the one number |
|---|---|---|
| 5 | 3; 1; 1 | 2 |
| **7** | 0; 0; 2, and 1; 1; 1, and 2; 0; 2 | **4** |
| 7 | 1; 3; 3, and 2; 2; 2, and 3; 1; 3 | 2 |

*Letters along which something runs drop out of the product that has to begin late, and so seven do what five did.* With five letters and four dimensions nothing else can run along; but five is what is asked. **So this line has to stay on the list.** agy-002's count had let it go, with the old line that nothing runs along the turn; main had taken that over, and saw it an hour later.

## 2. What is left

- **The force:** what goes with the turn, SU(3) and SU(2) and a charge, 12 states. *Nothing else has to part it.*
- **Matter: three whole families,** Q, u, d, L, e and a neutral one, each state once in each. Those with an even number of the two turned letters stand on degree one, of the one hand; those with an odd number on degree two, of the other, and are written as their opposites (B2091, section 5). No field has to be its own opposite.
- **Doublets that can give mass, five of them** (`verification/whole_list_two.py`). *The simplest has no coloured partner of its own* (agy-002): of the change *a letter goes to a number, on the volume,* T leaves just the two weak letters'. One more is among the changes of a letter to two, and three are among the places' even changes.
- *What nobody has seen:* of the 112 ordinary changes all but the 12 of the force and one doublet. **Among them are three coloured triples with just the charge that a doublet's partner would have,** so that matter can decay by them. That the first doublet has no partner is no gain while these are there.

## 3. Strictly counted

*By agy-002, but for the last row, which has one line more than its count (section 1a); it is asked to say whether that is right* (M160).

| | to the short end: the forces and three families | to the fuller end: and what gives mass, with its value |
|---|---|---|
| **the plain theory** | 8 and the three | 12 and the three |
| the history, the turn leaves the letters | 15 and none | 17 and none |
| the history, all five turned (B2091) | 15, or 14 said more tightly | 17, or 16 |
| **the history, two of five turned** | **14 and none** | **15 and none** |

*One more in each history's row if the line on the list is charged twice; one more in the last column if it is charged that the other scalars have no value; and one more in the last row if* the turn is one of the force's own moves *and* it does something *are charged as two,* since either can be refused alone. What goes from the list of `docs/THE_ARGUMENT.md` as it stood: that something parts the letters, and that it parts them into three and two. What comes: that the turn does something to the letters, as one of the force's own moves. *The plain theory cannot use it:* it has no turn, all its matter has one hand, and there four and one passes as well as three and two.

**So to the fuller end the history is three or four choices longer, and has no number where the plain theory has three families put in.**

## 4. What it costs

1. **The measure stands only up to a sign** (B2091). *And if one wants it to stand on the history itself, the same line has the other answer: four letters and two dimensions.* With all five turned it stands, but there the line alone leaves endlessly many, and it needs that a field is its own opposite.
2. *The clause about sorts stays:* 65 odd changes of the letters stand as well and have to be shut out.
3. At both special points only the Standard Model's force is felt, so terms there part the three strengths, and no relation is left (B2086, B2087).
4. The scalars that nobody has seen are still there, and four doublets too many. *How many numbers stay free with this list nobody has counted;* it will be more than B2089's, since the smaller force forbids less.

## What stands against it

1. **The line that does the work is made for this.** Why should exactly one number of dimensions be left? Nobody has a reason. *But it was there before, for five and four, and it now gives three and two as well.*
2. **That the turn is one of the force's own moves carries weight.** If the turn is the way that the force itself has along the closed history, it is so by itself; if it is a sign put on from outside, it need not be, and then a world of four letters and two dimensions is there beside this one.
3. **That nothing else acts on the letters carries weight too.** If the force has a way along the history that is not the turn's, there is a world of seven letters, in four dimensions like this one.
4. That the turn does something to the letters is put in. If it does nothing, the same line gives five and four and no parting.
5. That matter is what is odd among the changes of places is line 12 of the argument, and has no reason.
6. *It is known what one wanted to find.*

## Not claimed

That the turn does this. That the Standard Model has been derived. Any number of nature.
