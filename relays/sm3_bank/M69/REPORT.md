# M69: on a curved history, pull or push, and what holds the size? (sm3, 2026-12-26, P-964, P-965, P-920)

**With the sign that parts the force, what goes round pulls on 14 of the 15 cases that I computed. With the force whole it pulls on 8 histories and pushes on 7. It is no law: the shortest way with a plus decides, by its length and by how far it turns. With a law of lengths and one constant below nothing the size rests in a valley, against every small change of the lengths. But the four dimensions are then curved as strongly as the history itself, so it is a place of rest and not yet a world. To make them nearly flat costs two terms at the special points and one fitted number.**

Expectation first: EXPECT_M69.md, d47785423, public before the run. Own code: `ways.py` makes the closed ways (`python3 ways.py RUN CUT DIRECTORY`; its lists are too large to file), `pull_or_push.py` adds them up, `at_rest.py` does the letters; `spaces.py` and `words.py` are mine from M35. Both programs exit 1 under `--control`. The SM seat's sums not opened. No measured number. 0 of 19.

**Wrong in my expectation:** I expected a push on most. And I expected the sum over ways alone to settle badly; it does not.

**A mistake in M67, found here and mended there:** a way with a minus counts for nothing at all, for the force *and for matter* (12 - 12 and 16 - 16).

## What is put in

The list of the argument, one loop, everything without mass in seven dimensions. The history has size L and curvature -1/L^2. The cost is -Omega / (32 pi^2 L^4), so **Omega above nothing pulls.** *Gravity's own waves are left out.*

## 1. The numbers

| history | volume at size one | shortest way that keeps the hand | force whole | with the sign |
|---|---|---|---|---|
| F F F F F | 2.343 | 1.008, turns by 138 degrees | 1,700 pulls | has none |
| L F L F L F | 2.667 | 0.743, 126 | 4,280 pulls | 222 pulls |
| L L F L F L F | 3.156 | 0.348, 95 | -13,500 pushes | none |
| L L F F F F F | 3.304 | 0.241, 81 | -441,000 pushes | none |
| L L L L F L F L F | 3.456 | 0.136, 63 | -16,500,000 pushes | none |
| L F F L F F F | 3.717 | 0.449, 99 | 2,210 pulls | none |
| L L F L L F L F | 3.759 | 0.419, 96 | -5,840 pushes | 249 pulls |
| L F L F F F F | 4.130 | 0.651, 109 | 4,830 pulls | 950; 1,960; 2,030 pull |
| L L L L F F L F F F | 4.186 | 0.119, 55 | -45,300,000 pushes | 36,600 pulls |
| L L L L F F F L F F | 4.186 | 0.119, 55 | -45,300,000 pushes | 36,400 pulls |
| L L F L L F L L F | 4.552 | 0.534, 100 | 3,890 pulls | 1,300 pulls, all three |
| F F F F F F F | 4.941 | 1.083, 122 | 1,960 pulls | none |
| **L L L L F L L F L L F** | 5.027 | 0.201, 66 | -2,830,000 pushes | 8,650 and 8,580 pull; **-2,840,000 pushes** |
| L F L F L F F F | 5.227 | 0.705, 106 | 3,480 pulls | 2,490 pulls |
| L F F F F F F F | 5.702 | 0.577, 96 | 1,420 pulls | 841 pulls |

*(Three figures are kept. From least to most, the range left open is between 60 and 274 on every row, and it never reaches nothing. So every sign is sure within what is put in.)*

**Why the sign makes it pull.** A long row of adds makes a very short way that turns little, and there matter wins. On most of these histories the sign gives just that way a minus, and it drops out. Its double is left, which turns twice as far, and there the force wins. *Where the short way keeps its plus, as in the row in bold, it pushes.* So whoever may choose the history may choose the answer.

## 2. Does it settle, and what is sure by hand?

**It settles.** On F F F F F, by the longest way let in:

| longest way | 2.5 | 3 | 3.5 | 4 | 5 | 5.4 |
|---|---|---|---|---|---|---|
| Omega | 1,714 | 1,692 | 1,691 | 1,691 | 1,691 | 1,691 |

*(This is with an earlier point of change from ways to waves than in the table above; both lie in the range.)*

