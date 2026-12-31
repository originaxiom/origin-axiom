# M129: when another history must carry the difference, attacked

Seat sm3, 2026-12-31. Expected @ 66c78e9fb, before any program. Read: `REGISTER.md` @ da924d7b9 and nothing else on that branch, neither its expectations nor its programs nor its outputs. My program: `three_readers.py`, output `three_readers.out.txt`; with `--control` it exits 1. No measured value.

**The result stands. It says less than main's page says of it, it needs less than it uses, and it says nothing on one history among all.**

## (1) Does section 3 hold, and does it need the activities of the others known and held?

**It holds.** The logarithm of a visible size is a known thing less k times what the hidden add. The table of even against odd digits then gives the hidden totals back. I went through it by hand, the endless sum too: the sum that is left over, S_(q+1), does go to nothing, since the total number of runs is finite. Tried on 144 kinds at rest, 15 of them hidden: right to 2e-15. That the resting point need not be the only one is also right.

**Yes, it needs them, wholly, and the note says so itself.** Without it nothing is left. In my example the five hidden totals change by factors between 0.63 and 1.81, *no visible size moves at all*, and both crowds are at steady rest; the activities of the visible had to move by factors from 1.5 to 5. This can be done for any two hidden crowds.

**Main's sentence is too wide (row 2726, M129): "no change can pass unseen", "the others tell exactly what it was".** The note says it of the *traversal totals* only. Even with everything held on the visible side, two changes pass:
- (1) two more against (1) gone round twice one less: no visible size or activity moves. The note has this.
- If a run and the same run read backwards are both hidden, for instance (1,2,3) and (1,3,2), one against the other. The note does not need this, since its hidden runs read alike both ways; whoever hides another family does.

Up to 8 adds nothing else passes: 70 runs that go round once, 61 up to the mirror, and the table has rank 61.

## (2) Is it more than that a table has an inverse?

**A little.** For a finite list it is just that; 50 of 50 tables drawn by lot have an inverse too. So the finite result is no mark of our runs. For the endless list one thing is needed besides, that nothing blind is left at infinity. The note proves it, and shows by its own example that it can fail. The law of rest enters only so far as a visible size is a known one-to-one function of what the others add.

## Two things that the note does not have

**(A) Three readers are enough, exactly, with the whole endless family hidden.** Let u_c be what the hidden add to c, that is (1/k) log(z_c/x_c) less what the visible add. For every odd a > 1

    X_a = ( 3 u_(a-1) + u_(a+1) - 2 u_(a, a-1) ) / 2,       X_1 = ( 3 u_(2) - 2 u_(1,2) ) / 2.

*Why, by hand.* By the note's section 1, I(c,d) is 2K less the number of pairs of one run of c and one of d after which the order does not turn round. For c = (a, a-1) against (d): when d is over a or under a-1, every pair turns it. When d = a, the pair of equal runs does not, and neither does the pair a-1 with a, because the next two runs are equal and the turn comes one run late. So the count is 2 min(a,d) + 2 min(a-1,d) - 2 [d = a], and the combination above is 2 [d = a]. Going round again only multiplies. For (1,2) the same. The program finds it for a up to 25 against every odd digit up to 41, and reads X_1 and X_3 of the crowd at rest to nine places.

*What follows.* The endless alternating sum is not needed, and the price in precision of section 2 and the blindness of section 4 belong to the readers chosen, not to the crowd. (The note says as much of its blind example, that other rows can tell; here is one: the run (1,3) sees it.) *What does not follow:* that three sizes are all one has to know. What the visible add to these three is still needed, and that is a sum over all the visible.

**(B) It is not special to the odd digits.** For any hidden c, any w and any d, I(c^n w, d) = n I(c,d) + something bounded: only starts near the seam can tell c^n w from c for ever, and their number does not grow with n. Since I(c^n w, d)/n is at most a constant times m(d), the limit goes through the endless sum. So what a hidden run feels is the limit of what its near-copies feel, each divided by n. **Whatever is hidden, if each hidden run has visible ones that go round it again and again, the visible tell what every hidden run feels;** k is not needed. If the activities of the hidden are known too, every hidden size follows. The program tries 936 triples: the difference stays put from n = 4 on.

This makes the result wider and also plainer: the others can tell because every closed history has, among the others, longer ones that nearly are it. I know from books, and have not checked, that on a closed surface the crossings with all closed curves fix a crowd of curves.

**(C) An unknown factor.** If the even single digits have one common unknown factor in their activities, it is confused with X_1 and with no other total, since (1) meets every even digit just twice. By hand: g_1 alone moves. Visible runs that have a digit 1 in them tell the two apart.

## (3) What would have to be so for it to say something on one history among all?

As it stands it speaks of *how many there are of a kind, on the average*. One copy more of (1), kept there in a crowd of V, leaves a mark that, squared and set against the crowd's own trembling, goes down as 1/V (0.05 at V = 10, 0.00005 at V = 10,000; near rest, to first order, 144 kinds, k = 0.7). So a kind is told and a single one is not.

For it to speak of one history, three things would have to be so, and none is in our moves:
1. **The activities are not given from outside.** As long as somebody sets one for each kind, he has set the sizes, and *held* means held by him.
2. **The crowd is small, or the one is itself the crowd,** its own pieces being the sizes. But the pieces of one word are bound to each other already: every piece that begins must go on. Then that a change must show elsewhere is true by adding up, with no law of meeting, and the note's result would not be what says it.
3. **Somebody can read it.** All the visible sizes together are no single reading; the note says so.

*So I would not lean on it for our question.* It is a sound result on crowds at rest under a law that is put in.

## Against myself

- (A) has a proof by hand for all odd a, resting on the note's formula 2K less the pairs that do not turn; that formula I tried against direct counting only within its bounds, on 31 kinds.
- The rank in (1) is a count up to 8 adds and no proof.
- In (3) the figure is for the crowd near one resting point, cut at 9 adds.

No question to the author.
