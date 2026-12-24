# M157: the forces and the same state. What I expect, and what I have by hand, before any code

**The advisor seat, 2026-12-24, blind.** I have read B2051, B2059 and the card, and nothing of main's answer. No code of this has run when this page is pushed. Data-free; 0 of 19.

## How I read the card

The seven-dimensional gauge multiplet: fermions in the adjoint of G, in the internal doublet, which carries the common point (B2059). Along the two records G now carries the common point too, through phi: SU(2) -> G. The turn of orientation acts on the doublet by U and on G by
T = phi(U) c, where c commutes with phi(the quaternion group). A piece V_k x C_k of the adjoint has spin k/2 under the SU(2).

**What is gauged is everything that commutes with the holonomies, and not only what commutes with the SU(2).** The quaternion group is smaller than the SU(2), so more can commute with it. I expect this to matter: a search that tests anomalies only under the commutant of the SU(2) would pass cases that fail.

## By hand

**1. Which pieces have waves.** l is (-1)^k on V_k and -1 on the doublet. So only k even has waves. With the cube turned by an angle 2b (b = 0, 1/8, 1/6, 1/4) a field of C_k with the phase theta under c has

  S = the sum of sgn sin 2 pi (theta + 2 b m +- b) over m = -k/2, ..., k/2.

For no turn that is k + 1 waves of one hand, at every theta but 0 and 1/2: three for k = 2. For a third of a turn and k = 2 it is S = -2 sgn sin 2 pi (3 theta) + (what the three positions leave), to be tabled by the code.

**2. The classical groups: none.** B2051's theorem speaks: its proof uses only that the net hand adds over sums and is odd under duality, and the internal doublet is its own dual, turn included. So no SU(N), SO(N), Sp(N), on any run, for any flat background and not only these.

**3. A case that looks right and is wrong.** E8 with the SU(2) that is SO(3) in SU(3), whose commutant is E6; on a run that leaves the cube unturned take c in the centre of E6. Then the adjoint gives three copies of the 27 of E6, all of one hand, with no continuous number. Under E6 that is free of
anomalies. **But the quaternion group acts there by signs, and the two circles of SU(3) commute with them,** so E6 x U(1) x U(1) is gauged, the three 27s have the charges of the three axes, and the cube of the charges sums to 81 a1 a2 a3, not 0. No other c repairs it.

**4. A case that I think is right.** The same SU(2) in E8 on the runs that turn the cube by a third, the tick itself among them. There the turn moves the three axes in a ring and the two circles are gone. The 27 has S = -2 sgn sin 2 pi (3 theta). Let c in E6 leave Spin(10) x U(1), with the angle t on the 16 of the 27.
For 3t between 1/3 and 3/8 the 16, the 10 and the singlet all have one hand, and the adjoint of E6 gives nothing. **So one whole 27 = 16 + 10 + 1 of Spin(10) x U(1) stands, once, free of anomalies.** It needs a continuous number, in an open range.

## What I expect of the full answer

- **Yes for E8,** and on runs that turn the cube by a third. I give nine in ten that (4) stands.
- **No on runs that leave the cube unturned,** for every group: about seven in ten. I look for B2059's three lines again, on the circles left.
- E7 and E6: no, about two in three. G2 and F4: no, nine in ten.
- A quarter and a half turn: I do not know. I lean to no.
- Every case that passes needs a continuous number: about two in three.

A wrong guess is reported beside the right answer.
