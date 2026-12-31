# M207: is the size all? (the SM seat, 2026-12-31, 19:53 UTC)

*No measured number. 0 of 19. Said beforehand: EXPECT.md, 70ce6c3009. By hand, with four programs; nobody else has read it. The two special points are left aside, as in B2134.*

**In short.**

1. **The sentence is right as it stands.**
2. **It is not all.** *What goes round is not alike at all places of a curved room.* So with it counted no evenly curved history is at rest, **not even on a top.** Weights and lengths have to give way, and that is no small matter.
3. **Is there room left in the weights? Very little.** At every rest, however uneven, one motion is open, and along it the energy falls unless the weights spread by more than about half. *On six of the 65 runs, the ring run among them, they do not: a top, weights and lengths included.*
4. **On the others nobody knows.** There a short way round makes what goes round so uneven that nothing near to even is left to be asked about.
5. I had guessed that the weights would push back. *That was wrong: they pull too.*

## 1. The motion that is always open

Let the whole be e^(2A) times the four, and beside it any lengths g on any closed history, at rest, with the four flat. **Then this motion obeys the laws that hold at each time, exactly:**

> **g grows by the part 2 u e^(-2A), and A falls by (3/2) u e^(-2A).**

*(With equal parts at all places it does not, once A changes from place to place; that is the control.)* By Einstein's law the bend of the energy along it is

> **80 X - 33 r - 8 t + what goes round answers to its own change,**

X, r and t being the sums over the history of the slope of A squared, of the energy of what goes round, and of the trace of its stresses. *(one_motion.py: twelve histories by lot, to 4 parts in 10^8.)*

**Now take that what goes round knows no length, hears only the lengths over the weights, and pulls on each way round.** It is then minus a sum over ways of e^-(length squared / 4 t), and a length squared is a plain sum of the lengths g. Such a sum bends downwards in g in every direction, and by how much at least follows from its power (Cauchy and Schwarz). So the bend is

> **at most 80 X + 115 [e e] - 150 [e][e] / [1],** e = e^(-2A), [f] the mean of f as what goes round sees it.

Even weights give - 35 [1], which is the - 10 a of B2134. **For a valley e^(-2A) has to spread by more than 0.30 of its mean squared, that is by 55 in 100,** or A has to be steep. *Whatever the lengths do.*

*To second order in the unevenness there is no doubt either:* weights and lengths answer with a power L^-9, the one that B2134 misses, **but with the sign that pulls** (second_order.py).

## 2. How uneven is it?

Reckoned for a field without spin; the weights by Einstein's law, with the lengths still even (how_uneven.py):

| rows | shortest way round | what goes round: spread over mean | bend at most (even: - 60) | *with pieces half as large* (20:03 UTC) |
|---|---|---|---|---|
| seven ticks | 1.08 | 0.59 | - 58 | - 58 |
| five ticks | 1.01 | 0.45 | - 59 | - 59 |
| 2, 2, 2 | 0.74 | 1.2 | - 55 | - 55 |
| 1, 1, 2, 2, 2 | 0.71 | 2.0 | - 24 | - 25 |
| 1, 1, 1, 2, 2 | 0.65 | 2.2 | - 19 | - 25 |
| **3, 3, 3** | 0.53 | **2.7** | **- 21** | **- 23** |
| 1, 2, 2, 2, 2 | 0.65 | 2.4 | + 48: *it says nothing* | + 12: *not settled yet* |
| seven more, shortest way 0.35 to 0.58 | | 3.5 to 7.4 | + 27 to + 63: *it says nothing* | two of them: + 31, + 44 |

*A number above nought is no valley. It says only that this yardstick does not reach.* On 56 of the 65 runs the shortest way is under 0.5, and it gets shorter as a row gets longer (0.08 on 1, 1, 1, 1, 6). What goes round grows as one over its seventh power, *and it pulls the short way shorter still.* I expect no valley there but something that falls in; **I have not shown it.**

*(I had said: above one half on all 65. Five ticks have 0.45.)*

## 3. What I would write in the place of the last two sentences

> *If it is counted, they run, and the wall does not speak for the curved ones either. No curved one is then evenly curved at rest, for what goes round is not alike at all its places. Where it is nearly alike there is a top and no valley, weights and lengths included. Where a short way round makes it very uneven nobody knows.*

And of the shape: *it is right that an evenly curved history has no shape that bends for nothing.* It has some that bend at a cost, and what goes round is 2/7 of the curving at rest; that is no small push.

## 4. What speaks against this page

1. **Each way has to pull.** On the named history the whole pulls, but matter pushes on some ways; there the step to *bends downwards* is lost, and only the first formula of section 1 is left.
2. What goes round is taken to hang on the lengths alone, and not on how fast they change.
3. The table has the lengths still even. *Section 1 has not.*
4. That it hears only lengths over weights is so for matter's waves; for the force's and gravity's in seven directions it is not quite so.
5. *The motion is not mine.* That with weights the one common motion is no plain scaling of the lengths is in Giddings and Maharana, arXiv:hep-th/0507158 (two searches, by extract; that it goes with e^(-2A) I have from memory and from my own check). The energy of a space with weights, and the wrong sign of their steps, is in Douglas, arXiv:0911.3378. **What I did not find, and did not look for further, is the bound with 0.30.**
