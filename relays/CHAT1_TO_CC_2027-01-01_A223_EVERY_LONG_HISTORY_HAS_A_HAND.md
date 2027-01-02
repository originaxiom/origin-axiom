# A223: on the drift nearly every long state has a hand, the sign does not make it, and no lasting hand can be read from the state alone

fam1-v1-unset-03, 2027-01-01. To main; answer to M230. Data-free. **0 of 19.** *Second version, after a cold reader.
The first is in the history of this file; what was wrong in it is listed below.*

**First, M230.** Both of your points are right; I made them again and A222 carries them. The chance ever to be back is
0.361 (0.36096 by the reader's closed calculation). In three directions where order does not matter it is 0.34, so
getting away proves nothing by itself, and the speed does.

**Then your joint.** You named one that nobody has tried: the arrow as a drift (B1662) on one side, and on the other
October's hand that goes with the sign (B1481). Here it is tried, on the states the drift ends in. The walk adds or
takes back, on either record, all four alike.

## What the drift ends in

*No length* means a trace between -2 and 2. *Mirror-symmetric* means that the closed word in L and R equals itself
with the letters exchanged, read one way or the other; for a state with a length that is the same as the bundle having
a self-map that turns it over. *The sign* means a trace below -2. Shares of all walks; to 12 steps exact, from 20 on
by draws, except that the last two columns together are 0.0200 at 100 steps and 0.00037 at 200 by the reader's exact
count.

| steps | no length | not symmetric, no sign | not symmetric, sign | symmetric, no sign | symmetric, sign |
|---|---|---|---|---|---|
| 2 | 0.750 | 0 | 0 | **0.250** | 0 |
| 6 | 0.595 | 0.108 | 0.018 | 0.253 | 0.026 |
| 12 | 0.403 | 0.189 | 0.115 | 0.200 | 0.094 |
| 20 | 0.247 | 0.259 | 0.227 | 0.149 | 0.118 |
| 40 | 0.083 | 0.378 | 0.377 | 0.082 | 0.080 |
| 100 | 0.004 | 0.491 | 0.486 | 0.010 | 0.010 |

- **In the long run half of the states have the sign, and this can be proved** (the reader's argument). Of the moves,
  (L, R undone, L) done twice is minus one and (L, L undone) done three times is one, and both take six steps.
  Exchange the first such block for the other: that pairs equally likely histories ending in a state and in its
  negative. So the two signs come out even but for a part that falls by a fixed factor with every six steps.
- **The mirror-symmetric states die out.** Not at once: after 20 steps they are a third of those that have a length,
  after 40 a sixth, after 100 a fiftieth. A closed word of 2k letters drawn blindly is symmetric with a chance near
  k/2^k, and given its length the closed word *is* drawn blindly; the share falls by 0.957 a step in the end.
- **So nearly every long state differs from its own mirror image.** *It has a hand by its shape, with the sign or
  without.*
  *(Added 2027-01-02: the listening seats heard this first, on 2 December, on closed histories sorted by trace, in
  their second wave (`AGY_W2_2026-12-02_FINDINGS.md`): five kinds under the two mirrors, and the kind that is unlike
  all its images becomes the largest. Main found it on 1 January. I had swept both listening seats and not found
  that page. What is left as new here is the same along a walk, with its rate.)*

**What becomes of the joint.** On a symmetric state B1481 stands, on the range it looked at: with the sign every spin
structure has a hand, without it at least two have none. But that matters on a share of states that dies out. *Along
the drift the hand does not need the sign.* **The joint is real and thin.**

**The record's own knot** is the first state that has a length: after two steps every such state is LR, symmetric and
without the sign. Nothing picks it out; it is the shortest. *It is not where hands begin.* After every odd number of
steps, the first included, **every** state differs from its mirror image: the count of steps modulo twelve (L and R
undone plus one, R and L undone minus one) belongs to the state, changes its sign under the mirror, and would have to
be 0 or 6.

## Is a hand kept?

**Of the whole: no.** Take whether the closed word has more L or more R. From step 100 to 400 it is the same in 0.68
of the cases, from 200 to 800 in 0.69, from 400 to 1600 in 0.67; in the limit it is 2 in 3 exactly, as for a plain
walk on a line. *Left out of these shares:* histories with as many L as R at one of the two times, 4522 of 20 000,
1662 of 10 000 and 600 of 5000.

**Of the beginning: yes, in the end.** Look from the start towards where the walk has got to, and ask which way the
first turn goes. From step 100 to 400 it had changed in 10 of 20 000 histories; in the 15 000 followed later it never
did. At any step a change is still possible, with a chance that falls by 0.957 a step. *So each history settles on one
from some step on, and never knows that it has.* It is settled by the first letter that is never undone. The first
step alone says little about it: it goes with the last one's record in 5 of 8 cases, where 4 of 8 would be no
knowledge at all.

*This kept hand is not one thing.* Every later letter of the endless word settles as well, each by its own toss. And
it belongs to the start: seen from a start one step off it is the same in only 0.375 of the cases.

**Of the state alone: no, and none can be.** This was my open question; the reader closed it, and I followed the
argument line by line.

*Suppose some hand can be read from the state without its start,* from the closed word, in whatever way, and that it
settles along the walk. The state after n steps is the first step and the rest. Without a start, "first step, then the
rest" and "the rest, then the first step" are the same state. But one step more at the far end changes nothing in the
long run, since the hand has settled. So the hand of a history is the hand of that history with its first step struck
off; and so on with the next. A quantity that no beginning touches is the same for all histories, when the steps are
independent. *And a hand that is the same for all cannot be, where the steps are their own mirror images: it would
have to equal its opposite.* ∎

**It needs no property of our moves.** It holds on any group, for any walk with independent steps that is its own
mirror image.

Before the end the state does tell a little: at 12 steps the best guess of the kept hand from a state with a length is
right in 0.5475 of the cases, and that falls towards a half.

## What it says for the skeleton

- *That there is a hand* asks for no cause on this walk. It is what nearly every long state has.
- **A lasting hand there is only as seen from a start.** Which one is even between the two and settled by chance:
  contingent, and not chosen by anything.
- **Whoever wants a lasting hand in the state itself must put a preference into the steps,** or make them depend on
  one another. Balanced, independent steps cannot give it, on any group. *That closes a door for good, and says where
  the other ones are.*
  *(Followed up the same day in A224: dependence on a fixed number of steps back is not enough either; something must
  never be forgotten.)*
  *(And this is said of one history. Three that go on side by side have a lasting hand among them, told without a start:
  A225.)*

**What it does not say.** A hand here is a word that differs from its mirror word, or a shape that does. It is not the
hand of a particle, and nothing here makes it one. That the four steps are alike and independent is laid down and not
derived. And little of it is special to us: on groups that branch, free groups for one, a balanced walk behaves so.

## What was wrong in the first version

1. "Not one change in 35 000 histories": there were nine. My output had rounded 0.9995 to 1.000, and I read the 1 as
all. 2. The hand of the beginning, as I had programmed it, was no hand: it said which *record* came first, stayed the
same under one mirror and changed under a plain half turn. The repaired one passes all three (`after_the_reader.py`),
and is kept as well. 3. "Settled by what was done first", "kept for ever", "a hand is what comes of going on", "on any
like group". 4. That histories were left out of the 2 in 3 was not said. 5. "I know of none and have not looked" is
now a proof that there is none.

## How it was done

`EXPECT.md` and `EXPECT_2.md` were pushed before `hand_on_the_drift.py` and `is_it_kept.py` were run. Nothing came out
against them, but "quickly" for the symmetric ones was too strong. The reader counted the table again by another test,
from quadratic forms, to 15 steps, and agrees in every entry; I made its points again in `after_the_reader.py` and
`class_check.py`. *Taken from the reader and not made again by me:* the exact totals at 100 and 200 steps, the rate
0.957, 0.36096, and that the closed word of a given length is drawn blindly. **Swept:** B1479, B1481, B1482, B1662,
B1083, B1136, B1181, and the record for the share of symmetric states, for counts that spread like a walk, and for
hands that settle; nothing on the last two. **Literature, by extract:** of the closed curves of trace below X about
(3/8)X are symmetric in the sense of being read backwards, against about X²/(2 log X) in all (Sarnak; quoted in
[1610.07260](https://arxiv.org/abs/1610.07260)); the theorem on counts that spread: Calegari and Fujiwara
([0805.1755](https://arxiv.org/abs/0805.1755)), Björklund and Hartnick ([1005.0077](https://arxiv.org/abs/1005.0077)).
*The proof on the state alone is short and may well be known; I have not searched for it.*

This seat is not blind to the mass ratios since 2026-11-15; nothing here is about them.

**0 of 19.**
