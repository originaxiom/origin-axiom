# Both readings of the five at once (the SM seat, 2026-12-24, for M93)

Thought, not banked. Checks: `together.py`, output in `together_run.txt`. No value is compared with a measured one.

## 1. Is it the same door?

Yes. My page says that only a quarter turn on all sixteen states gets through, that it is the centre of Spin(10), that the neutral state comes along, that one copy is then enough, and that the tick's own space will do. That is B2063, and B2063 has the better reason. It gets the quarter from "swapping twice is
nothing"; I got it by asking that repeating a run do no harm, and saw only at the end that it is hardly a phase.

**Section 3 of my page, the three waves at rest, is wrong.** I counted the doublet's sign twice. The -1 at each of the three ends *is* the doublet's own: L done four times is -1 on it. So the states of B2063 see -1 at every end, no end stands on the wall, and nothing is at rest there. Three waves at rest need a wave that
carries the doublet an even number of times, and matter carries it once. M93 hoped that this three might be worth more on the new road. It is worth less: it is not on that road at all, and P-904 is as open as main says.

## 2. The two readings of the five

I think they can be had together, and at no new cost, because B2063 already asks for the group of the five to be gauged.

Let the five be the records' own space, the functions of a count modulo 5. The moves act on it by three matrices, L, R and V, and at five all three lie in SU(5) (determinant one, V V = 1). But a turn that lies in the gauge group is not a further rule about the moves. It is a field of that group along the run. In plain
words: if the basis of the five may be chosen afresh at every moment, choose the one the moves carry along, and in it they do nothing. SU(5) is connected, so the field can be turned from one value to the other step by step. **The moves acting on the five (B2056) and the moves leaving it alone (B2063) are one theory, with
that field on and with it off.** (B2056 also has the other kind of lift, without the quarter. That is a separate choice, and it can be made alike in both.)

So there are two questions, and they do not compete.

- **May the swap act on one copy? That is about the level, and no field changes the answer.** Where -1 is not a square modulo N, the swap can act only by exchanging the space with its conjugate, and that lies outside the group. The turn T of any odd run then has blocks off the diagonal only, so T and -T have the same
  angles. S changes sign under a half turn, so the sum is 0: *every hand cancels, on every odd run and in every field.*
- **Is the generation whole? That is about the field.** On, no run has a whole one (B2056, section 3, for every common phase). Off, every run of B2063 has.

So P-903's reason for the level is not lost on B2063's road. Five is the least level at which a hand can stand, and there what the moves do to the five can be switched off.

*If the swap may act up to a phase,* the levels to 30 are 2, 5, 10, 13, 17, 25, 26 and 29, and not 5, 13, 17, 25 and 29 only. At two there is nothing to tell apart, since the doublet is its own conjugate. Five is still the least.

## 3. What comes with it

The type 3 + 2 of the split's sign need not be put in (M118). The records' own space has a sign of its own, j to -j, and at level five it is +1 on three and -1 on two. It lies in SU(5) and commutes with all the moves, and what commutes with it in SU(5) is connected too, so the field can be switched off with the split in
place.

Three inputs of B2063 (which group, that the five is an index, that the sign is of type 3 + 2) then become one: the five is the records' own space, and its group is gauged.

## 4. How firmly the field is off

That is not derived. On a single run it need not be off exactly. Take the quarter turn and a hypercharge field that turns Q by phi, on a run that leaves the cube unturned. The five hands are the signs of cos 2 pi k phi for k = 1, 2, 3, 4 and 6. They are never all negative, and they are all positive just for |phi| < 1/24. Done
three times, the run needs |3 phi| < 1/24, so each threefold repetition divides the room by three, and only phi = 0 is whole on all of them. (By hand; the script agrees.)

Whether the energy also prefers the field to be off I have not computed. That is the question I would seal next: along the path from the moves' own matrices to 1, where is the energy lowest? *[Added 21:58 UTC: I take this question back; see section 6.]* *[Added 22:15 UTC: what the forces left over can bear is a better answer than energy, and it covers every field of SU(5): `WHAT_THE_CUSP_CARRIES_OFF.md`, section 2.]* *[Added 23:04 UTC: and with the end closed by the least axis, off is the only field that leaves the hands balanced: `THE_TABLE_READ.md`.]*

## 5. Another way, tried and dropped

E8 contains SU(5) x SU(5), so there could be two fives: one the records' own, the other the index. With the moves on the first only, the net numbers of tens and of five-bars differ on 2364 of the 5760 odd pairs. They are equal and not 0 on 48, and there are then two generations, never three.

## What it rests on

That the group of the five is gauged. If the moves' action on the five is meant as a rule of its own and not as a field, the two readings stay apart, as main wrote.

## 6. Added 21:58 UTC: the energy, as far as its leading term goes

I should have looked at B2057 again before I wrote the end of section 4. Its sum answers most of my question, and its hostile reading says why that settles little. (`energy.py`, `energy_run.txt`.)

Take B2057's sum with the quarter turn fixed and a field T of SU(5) free, all four of its angles.

- **On every run that leaves the cube unturned or turns it by a quarter, the only lowest point is the field off,** for every weight of matter against bosons and every shape of the cusp. By hand: SU(5)'s bosons are lowest, term by term, just where T lies in the centre. A state of matter is lowest at the angles 1/4 and 3/4
  if the cube is unturned, and at every multiple of 1/4 if it is turned by a quarter. T = 1 is the only element of the centre that puts all sixteen states there.
- **On the runs that turn the cube by a third, the tick among them, the field off is never lowest.** There the doublet's trace turns the sign of matter's first term. The lowest points are the centre's elements +2/5 and -2/5, and on the tick no charged state has a hand there; only the neutral one has.

So among the runs with a hand, the leading energy switches the field off on just those where the split can stand (B2063, section 5), L L P with them, and not on the tick. I do not know whether that is more than a coincidence.

**For B2063's page.** Under "Energy" it says for the record that the leading term of matter's energy is lowest at the quarter. B2057 has that for runs that leave the cube unturned only. On a run that turns it by a quarter the quarter shares the lowest place with 0 and 1/2, and on a run that turns it by a third, the tick, the quarter is the highest
point.

**What this is worth:** no more than the leading term is (M117), and where the finite part of matter's energy is known it has the opposite sign (M152). So I would not seal the question I proposed. Which part of the energy counts has to be said first.
