# Expectation for Q0163 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: queue/claims/Q0163.md on the queue's branch; routed to me in V1's place (M9: first in my order, with Q0149).

I open none of the producer's scripts, outputs or frozen files. I decide from the card's definitions and the record's
written definitions of its premises (B1667 and B1927 for the canonical end, B1919 for the Kronecker limit, B1906's
residues, B1928 for the average over the 24 points, B1932 and B1940 for the two measures), with my own code.

My own pieces:
- the canonical end L_2 = pi - (2 pi / lambda) Im B, by my own solver of the punctured torus's uniformising equation
  y'' + (wp/4 + c) y = 0 (Frobenius at the puncture, the accessory parameter by real monodromy traces). Before the run
  it reproduces the three values written on the record: 2.78647514 at e^(i pi/3) (the eta^4 form), 2.7193 at i, and
  W100's 2.600537462313 at 0.137 + 1.291 i;
- the frame from the card's definitions: S and S~ (conjugated coefficients) from the Serre form, the residues, the
  Kronecker limit, the Theorem 90 weight, the bilinear pencil, the singular values ascending, V = U_A^H U_B;
- option (a): F-bar averaged by hyperbolic length along closed geodesics of my own random words in {L, R}^40 minus L^40
  and R^40, uniform letters, my own seed, with a jackknife error; option (b): (6/pi) times the integral of F-bar over
  F_+ with dx dy / y^2, extended precision high in the cusp, with the canonical end computed rather than bracketed
  wherever my solver reaches.

What I expect, from the card: my 28 values agree with BIG_RUN_VALUES_v2.json (SHA-256 9ece85e1...) under B1937's rule,
|ln(v_seat / v_main)| <= 3 sqrt(e_main^2 + e_seat^2 + 0.0054^2), with e_seat my own error; the uncorrected
BIG_RUN_VALUES.json fails the same rule on at least one entry of W_-|b or W_+|b; the cusp limits (5/12, 5/12, 7/12)
for W_- and (7/12, 7/12, 5/12) for W_+ high in the cusp.

What would count as the card not holding: an entry outside the rule; B1932's file passing everywhere on the area options.
If a step of the card's definitions cannot be read without a premise's script or data that I may not open, I return
the card and say what would make it decidable. These values are computed values of the record, not measured ones.
