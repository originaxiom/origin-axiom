# EXPECT — Q0207 (sm2), written before any run

The card claims:
- zero temporal charge on span{psi, J psi} is [a,b]+[c,d] = [a,c]-[b,d] = [a,d]+[b,c] = 0;
- by Jacobi these force the four real vectors to commute;
- a projector argument confines them to the center of a compact centralizer (dimension at most 8);
- the pure SL(2, F_25) in Q0008's holonomy, with -I acting as -1, forces an invariant span of dimension at least 12.

I will check:
- on the symmetric pair (so(5), so(4)), p = R^4 and T_h = i ad(h): the compressed 2 x 2 matrix on span{psi, J psi}
  (psi = (a+ib, c+id), J psi = (c-id, -a+ib)) is M11 = -M22 = -2<h, E1>, Re M12 = 2<h, E3>, Im M12 = 2<h, E2> (sympy),
  so it vanishes for all h iff E1 = E2 = E3 = 0;
- the Jacobi identity |E1|^2 + |E2|^2 + |E3|^2 = sum over pairs |[v_i, v_j]|^2, for any Lie algebra with an invariant form
  (so(5), seeded random vectors, exact);
- the projector: for A(s) normal with [A', A] = 0 and constant rank, P' = 0 (exact derivation steps on matrices), and a
  non-commuting family moves P;
- c(xi)^2 = -|xi|^2 for 3-dimensional Clifford matrices, so a nonzero covector is invertible;
- SL(2, F_25): the upper and lower unipotents generate a group of order 15600; the diagonal acts on the upper unipotents by
  t -> x^2 t; the nonzero squares number 12, so the orbit of any nonzero additive character has 12 distinct characters;
  the rank of E8 is 8 < 12.

Q0008's holonomy containing the pure SL(2, F_25), with -I as -1 on the odd part, is a premise, as are the analytic
continuation and the maximum-rank ball argument (the card's hand proof).

**Expected verdict: ACCEPT** if all of this holds. REFUSE on a sign or count failure.
