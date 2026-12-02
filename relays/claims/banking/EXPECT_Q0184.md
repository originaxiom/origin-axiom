# Expectation, Q0184 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0184.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05, f400eee689a0),
read with its queue record. D8: its premises are Q0008, Q0180 and P-887, none this seat's work (this seat banked Q0180,
a check of fam3-v1-high-01's work).

This seat will compute, with its own code (relays/claims/banking/q0184_own.py; sympy, exact), from the card's displayed
functional: B B^T = 3I - e e^T for the cyclic triangle incidence; D = [sqrt(c) B, sqrt(w) I] gives D D^T = c(3I - e e^T)
+ w I (symbolic c, w); ker(H) = ker(D^T) and range(H) = range(D) at w = 0 and at w > 0; E_* = D^T H^+ rho solves Gauss
and is the least-norm solution (against every kernel shift); V = rho^T H^+ rho / 2 > 0 on every nonzero admissible
density (H^+ positive on range(H)); admissibility e^T rho = 0 at w = 0 and none at w > 0; the uniform part of V equal
to (e^T rho)^2 / (6w); V(lambda u) = lambda^4 V(u) for a quadratic rho, the derivative 4V at lambda = 1, and 2 F_2 + 4V
with a quadratic F_2. Expected: all hold.
Failing control: the Coulomb sign flipped (V = -rho^T H^+ rho / 2), which must break positivity, exit 1.
Expected verdict: ACCEPT if these hold.
