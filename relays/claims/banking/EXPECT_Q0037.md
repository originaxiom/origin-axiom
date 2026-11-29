# Expectation for Q0037 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: relays/claims/CLAIM_2026-11-27_discrete_remnant_27_refiled.md on sm/cards at 1c5b13d0ae (queue commit).

What I will compute, with my own code (standard library and sympy, exact), from the card's definitions: the E6
Cartan matrix (Bourbaki numbering) and the 27 = V(omega_1) as the Weyl orbit of its highest weight; psi = 3 times
the fundamental coweight of node 1; chi as the Cartan direction of D5 (nodes 2-6) commuting with SU(5) (nodes 3-6),
normalised to -5 on the SU(5) singlet of the 16; Y as the direction of SU(5) commuting with SU(3) x SU(2) (nodes 3,4
and 6), normalised to 6Y = 6 on the singlet of the 10_-1; the fields named by (psi, chi, 6Y) and their
multiplicities; eta = (3 chi - 5 psi)/4 on every field; V_SM = span(coroots 3, 4, 6, Y), V5 = V_SM + R eta. Then:
the residual discrete group for the vev sets {nu^c}, {N}, {nu^c, N} in V5 and in R^6, as the index of the image of
the integer points of V under x -> (w.x)_w (gcds of minors, exact); whether exp(2 pi i eta/5) lies in the SM torus
(eta/5 in V_SM + Z^6, tested against the integer annihilator of V_SM); whether a matter parity exists in V5 (it
cannot if L and H_d pair identically with all of V5); the compact stabilisers of the single vevs and of the pair
(the Cartan's kernel plus the roots orthogonal to the vev weights: dimension and rank).

What I expect: eta = -2 on Q, u^c, e^c; 1 on d^c, L, H_d, Dbar; -5 on nu^c, N; 4 on H_u, D. Residual of order 1 in
V5 for all three vev sets; exp(2 pi i eta/5) in the SM; no matter parity in V5; stabilisers of dimension 45 (rank 5,
Spin(10)) for one vev and 24 (rank 4, SU(5)) for both.

What would count as the card not holding: any of these otherwise (the card's own list: a nontrivial residual modulo
the SM in SM x U1-eta, exp(2 pi i eta/5) not in the SM, a matter parity there, nu^c and N unequal under eta).
I do not decide the card's reading of P-614 or the GENESIS line, only the computation.
