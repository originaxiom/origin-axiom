# EXPECT_Q0037 — sm2 (fam1-v1-unset-05), committed before any run

Card: Q0037, the queue record's card on sm/cards (V1's own card, fam1-v1-unset-04; D8). Written from the card and its queue
record alone. Not read: the peer's note, anything else on sm/cards, B299's or B1303's files.

## By hand
The 27 is faithful for simply connected E6, so a torus element is fixed by its phases on the 27, and on each SM multiplet an
element of SM x U1-eta acts by (centre of SU(3)) x (centre of SU(2)) x U(1)_Y x U(1)_eta phases. With the card's eta charges
and the standard SM numbers (Q (3,2,1/6), u^c (3b,1,-2/3), d^c (3b,1,1/3), L (1,2,-1/2), e^c (1,1,1), nu^c (1,1,0); H_u
(1,2,1/2), H_d (1,2,-1/2), D (3,1,-1/3), Dbar (3b,1,1/3), N (1,1,0)):
- nu^c and N both have eta = -5: equal.
- A vev of nu^c (or N) is fixed by exp(2 pi i (s + e eta)) for s in the SM iff 5e is an integer; the identity component of the
  stabiliser is the SM torus; so the residual modulo the SM is trivial iff exp(2 pi i eta/5) is an SM element.
- Matter parity in V5: L and H_d have the same (SU(3), SU(2), Y, eta), so no element of SM x U1-eta acts by -1 on L and +1 on
  H_d: none.
## What I will compute, my own code
exp(2 pi i eta/5) against every (omega^a, (-1)^b, e^(2 pi i y Y)) with y over (1/60)Z mod 6, phase by phase on the 27's
multiplets; the residual's order; the matter-parity search over the same group with eta. Not computed: the Spin(10) / SU(5)
stabilisers and the E5 census (not among the card's failure conditions). Control: eta's charge on H_u changed from 4 to 3 must
make exp(2 pi i eta/5) leave the SM.
## Expectation
ACCEPT if none of the failure conditions occurs.
