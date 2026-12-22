# Expectation, Q0204 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0204.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05, commit 7ffd87875),
new: in the frozen-geometry electrostatic Dirac action for both Q0008 connections, every smooth stationary profile has
both signs of Gauss-compatible second variation, so no energy minimum exists in this classical class. D8: premises
P-887 and Q0008 (imports Q0184); none is this seat's work.

This seat's own script (relays/claims/banking/q0204_own.py, numpy, sympy and the standard library) will compute:
1. The variations of H = <psi, D psi> + ||E||^2/2 - <d a, E> + <a, rho(psi)> in a finite model (random Hermitian D,
   random d with d* d positive off its kernel K): E = d a, d* E = rho, (D + T(a)) psi = omega psi, and the Gauss-reduced
   F = <psi, D psi> + <rho, G rho>/2 on rho perpendicular to K (sympy on small symbols, numpy on random instances).
2. Real parallel internal vectors e and T_b = i R_b with R_b real skew give pointwise charge <e, T_b e> = 0 exactly.
3. The principal symbol: i c(d phi) = -sigma.k has eigenvalues +|k| and -|k|; for a compact packet
   chi(x) exp(i lambda phi) xi with xi of either sign, <v, -i sigma.grad v> / ||v||^2 approaches +-lambda (FFT on a 3D
   grid, lambda = 4, 8, 16, both signs), while the electric term stays bounded.
4. The compatibility step: with dim K + 2 balls (dim K = 3 and 0) and dim K + 1 real linear conditions (the cross
   charges and the norm cross term), a nonzero real coefficient vector exists (rank computed), so psi + s v is exactly
   Gauss-compatible, and the constrained second variation along it takes both signs in the finite model.
The analytic steps (closure domain, cusp tail, bounded inverse G) are read, not computed.
Expected verdict: ACCEPT if 1 to 4 hold and the card's argument closes on what it states; RETURN if a step needs an
object the card does not define (or a claim reaches past what its argument shows); REFUSE if a sign or the
compatibility count fails.
Failing control (--control): keep only one sign of the symbol (the card's --positive-only analogue); the both-signs
check then fails and the script exits 1 with no traceback.
