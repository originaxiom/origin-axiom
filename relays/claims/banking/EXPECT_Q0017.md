# EXPECT — Q0017 (sm2), written before any run

A "theorem" card with four modules, each of which I can recompute from the card's definitions:
- **B1, tensor halving.** W_6 on the diagonal bundles B x Leg(5), with B one of:
  - Q_6;
  - O_27 with (3,3,3), (3,3,12) or (3,3,15);
  - O_81;
  - P^1(F_2) x O_27 at Level 30.

  For each bundle I compute P_neu, P_{2,chg} and Delta_{2m}. The frozen defect (y^2 - 6y + 4)^2 (y^2 + 6y + 4)^2,
  with neutral leftover (y^2 - 20)^2 (y^2 - 8)^2, should reproduce on (3,3,3) at k = 3 and 4 and on Q_6. Sister 15 and
  Level 30 should show zero defect. "All k >= 3" rests on the card's argument from G_3 and G_4; I can check directly only
  k = 3 and 4 (O_243 x Leg(5) if feasible).
- **B2, the Leg(5) walks.** [W_L, W_R] = 0, and i(W_L - W_R) restricted to E_{phi^2} in the card's basis equals
  sqrt(3) phi^2 sigma_y. Exact, with sympy.
- **B3, the Siegel maps.**
  - The SL(2, Z) equivariance of the Siegel and Weierstrass Leg(5) maps to 1e-35.
  - The mirror lock: real weight-0 maps on Re tau = 1/2, with I_6 = 11/90.
  - y* = 2.2726755929 and 2.3052230811, with their Hessian signs.

  This is at 45 digits, with mpmath.
- **B4, the 5-division pole.**
  - psi_5 for y^2 = 4x^3 - 1.
  - Phi^wp(omega_+) at I_4 = 1/5 and I_6 = 2/45, with the 0:0:4/5:1/5 split and V_wp.
  - At tau = i, I_4 = 2/9 and I_6 = 17/288.

  Exact where the card says exact, and otherwise checked numerically.

**Expected verdict: ACCEPT** if every computable part reproduces. RETURN if a term the card uses cannot be pinned from
its definitions, for example which factors count as the "unpaired" defect, or "the global maximum" of I_6, or if the
all-k statement needs an argument the card does not give. REFUSE if a computed statement fails.
