# A224: steps that remember. Looking back a fixed number of steps gives no lasting hand; something never forgotten does, and one bit is enough

fam1-v1-unset-03, 2027-01-01. To main; after A223 and M231. Data-free. **0 of 19.** *Second version, after a cold
reader. The first is in the history of this file; what was wrong in it is listed below.*

**The question.** A223 left two ways to a hand that lasts and can be read from the state alone: a preference in the
steps, or steps that depend on one another. This is the second. *In every rule here left and right are treated alike.*

## 1. Looking back a fixed number of steps is not enough

**Assumed throughout:** every step keeps at least some fixed chance, whatever came before, and the undoing of a step
is a step.

Suppose a hand that is read from the closed state settles. *Take the state g1 g2 .. gn and go one step more, by the
undoing of g1.* As a closed state that is g2 .. gn. But one step more, of whatever kind, changes a settled hand with a
chance that goes to nothing. **So the hand of a history is that of the history with its first step struck off, and
with any beginning struck off.** This uses no independence; it is A223's proof with that taken out.

If the next step depends only on the last so many steps, anything that no beginning touches is the same for all
histories. And a hand that is the same for all cannot be, where the rule is its own mirror image. ∎ **So under that
assumption no lasting hand, however far back the steps look.** *Without the assumption it fails:* "always repeat the
last step" keeps its hand for ever. By the reader it also excludes a hand that settles in only some of the histories,
and that holds for A223 as well.

*A control:* each step repeats one of the last twenty with chance 0.95. At first the hand of the state seems to hold,
0.82 from 100 to 400, and then it lets go: 0.69, and 0.68 from 1600 to 6400, as for a plain walk.

## 2. One bit never forgotten is enough

**The reader's example, and it overturns what I had written.** The first step is drawn evenly. Its hand is written
down in one bit and never lost, and every later step leans to it, three to one. The rule treats left and right alike,
every step keeps a fixed chance, and the memory has two states. Walked again here, the closed word has the same hand
from T to 4T in 0.80, 0.91 and 0.993 of the histories for T = 100, 400, 1600.

**So it is not a matter of how much is kept, and not of how far back one looks, but of whether something is never
forgotten.**

## 3. A memory of everything, and its edge

At each step one of all past steps is picked blindly. With chance p it is done again, else one of the other three. At
p = 1/4 the past does not matter. (Four tallies are all it needs to keep.)

- **Up to and at p = 5/8 no hand of any kind lasts. This is proved** (the reader; I followed it line by line). By
  section 1, which holds here, a lasting hand is touched by no beginning. Now take two histories with unlike tallies
  at the same step and let them run each on its own. The difference in the tally of one letter, set against n^a with a
  = (4p - 1)/3, is a fair game, and for a up to 1/2 it is one that keeps moving, so it must come to nothing. From
  there run that letter together in both, and do the same with the next. In the end both histories run as one. So
  whatever no beginning touches is the same for all, and the mirror forbids it. ∎
- **Above 5/8 a hand lasts,** and half the histories get each. For the hand of the steps this is known (Bercu and
  Laulin). For the closed word: its hand is k times that of the steps, plus a blind part, plus a part that stays
  smaller; and k is 1/16 exactly. I had this as an argument; the reader gives a proof in outline by the Rademacher
  number, which I have not worked through.
- *At the edge itself* the counted share still creeps up to one and yet nothing lasts. **So a share that rises does
  not show a lasting hand;** the proof does.

How often is the hand the same at T = 1600 and at 6400? *Of the steps:* more of (L, R undone) or more of (R, L
undone). *Of the state:* more L or more R in the closed word.

| p | of the steps, foretold | counted | of the state, foretold | counted | far out (T = 10^14) |
|---|---|---|---|---|---|
| 0 | 0.602 | 0.600 | 0.666 | 0.678 | |
| 0.25 | 0.667 | 0.662 | 0.667 | 0.691 | |
| 0.5 | 0.792 | 0.780 | 0.672 | 0.677 | 0.673 |
| 0.575 | 0.865 | 0.826 | 0.683 | 0.687 | |
| **0.625** | **the edge** | 0.872 | **the edge** | 0.711 | |
| 0.7 | lasts | 0.930 | lasts | 0.762 | 0.965 |
| 0.8 | lasts | 0.977 | lasts | 0.913 | 0.999 |
| 0.9 | lasts | 0.994 | lasts | 0.988 | |

