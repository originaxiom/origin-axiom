# Expectation, Q0099 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: CLAIM_2026-11-29_ul11_weil5_exterior_up_down_unification_and_minimal_level30.md (new). Read: the card and the
queue record. Derivation only: no value is compared with a measured one.

This seat will compute, with its own code (relays/claims/banking/q0099_own.py):
- G SL_2(F_5): order 120, commutator subgroup the whole group. Weil_5(r), r = 1, 2, from T_r and S_r as written: the
  group they generate (120 matrices), det = 1 on all, P = rho(-I) as e_x -> e_-x.
- Y 6Y = (I - 5P)/2: eigenvalues (-2, -2, -2, 3, 3); on Lambda^0 + Lambda^2 + Lambda^4 the multiset {0:1, -4:3, 1:6, 6:1,
  2:3, -3:2}, Tr = Tr^3 = 0. The linear (5 + 5*)^3 triples with 6Y sum 0: expected 0 of 1000.
- C C_up and C_down as written (Levi-Civita, the interior map). Their SL_2(F_5) invariance under Lambda^k rho for all
  120 elements, r = 1, 2. The ranks of their flattenings onto the multiplets read as 6Y-eigenspaces (u^c: Lambda^2 at
  -4, d^c: Lambda^4 at +2, L: Lambda^4 at -3, with Q: Lambda^2 at +1, e^c: Lambda^2 at +6, H in V_- at +3, bar H_4 at -3):
  expected [3, 3, 2]. The card does not spell out the Gramians; that is this seat's reading.
- N the level scan 2 <= N <= 120 with the three conditions as written, and |SL_2(Z/30)|. Expected [30, 60, 90, 120],
  30 and 17 280.
Failing control: r = 1 with G_r replaced by sum zeta^(r b^2) (the other normalisation), which must break det = 1.
Expected verdict: ACCEPT if all reproduce.
