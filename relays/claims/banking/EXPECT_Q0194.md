# Expectation, Q0194 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0194.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05; new), read alone
as M71 allows. D8: premises P-887, Q0159, Q0008 and imports Q0180 to Q0184; none is this seat's card.

This seat will compute, with its own code (relays/claims/banking/q0194_own.py, sympy), on the Milne metric over the
hyperbolic cusp chart h = dt^2 + exp(-2t)(dx^2 + dy^2):
- g = -dtau^2 + tau^2 h = a^2 g_0, a = exp(eta), g_0 = -deta^2 + h; g Ricci-flat;
- the Maxwell density sqrt|g| F^2 and the Hodge star on two-forms unchanged (generic F);
- the spin connection from the scaled coframe and the Dirac operator with a U(1) connection A (general functions): the
  extra term (3/2)(a'/a) gamma^0 before the overall a^-1, and D_g(a^(-3/2) psi) = a^(-5/2) D_(g_0) psi for general psi;
- J^mu scaling a^-4, sqrt|g| J^eta unchanged, unit-normal flux through t = const and eta = const unchanged, the Dirac
  norm unchanged;
- orthonormal E and B scaling a^-2, energy density a^-4, total energy a^-1, and positive T_00 for a nonzero field.
Failing control: the spin weight omitted (Psi = a^-1 psi), exit 1.
Expected verdict: ACCEPT if these hold as written; RETURN or REFUSE otherwise, without a reading of this seat's own.
