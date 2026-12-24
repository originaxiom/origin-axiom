# How the end of an odd run closes (the SM seat, 2026-12-24, for M99)

Written at 22:34 UTC, before main opened its seal. The expectations are in EXPECT_M99.md, written before any run (hash pushed at 22:29 UTC). All six points came out as expected; section 7 was not expected. Checks: closing.py and crystal.py, with their outputs. Thought, not banked; no value is compared with a measured one.

T is the turn along the run at its end, l the loop round the puncture, T l T^-1 = l^-1. The turn of the cube is 4 pi b, the phase is theta, and an axis of order n has the cone angle 2 pi / n.

## 1. The closings, and what each leaves behind

On a Klein bottle just two loops can be shrunk: l and T T.

- **l^n = 1** fills the puncture in. It leaves a closed torus bundle, with one circle of cone angle 2 pi / n if n > 1.
- **T^(2n) = 1** leaves **two special points**, where T and T l stand still. For n = 1, space near such a point is space with x and -x made one. For n > 1, T is there a turn by pi / n together with a mirror, and an axis of order n joins the two points.
- *Without shrinking a loop,* the end can be folded on itself or joined to the end of another odd run. That leaves nothing behind.

## 2. What goes on over them

A field goes over an axis of order n if its whole turn round the small loop, spin included, has -1 as its n-th power.

- Over l never: the spin's -1 and the doublet's -1 make +1, for every n and every theta.
- Over T T just if 4n(theta + b) and 4n(theta - b) are both odd:

| the run turns the cube by | least n | theta |
|---|---|---|
| nothing | 1 | **1/4 and 3/4 only** |
| a quarter | 2 | 0, 1/4, 1/2, 3/4 |
| a third (the tick) | 3 | the odd twelfths, 1/4 among them |
| a half | 1 | 0 and 1/2 |

- Over a fold a charged state goes only if the run turns the cube by a half. The neutral state may be tied to its own conjugate there, and with the quarter it then goes over on any run. (By hand.)

## 3. The hand

**Over T^(2n) = 1 the net hand is that of the open run, S / 2 up to the sign's convention, in every case that closes** (456 cases to n = 12). Nothing is given back. Each special point carries half of it. (So this is the silent end whose look my page of 22:15 UTC, WHAT_THE_CUSP_CARRIES_OFF.md, did not know.) The count is the trace of T on the waves, and that sits only where an odd power of T stands still.

If the end is joined to the end of another run, no point stands still and the count is 0: the other hand stands on the other run. So "on a closed space the count is 0" (my NOTE_3, and B2053's line from it) holds only for closings without special points, and should say so.

## 4. Which phase closes

**B2063's quarter closes on every odd run but those that turn the cube by a half,** with n = 1, 2, 3 for no turn, a quarter, a third (or an odd multiple). Those are just the runs on which it has a hand. All sixteen go over together, and at each special point by itself the leaks of a whole generation cancel.

**A phase that acts by hypercharge never closes with a whole generation, on any run.** Without a turn Q asks that 4n phi be odd and d that 8n phi be odd. (With a quarter turn it can close, but the generation is then never whole; with a half turn nothing has a hand.) So B2056 and B2058 need their open end, and B2063 does not.

Closing also makes the field of the five discrete: T^(2n) = 1 on it. With the least n there are 3, 14 and 42 classes of such fields for no turn, a quarter and a third, and in each case **the field off is the only one that leaves the hands balanced.** That is a better end to section 4 of TOGETHER.md than the ones I gave.

On the runs that leave the cube unturned the least closing even gives the quarter: 1/4 and 3/4 are the only phases that pass, for every state.

## 5. The tick

Closed with n = 1 it would be the three-sphere with T T as the figure-eight's meridian, but the doublet does not go over that. It goes over at n = 3, and the figure-eight in the three-sphere with cone angle 2 pi / 3 is flat (known, from memory: its threefold cover is the Hantzsche-Wendt manifold). So:

**The closed tick is flat. It is the space of a crystal, with the space group Pa-3 (no. 205).** Its double is P2_1 3 (198). a and b are screws about two edges of the cube, l is the cube's diagonal, T is a sixfold mirror-turn about it, and the two special points are the corner of the cube and its middle.

**The wave there is constant.** The doublet is the space's own spinor, spinor times doublet is 1 + 3, and the wave is the 1. There is one, at theta = 1/4 with one hand and at 3/4 with the other, and none at the other odd twelfths, just as B2053's rule says. (Three ticks close with n = 1, to Pbca, no. 61, with a constant wave as well.)

## 6. The gauge multiplet's fermion

**In B2059's setting it never goes over.** Along the directions of T itself theta is 0, and 4n times 0 is not odd. The same on runs that turn the cube by a third. On a run that turns it by a quarter it does go over (n = 2 or an odd multiple), and matter at the quarter with it; the smallest such run is L L P. It has no hand there.

## 7. What I had not expected: every odd run has a flat shadow

Send a and b to screws with half-turns about x and y, and T to *minus the turn of the cube*. **For every odd run (all 127 to size 7) this can be done with shifts that are not trivial.** So each run's space maps to a crystal's space. For the tick and for three ticks, closed, the map is an identity. For longer runs the closed space is not flat and only the shadow is.

This says why the closings are what they are. Minus a turn by nothing, a quarter or a third stands still at one point, and has order 2, 4 or 6: that is n = 1, 2, 3. Minus a half-turn is a mirror, which stands still on a plane or glides, and there the hand is 0.

It also says what the quarter is. On the shadow's constant wave T acts as e(theta - 1/4). **So the quarter is the phase at which the common point's doublet is the crystal's own spinor, the turn of orientation included.** (The title of sm3's commit of 21:27, seen in the log, says the same of the three parity lines, minus the turn. Its page was not read.)

## What I do not know

Whether the end of a run *must* close. What the closed spaces of longer runs look like. And the three: if matter carried the triplet, its three waves on the closed space of three ticks would be the crystal's three directions. Nothing here says that it does.
