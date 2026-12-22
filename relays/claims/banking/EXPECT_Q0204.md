# EXPECT — Q0204 (sm2), written before any run

The card claims:
- the action's variations give E = d_A a, d_A* E = rho(psi) and (D_A + T(a)) psi = omega psi;
- on Gauss-compatible profiles the reduced energy is F = <psi, D psi> + <rho, G rho>/2;
- at any stationary profile there are exactly compatible paths with both signs of second variation, built from dim K + 2
  packets with real internal vectors (zero charge), with coefficients killing the dim K cross charges and the norm cross term.
The continuum steps (domain, tail, G bounded) are a hand proof; its own script is a two-cell control.

I will check:
- in a finite model (sympy, real coordinates of a few cells), that the variations of H give the three equations and that
  eliminating E and a gives F;
- that rho(r) = 0 for real internal vectors r (any real skew generators);
- a finite model (numpy) with 6 cells, spin C^2 and internal C^3 carrying so(3), a path-graph Laplacian (K = constants ⊗ R^3,
  dim 3), D = D_0 + k h with h = sigma_3 per cell, and psi a conjugate pair plus real-internal noise (so rho(psi) is
  perpendicular to K). For dim K + 2 = 5 packets of one spin sign, I will find the coefficient null vector, check that
  rho(v) = 0, that d rho(psi)[v] is perpendicular to K and that Re <psi, v> = 0, so that rho(psi + s v) and the fixed-norm
  rescaling are perpendicular to K for all s. The second variation 2 <v, D v> + <d rho[v], G d rho[v]> - 2 omega |v|^2 then
  takes both signs for k large, while the electric term stays bounded in k. The same for dim K = 0 with 2 packets.

**Expected verdict: ACCEPT** if all of this holds. REFUSE if the compatible packets cannot carry both signs. The continuum
analysis is taken from the card's proof.
