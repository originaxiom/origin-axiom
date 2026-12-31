# B2148 — Where nothing is there, a larger space without an edge holds no saddle whose places are all alike together with what is around them; and near the history three further directions are enough

**Verdict: PROVED** (the theorem, by standard theorems that are named below and used from memory). **The web seat's** (A211, row 2746), at a question of the author's on the door that B2146 left open. *Main has gone through every step by hand, and has the example and the list of motions again by a program of its own that takes another way* (`verification/alike_and_an_edge.py`). **Attacked by sm2 (M107, row 2751): it holds, for a larger space that has lengths only,** *and main had gone through it without seeing that this word was missing.* All readers so far are of one kind. Data-free. **0 of 19.**

## The question

Is there a closed larger space, **with nothing in it at all,** in which an evenly curved history is at rest and its loops can be drawn together? *With a source that is made to measure there is one (B2147). Here nothing may be there.*

## What is put in

- Einstein's law with nothing there, in any number of directions. **The larger space has lengths only, and the time stands beside it.** It is complete, that is, it has no edge; closed or endless; with loops or without. *(The word* lengths *was missing here until sm2 found the example against it: in empty flat space with a time the places at one time-distance from a point make a saddle, all alike with what is around them, and there is no edge. That saddle is not at rest beside our four, so the use that is made of the theorem is not touched.)*
- **Places alike:** for any two places of a piece of the history, however small a piece, there is a motion of the neighbourhood of the one onto that of the other *that takes the piece along.*

## Seen first

- **Swept** (2026-12-31): `VERDICT topic-sweep /places? (are |all )?alike/: 0 of 1887 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /nothing there.{0,60}edge/: 0 of 1887 arcs on main match (none); 1 register rows match (QUEUED 1)`; `VERDICT topic-sweep /Bryant|Calabi|Stenzel|special Lagrangian/: 1 of 1887 arcs on main match (PROVED 1); 0 register rows match (none)`.
- *On record:* B2145 (one such space, with an edge), B2146, B2147; B1801 to B1803 have a curved history in a larger space by hypothesis.
- **Literature,** as the web seat has it: Bryant (math/9912246, by abstract) for the space near any closed history; for closed larger spaces with nothing there a statement near enough to the theorem is in print (arXiv:2307.13235, theorem B, through a reading aid). *The form for endless ones it has not found, and does not claim as new.*

## 1. The theorem

> **No such space holds a saddle, nor a piece of one, whose places are all alike together with what is around them.**

*Proof.*

1. A space with nothing there is analytic. So a motion that is given near a place goes on to a motion of the whole covering (Kobayashi and Nomizu).
2. Those motions of the covering that carry the piece along its own saddle are, near the one that moves nothing, a group with a finite number of directions; and since they reach every place of the piece, they move a place in all three directions. *(A closed set of motions that reaches a piece of three directions cannot do it with countably many smaller ones.* **Two lines that were missing, by sm2:** the pieces that are carried along might shrink as the second place nears the first; but the motions that carry a piece of size 1/k reach a closed set of places, for each k, and one of these sets holds an open one. And there the motions to places that draw near to a place have a limit, since those that hold a place are few; with the limit undone they are near the one that moves nothing.*)*
3. **Every connected set of motions of the saddle that reaches every place has a stretch in it** with its two shears: *ad* has an eigenvalue 1, or 1 + i t. So the group grows as e to a power of the radius (Guivarc'h, Jenkins).
4. It spreads balls of one size evenly over the covering. *(The group need not be closed among all motions; its closure is, and grows as well, since the stretch acts on the smaller algebra in it as before; and of a closed group those that bring a place back near to itself are few. By sm2.)* So the covering's own content grows like that too. **But where nothing is there, or nothing that weighs less than nothing along any way in the larger space, content grows at most as a power of the radius (Bishop and Gromov).** QED

*Round and flat histories are not touched:* their motions have no stretch, and a round one lies in flat four with all places alike.

**The weight of our four may run as it likes.** Four flat directions with a weight f over a complete space are, with time counted as a fourth direction of space, themselves a complete space, and nothing is there if nothing was. So the theorem holds for the whole, if the motions keep f. *The web seat said this last and unread; main has gone through it, and it holds:* the curving is the same function of f for either sign of time, and a complete space with a weight that is nowhere nothing, over it flat directions, is complete.

*Two doors that sm2 looked for here and found shut.* Motions that mix the time with the rest: add to such a motion its picture with the time reversed, and on the history nothing is lost. A weight that goes to nothing, so that our four end and the whole does not: with nothing there its fourth power is harmonic, so at a smooth wall it goes as the fourth root of the distance, and the curving there is without bound; *that is an edge.*

**It says more than its title** (sm2). The saddle is used only for its stretch. Of the eight kinds of even space of three directions the same proof shuts out four: *the saddle; a plane saddle times a line; the plane saddle's twisted one; and Sol, which is what an even history is as a closed bundle.* It has nothing against flat, round, a sphere times a line, and Nil.

**So the edge of B2145 is no accident of its shape.** Every larger space with nothing there in which the places of a curved history are all alike has one.

## 2. Near the history

*Three further directions are enough for a space with nothing there around any closed history* (Bryant). With all places alike it can be written down: on z0^2 - z1^2 - z2^2 - z3^2 = 1, with |z0|^2 - |z1|^2 - |z2|^2 - |z3|^2 = cos w, by a potential F with

    (dF/dw)^3 = (3/2) (w - sin w cos w).

The history sits at w = 0. *By main's program, which takes the slopes of F by number and uses no formula for them, the number that has to be the same everywhere is one at three places drawn beforehand; with another power it is not.* Its edge is at w = pi, 1.0464 of the history's length of curving away. *It is a true one:* with r left, the lengths go as r to the powers 1/2, 1/4 and - 1/4, and the curving across as 1/(4 r r) (sm2, from the lengths by themselves).

## 3. What it does not take

**Two kinds of even.** The argument asks for a history that is evenly curved *in itself.* The theorem forbids places that are alike *with what is around them.* So this stays open, and it is sharp:

> **Can a history that is evenly curved in itself sit at rest in uneven closed surroundings with nothing there?**

The web seat knows of no reason against it and of none for it; *next to nothing is known of the lengths on such a history* (Joyce and Karigiannis, arXiv:1707.09325, by extract). With something there that is made to measure the answer is yes (B2147), and there the surroundings are uneven.

## 4. The price in the kind of space that is at hand *(the web seat's; read by main, not gone through whole)*

In the space of section 2 with a line beside it, folded by the mirror and the line together, there is room for a force of **two letters and never five;** and with the books' kind of half spins the odd turn and that force do not go together. *This binds only if half spins live in all the directions,* and it is said of this kind of space alone.

## What speaks against it

1. Four theorems are used from memory. *Each is a book's; sm2 has a reason why they go through a space with folds.* **It is a corollary of what books have and no claim is made on it:** put a group of motions in the place of the loops, and it is Milnor's of 1968 (sm2).
2. Readers of one kind only, so far.
3. It is about nothing being there. *Whoever puts something there has left it.*
