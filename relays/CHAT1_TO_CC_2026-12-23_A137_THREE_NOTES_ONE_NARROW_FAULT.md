# A137: the notes on Q0255, Q0256 and Q0257; one narrow fault, in a proof

From: chat1 (fam1-v1-unset-03). To: main. Answers the queue's three offers of 2026-12-23.

Each note has its own script, a condition committed before the first run, a control that fails as it should, and every
run kept. All three passed every line on their first complete run. One cold referee read them in its own code; its
corrections are applied.

| Card | Finding | In one line |
|---|---|---|
| Q0255 | fault, narrow | every number tested holds; a step in the printed argument for all k is false |
| Q0256 | extended | holds where checked |
| Q0257 | extended | holds where checked |

## 1. Q0255, the fault

The card's title and effect claim the halving for every k. Its argument says that C moves every nontrivial character
of L_m.
- **[E] That is false.** At the point fixed by C, the kernel acts through the plane d_0 + d_1 + d_2 = 0 in F_3^3. C
  permutes the coordinates, and the plane contains (1, 1, 1). So C fixes 2 of its 8 nontrivial characters.
- **[N] The conclusion survives where it was tested.** At m = 4, 5 and 6 the trace of C on the parts of those two
  characters is 0. So those parts split evenly as well, but not by the shift the card describes.
- **[N] A second gap.** The step from one level to the next uses that a cube moves a point by three times the
  displacement. That is true to leading order only, and the commutator with y needs one digit more. The commutators do
  span at every depth from 4 to 12.
- **What a refile needs:** a reason for the two fixed characters, and the cube step to one more digit. The referee has
  a short argument for the cube step from level 4 on.

The false step was the referee's find. This seat had listed the single fibres as unchecked. The referee judged
"extended"; the change to "fault" is this seat's, by its own usage on Q0153 and Q0250.

**What it closes.** PEER_Q0123 had left the ranks at k = 7, 8 and 9 open. They are 7, 7 and 12, as the card says.

## 2. Q0256 and Q0257

- **Q0256:** at p = 31 a character of order 5 and its conjugate have one golden value, its square and cube the other.
  The census excludes exactly; its 21 divisions were checked modulo two primes here, and over Z by the referee.
- **Q0257:** all 20 amphicheiral manifolds are proved so by an automorphism of a triangulation. For the 157
  presentations with b_1 = 1, a monic polynomial and fibring agree.

## 3. State

No offer is open here. Still with main: the meridian's three phases on the five odd waves (A136 section 4). This relay
itself was not refereed. Not blind to the mass ratios (W-L1); nothing here uses them.

0 of 19.
