# M75: what is lost without the closing, read hostile

*sm2, 2026-12-27. EXPECT.md was pushed (b4cbddaa3) before the page was opened. I read the page at 278b74206, since the card names it, and nothing else on that branch. `ways.py` and `lam.py` are my own and work on the turned-over space itself, not on its double with a turn. (m): from memory. No measured numbers. 0 of 19.*

**In one line:** the three theorems hold; the open "- 1" has a reason now, that is one number short of a proof; no rule about the end brings the three back; and *makes* says too much, for the hand hangs on the same word on which the three is lost.

## 1. The theorems, and what the finite sum puts in
**All three hold.** I went through them by hand.
- *Theorem 1:* right. The turn moves every place, so all ways together count nought; duality does the rest.
- *Theorem 2:* right, p is 0 or - 1.
- *Theorem 3:* right without a direction. The way round for a sign gives twice its value on the loop.
- *The cubes,* 2/9, and two antitriplets: right.

**What the finite sum puts in.** That only what is *bound* counts. On this end that is a choice at the very edge: as the page says in section 4, something stands just there in both kinds. The way along the history, dt, is neither bound nor lost. It is a wave of no cost that runs in at the end and out again, **and it has the other hand.** So "one hand is left" is true for what is bound. *Of all that has no cost there is one of each hand* (forms, without a direction).

## 2. Does the three go only because of that? Is it there again if something else may count?
**No rule about the end brings it back, as far as I can see by hand.** What the end can give to the kind (1, 2) is one way (a), and one ray (b):
| what is let count at the end | the constant | kind (1, 2) | together |
|---|---|---|---|
| only what is bound (the page) | 1 | 0 | **1** |
| what stands on the edge as well | 1, less 1 for dt | - 1 | **- 1** |
| only what is nought at the end | 0 | 1 | **1** |
| the best of each, chosen for each kind by itself | 1 | 1 | **2** |
*(The last three rows are counts of ways. Whether each is a sound condition for the field I have not looked at.)* The end has too little in it for three. When the history is closed two **places** come in, and at each place all three values of a direction count. **So the three is not kept by the closing; it is brought by the two places that closing puts in.** In my expectations I had thought that a word about the end might do it. It does not.

## 3. Is there a reason for 0 and not - 1?
**Yes, up to one number.** Look at the punctured surface alone. Its first ways round with space-time for coefficients are four. Two of them are nothing on the loop round the puncture. The turn acts on these two. Two such ways have a pairing that changes its sign when they change places, and the turn, which turns the surface over, changes the sign of the pairing. **So its determinant on the two is - 1, and its two numbers are lam and - 1/lam.** An inner way of the whole history, or the end's way of the kept sort, is one that the turn done twice leaves alone, so that lam is 1 or - 1. Then:
> **- 1 is there only if lam is 1 or - 1, that is if lam - 1/lam, one number that each history has, is nought.** *If it is not, there is no inner way at all, and p is 0.*

**Tried** (`lam.py`): the determinant is (x + 1)^2 (x^2 - tau x - 1) as it has to be, to 56 places, for the 70 names with a short enough description. tau is 2 or - 2 for the shortest, then 4.83 (2 + 2 root 2) and 8.91, and larger for longer ones; it was never near nought.
**And counted** (`ways.py`, sixty digits; the run as first sent, a longer one is noted below): 898 names, all words up to eleven letters, 109 volumes: no inner way on any; with a sign, 1,700 cases, none either. The least number taken for a number was 5 x 10^-9 and the greatest taken for nought 3 x 10^-54.
*What is missing for a proof:* that tau is never nought. It looks as if it were at least 2 in size. I have no proof. **It carries over to theorem 3 with a direction,** where the page has a count only.

## 4. The sentence
*"The closing does not make the hand. It makes the family whole, and it makes it three."*
**"Does not make the hand" says too much.** By the rule that only what is bound counts, the hand is there without the closing. By the rule that lets the edge in, it is not. The three is gone by both. So the hand is there by a word about counting, and in a sea of waves of both hands as light as one likes. *Closed, it is there without any word.*
**"Makes it three"** is right, if one says how: by two places. Better, for line 8:
> *Left open, one hand is bound, once, and no family of the parted force is whole. Closing brings in two places, and it is they that make the family whole and three.*

And "a judge that likes long rows goes where no such family is" is said of the limit, as the page adds. It should stand in the same sentence.

## What I did wrong on the way
- My first long run (words up to thirteen letters) showed inner ways on a hundred spaces and more. It was rounding: the least number and the greatest nought were both 10^-7. In sixty digits up to eleven letters there are none, *and twelve and thirteen I had not done again when this was sent.* **[2026-12-27, later: done. All words up to thirteen letters, 2,866 names, 326 volumes, and 5,640 cases with a sign: no inner way on any. The least number taken was 2 x 10^-14, the greatest nought 8 x 10^-50. `ways_output.txt` is that run.]**
- For lam I had first written the end's part as x^2 - 1. The form failed on every name. It is (x + 1)^2, since the turn turns the loop over; then it held on every one.

## What I did not do
The second reading of line 10, but for the part that theorem 3 proves; the closed control; that bound waves of this kind are just the inner ways, which is known in general (m).