*That my list of ways is whole* is checked by three numbers that must come out whole, and do. The heat of the plain functions goes to 1 (1.0002 on F F F F F). That of the turning one-forms goes to -1. That of spin two goes to 2: **the two bendings of B2080, found here from closed ways alone.** The control forgets the ways that turn space over, and the 1 is gone.

**Sure by hand:**
- The space itself, without any way round, pushes a little: 2.9 for each unit of volume.
- Ways that turn space over only pull. Matter does nothing on them.
- A short way pushes if it turns by less than 101 degrees, and pulls if by more.
- A way with a minus does nothing.
- **At the special points there is a logarithm.** Omega grows by 27 each time the size grows by e. *So the number is not quite the history's own:* the law has to have a term at the points, and that term shifts it. Against 222, the least number of the table, that is small, and against the others smaller.

## 3. Does the size rest?

**With a constant below nothing in a law of lengths: yes, in a valley, and against all small changes of the lengths, not only against those that are the same everywhere.** By hand, in units of the size L:

| change | its weight squared |
|---|---|
| of the size, everywhere alike | 4 |
| of the size, from place to place | more than 4 |
| of the shape, from place to place | at least 1 |
| of the shape, everywhere alike | there is none |

What goes round changes little here if the size is long against gravity's own length. If it pulls there is also a top, at a very small size; within that everything falls shut. *So the valley is a valley and not the lowest place.*

**The price:** the four dimensions are curved below nothing, and their radius squared is 3/2 of the history's, whatever the constant is. *They are no larger than the history.* Nothing would look four-dimensional there.

**Can the four be nearly flat?** By the signs of the terms alone:

| what goes round | what is needed beside the law of lengths |
|---|---|
| pushes | one term at the special points, that pulls, and one number fitted |
| **pulls** | **two terms there, one that pulls and one that pushes, and one number fitted** |
| either | *a constant alone never does it* |

*And here the sign of Omega matters:* the parting of the force makes it a pull on nearly all, and so the dearer case.

## 4. What is free then?

- **Of the history: nothing.** Its shape is fixed, its size rests, and its volume, its ways and Omega are numbers without choice.
- **Of the law: two pure numbers.** Three things have a length: gravity's strength, the force's strength, the constant. One of them is the unit.
- *With them the three of the neutral states,* as before. And the terms at the points, if one asks for nearly flat dimensions: one or two more, one of them fitted.
- On three ticks the same two are free, and the three lengths of the history run.

*So the sizes have moved from the history to the law.* That is a gain in kind, since the history no longer has a dial. It is no gain in number, and which history it is is still chosen (B2073).

## 5. What has to be put in, and is there a cheaper way?

| | line | number |
|---|---|---|
| 1 | lengths have a law, the usual one | gravity's strength |
| 2 | it has a constant, below nothing | one |
| *for nearly flat dimensions, in place of 2* | *one or two terms at the special points* | *one or two, one of them fitted* |

**Cheaper ways that I tried:**
- *No constant, a round history, and a push:* a valley with line 1 alone. But a round history has no sign on its records (M63), so nothing parts the force.
- *No constant, a hyperbolic history:* a top or a run, never a valley.
- *No law of lengths at all:* then only the logarithm at the points is left. By letters it gives a valley, at a size smaller than that of the term at the points by e to the Omega/27. It is where one loop can no longer be believed, and there is no gravity in it. I do not count it.

**So I see none that keeps the parting of the force and costs less than two lines.**

## What would undo this

- A closed way that I have missed. The three whole numbers speak against it.
- Gravity's own waves: they pull on three ticks. Here I have not added them.
- More than one loop. If the size is long against the force's own length it is small.
- Another count of matter: with the force whole, five of the fifteen would turn with one copy more or less (2.4 to 3.9 copies would even them).

## What I would keep

1. **What parts the force makes the round trip pull,** on nearly all; not as a law.
2. **A curved history can rest, and only together with four dimensions as curved as itself.**
3. **The free numbers go over from the history to the law.**

## Not checked

The table of question 3 is by hand, beyond the 4. I know from memory that such products of two spaces, both curved below nothing, are held for steady in books. Large changes, and falling through the top. Whether some history with a sign has Omega near nothing.

*For the SM seat, if main will pass it on:* the shortest ways in the first table, and their turnings, are what I would lay beside its lists.
