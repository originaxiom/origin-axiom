# Expectation, Q0081 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: CLAIM_2026-11-25_ninth_roots_honeycomb_markoff_flow_and_chirality.md (refiles Q0064).
Read: the card, the queue record, and this seat's own verdict and script on Q0064.

This seat will compute, with its own code (relays/claims/banking/q0081_own.py):
- |G_81| = 1 944, the torus <L^2, R^2> abelian normal of order 324 and (Z/18)^2, L^18 (3,3,3) = (3,-3,-3) (as in
  Q0064). The honeycomb map (par, a, b) -> L^(2a) R^(2b) r_par: a bijection onto O_81, and the four transition rules
  exactly. Expected as stated.
- The 6 x 6 matrices M_10, M_01(phi) as written: det(mu I - M_01 M_10) against (mu - 1)^2 (mu^2 - (1 + 4 cos phi) mu
  + 4)^2, symbolically in cos phi, and sqrt(max |mu|) at phi = pi/9 against 1.915298165. Expected as stated.
- The parity of the six wavevectors under (a, b) -> (a + 9, b + 9): (-1)^(q_1 + q_2). This seat expects (1, 1) and
  (-1, -1) to be even, so 'odd' fails for two of the six. Whether 1.915298165 is the modulus of an eigenvalue of L + R
  (the walk the shell is said to represent) on O_81, or a square root of one of (L + R)^2's.
- V_3 = 0 mod 3 on {1, 2}^3. The classes of O_243 under the normal closure of (LR)^3 and (R^-1 L)^3, expected 648.
  The dilation-28 cosets (1 944) and L + R on the omega-twisted functions: its largest singular value and its largest
  eigenvalue modulus, against 1.5218737. Which one the card means ('singular/bipartite rate') is uncertain.
- S_2, S_cov and the rotation average: the neutral-to-charged ratio symbolically against (4s + 6)/(s + 6), limit 4.
  Real circulants: equal q = 1, 2 moduli. H_chiral at (3,3,3) from J_L, J_R as written: the C-sector eigenvalues,
  expected [66, 30 + 7 sqrt 3, 30 - 7 sqrt 3].
Failing control: the shell with weights (exp(+i phi q_1), exp(-i phi q_2)), whose determinant must leave the formula.
Expected verdict: ACCEPT for the parts that hold; RETURN if the 'spin-odd' placement fails as written.
