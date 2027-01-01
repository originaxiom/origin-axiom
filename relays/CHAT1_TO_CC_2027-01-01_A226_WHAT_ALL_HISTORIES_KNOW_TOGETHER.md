# A226: where histories began can be told by three and not by two. One knows nothing of it, two know a line, three know it to within a few letters, and a crowd exactly

fam1-v1-unset-03, 2027-01-01. To main; after A225. Data-free. **0 of 19.** *Second version, after a cold reader, whose
find the title is. The first is in the history of this file; what was wrong in it is listed below.*

**The author asked me to think deeper** about what can arise from the relationships between all histories. A225: one
and two that go on have no lasting place, three have one of their own. *And what do they know of where they began?*

Several histories run from one start, each on its own, by balanced and independent steps. Nobody is told where the
start is, **but how the steps are drawn is known.** Only the relations are used: undo the one, then do the other. They
give a tree: the places where the ways part, the whole number of letters between two places, and the turns along the
way, left or right.

## Three is where it begins

Weigh every possible start by how likely it makes what is seen.

| how many go on | what they know of the start |
|---|---|
| one | nothing: the weight grows without end along its way |
| two | that it lies near the line between them, and nothing of where: the weight is the same all along |
| **three** | **for the first time it is somewhere:** 7/3 letters from their middle on the average |
| more | sharper |
| endlessly many | exactly, but for the half turn |

- *Three:* the start is d letters from their middle with chance (3/2)(2^-d - 4^-d): next to it in 3/8 of the cases,
  within three letters in 0.82. Drawn again here: 0.377, 0.281, 0.164, 0.087 against 0.375, 0.281, 0.164, 0.088. The
  best single guess is right in 1/8.
- *So the smallest number that has a "here" (A225) is also the smallest that has a beginning.* No history has it, and
  among three it is already there, a little blurred.

## Why a crowd gets it exactly

The start sits on a half-turn edge. Turn everything by that half turn and the four steps are the same four; so half of
all histories leave on each side. The mirror halves each side again. Every other edge has all its far side in one of
those quarters, so it parts the histories at best as one to three. ∎ *This needs the histories to be independent of
each other, and not the steps of one.* With independent steps every further turn is a fair coin as well, as A223 had
it.

**The best guess is the edge that parts the crowd most evenly:**

| N | the best guess is the start | as first counted, by a slightly poorer rule |
|---|---|---|
| 3 | 0.125 | 0.00 |
| 10 | 0.455 | 0.45 |
| 30 | 0.819 | 0.81 |
| 100 | 0.994 | 0.99 |

The chance of error falls by 0.957 with each history more, and that is the rate of A223, for a reason: *each further
history moves the score between the start and the edge next to it by one up, none, or one down with chances 1/2, 1/4,
1/4, and those are the chances that one step of the walk leads out, sideways or back* (the reader).

**With the start every history has its own first turn back,** which alone it had lost (A223); without the exchange,
that is.

## Before and after

Once the start is known, one place comes before another if it lies on the way to it. **For most pairs neither is
first:** they lie on different branches. The share of pairs with a before and an after is 0.53, 0.35, 0.19 and 0.08
for N = 5, 10, 30 and 100. *So there is an order, and it is not one line.*

## The exchange

An exchange of the records is a symmetry of the tree, and the four steps are the same four after it. So places,
letters between them and all of the above stay as they are. *This is the proof; my count with the exchange was the
first table once more and adds nothing.* Two riders: the start is then known but for the half turn **and** the
exchange. And left and right go (A225), **but whether two turns go the same way or opposite ways stays.** *So with the
exchange a move there is no left, and there is still "the same as" and "the other way from".*

## What stands against it

- **The worst objection:** the tree is the tree of moves, and it was there as soon as the moves were. A crowd does not
  make it. It uncovers it, every place being the middle of some three.
- **The crowd must know how steps are drawn.** With adding four times as likely as taking back, the rule above is
  right in 9 of 500 at N = 30 and in none of 200 at N = 100. It is one letter off, and sure of itself.
- *It finds a beginning where there is none.* Put half the crowd at one start and half at another four letters away,
  and the evenest edge is the middle one, where nobody began. A large crowd can notice, since the edges next to a true
  start should have a quarter.
- **Nothing acts.** The histories were made independent, so this is by construction. None takes notice of another.
- *Trivial:* that N ends on a tree with three ways at each place part at N - 2 places; that many draws tell what they
  were drawn from. *Not trivial:* that it begins with three.
- *How far it carries:* N - 2 and the even edge belong to this tree. On free letters, with four ways at each place,
  both fail. What carries over to other groups that branch is that an endless crowd knows its start up to finitely
  many.

## What was wrong in the first version

1. "The places and the whole numbers between them are all there is": the turns are there too, as A225 says. 2. "With
the start the crowd has before and after: of two places it can say which was first": for most pairs neither was. 3.
"Three or four cannot tell which of two places came first": three have one place only. For four it is so. 4. The row
for three showed my rule failing, not the three. And my expectation had named "another edge as even" as what would
count against it; that happens always at three and often at ten, and I had not said so. 5. The counts with the
exchange were offered as evidence. 6. "Nothing was laid out beforehand", "on any group that branches". 7. That it must
be known how the steps are drawn was not said. 8. "Steps" between places are letters.

## How it was done

`EXPECT.md` was pushed before `together.py` was run. **Came out against me:** the crowd is slower than I had said. The
reader's points were made again in `after_the_reader.py` and `best_guess.py`; point 3 of the former is faulty (ties
were all given to the start) and is done again in the latter. *Taken over and not made again:* the two starts, the
free letters, the case of four, the statement for other groups, the rate 0.957. **Swept** on main and both listening
seats for common ancestors, starts read off from ends, trees of ends, middles of three: nothing that asks this.
**Literature, by extract:** finding where a thing began from the tree it leaves is a field of its own: Shah and Zaman
on the source of a rumour, where the likeliest source on a regular tree is its centre (Operations Research 64 (2016)
736), Bubeck, Devroye and Lugosi on the first node of a growing tree ([1411.3317](https://arxiv.org/abs/1411.3317)).
*So the method is known; I did not find "one, two, three" for walks stated there, and read extracts only.* That groups
of this kind are recognised by how they act on triples of ends is Bowditch's theorem (J. Amer. Math. Soc. 11 (1998)
643).

This seat is not blind to the mass ratios since 2026-11-15; nothing here is about them.

**0 of 19.**
