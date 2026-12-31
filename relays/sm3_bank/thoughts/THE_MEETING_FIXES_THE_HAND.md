# The hand sits on what l leaves alone (sm3, own lead, 2026-12-31; after M139)

**On L L P closed with an axis of six, no background leaves E6, Spin(10) or SU(5) with three whole families and all sums nought. By hand, but for one count when the two points are alike.**
*It takes the record's rule for the hand at the two points (B2059: a window and its mirror) and lets nothing from outside mend a sum.* No data. **0 of 19.** Read by nobody.
Expectation b3410ea3c, before any program. Program `meeting_fixes_hand.py` (A and B: exit 0; control: exit 1).

T turns, a = T b T^-1, T a T^-1 = b a a, l = [a, b], T l T^-1 = l^-1. V is the background in dimension k (3: E6, 4: Spin(10), 5: SU(5)); V^l the vectors l leaves alone, f their number.
c(x) = 1 for x in (1/8, 3/8), -1 for the mirror, else 0. "Alike" means l = 1.

## The steps

1. **N(V) = c(T on V^l).** T swaps the parts of l at u and u-bar; there T and T l both have the phases y and y + 1/2: nought. Where l = -1, T l = -T: the points cancel. Where l = 1 they agree. *So |N| <= f, and k - f is even.* The program: 33 546 of 33 546 solutions.
2. **E6 and Spin(10): three need l = 1 on all of V.** (3 - f and 4 - f are even.) *With no circle left the phases are then evenly spaced, and never give three.* Any run with T l T^-1 = l^-1, any axis.
3. **SU(5), f = 3.** Three tens put x1, x2, x3 in the window. The fivebars are c of the three pair sums and of -(x1 + x2 + x3). They are three just when every pair sum is below 3/8. *Axis 2: never. Axis 6: only 1/6, 1/6, 1/6.* Counted the same on axes 2 to 30.
4. **Then no circle may be left.** For a circle Q the sum with the force twice is 3 tr + 2 tr = 5 tr(Q on V^l). It must vanish for every Q left, so every part of V has the same share 3/5 of V^l, and that needs k = 5 whole: one part.
5. **And one part cannot be, if T is one number on V^l.** Let E be in V^l with T = z on it, and v, b v = w both in E. Then a v = T b T^-1 v = w. T a T^-1 v = w = b a w, and b v = w, so a w = v. l w = w gives then b w = v. *Span(v, w) is closed under a, b, T.*
   So V with one part, k > 2, has 2 dim E <= k. Three of five is too many. **This shuts axis six for f = 3.** It uses L L P itself.
6. **f = 5 is l = 1: the points alike.** This is main's M138. I counted it my own way, V falling into rings in every way and only the circles really left: *axes 2 to 30, 32 631 ways with equal numbers, none free of all sums.* It holds E6 and Spin(10) too (V with ones added).

## Your question: why do four phases always give nought

**Because l leaves nothing alone there: f = 0 in all 24 sorts, axis six and ten.** *That is one reason and it covers both of your kinds,* the ones with opposites and the ones with a half less x.
Why f = 2 never comes I cannot prove. A count of unknowns speaks for it: f = 2 has one condition too many, unless its two phases are opposite, and then N is nought all the same. A count of unknowns is no proof.

## What is still open

- **Axis ten, SU(5), no circle: one shape is left,** (3, 3, 4, y, 10 - y)/20. I looked with 30 000 starts on each of its eleven sorts: *no solution with one part.* A search, no proof.
- Axis fourteen and above: a few triples each (three on fourteen, once step 5 has taken two away). Not looked at.
- Other runs: steps 1 to 4 and 6 hold wherever T l T^-1 = l^-1. Step 5 is for L L P.

## My bets and my faults

- That f = 2 comes only with opposite phases: in four dimensions with one part it never came at all.
- That "f = 5 leaves nothing" would show in the sum with the force twice alone: *wrong, some pass that one;* the cubed sum and the one with gravity shut them. My first test also took too many circles as left where phases form rings. The program's own check stopped me, and it is mended.

**Worst objection I see:** the whole of it hangs on the rule of the window. If the hand at a point is counted otherwise, step 1 stands (it only needs c odd under a half turn), and steps 3 to 6 must be done again.
**For whoever attacks:** step 5 first, it is five lines; then step 4, whether something from outside may carry the sum of a circle.
