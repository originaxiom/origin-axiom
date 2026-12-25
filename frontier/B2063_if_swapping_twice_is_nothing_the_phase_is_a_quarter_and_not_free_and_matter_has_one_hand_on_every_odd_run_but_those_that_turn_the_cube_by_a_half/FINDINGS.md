# B2063 — If swapping twice is nothing, the phase is a quarter and not free: matter has one hand on every odd run but those that turn the cube by a half; a repeated run keeps it; and the split between strong and weak can stand already on add, add, swap

**Verdict: PROVED** (exact statements about every closed run with an odd number of swaps, from B2053's rule; the wave equation solved on four runs; data-free). Main, 2026-12-24. **The question of P-901, by the marks sealed before any code: PASS.** Found blind by agy-exp, the same on every point; read hostilely by agy-002 (M122, harvest row 2184): it stands on all six points asked. A weave result: no run and no phase is chosen. **0 of 19.**

## The question

B2061 ran into a wall: with a phase that acts through the five, as hypercharge does, a generation that is whole once is never whole three times over, and nothing can stand on the threefold run. **Is the phase the wrong one?** What stands if there is no phase at all but what the moves themselves do?

**The marks, sealed first** (SHA-256 219000f83862141ab4b18d28f414b4e587006051bfe7c2ecfbf85112a942873f, `verification/sealed/THE_QUARTER.md`): *pass*, if the only phases that every move keeps are 0, 1/2 and +-1/4, every odd run without a half turn has a hand at +-1/4, and the wave equation has exactly one wave of one hand there; *fail*, on one exception. It names its cost: the three of B2061.

## What is put in

- The tick as an act (GM5c's branch, OPEN there); the common point; a wave with spin; B2051's premises for the hand of matter, the open cusp among them (P-902) *[no longer, 2026-12-24: on this road the end closes on every run that has a hand, with two special points, and the hand is kept, B2064]*; that the field is its own conjugate (M116).
- **That the states carry the moves as the records do, with no extra sign:** every relation of the moves holds on them exactly, the swap done twice being nothing among them. (With Pin+, on the whole field, spin included.) This is one choice against the other ways a wave with spin could carry them, listed in section 1. *[Counted better, M122: two choices, each a yes or no: that the swap done twice is +1 on the whole field, and that the adds' own relation holds without a sign. On which part of the field the sign is written, the spin's (Pin+ or Pin-) or the state's, is a convention; the square on the whole field is not. So Pin+ is no premise beside this one.]*
- A gauge group and a complex representation for the matter: the 16 of Spin(10); or one, five-bar and ten of SU(5), where three signs are to be set and two of them are tied by the anomalies. **The moves do nothing to it:** it is an index and not the records' own space. *[Said better by the SM seat, harvest row 2189: or it is the records' own space, its group is gauged, and the field the moves would make on it is still. Then the group, the index and the type of the split are one input and not three; see "What it costs".]*
- For the split, one parity of the counts on the fibre, and that it has the type 3 + 2 (M118).
- **Not put in, and needed by B2058:** a phase, or an element of SU(5)'s centre; that only runs which leave the cube unturned are taken; the edge or the range of B2056.

## Seen first

- **Swept:** `VERDICT topic-sweep /swap.{0,60}(twice|square|P P)|P P = \\+?1|square of the swap/: 2 of 1801 arcs on main match (PROVED 2); 0 register rows match (none)`; `VERDICT topic-sweep /(quarter|theta = 1/4|phase i\\b).{0,80}(hand|one-handed|wave)/: 1 of 1801 arcs on main match (PROVED 1); 0 register rows match (none)`. They are B2053, B2044 and B2056. B2053 took the whole circle of the phase. B2056 asked for the moves' own
  action on the five as well, and found P P = 1 there to ask a factor i on the 2; it did not ask what the moves do to a state the five does not see.
- **The web seat's A153** (section 3): on the action's own space the swap done twice is +1 and nothing else, if it is to exchange all the linear moves.
- **Literature, from memory:** that a field on a space without orientation carries a Pin structure, and that the two kinds differ by the square of a reflection, is standard; sixteen Weyl fields as the number at which such a sign costs nothing is known from the anomalies of a Z/4 (Garcia-Etxebarria and Montero, 2018; not read here). One web search, 2026-12-24, extracts only: an index theorem for Dirac operators with cusps that is equivariant is in arXiv:2110.00390; for hyperbolic spaces without orientation nothing was found.

## 1. The phases that every move keeps

The moves have lifts u on the common point's doublet, in SU(2), the double cover of the cube's 24 rotations. There the swap squares to -1. Give L and R one phase and the swap another, and ask for the relations of the moves (`verification/kinds_of_lift.py`, from the matrices):

- **All of them exact, a true representation of the moves:** L takes a sign, and the swap takes i or -i. That is one way, up to the signs of L and of P. The swap done twice is +1 and its determinant is -1, as on the records; the half turn acts as -1. **On every run with an odd number of swaps the phase is 1/4 or 3/4.** Nothing continuous is left.
- **All exact but the swap's square, which is -1:** the swap takes a sign as well, and an odd run has the phase 0 or 1/2.

There are no others. *(Found while writing, and not in the sealed file or the blind answer: were the adds' own relation, L R^-1 L = R^-1 L R^-1, allowed an extra sign too, L could take i, and there would be two kinds more, with a hand on the runs of odd size only, or of even size only. Both are left aside with the second kind above: they are not what the records do.)*

## 2. What stands there

By B2053 the net hand of a state on an odd run is told by S = sgn sin 2 pi(theta + b) + sgn sin 2 pi(theta - b), b the turn the run gives the cube.

| turn of the cube | one-handed for theta in | at 0 and 1/2 | **at 1/4** | runs of odd size | runs of even size |
|---|---|---|---|---|---|
| none, b = 0 | 0 to 1/2 | nothing | **one hand** | 1/12 | never |
| a quarter, 1/8 | 1/8 to 3/8 | nothing | **one hand** | never | 1/2 |
| a third, 1/6 | 1/6 to 1/3 | nothing | **one hand** | 2/3 | never |
| a half, 1/4 | never | nothing | nothing (a wall) | 1/4 | 1/2 |

(The shares are the limits for long runs, B2053. The picture: `figures/the-quarter.svg`.) **In the second kind, the swap done twice -1, no state has a hand on any odd run. In the first, the moves carried exactly, every state has one on every odd run that does not turn the cube by a half,** on 3/4 of the runs of odd size and 1/2 of those of even size. The quarter is the middle of each range. **The tick itself is among them.** On all 390 odd runs of up to
twelve adds there is no exception (`verification/quarter.py`, exact).

So the hand of B2053 is not something the free phase brings. It is what a wave with spin does when it carries the moves exactly, "exchanging twice changes nothing" included.

## 3. The matter falls into two halves by itself

Conjugation on the doublet commutes with the lifts u and turns the sign of i. So a field that is its own conjugate cannot have the swap act alike on a state and on its conjugate: it acts as i M u, with M M = 1 and M turned over by the conjugation. **M parts the field into two halves, each the other's conjugate, and each is of one hand.** That matter is one half and not both (B1952) is then not an
extra bit but what the exact moves ask; what is left is which half is called left. *[M122: the two halves are parted, and that is new; but without the condition that the field is its own conjugate they are still two generations of the same hand and not one. M116's premise does that work here as before.]*

*A thought of the builder's on this (its page of the same day, harvest row 2186), exact:* take a field and its conjugate as one state. It is silent, so by B2062 a line runs through it that every turning run flips, and that line is conjugation. The line between the halves, M, is one the turning runs keep, and the two cross: M J = -J M. "So what makes the hand visible is the same line that would have hidden it."

*If Spin(10) is gauged,* M has to commute with it, so M is +-1 on the 16 and the opposite on its conjugate: the halves are the two spinors, and i M is the generator of the group's own centre, a quarter turn. *If only SU(5) is,* M has a sign on the one, the five-bar and the ten; the anomalies ask that the last two agree, and the first is free.

**So on every such run all sixteen states stand with one hand, the neutral one too, and none is on a wall.** In B2056 and B2058 the neutral state had no gap; that is gone.

## 4. There is no wall

A quarter turn, done an odd number of times, is a quarter turn, this way or the other. A run that gives a hand gives one when it is done three, five or seven times over. All sixteen turn together, so nothing is ever out of balance. One copy of the matter is kept by every move, not only by the tick. **B2061's wall and its ring of three both came from a phase that the ten and the five-bar feel
differently; here they feel the same one.**

**The same quarter from the side of the matter** (the web seat, A155, harvest row 2187; the SM seat, row 2189; each under seal and before it had read this page). Let the phase act through hypercharge and B - L in any way, and ask only that Q, u, d, e and L stay one consistent set on the run done any odd number of times. One phase is left, and its mirror image: a quarter on all sixteen, the neutral state along with the rest, though nothing was asked of it (checked by main on runs that leave the cube unturned, for phases to order 48 and twelve odd numbers of repetitions up to 47). *So what
the moves give and what the matter needs is the same phase.* The edge at 1/4 in B2056 was the moves' own value all along; read as the sixteen it is the middle.

## 5. Where the split can stand

A parity of the counts can sit on the fibre if the run keeps it. A run that leaves the cube unturned keeps all three; **a run that turns it by a quarter keeps one, the parity of its own axis.** The lift of such a run is a turn about that axis and commutes with the parity's unit, so the states that feel the parity have the same hand as those that do not. So the split 3 + 2 stands on all of these, and
**the smallest is L L P: add, add, swap,** on whose fibre there is exactly one such parity (agy-exp's count: trace less fifths, 2 - 1). The tick itself keeps none.

With SU(5) gauged the group left is the Standard Model's. With Spin(10) it is SU(4) x SU(2) x SU(2), Pati and Salam's: more would be needed to come down from there. In both, all sixteen states have the one hand.

## The wave equation, solved

`verification/wave_at_the_quarter.py`, main's solver, the hand read off each solution; no index theorem:

| run | parity on the fibre | at 1/4 | at 3/4 | at 0 and 1/2 |
|---|---|---|---|---|
| L P, the tick | none | one wave, + | one wave, - | no wave |
| L L P | none | one wave, + | one wave, - | no wave |
| **L L P** | **of both counts together, the one it keeps** | **one wave, +** | **one wave, -** | no wave |
| L L P | of one count alone (a control: it keeps neither) | no wave | no wave | (not a state of this run) |
| L L L P | none | one wave, + | one wave, - | no wave |
| L P L P L P | none, and of one count | one wave, + | one wave, - | no wave |

Every wave to an angle of 6e-6 or less, the next at 0.70 or more, and the turn of orientation carries it to plus or minus itself to 1e-7.

**And heard before it was said:** agy's blind listening on the two-sided covers of these four runs (AGY-L6, harvest row 2172) finds each time that the moves' own product, with no phase, lies at the exact middle of the arc on which the wave stands. That is this page's quarter, seen from the double run: i u done twice is the plain product of the adds.

## Energy

The phase is not free, so nothing has to choose it. For the record: the leading term of matter's energy at the cusp is lowest at the quarter (B2057), and the finite part highest there (the builder's M152). *[Put right 2026-12-24 by the SM seat (section 6 of its page, harvest row 2189), checked by main: that is so on the runs that leave the cube unturned. On a run that turns it by a quarter the quarter shares the lowest place with 0 and a half; on one that turns it by a third, the tick among them, it is the highest point.]*

## Blind

agy-exp was asked without main's answer (M97; its expectations at 88b1a62d1, before any code; its answer at 239726acc, harvest row 2178). **The same on every point:** two kinds of lift, +-1 and +-i, told apart by the swap's square, with the adds' own relation exact; nothing in the first, a hand in the second on every odd run but those of order two; the conjugate's opposite hand; the 16 of Spin(10) with no choice among its
pieces; no wall at three, five and seven; L L P as the smallest run for the split; the two groups; and that the three of B2061 is lost. It adds the shares to size 16, and that on L L L P a split by thirds of a turn is possible as well.

## What it costs

- **The three.** One copy is enough and every move keeps it. B2061's ring is not needed, and where three generations come from is as open as before (P-904).
- **The reason for five.** B2056 has the swap act on the five because -1 is a square modulo 5, and the SM seat sees in that a reason for the level (P-903). It needs the five to be the records' own space, and then the moves act on it and give the hand to the weak doublets only. Here the five is an index the moves do not touch. The two readings pull apart, and this page takes the second.

  **Mended the same evening by the SM seat (its page TOGETHER, harvest row 2189; checked by main, `verification/both_readings.py`): the reason for five is not lost.** Let the five be the records' own space and its group be gauged, as this page asks of the group anyway. The adds and the swap act on it by matrices of determinant one, so they lie in SU(5), and what lies in the gauge group is not a rule about the moves but a field along the run, which can be turned
  down to nothing step by step. *The moves acting on the five (B2056) and leaving it alone (this page) are one theory, with that field on and off.* May the swap act on one copy at all? That is about the level, and no field changes it: where -1 is not a square, every hand cancels on every run and in every field, and five is the least level where a hand can stand. Is the generation whole? That is about the field: off, it is. **And the sign of type 3 + 2 need not be put in** *[as a type; that it is this sign that sits on the fibre is still a choice, since with the field still nothing forces it, M124]***:** the count's own
  sign, j to -j, is +1 on three and -1 on two, lies in SU(5), and commutes with all the moves. So three inputs, the group, the five as an index and the type of the split, become one: *the five is the records' own space, and its group is gauged.* What is not derived is that the field is off *[on an open run; on a closed one it is, B2065]*: with a hypercharge field phi beside the quarter the generation is whole for |phi| < 1/24 on a run that leaves the cube unturned (1/48 for a quarter turn, 1/72 for a third; Review 100), a third of that on the run done three times, and on all repetitions at 0 alone.

- **One of two things about the group** (M122). Spin(10) fixes the two halves and leaves no sign free, but the split then stops at Pati and Salam's group. SU(5) comes down to the Standard Model's, but the neutral state's sign is free and the anomalies have to tie the other two. No choice of the two gives both.

## Hostile

agy-002 was asked to break the page on six points (M122; its expectations at 8a4e6df55, before it was opened; its report at 576e994bd). With its own construction: the square of the swap on the whole field does not depend on convention; the condition on the conjugate commutes with i M; on L L P the lift commutes with the unit of the one parity kept, and the states that feel it have the same angles and the same hand; the split's group in Spin(10) has dimension 21. The neutral state's missing gap (M116, M118) is mended here. It adds the three notes entered above. What stays open is named below.

## Not claimed

- That nature is such a run, that these waves are matter, or that the states must carry the moves without an extra sign: a wave with spin could do otherwise, and that is put in. No mass, no angle, no size.
- That there is exactly one wave for each state on every run: the count proved is the net one; on four runs the equation shows one.
- Anything if the cusp is closed (P-902). *[2026-12-24: answered in B2064.]*

## What it leaves

The three (P-904). What closes the cusp, and what stands at its far end, is B2064 (P-902). Which part of the energy counts for the field on the five (P-903): to the leading order it is still on the runs that leave the cube unturned or turn it by a quarter, and not on the tick (the SM seat).
