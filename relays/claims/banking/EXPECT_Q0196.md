# Expectation, Q0196 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0196.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05; refiles
Q0191): the hyperbolic Maxwell end gives a weighted source law and a smaller seam impedance. Read with its queue
record. D8: premises Q0173, Q0180 and P-887; none is this seat's work.

This seat's own script (relays/claims/banking/q0196_own.py; mpmath at 30 digits, sympy where exact) will compute:
1. K_0, K_1 from the card's integral definitions (checked against mpmath besselk at sample z); K_0' = -K_1 and
   (z K_1)' = -z K_0 numerically and by differentiating under the integral.
2. h_w(t) = exp(t) K_1(w e^t)/K_1(w) solves -(e^{-2t} h')' + w^2 h = 0 (residual at sample t, w), h(0) = 1, is positive,
   decreasing and decays; the impedance k(w) = -h'(0) = w K_0(w)/K_1(w), with 0 < k(w) < w on a grid of w in
   (0.01, 20); at w = 0 only constants have finite energy, so k(0) = 0.
3. For j = C exp(-beta(e^t - 1)): v(0) = 0 gives the flux v'(0) = p_w = int h_w j dt (Green's identity checked by solving
   the boundary-value problem numerically at sample (w, beta)); at w = 0, p_0 = C e^beta E_1(beta), by quadrature and by
   the closed form; at w > 0 the change of variable y = e^t gives C e^beta/K_1(w) int_1^inf K_1(wy) e^{-beta y} dy.
4. The seam law (S + k(w)I) phi = J_eff + p: compatibility at w = 0 (1^T S = 0) and positive energy for a nonzero
   feasible source on a 3-site model with this seat's own positive core form.
Expected verdict: ACCEPT if 1 to 4 hold to the stated precision; RETURN if any formula differs or rests on an
undefined object; REFUSE if the impedance inequality or the massless pairing is false.
Failing control (--control): the flat impedance k(w) = w used in place of w K_0/K_1 in the hyperbolic equation's
flux check, which then fails; exit 1, no traceback.
