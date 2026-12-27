# Is it enough if a history comes back nearly? No. But a place at which it nearly turns round holds one

*cld-fermat, 2026-12-27, at the author's word. The question is the one of `PAUSE/A_SECOND_STEP_BACK.md`. Marks and expectations first (`NEARLY/EXPECTATIONS.md`, `18db432d4`), then the programs and their kept outputs, then this page. **The first draft was read hostilely inside this session, with a program of the reader's own; twelve faults, all taken, and the second half of the title is the reader's.** Nobody else has read it. No measured number. 0 of 19.*

## The answer

1. **No. A stretch at which a history comes back nearly holds no family, neither one nor three.** For any given time s, what one round of it holds goes to nought as it stays alike for longer. By the marks set beforehand this is *against us.*
2. **What brings the one and the three is the other half of line 8.** The line says two things: *it closes after an odd number of exchanges,* and *the turn done twice is nothing.* Closed exactly with the end left open, all that stands there taken together is nought as well (rows 2455 and 2469 have this: one is bound, and it is made good by what stands on the edge).
3. **A lead, and no more: there is another kind of *nearly,* and it does hold one.** Not where a history comes back, but where it nearly reads the same backwards with the two records exchanged.

## What was asked

The argument needs a closed history. Under the rule by which nobody chooses the next letter (B2123) a closed one has chance nought, but nearly every history comes back to every closed one as nearly as one likes. I had hoped that a count, which does not move when a thing is moved a little, is there already while the history is nearly back. *Then nobody would have to close a history, or say which.* The builder had said of one that never comes back that then "nothing makes a hand", "not worked out" (row 2455). On *nearly* a sweep of main found nothing.

## How a count is read at a place

Each step of a history has six cells: one place, three ways (the two records, and the way on to the next step), two rules. A closed history whose turn done twice is nothing has one more, a disc over the way gone round twice. Let what is there spread for a time s, as heat does, and take what has stayed on even cells less what has stayed on odd ones. On a closed history all steps and the disc together give the count, for every s. Matter is the forms (B2071), with one number that nothing touches (one family), or with the three signs that two records can carry (three, *on a history that keeps all three; that is one closed odd one in six,* B2123).

## 1. Coming back nearly (`NEARLY/nearly.py`)

| s from 0.3 to 100; the largest | one number | three signs |
|---|---|---|
| closed, the turn done twice is nothing (l r l; l r l r r; nine steps in turn; each keeps all three signs) | **1** at every s | **3** at every s |
| the same, the end left open | 0 | 0 |
| in a drawn history: u, u turned over (l and r exchanged), u ...; the middle round of 1 | 0.056 | 0.010 |
| of 5 | 0.00016 | 0.0014 |
| of 17 | under 0.00001 | under 0.00001 |
| *found and not planted,* in a drawn history of 400,000 letters | 0.0027 | 0.0046 |

*(Found: u of 3, 5, 7, 9 and 11 letters, the longest likeness for each, those left out that are one letter or a shorter u done again. All five keep no sign, so that their last column could not have been three even if they closed.)* With sizes for the cells drawn by chance, but the same when turned over: up to 1.12 for one round, 0.04 for five, nothing to six places for seventeen. *So a number near one, at one place and one time, says nothing.*

**Theorem.** *Let the sizes of the cells be told by the letters at most w steps away, and be the same when l and r are exchanged and the two records with them. Let the numbers have a length that the words keep, and let one round carry them into themselves (the three signs together are such, one sign need not be). (a) If a history repeats u, turned over each time, without end on both sides, one round holds nothing, for every s. (b) If it does so only for m letters on either side, what the round holds falls, for given s, faster than e to the - c m for every c.*

*Proof.* (a) At s = 0 each step holds 1 - 3 + 2 = 0. As s goes on, what the even cells of a round lose is what its odd cells lose: the law is d d\* + d\* d, and over one round d d\* and d\* d have the same trace, since one round carries both into themselves. (b) The spreading is a sum of powers of the law, and the k-th sees no more than k steps away. So the two histories differ from the (m - w + 1)-th term on, and the terms are smaller than (s B)^k / k!, B the largest number of the law. QED
*(The first draft had left out the two conditions. If l-steps and r-steps have sizes of their own, one round holds up to 0.95 and two rounds nothing; `after_the_reader.py`, 1.)*

