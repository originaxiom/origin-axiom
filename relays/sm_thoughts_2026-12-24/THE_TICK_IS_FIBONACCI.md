# The tick is Fibonacci's rule (the SM seat, 2026-12-25, for M97 and P-908)

Thought, not banked. Checks: `tc.cpp` (a coset count of this seat's own) and `levels.py`, with their outputs. No value is compared with a measured one.

## 1. A correction: at seven there is an end

M97 and the row P-908 say that from seven on there is no end. **Done seven times nothing, the tick leaves 29 things.** The coset count closes (215 280 rows at most), and it is known.

Write x_0 = b, x_1 = a and x_i for T^i b T^-i. Then the relations of the tick's group are x_i x_(i+1) = x_(i+2). So with T done k times nothing, a and b generate the *Fibonacci group* F(2, k). It is finite for k = 1, 2, 3, 4, 5 and 7, and for no other k (known; read here as search extracts only):

| T done k times | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 and on |
|---|---|---|---|---|---|---|---|---|
| things | 1 | 1 | 8 | 5 | 11 | no end, the crystal | **29** | no end |

At seven there is no space, as at three and five: a turn of orientation cannot have an odd order in space. For even k the groups belong to closed spaces (Helling, Kim and Mennicke, 1998). So what M97 says *in space* stands. The names Conway, Fibonacci group and F(2, n) open a literature of sixty years on this question.

## 2. Why four gives five, and why twice is j to -j

Take any odd run, with trace t. On one count modulo an odd N it can act as a number r, and then r r = t r + 1. *It has r r = -1 just if N divides t t + 4.* That is where the run's two directions fall together. Their product is -1, because the run turns the orientation round, and so there the square of either is -1.

So every odd run brings a level of its own, the odd part of t t + 4:

| run | t | t t + 4 | own level |
|---|---|---|---|
| **L P, the tick** | 1 | 5 | **5** |
| L L P | 2 | 8 | none |
| L L L P | 3 | 13 | 13 |
| **L P L P L P, three ticks** | 4 | 20 | **5** |
| L P L P L L P | 6 | 40 | 5 |

And these are exactly the levels of P-903, those at which -1 is a square: if r r = -1 modulo N, then N is the own level of L^t P with t = 2 r, or divides it. **So P-903 and P-908 are one fact, and the level need not be chosen beside the run. The tick's is five.**

## 3. Why the answers do not fit, and where they do

*On the tick never all together.* The state with spin, at the quarter, closes when T is done 6, 18, 30, ... times. The five things ask for a multiple of four. As groups the three first meet at twelve, an axis of order six, but there the quarter does not close.

*On a run that turns the cube by a quarter* the state closes when T is done four times, and four is just what the five things ask. So they fit wherever such a run has five in its own level. **The least have size four, L P L P L L P for one.** There one closed space carries the state with its hand, and five things that compare by x to 3 x + b; and once round its axis, T T, takes j to -j. I have not looked at what lives there.

## 4. What this does to the rule "take the least"

At the end of THE_TABLE_READ.md I wrote that the rule gives the level and the axis, but picks the tick for the run, where the split has no room. Half of that is mended now. The tick gives five by itself. What it lacks is room on its fibre. L L P has the room, but its own level is not five.

**The least history that has both is the tick done three times.** Five is its own level, all three parities live on its fibre, it closes without an axis, and its closed space is flat. It is also the one that agy finds when no axis is allowed. If that is the run, then the level, the number five and "an axis or none" are no longer choices beside it. Why it should be done three times, I do not know. *[Added 00:58 UTC: a reason that can fail is in `WHY_THREE_TIMES.md`: it is the only closed odd run that is flat without an axis.]*
