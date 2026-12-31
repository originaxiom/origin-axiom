# M129, what I expect, written before any program

Seat sm3, 2026-12-31. Opened: the one note that main names, `relays/claims/physical_registration/REGISTER.md` @ da924d7b9, and rows 2723 to 2729. Not opened: its expectations, its programs, its outputs, and everything else on that branch. No measured value.

*What is said below was worked out by hand from the note's own conventions (its section 1). A program of my own will then try to break it.*

## The three questions

**(1) Section 3 holds.** The step is one line: the logarithm of a visible size is a known thing minus k times what the hidden ones add, so the same visible sizes mean the same hidden part, and evens against odds make a table that gives the totals back. **It uses that the activities of the visible are known and held, wholly,** and says so. Without it there is nothing left: for any hidden crowd whatever, and any visible one, there are activities that put both at rest. I expect to show it by an example in which the hidden changes a great deal and no visible size moves.

**And the sentence on main's pages (row 2726, M129) says more than the note does.** *No change can pass unseen* is not so: only a change of a *traversal total* is seen. Two kinds of change pass: copies of a run against copies of the same run gone round twice (the note says it), and, once other families are hidden, a run against the same run read backwards (the note does not need it, for its hidden ones read alike both ways).

**(2) A little more than that a table has an inverse, and not much.** For a finite list it is just that, and any table drawn by lot would do as well. For the endless list something is needed besides, that nothing blind is left at infinity, and that the note proves. The law of rest enters only by this, that a visible size is a known one-to-one function of what the others add.

## Two things that the note does not have, expected by hand

**(A) Three readers are enough for one hidden total, exactly, with the whole endless family hidden.** The note's road goes through an alternating sum over all larger readers. With u_c for what the hidden ones add to c (the size-equation divided by k), and a odd, a > 1:

    X_a = ( 3 u_(a-1) + u_(a+1) - 2 u_(a, a-1) ) / 2,        X_1 = ( 3 u_(2) - 2 u_(1,2) ) / 2.

It comes of this: a run of two digits (a, a-1) meets a hidden (d) in 2 min(a,d) + 2 min(a-1,d), less 2 if d = a. If so, the price in precision of section 2 and the blind example of section 4 belong to the readers that were chosen, and not to the crowd. *Fails if any odd d up to 25 gives another count.*

Also: on odd single digits (a-1) and (a+1) together count just as (a) twice, so the *cost* that a hidden (a) feels is the mean of what its two neighbours feel, up to known terms.

**(B) It is not special to the odd digits.** Take any hidden c and any w: the run c n times and then w meets every d in n I(c,d) and something bounded. So, dividing by n, what a hidden c feels is the limit of what its visible near-copies feel (the bound I <= 2 l(c) m(d) lets the limit go through the endless sum). Hence *whatever family is hidden, as long as each of its runs has visible ones that go round it again and again,* the visible sizes and their activities tell what every hidden run feels; k is not even needed. If the activities of the hidden are known too, they tell every hidden size. *Fails if I(c^n w, d) - n I(c,d) is not constant from some n on.*

I know from books, and have not checked, that on a closed surface the crossings with all closed curves fix a crowd of curves; (B) is a cousin of it.

**(C) A factor nobody knows.** If all visible single digits have one common unknown factor in their activities, this is confused with a change of X_1 and of nothing else. Runs that have a digit 1 in them tell the two apart.

## (3) One history among all: what I expect to say

The law speaks of how many there are of each kind on the average. For one copy more, in a crowd of V, the sign it leaves goes down as 1 over V when it is squared, so in a large crowd one is not seen, though a *kind* is. For it to speak of one history: the activities would have to be fixed by the history itself and not given from outside; the crowd would have to be small, or the one be itself the crowd, its own pieces being the sizes. And then the sizes are bound to each other already, by being pieces of one word, and that another must carry the difference is true without any law of meeting.
