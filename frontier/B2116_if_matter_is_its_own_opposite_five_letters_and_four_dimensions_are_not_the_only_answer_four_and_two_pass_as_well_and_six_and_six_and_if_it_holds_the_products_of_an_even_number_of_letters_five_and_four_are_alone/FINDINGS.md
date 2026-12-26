# B2116 — If matter is its own opposite, five letters and four dimensions are not the only answer: four and two pass by the same lines, and six and six; if matter is the half with an even number of letters, five and four are alone

**Verdict: PROVED,** by hand and by matrices and whole numbers (`verification/which_numbers.py`). *Found by a cold reader of Review 102,* who had `docs/THE_ARGUMENT.md` whole, with the arcs on which it rests, and had been asked to break it (2026-12-26). Main has proved it again, and it is so. **It takes the word *only* from the fourth sentence of the argument as that page stood,** and one line of the page is said otherwise since. No theorem of B2082 falls: it speaks of the even half. Data-free. **0 of 19.**

## The question

The argument asked for as many letters as leave exactly one number of further dimensions in which matter has a hand, and said: *the only answer is five letters and four dimensions.* That was proved for matter that is the products of an even number of letters (B2082). Then the page took another line in its place, that **a field of matter holds all products and is its own opposite** (B2097, B2098), called it *the same, said otherwise,* and kept the answer. *Is it the same for every number of letters?*

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /four letters.{0,40}two (further )?dimensions|six letters.{0,40}six/: 0 of 1856 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /own opposite.{0,120}(even|odd) number of letters/: 1 of 1856 arcs on main match (PROVED 1); 1 register rows match (DONE 1)`.
- *On record, and nobody had laid it beside the page:* B2091's own output has the line *4 letters, 2* for all letters turned, and B2095 says that every even number of letters with four turned leaves one number, two. B2097 has its second theorem for numbers of dimensions that four divides, and nobody asked what the others do if the number of letters is even.
- **Literature** (from memory): which spins can be their own opposite in which number of dimensions, by a rule that goes round after eight; that the products of N letters are the two spinors of 2N directions, their own opposites truly, up to a sign, or not at all, by a rule that goes round after four in N.

## What is put in

The argument's lines 1 to 12 as they stood: D further dimensions, D even; three directions of a history, which a turn takes over; one field of matter with a spin in all D + 3 directions, the history's own spin beside, a direction of the history, and all products of N letters; it is its own opposite; the turn, done twice, is nothing, and does the same to every letter. And what stood on no line: that the sums over what is left vanish.

## 1. When there is such a field

**Theorem 1.** *For an odd number of letters there is one in every even D: with all letters turned if four divides D, with none turned if not. For an even number N there is one only if D is 2 N - 6 up to a multiple of eight; then the turn may take all letters over, or none.*

*Proof.* The field is joined to itself in its law by the pairing C of the spins, the pairing of the own spin, and the pairing P of k letters with the N - k others.
(a) *The turn has to leave the law alone.* It is i times the product of the three matrices of the history's directions. Taken through C it leaves the law's matrices as they are if D is 2, 6, 10 and so on, and turns their sign if four divides D (the pairing takes each matrix to plus its transposed in the first case, to minus it in the second). The letters bring the sign of k letters times that of the N - k others: (- 1)^N if all are turned, and 1 if none is. So with four dividing D, N has to be odd and all are turned; else N is even, or none is turned.
(b) *The law has to be there,* for the values of the field anticommute: what joins it to itself has to be symmetric. The spins' part is symmetric for D = 6, 8, 14, 16 and not for D = 2, 4, 10, 12; the own spin brings a minus. So P has to be symmetric for D = 2, 4, 10, 12 and not for the others. If N is odd, k letters are never paired with k, and either can be had. If N is even the products of N/2 letters are paired with one another, symmetrically just if N/2 is even. So for N = 4, 8 and so on, D is 2 or 10; for N = 6, 10 and so on it is 6 or 14. QED

## 2. When its sums vanish

**Theorem 2.** *With all letters turned the sums vanish just if D is at most 2 N - 6. With none turned they never do.* *Proof.* What is left has one hand for an even number of letters and the other for an odd one. The sum of (- 1)^k times the p-th power of the charge over all products is what stands at the p-th place of the product of 1 - e^x over the N letters. That product begins with x1 x2 ... xN, and goes on in steps of two, for the charges add up to nothing. So all powers below N give nothing, and the N-th does not. Asked for are D/2 + 1 and every second one below it, and by theorem 1 that is even or odd as N is. So N must not be among them. With none turned all has one hand, and by theorem 1 D is 2, 6, 10 and so on; there the power nought is asked for as well, which counts, and nothing is taken off. QED

## 3. How many numbers of dimensions are left

| letters | matter holds all products and is its own opposite | matter is the products of an even number of letters |
|---|---|---|
| 3 | none | none |
| **4** | **2** | none |
| **5** | **4** | **4** |
| **6** | **6** | none |
| 7 | 4, 8 | 4, 8 |
| 8 | 2, 10 | none |
| 9 | 4, 8, 12 | 4, 8, 12 |

*(For an even number of letters the even products are their own opposites in charge: where four divides D that is no hand, and elsewhere the power nought does not vanish.)*

> **"Exactly one number of further dimensions" has three answers if matter is its own opposite: four letters and two, five and four, six and six. It has one if matter is the half with an even number of letters: five and four.**

*In all three the number of dimensions is twice what the letters are more than three.* Four letters in two dimensions leave 1 + 6 + 1 of the one hand and 4 and its opposite of the other; six in six leave 1 + 15 + 15 + 1 and 6 + 20 + 6. Both are whole and sound as far as these sums go.

## 4. What it does to the argument

- **For five letters nothing changes:** there the two ways are one (sm3, B2098, section 3), with the same force, the same three families and the same list.
- **The word *only* does not follow from the lines as they stood.** One of these has to be put in: that matter is the half with an even number of letters; or that the letters are odd in number, *which is to say that a thing can be told from its opposite by its charges;* or that a thing and its opposite have unlike hands, which is what *four divides D* says. The page takes the first, *in the place of* the line on opposites, so that it has as many lines as before. *[Since the night of the same day it takes none of them: it puts the five in openly, and the four comes with it (B2119).]*
- *It trades a line for a line,* the page had said of the line on opposites. **The trade was not even:** it lost the answer.
- **And one thing was on no line:** that the sums vanish. Matter with five letters has a hand in four, eight, twelve dimensions and so on; it is the sums that leave four alone. Line 4 says it now.

## What stands against it

1. *Nothing is asked here but these sums.* What a whole space that is turned over may ask besides has been looked at for five letters and four dimensions only (rows 2337 and 2339).
2. Whether four letters in two dimensions, or six in six, would be a world in any other sense nobody has asked. *In two dimensions a force has no waves of its own.*
3. Odd numbers of further dimensions are left out, since nothing has a hand there.

## Not claimed

That this is a reason for five. It takes one away.
