# What do two with unlike memories agree on? (sm3, 2026-12-28)

*For P-976 (M91; docs/THE_PLAN.md, the first path). Expectation 10080c3c8, public before any program; `two_agree.py`, exact sums, with its
control. It goes on from FROM_INSIDE.md. No data. Attacked by nobody. 0 of 19.*

**In four lines.** What somebody inside finds is one long row and a short word between two such rows. The row is as long as his memory, and it is his. **The word is not: it is a fraction p/q, and it comes with the
weight 1/q^4, whatever the memory.** So two observers agree on a whole list of pure numbers, and all are sums over fractions. *Asked for more of that kind, I have all there is of it; and
it says little that is good for us: hardly any of these closings holds a curved space.*

## 1. The word is a fraction

An observer with the memory m finds a closing where the history holds A w k w B: k a long row, w a word of few letters that comes twice, A and B long. *(Two long rows in one round cost one more power of m.)*

> **For long memories a word counts with the weight 1/q^4, q the measure of its fraction. Each fraction is there once among the odd closings and once among the even ones.**

*Proof, in short.* After a long row the share is the even measure on the numbers between nothing and one. To draw the rows w and then a long row is to fall close to a fraction p/q, and the stretch there goes as 1/q^2 (known). It has to happen twice: 1/q^4. Each
fraction can be written with an even number of rows and with an odd number (the last row n, or n - 1 and 1), once each; an exchange goes with each change of rows, so the long row and an even word make an odd closing. All the rest hangs on m and is the same for all words. QED

*Tried* by exact sums, no drawing. The number of odd closings goes as (log m)/m^3, with 2/log 2 = 2.8854 for the plainest; found 2.8983, 2.8884, 2.8862 at 256 to 12,288. Five words beside the plainest, times q^4: off by five to twelve in a hundred at first, by one in a hundred or less at the end, and
shrinking each time. *With a coin nothing of it holds:* there one half counts as much as a half of the plainest.

## 2. What they agree on

| | the number | |
|---|---|---|
| odd closings that are the plainest, one row and an exchange | zeta(4)/zeta(3) = 0.9004 | exact |
| those with the word of p/q | 1/q^4 of the plainest: 1/16, 1/81, 1/81, ... | exact |
| even closings for each odd one | 1 | exact |
| the plainest among those that hold for j rounds | zeta(2j + 2)/zeta(2j + 1) | exact; 0.9811 for two |
| **odd closings that keep all three signs, one, none** | **1/30, 1/2, 7/15** | exact |
| signs kept, in the mean | 3/5 | exact |

*The signs, by hand.* One more letter in the long row turns "one sign" into "all or none", so one sign is a half. All three need q even, and then the long row of the right parity. Of all fractions so weighted one in fifteen has an even q: at 2 the weights add up to 1 + 1/14, and 1/14 of that is the even ones. So 1/30. *In FROM_INSIDE.md
I had read off 43, 54 and 3 in a hundred. That was still the memory's.*

**They agree slowly,** with 1/log m: for the memories that one can draw the even ones are still eight for ten.

## 3. Which of them is a space

I tried all words up to q = 8 with a row of five or six.

- **p/q with p neither + 1 nor - 1 to the measure q:** ten words, and each closes to a curved space.
- **p = + 1 or - 1, with the plainest:** twelve words, and I found a curved space for none.

*A guess, when this was written:* only the first sort holds a curved history. It is the rule by which knots with two bridges are told from the plain windings. **These are 0.0076 of all odd closings, fewer than one in a hundred;** and of them about 7 in a hundred keep all three signs.

**The half of it that says "none" is a theorem now** *(M92; expectation b358e162d, public before the program; `no_space.py`).*

> **No odd closing with one row, and none with three rows of which one is a single letter, is a curved space.** *So of the closings that are found by a long memory 0.0076 at the most are one.*

*Proof.* Close an odd history of the rows n_1 ... n_r, the turn done twice nothing. Its two-sided space has the group x_(i+1) = x_i^(n_i) x_(i-1), i counted round 2 r. *One row k:* x_0^k = 1 and x_1^k = 1, and nothing more: two pieces that have nothing to do with each other.
*Rows 1, n, k:* put u = x_2, v = x_5, x = x_1, N = n + 1, K = k + 1. The relations come down to

u^K v^K = 1, x^N = u v, (u^K x)^N = u v.

In a closed evenly curved space nothing but 1 has a power that is 1, and all that commutes with one thing other than 1 is powers of a single thing. Let z = u^K; it commutes with u, and with v, being v^(-K). *If z is not 1,* u and v are powers of one thing. If then u v is not 1, x commutes with it as well, being a root of it, and so all three are powers of one thing; if u v is 1, x is 1, and u is left alone.
*If z is 1,* so are u, v and x. A curved space has more than that. QED *(Words of p/q with p = + 1 or - 1 are just 1, n and n, 1. The two forms of the group have the same number of maps into S4 and S5 for n and k up to 5, 50 cases; with n in the place of n + 1 none agrees.)*

*For three ticks, n = k = 1, this is the flat space, as it has to be: flat is not what is ruled out.* The other half, that all other words do give a curved space, is still what a solver found, ten of ten.

And here two observers agree on more than a number. The space of a closing with a long row is nearly that of a row without end (TWO_SIDES.md), and there the word alone is left. *So for such a word both have nearly the same space before them, though their rows are unlike.*

## 4. What it says to the path

1. **There is something definite that hangs on nobody's memory.** It is no history and no length. It is a list of fractions with their weights.
2. *It is the rule's and not our world's.* All of it follows from the share. Who changes the rule changes the numbers.
3. **It does not give line 8 back.** A closing that two agree on is, in more than ninety-nine of a hundred, one without a curved space, and three families in the plainer reading come once in thirty. An observer drawn at random does not find what the argument needs. *Nor can one say "he has to be where families are": that is a new line.*
4. *To have it otherwise* something besides the share would have to favour the odd words. I know of nothing on the page that does.

So by the plan's test I would say: **the path gains something that we did not ask for, a short exact list; it takes away no line.**

## Against it

1. "Known" is most of the parts: the measure is Gauss's, the 1/q^2 is in every book on fractions. That a memory without a unit leaves just this I have not looked up.
2. The proof is short of one thing: that closings with two long rows in one round are fewer by a power of m is by hand and not summed.
3. In section 3 "none" is proved, and "each closes to a curved space" is what a solver found for ten words, with rows of five or six.
4. These are small fractions made of small whole numbers, and there are many of them. **Whoever lays them beside something in nature will find a likeness, and it will mean nothing.**
5. It is said of one observer's rule for closings. That he compares with the last time only is still put in.