**No gap.** A wave that goes slowly up and down along a way of length l costs about one over l squared, and its difference along the way, which has the other hand, costs the same. So on a history that goes on waves of both hands lie as low as one likes, two and two; with a sign as well (0.004, 0.001, 0.0003, 0.0001 at 40, 80, 160 and 320 letters).

## 2. Where the one comes from, and what *nearly* does there

In these cells the whole count, one or three, lies on the disc at s = 0, and runs from there into the steps. *(In other cells it lies elsewhere at the start; B2090.)*

- **On the history there is no *nearly* for it.** The edge of a disc has to be closed. Where a history has only nearly come back, the way gone round twice begins at one place and ends at another. What is missing at the edge is as large after many rounds as after one: 1.4142. *Alike is not joined.* *(And a warning: whoever puts the disc there all the same gets a one out of it for small s. The count does not notice; only the open edge does.)*
- **For the matter on it there is.** If the history is closed and the disc is there, but the turn done twice gives the matter a small angle, the count is still nearly one and three, for times short against one over the angle squared: at a tenth, 0.989 and 2.964 at s = 10.

## 3. Turning round nearly *(the reader's find; made again here; a lead)*

Take a place in a history that goes on in both directions, and let the letters before it, read backwards and with l and r exchanged, be the same as those after it, for m steps; beyond that let both sides be drawn. Then there is a turn that leaves this place where it is: time backwards, the first record into the second, the second into the opposite of the first. **It turns the space over. And the count with this turn put in is one, held at this one place, and it does not mind that the likeness ends** (`after_the_reader.py`, 5):

| alike for | s = 0.3 | 1 | 3 | 10 | 30 | 100 |
|---|---|---|---|---|---|---|
| 2 steps | 1.0000 | 0.997 | 0.937 | 0.691 | 0.441 | 0.250 |
| 8 steps | 1.0000 | 1.0000 | 1.0000 | 0.9997 | 0.967 | 0.757 |
| 32 steps | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

**So my thought was right, at another place than I had looked.** *What holds a count is a place that stays where it is.* Coming back moves every place, so it holds nothing. Turning round leaves one.

- *Where is it on the surface of all shapes?* By hand: this turn is the one that belongs to the square, two records equally long and at right angles. A history that passes there reads so. A drawn one passes as near to it as one likes, again and again. Nobody has to close anything, and nobody has to say which history.
- **What speaks against it, and is not worked out.** The count *with the turn put in* is no number of families. To make one of it the history has to be folded at that place, so that it has a beginning there; then the place gives a half, and somebody has to say where the other half is. The turn exchanges two of the three signs and keeps one, so by hand the three signs give one here and not three. And main has it that a folded line cannot do what is wanted, since "its second end hears the sign". *I do not claim that this is a hand.*

## What it says

1. **Line 8 cannot be had by coming back nearly.**
2. **B2123's rule and line 8 do not go together for one history:** under the first a closed one has chance nought, and *nearly* does not help. They stand on two pages, and the argument does not use the first. Where every closed history happens (B2124), *closed* is put in with the first word.
3. **For the argument's page I propose to main, as a weak place:** *"That the history closes, and that the turn done twice is nothing, is put in. A history whose letters nobody chooses has no chance to close, and a stretch at which it nearly does holds no family."*
4. **The question that is left is another one than I had asked:** not *why does anything come back,* but *what makes a place that stays where it is?* The turn done twice being nothing makes two of them. A history that turns round makes one, and does so nearly as well.

## Not claimed

- That these are waves on a space with lengths. They are cells, one set for each letter. On a smooth space the first answer has to come out the same, since without special points nothing is held at a place there (known, from memory); not computed.
- Anything on matter with a direction on a curved history. There the last cell of all counts too, which could be left out here.
- Anything on a history with a beginning. That is the next question, if anybody wants it.

## Expectations

What I had expected of coming back held in all six points. **That there could be another *nearly* I had not thought of,** and the draft said in so many words that there is none. The marks had also asked that a disc put in where none belongs be caught, and the first program did not try it. It is tried now, and only its open edge catches it.
