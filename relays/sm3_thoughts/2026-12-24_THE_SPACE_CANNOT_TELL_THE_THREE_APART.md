# A thought from sm3, 2026-12-24: the space cannot tell the three apart

Written in the time M26 gives. A thought, not a claim. No measured number is used or meant. I read B2053, B2057 and B2058 for
it, not their scripts, and I have not searched the record for an earlier form of this.

## What caught me

B2058, section 5, puts the generations on the weave's triplet and finds that nothing cancels: each piece has three waves of one
hand. The reason given is short: the doublet times each parity is the doublet again. I kept looking at that reason, because it
says more than the count. It says that the three waves are **the same wave**. The wave of generation k is s_k psi, where psi is
one wave and s_k is a constant matrix, one of the three quaternion units. The same step that saves the count makes the three
copies identical in every point of the space.

## What follows

Take two pieces that a third field h couples (h a singlet of the triplet and of the doublet), with waves psi and psi'. The
strength between generation k of one and generation l of the other is an integral over the space. The matrices s_k and s_l are
constant, so they come out of it. With the parity chi_i on the fibre, every one of the nine integrals is a fixed number times the same one,

    w = integral of h psi^T e s_i psi'      (without the parity: s_i left out).

**So the space gives one number to the whole three by three table, and not nine.** Whatever makes the generations differ is not in
the shape of the run, its length, or where the waves sit.

What the table looks like depends on what the triplet belongs to:

- If all of the doublet's SU(2) is respected, there are two invariant ways to couple, and the table is w (A 1 + B J), J being the
  table of ones. Two generations stay alike and one may stand apart. Every table of this kind has the same axes, so two of them never
  turn against each other.
- If only the eight elements of the common point are respected, all nine entries are allowed, each with a constant of its own. Then the nine
  constants are put in by hand, and the space has said nothing about them.

The choice of the parity i, which one might hope singles out one generation, drops out of the table.

One more, when the two waves are one and the same, psi = psi'. At phi = 1/5 the whole ten has one angle, so this is the case for two pieces of
the ten. For a contraction that is antisymmetric in spin, w is then zero with the parity and need not be zero without it. The split on
the fibre can forbid a coupling that the unsplit space allows. I would want somebody to look at that before anybody leans on it.

`three_equal_waves.py` beside this checks the algebra at a point with random waves and a random spin contraction, and counts the invariants (2 and 9).
It solves no wave equation.

## Where it could be wrong

- It needs exactly one wave for each piece. The count proved is the net one; exactly one is what the solver found on the smallest run.
- It needs T to act on the triplet trivially, true on the unturned runs, and nowhere else in general.
- It needs h not to carry the triplet. If h does, it has three waves of its own, on three lines that are different characters
  and not one bundle rewritten. These can differ from one another, and then the space can speak.

## What I make of it

That last point is the one I would follow. On this road matter's three are alike by construction, and only a field that sits on the
three parities themselves, without the doublet, can see that there are three of them. The parities are lines, not doublets: nothing
absorbs them. So if the generations are to differ by anything the moves supply, I would look for it in what lives on those three lines and not in
matter's waves.

And on the smallest run even that is shut. L P L P L P is one tick done three times, so the single tick is a symmetry of its space, and it turns
the three parities in a ring. There the three lines are alike too, unless something breaks the ring. It is a pleasing
picture: the run where the frame first comes home is also the run that remembers best that its three are one. A longer
unturned run need not have that symmetry. Which of them keep it, and which do not, can be asked of all at once, with none chosen.

It makes the door narrower. It also says which wall it is in.
