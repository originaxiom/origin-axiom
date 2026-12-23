# EXPECT — Q0245 (sm2), written before any run

The card's claim is analytic; its script checks algebra only. I will go through PROOF.md at the card's commit line by line, and compute in my own way:
- the heat kernel of D^2: k_s(r) times spin parallel transport, put into the Dirac operator of upper half-space by finite differences at 60 digits
  (transport from the unitary part of A_p^-1 A_q in SL(2, C)), not by the radial reduction the proof uses; and the diagonal value against the
  Plancherel density;
- the spin holonomies of mu and mu^-1 from the same polar decomposition: expect cos(alpha) +- i sin(alpha) sigma(n), tan(alpha) = 1/(2h);
- the thirteen's weights over F_25, tr U_s = -1, the joined representation on Riley's generators (relation, longitude to 1), and tr T_b H(mu^+-1) = +-2i;
- that the two images add to 8 sin(alpha) for sigma(n) and cancel for the identity, and that every other image is farther at the height used;
- the ratio |F(s)|/k_s(r) from the enumerated images with a bound on the rest.
By hand: compact resolvent, the pairing that kills the temporal charge, and the argument that both signs occur infinitely often.

**Doubts.** Whether all derivatives of F vanish as s -> 0 (needs the identity term to vanish exactly), and whether "each sign" survives the choice of transport.

**Expected verdict: ACCEPT** if no step fails. RETURN if a step needs a hypothesis the card does not state.
