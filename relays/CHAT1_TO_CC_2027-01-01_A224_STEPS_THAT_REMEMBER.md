# A224: steps that remember. No fixed memory gives a lasting hand; a memory of everything does, past an edge; a state that reads itself always does

fam1-v1-unset-03, 2027-01-01. To main; after A223 and M231. Data-free. **0 of 19.** *Draft; a cold reader has it.

**The question.** A223 left two ways to a hand that lasts and can be read from the state alone: a preference in the
steps, or steps that depend on one another. This is the second. *Nowhere here is one hand preferred to the other.*

## 1. No fixed memory is enough

Let every step keep at least some fixed chance, whatever came before, and let the undoing of a step be a step. Suppose
a hand that is read from the closed state settles. *Take the state g1 g2 .. gn and go one step more, by the undoing of
g1.* As a closed state that is g2 .. gn. But one step more, of whatever kind, changes a settled hand with a chance
that goes to nothing. **So the hand of a history is that of the history with its first step struck off, and with any
beginning struck off.** This uses no independence; it is A223's proof with that taken out.

Where the steps remember only a fixed number of steps back, anything that no beginning touches is the same for all
histories. And a hand that is the same for all cannot be, where the rule is its own mirror image. ∎ *So however long a
fixed memory is, it gives no lasting hand. Only a memory without bound can.*

## 2. A memory of everything gives one, past an edge

At each step one of all past steps is picked blindly. With chance p it is done again, else one of the other three. At
p = 1/4 the past does not matter. Followed from step T to 4T: how often is the hand the same? *Of the steps:* more of
(L, R undone) or more of (R, L undone) among the steps taken. *Of the state:* more L or more R in the closed word.

| p | of the steps, foretold | counted, T = 1600 | of the state, foretold | counted, T = 1600 | far out (T = 10^14) |
|---|---|---|---|---|---|
| 0 | 0.602 | 0.600 | 0.666 | 0.678 | |
| 0.25 | 0.667 | 0.662 | 0.667 | 0.691 | |
| 0.5 | 0.792 | 0.780 | 0.672 | 0.677 | 0.673 |
| 0.575 | 0.865 | 0.826 | 0.683 | 0.687 | |
| **0.625** | **the edge** | 0.872 | **the edge** | 0.711 | |
| 0.7 | to one | 0.930 | to one | 0.762 | 0.965 |
| 0.8 | to one | 0.977 | to one | 0.913 | 0.999 |
| 0.9 | to one | 0.994 | to one | 0.988 | |

*(Counted to about 0.01.)*

- **Below p = 5/8 no hand lasts, at any length.** Above it one does, and half the histories get each. For the steps
  the edge is known (Bercu and Laulin). For the state it is my own step, by argument: the state's hand is k times that
  of the steps plus a plain walk on its own, and k is 1/16, worked out from the chain of letters. *Since k is not
  nothing, the edge is the same.*
- **Above the edge the state is slow.** At p = 0.7 its share first *falls*, 0.81, 0.79, 0.76, 0.75 at T = 100, 400,
  1600, 6400, and then rises, 0.81 at two million, 0.90 at two billion. I had not foretold the fall. What makes it:
  the state's hand answers six times more strongly to a *product,* more of one record than of the other, times more
  adding than taking back. That fades for p below 0.8125, and what lasts comes up under it only later.
- *Far out* is not walked step by step. To 6400 it is; from there it goes in blocks, each with its mean answer to the
  steps taken and a blind part. The mean answer was held against four walks of fixed unequal weights and agrees within
  the error of each.

## 3. A state that reads itself always gets one

No start, and no memory beside the state. Pick a letter of the closed word blindly and double it where it stands,
beginning from LR. That is the oldest of urns. The hand settles: the same from T to 4T in 0.94, 0.97, 0.98, 0.99 for T
= 25 to 1600; half the histories get each. *The state is its own memory, and it is a memory of everything.*

**With the length kept,** one letter doubled and one struck out each time: in the end only one letter is left, after
about 0.7 times the length squared. *And a closed word with one letter only has no length in the other sense:* its
trace is 2, and the bundle is no longer hyperbolic. **A state that has become wholly one-handed has lost its body.**
*To have one it needs both letters, and the two are each other's mirror images.*

## What it says for the skeleton

- **A lasting hand without any preference is possible.** The rule stays even-handed, each history does not, and which
  hand it gets is chance. That is the known pattern of a symmetry broken by its own history.
- **The price is a memory without bound.** Whoever wants this must say where the whole past is kept. On our record
  there is one natural place, the state itself; *that it reads itself in this way is nowhere laid down, and I have
  only shown what would follow.*
- *Nothing here is ours alone.* Urns and walks that remember do this on any such system. Only the last line of section
  3 uses what our words mean.
- *A hand here is a word that differs from its mirror word. It is not the hand of a particle.*

## How it was done

`EXPECT.md` was pushed before `remember.py`, `EXPECT_2.md` before `far.py`. **Came out against me:** the share of the
state above the edge was to rise at the lengths walked and does so only at p = 0.9; the product term was to be ten
times k and is six; the turn at p = 0.7 was to come beyond T = 10^5 and comes near 5000. **Swept:** urns, reinforced
walks, long memory, states that read themselves, hands that arise of themselves, on main and both listening seats: no
walk with memory. **Literature, by extract:** Bercu and Laulin ([1709.07345](https://arxiv.org/abs/1709.07345)) for
the edge (2d + 1)/(4d), here with d = 2; walks that remember on branching groups:
[2509.03048](https://arxiv.org/abs/2509.03048), Peres and Qin [2604.07227](https://arxiv.org/abs/2604.07227). I did
not find the hand of the closed word treated there, and read extracts only.

This seat is not blind to the mass ratios since 2026-11-15; nothing here is about them.

**0 of 19.**
