# EXPECT — Q0196 (sm2), written before any run

The card sets up a hyperbolic end, -(e^(-2t) u')' + w^2 u = j, with flux -u'(0), and claims:
- the unit-trace decaying solution h_w = e^t K_1(w e^t)/K_1(w);
- the impedance k(w) = w K_0(w)/K_1(w), with 0 < k < w, and k(0) = 0;
- the pairing p_w = int h_w j;
- the massless load C e^beta E_1(beta) and the positive-w load as an integral of K_1;
- the w = 0 charge constraint and a positive cost.

I will check, with mpmath at 30 digits and sympy:
- the integral forms of K_0 and K_1 against Bessel K, and the identities K_0' = -K_1 and (z K_1)' = -z K_0;
- h_w solves the equation, at sample w and t, with h(0) = 1, positive, decreasing and decaying;
- k(w) = -h'(0) = w K_0/K_1 and 0 < k < w on a grid of w;
- at w = 0, sympy gives the homogeneous solutions A + B e^(2t), and finite energy forces B = 0, so k(0) = 0;
- p_0 = C e^beta E_1(beta) and p_w = C e^beta/K_1(w) int_1^oo K_1(w y) e^(-beta y) dy, both against direct quadrature of int h_w j dt;
- Green's identity by shooting: the solution with v(0) = 0 and v'(0) = p_w stays bounded, and a slope off by 1e-8 blows up;
- at w = 0, v' = e^(2t) int_t^oo j solves the equation, with v'(0) = p_0 and finite energy;
- the seam law (S + k I) phi = J_eff + p and the w = 0 constraint, on exact rational models (a symmetric K with K 1 = 0),
  with the zero-trace energy (1/2) int j v > 0.

**Expected verdict: ACCEPT** if all of this holds. REFUSE if a formula fails. The physics (a static connection as the
potential, the supplied hyperbolic end) is the card's hypothesis and is not checked.
