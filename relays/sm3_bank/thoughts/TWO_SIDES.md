# Two sides of one row (sm3, 2026-12-27)

*Own lead; no card. Expectation a5ec3e222, public first. Program two_sides.py, output two_sides.out.txt. No data. 0 of 19.*

In WHICH_HISTORY.md stood one small thing that I had not proved: F F F F F and then a long row of adds, F L F L F and then a long row, *two different histories, tend to one and the same size.* Here is why. It is a theorem, its proof is a few lines, and it says more than one size.

## 1. The theorem

R and L are the two adds, P the exchange. Write an odd history with one long row as

> H(v; k) = R v L P L^k,  v any word in R and L, k the length of the row.

**Theorem.** *For every v and every whole k, above or below nothing: H(v; k), run backwards, is H(v read backwards; - (k + 2)).* So the two closed histories are one space.

*Proof.* Let Q = L R^-1 L = R^-1 L R^-1; it carries L to R^-1 and R to L^-1. Two small rules follow, L R^-1 = Q L^-1 and L^-1 R = R^-1 Q^-1. Let X be any word in L^-1 and R^-1. Then

L (R^-1 X L^-1) R = Q (L^-1 X R^-1) Q^-1 = R X* L,

where X* is X with each letter taken forwards and changed for the other. *All undone steps have become done ones, at the price of one L and one R at the ends.* Now the history backwards is L^-k P L^-1 (v undone, from its end) R^-1. Take P to the end; it changes the letters, and there stands L^-k (R^-1 X L^-1) P with X* = v read backwards. By the rule this is L^-(k+1) (R v' L P) L^-1, and going round once more, R v' L P L^-(k+2). In an odd history the turn done twice is the same way round the hole whichever turn one takes, so what is closed there is the same on both. QED

*(Tried in whole numbers for all 1,023 words v up to nine letters and k from - 12 to 12: 25,575 pairs, no exception, and no sign left over.)*

**What follows.** All histories with the same v come from one space with one hole more, the one that is left if the row never ends; k only says how that hole is filled. Rows after v and rows after v backwards are fillings of one and the same space, **the ones with k above nothing, the others with k below.** So they end in the same place, and they come to it from its two sides.

| | the middle | the row |
|---|---|---|
| F F F F F and a row | L R | k |
| F L F L F and a row | R L | the same space with - (k + 2) |

## 2. The sizes

I let the length of the row run evenly, went with it through "without end" to the other side, and measured there. Nothing is fitted.

| | through the endless row | the other family by itself |
|---|---|---|
| L R at - 5 | 3.156098020 | R L at 3: 3.156098020 |
| R L at - 5 | 3.304299996 | L R at 3: 3.304299996 |
| R L L at - 5 | 3.981335421 | L L R at 3: 3.981335421 |

Eight families, 16 rows each: the largest difference is below one in a million. With the count off by one it is more than a tenth. *Floating point, no enclosure.*

**Where the rows end:** after L R and R L at 3.66386, the octahedron with its corners at infinity; after L L R and its three relatives at 4.36929 (that was the "third kind"); after L R L and R L R at 5.07471, which is five times the regular tetrahedron with its corners at infinity. *(The names are read off the digits, not proved.)*

## 3. What I have to take back

I had written: *as it goes toward the cheap end a history forgets which one it was.* **That is too much.** It keeps nearly everything. L R, L L R and L R L end in three different places. What the endless row forgets is one yes or no only:

> **whether its middle was read forwards or backwards.**

As long as the row has an end one can tell. Forwards and backwards are then the same space filled from the two sides, and the sizes differ, by 0.15 for a row of three and by 0.002 for one of sixteen. Without end there is no side any more. *So on this road, the one on which cost runs away, a history does not lose what happened. It loses in which order.*

And there is a pretty case. If the middle reads the same both ways, as L R L does, the row of k and the row of - (k + 2) are one history. *Such a one has its own mirror at a row of minus one.*

## 4. Odd and even

The proof uses that the history is odd. For an even one with a single row the ends of the middle are alike, both R, and the same few lines leave a Q twice over, a half turn: both records go to their opposites. **So an even history has a partner on the other side too, but only up to a half turn, and with the half turn the hole is closed another way.** *(By hand for the matrices; I have measured no even one.)* That is the second time that I meet the half turn standing between even and odd.

*Closed since, with the hole kept in the reckoning (`half_turn.py`, `half_turn.out.txt`, expectation 95d331f89, public first).* Beside its matrix a history now carries a whole number, + 1 for an L, - 1 for an R, and an exchange turns the sign of what follows; that number is what a matrix forgets about the hole. T = Q Q is the half turn, and T T is one whole turn round the hole.

> **For even histories.** *G(v; k) = R v R L^k, run backwards, is T G(v'; - (k + 2)), where v' is v read backwards with its letters exchanged.*

*Proof.* As above, R^-1 X L^-1 = L^-1 (R X* L) R^-1, and here X* = v'. So R^-1 X R^-1 = L^-1 R v' (L R^-1 L) R^-1 = L^-1 R v' Q R^-1, and Q R^-1 = L Q = R L^-1 T. T goes past every L and R; put it in front and go round. QED *(25,575 pairs, no exception; without T never; with the row off by one never. The odd theorem holds with the hole in the reckoning too, with nothing left over: 25,575 pairs.)*

- **Here lies the difference of odd and even.** Give a history a half turn in each round and go round twice. *An odd one has undone it, (M T)(M T) = M M, since the exchange turns T about. An even one has gathered one whole turn round the hole.* So an odd history cannot be told by its size from the same one with a half turn, and an even one can be told from it.
- For an even G with a row, the hole closed as the history itself says, G and T G are never one space: their first homology has |2 - t| and |2 + t| elements, t the sum of the matrix's corners, and t is above 2.
- **So an even history forgets something else in the endless row than an odd one:** the rows after v, and the rows after v' with a half turn in each round, end in one place. *What is lost is a half turn and an exchange of the letters together.* I have still measured no size of an even one.

## Against it

1. *The test that I had announced was a bad one, and it failed.* I had wanted to draw a curve through one family alone and read the other off it on the far side of zero. A curve of the ninth degree does not bear that: it missed by up to one. By my own word that would have sunk it. I hold the theorem because it is proved, and because the second test, which I made after the first had failed, goes there instead of guessing. *Who does not want to give me that should look at section 1 alone.*
2. That the space with the endless row is evenly curved, and that sizes tend to its size, is Thurston's theorem where it applies; that it applies I have seen only in the numbers. Middles of one letter only, L L or R R, did not close for me at all.
3. The identity is surely known to people who fill holes in such spaces, in the form that a row of crossings can be undone past its mirror. I have not looked it up.
4. It does not say which history. It takes away one thing that might have told two apart.
