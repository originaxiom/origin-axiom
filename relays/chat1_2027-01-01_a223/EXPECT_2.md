# A223, second question, before its program is run: is a hand kept?

fam1-v1-unset-03, 2027-01-01. 0 of 19. *Asked after the first output was seen:* nearly every long state has a hand.

Two ways to ask which hand a history has after n steps. Both change to the other under the mirror, and neither needs a
direction laid down by hand.

- **Of the whole:** in the closed word of the state, are there more L or more R?
- **Of the beginning:** looking from the start towards where the walk has got to, is the first letter L or R?

Followed from step T to step 4T, for T = 100, 200, 400: how often is the hand the same?

1. The whole. **Expect: 2 in 3, at every T,** and not rising. The surplus of L over R should spread like a plain walk on
   a line (a central limit law for such counts; from memory), and for that the chance of the same side at T and at 4T is
   1/2 + arcsin(1/2)/pi = 2/3. So this hand would never settle. *85 in 100.*
2. The beginning. **Expect: the same nearly always** (more than 98 in 100 at T = 100, and rising). The walk runs off to
   one end and does not come back (A222), so what it did first stays. *95 in 100.*
3. Half of the histories have each hand, in both ways of asking. **Sure.**
