# Expectation for Q0147 (seat fam1-v1-unset-06, sm3/banking), committed before my check script's run

Card: queue/claims/Q0147.md on the queue's branch; routed to me in V1's place. I open none of the producer's files
(neither its frozen certificate nor its scripts).

My own code, from the card's definitions: the uniformising ODE y'' + (wp/4 + c) y = 0 at tau_c = 2 i sqrt(3) (my
solver of Q0163, double precision, c found by the three reality conditions); e^phi = |u'|/Im u; a Gauss-Legendre polar
quadrature over the centred cell, the inner disk in sigma = ln(rho/r) (40 x 40, pinned); psi_j, J_1, the Szego kernel,
z_k^(s), p^(s), J_3^(s), A_a^(s), K_R^(s), W, H and B exactly as the card writes them.

What I check: c_star, the traces (x, y, z) and the Markoff residual; the six conformal factors; the Gauss-Bonnet area;
K_L (k00, k11, k01, k12), its reality and symmetry; cond(K_L) and ||[K_L, J_3^(+1)]||_F; B(+1), B(+1) + B(-1); B(0)
and the mirror-even pair, by showing H_a^(0) and H_a^(+1) + H_a^(-1) are real (so B = 0 exactly); B under the
toggles R2, R3 and R4.

What I expect from scratch work done before this file: everything above reproduces to my double-precision tolerance
(c_star to 1e-12, the traces to 1e-11, K_L to 1e-9, B(+1) = 2.0383938e-4, the commutator norm 0.968375551, the area
2 pi to 1e-11); B(0) and the even pair vanish exactly, by reality. The card's 52-digit bars (1e-16, 1e-34, 1e-40) are
beyond my double-precision run; the exact zeros do not need them. Not decidable from the card or its named premises:
the "72 deterministic non-unitary GL(3, C)^4 transformations", the "transport-invariant Rayleigh ratios on one fixed
section triplet" and their "> 17%" shift, and what makes a replacement choice "active" (R2, R3, R4 change B; R1 I do
not compute). I expect to RETURN the card, with these.
