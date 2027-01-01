# A224, after the first output, before the second program

fam1-v1-unset-03, 2027-01-01. 0 of 19.

**What came out against me.** Above the edge, W's share was to rise with T. At p = 0.9 it does. At 0.8 it stands still
(0.911, 0.909, 0.913), and at 0.625 and 0.7 it *falls* (0.811, 0.791, 0.762 at 0.7).

**What I think it is.** k is small, 1/16. So the lasting part of W is weak and overtakes the blind part only late. And W
answers to something else as well: to the *product* of "more of one record than of the other" and "more adding than
taking back". That product too changes its sign under both mirrors. It is strong, and goes as n^(2a - 1) against n^(1/2)
for the blind part, so below a = 3/4 (p = 0.8125) it fades, and it is what is seen at the start.

**To test it:** the walk is followed step by step to 6400 and from there in blocks, where a block's W is its mean answer
to the steps taken plus a blind part. The mean answer is worked out from the chain of letters for any four weights.

**Expect:**

1. Control: the mean answer agrees with walks of fixed unequal weights, to 2 in 100. The product term is at least ten
   times as strong as k. *80 in 100.*
2. At p = 0.7 the share falls further, turns, and rises: the turn beyond T = 10^5, and by T = 10^12 above where it
   turned by at least 0.05. *75 in 100.*
3. At p = 0.5 it stays at the 0.672 foretold, at every T. *85 in 100.*
