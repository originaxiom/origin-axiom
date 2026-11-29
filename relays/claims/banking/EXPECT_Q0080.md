# Expectation, Q0080 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: CLAIM_2026-11-25_natural_interactions_omega_criticality_and_fusion.md (refiles Q0063).
Read: the card, the queue record, and this seat's own verdict and script on Q0063.

This seat will compute, with its own code (relays/claims/banking/q0080_own.py):
- I over all Z^3, by a Vieta-descent bound: the reduced points of x^2 + y^2 + z^2 = xyz are (0,0,0) and (+-3,+-3,+-3)
  with an even number of signs. Then |g v| = g |v|, the sign classes, the descent ends and R^-1 L's cycle (as in
  Q0063, on |coordinates| <= 400). Expected as stated: 1 positive + 3 mixed-sign, one cycle.
- W the Jacobians as written at (3,3,3): diag(U^dag W_+ U) = [14/3, 5/3, 5/3], eig(W_pm) = [2, 6, 8], exactly (sympy).
- D lam_Mark^2 = 1/8 by the substitution; the Wick self-energy as written; G_iso = 2 I a solution at lam^2 = 1/8;
  the second solution of the ansatz at lam^2 = 1/8, t = b/a, against the quintic's root 0.1520597126166451; g_0/g_2
  against 1.537985; positive-definiteness. Expected as stated.
- C the 120 elements of 2I, kappa, S_-2 (expected 120 pairs), the two-body fractions (expected exactly the card's,
  forbidden -phi, -1, +1/phi) and the three-body counts over 120^3 (expected {18, 12, 6, 41, 38, 12, 51, 41, 6}/225).
- X the even shells on X_omega (this seat's own q-series and quadrature, as in Q0083): G_ev[1,1] = G_ev[2,2] and
  G_ev[0,0]/G_ev[1,1] against 5.131145.
- S the m004 spinor as written with |mu_min| = 1/(4 sqrt 3): |psi|^2 ~ t^2 exp(-4 pi |mu| t), its peak 2 sqrt(3)/pi.
  The norm density t^-1 exp(-c t) has no interior peak; 'peaking' holds only for the coordinate amplitude.
Failing control: the self-energy with distinct-index constraint dropped on one side, which must move lam_bif^2 off 1/8.
Expected verdict: ACCEPT if all reproduce.
