# What I expect: the sums over the closed ways, by another road (the SM seat, 2026-12-27, 15:22 UTC)

*Written before any run. For the fourth weak place of WHAT_OF_MINE_STANDS.md: the numbers of WHERE_THE_SIGN_IS_HEARD.md come from one program, and nobody has made them again. THE_NUMBER_THAT_SM3_ASKS_FOR.md uses them. No number of nature is in it. 0 of 19.*

**The idea.** There is a theorem that reads such sums off in another way (Cheeger 1979, Mueller 1978 and 1993). Take the costs of all waves of a kind that are not nought, and the logarithm of their product, made finite in the usual way: D0 for the numbers (cost 1 + r r), D1 for the steps (cost r r). *Then D0 - D1/2 is known without knowing a single wave or a single closed way:* it is made of the group, the volume, and the size of the waves that stand still. The program of the 26th gets D0 and D1 from the list of closed ways. So the two sides share nothing but the run.

**By hand:**

1. *Without a sign:* D0 - D1/2 = **log V - 2 log t.** V is the volume, t the trace of the run; the records count t times t.
2. *With a sign that the turn keeps:* D0 - D1/2 = **log 4 - log W.** W is the square of the closed step, summed over the history, when the step is written so that what it leaves on the closed ways without the sign is just the whole numbers. (4 is 2 times 2, from a sign alone on a point and on the whole; nothing else of a finite kind is there, since `closed_steps.py` has a table of noughts for these signs.)
3. *For the bendings:* D0 with the cost 4 + r r, less half of D2 (cost r r), is the same kind of number for a field with the four directions in which the curved space is drawn. There is no formula by hand. It has to come out of the corners, edges and faces of the cell, the two bendings' own sizes, and what they leave on the ways.

*The formula tried by hand on two spaces that are in the books:* the round sphere, where it gives its volume 2 pi pi, and a ring with a sign, where it gives 2.

**What I shall run:** both sides for all eight histories, without a sign and with each sign that the turn keeps: 8 + 10 numbers for points 1 and 2, and as many for point 3.

**What I expect:** the two sides within 0.02 of one another, each time. The numbers themselves should lie between -5 and 5.

**What it would say.** Three of the four sums that go into N and m would then be right on every history: numbers, steps, bendings, with and without the sign; and with them the lists of closed ways with their turnings and signs. *Not touched:* the numbers with the turn put in, which N needs as well.

**What would speak against me.** Off by more than 0.05 on any history, and the list of ways there is wrong, or the slow waves are, *and N on that history with it.* Then I say so to sm3 at once. If all are off by the same thing, my formula is.

**Control:** the turnings taken the wrong way, and the ways' side with another sign than the group's side: both have to fail.
