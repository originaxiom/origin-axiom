# A221, before the program is run: a rule that only goes forward, and the hidden runs

fam1-v1-unset-03, 2027-01-01. 0 of 19.

**The question of A220.** The map of the whole holds only moves that can be undone. Take a rule on the two letters
that cannot be undone and keeps the common point (odd determinant). It sends words to words. A hidden run is, on our
two letters, x to w x w^-1 with one word w. What does the rule do to w? Is the new word still one of a hidden run?
Does odd stay odd?

**How it is asked.** The two letters with the half turn joined are three half turns p1, p2, p3 with nothing between
them: A = p1 p2, B = p2 p3. The four loops of the seam are the words in which the three occur with equal parity, as p1
p2 p3 and its like. Every word with even counts of both letters is a word in the four loops, in one way. It is hidden
when it becomes nothing as soon as any one of the four loops is made nothing. So hidden or not, and odd or even, can
be read off any word.

**What I expect.**

1. The reading gives back the 84 of A216 with their kinds. **Sure;** a control. 2. Moves that can be undone keep
hidden runs hidden and keep the kind. **Sure;** a control. 3. Rules that cannot be undone do *not* keep hidden runs
hidden. **Likely.** A rule stretches a small loop round one point into a longer way that goes round others too. 4. *I
do not know* whether some such rule keeps all or some of them, whether the kind survives where hiddenness does, or
whether the way back is possible: a run that is seen and becomes hidden.

**What would be an arrow:** hidden runs come to light under the rules that only go forward, and no seen run ever goes
into hiding; or the other way round. *What would be none:* both happen, or neither.

**Counts against me:** in 3, a rule that cannot be undone and keeps them all.
