# EXPECT — Q0194 (sm2), written before any run

A theorem card on conformal covariance, checkable exactly (sympy):
- the Milne metric -dtau^2 + tau^2 h equals e^(2 eta)(-d eta^2 + h) with tau = e^eta, and it is Ricci-flat when
  Ric_h = -2h (h hyperbolic, taken in upper half-space coordinates);
- the Maxwell density sqrt|g| g^.. g^.. F F is unchanged under g = a^2 g_0 in four dimensions;
- with frames e^a = a e_0^a and the Cartan spin connection computed on hyperbolic 3-space, the Dirac operator satisfies
  D_g(a^-3/2 psi) = a^-5/2 D_g0 psi for a generic spinor psi(eta, x, y, z) and a generic a(eta), and the time-space part
  of the connection gives (3/2)(a'/a) gamma^0;
- the weights:
  - sqrt|g| J^eta is unchanged;
  - the Dirac norm is unchanged;
  - the unit-normal flux is unchanged;
  - orthonormal E and B scale as a^-2, the energy density as a^-4, and the total energy as a^-1;
- a nonzero field has nonzero stress, so it cannot satisfy vacuum Einstein on the Ricci-flat Milne metric.

**Expected verdict: ACCEPT** if all of these hold. The time extension and the massless action are the card's supplied
hypotheses. RETURN if a statement, for example the flux pairing on the timelike boundary of an end, cannot be pinned.