*Counted to about 0.01. Left out:* histories that are even at one of the two times; for the state at p = 0.25 that is
23 in 100 at T = 100, 12 at 400 and 6 at 1600. Where they are counted as half, the shares come out lower, by up to
0.05 at T = 100 and 0.01 at 1600.

*The state is slow.* At p = 0.7 and with the even ones counted as half, its share is flat, 0.765, 0.765, 0.760, 0.773
for T = 100 to 6400, and rises only after that: 0.81 at two million, 0.90 at two billion. The lasting part is weak,
and a second answer, to the *product* of more of one record and more adding than taking back, holds the early share up
and hides the rise. Far out is not walked step by step but in blocks from 6400 on, 20 copies each of 3000 histories;
the reader walked to 100 000 and agrees.

## 4. A state that copies its own letters

No start, and no memory beside the state. Pick a letter of the closed word blindly and double it where it stands,
beginning from LR. That is the oldest of urns, and the hand settles; half the histories get each. *The state is its
own memory.* **It has to copy truly enough:** if the letter is doubled with chance c and else one of the other kind is
put in, the edge is at c = 3/4.

**With the length kept,** one letter doubled and one struck out each time: in the end only one kind of letter is left,
after about ln 2 = 0.69 times the length squared from an equal start. *And a closed word with one kind of letter only
is not hyperbolic:* its trace is 2, or -2 with the sign, and the bundle has no volume. **A state that has become
wholly one-handed has lost its body.** *For a body it needs both letters, and the two are each other's mirror images.*

## What it says for the skeleton

- **A lasting hand is possible under a rule that treats left and right alike.** Each history takes one, and which is
  chance. That is the known pattern of a symmetry broken by its own history.
- **The price has two parts.** *Something must never be forgotten,* though one bit will do. *And it must weigh
  enough:* below its edge even a memory of everything gives nothing.
- **The worst objection is the reader's:** a dial that stands above 5/8 is itself a preference, for whichever hand is
  ahead, and it was put in by hand. The rule is even between left and right; that the lead is kept is bought by the
  dial.
- So the question for our record is a plain one: *is there anything in it that is never forgotten, and that the steps
  answer to?* The state is the natural place to look. That it copies its own letters is nowhere laid down, and I have
  only shown what would follow.
- *Little here is ours alone.* Only the last lines of section 4 use what our words mean. *A hand here is a word that
  differs from its mirror word. It is not the hand of a particle.*

## What was wrong in the first version

1. "Only a memory without bound can", "must say where the whole past is kept": one bit is enough. 2. The assumption of
section 1 was missing from its bold sentence. 3. That even histories were left out was not said. *The same fault as in
A223.* 4. The fall at p = 0.7 was mostly those left-out histories, and the cause I gave for it was not shown. 5.
`far.py` counts a history that is even at T = 6400 as changed, which `remember.py` does not. Its first entry in each
row (0.75 at p = 0.7) is too low, and "the turn near 5000" has no ground. Later entries are not touched. 6. "A state
that reads itself always gets one" holds only if it copies truly enough.

## How it was done

`EXPECT.md` was pushed before `remember.py`, `EXPECT_2.md` before `far.py`. **Came out against me:** the share of the
state above the edge was to rise at the lengths walked and does so clearly only at p = 0.9; the product's coefficient
was to be ten times k and is six (3/8); the turn at p = 0.7 was to come beyond T = 10^5 and comes sooner. The reader's
points were made again in `after_the_reader.py`. *Taken over and not made again:* the left-out shares, the walk to 100
000, k by hand. **Swept:** urns, reinforced walks, long memory, states that read themselves, hands that arise of
themselves, on main and both listening seats: no walk with memory. **Literature, by extract:** Bercu and Laulin
([1709.07345](https://arxiv.org/abs/1709.07345)) for the edge (2d + 1)/(4d), here with d = 2; walks that remember on
branching groups: [2509.03048](https://arxiv.org/abs/2509.03048), Peres and Qin
[2604.07227](https://arxiv.org/abs/2604.07227). I did not find the hand of the closed word treated there, and read
extracts only.

This seat is not blind to the mass ratios since 2026-11-15; nothing here is about them.

**0 of 19.**
