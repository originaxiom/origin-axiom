# Expectation, Q0104 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0104.md on the queue's branch (fam3-v1-high-01, agy/cusp-action-2026-11-20, d8222d54b2ee; refiles
Q0027), read alone as M71 allows: the claim card only, with its queue record. D8: it rests on B2002 to B2017's listening
arcs and touches A01, A03, P-374, P-630, P-882; none is this seat's work.

This seat will compute, with its own code (relays/claims/banking/q0104_own.py, reusing its own Q0007 and Q0166 code),
from the card's definitions:
- the census: every <L, R>-orbit on (Z/N)^3 at N = 9, 27, 49 and 81 (expected 489 orbits at 81), W_6 = sum C^j (L + R)
  C^-j, and the categories. An orbit whose top charged eigenvalue exceeds 3 (Lanczos, with a margin) cannot halve in any
  category, since 2 lambda would exceed W_6's spectral radius 6; every other orbit is decided exactly (S by GF(p)
  charpolys joined by CRT). Expected: at mod 81, 18 halving orbits, 15 of them off the cusp leaf, on k in {9, 27, 36,
  54, 63}; at mod 27 and 49 nothing beyond B2017's three sisters;
- the subgroup lattice of G_3 and G_4 (this seat's own Q0166 search): H <= ker rho <=> (a'), [<C>, M_6] <=> (a), and no
  strict (b), on all 45 and 100 classes;
- at mod 243: the new-fiber complement (5184 dimensions) and its largest W_6 eigenvalue against f_new (and
  f_new's irreducibility over Z, by flint's factorisation); x_max^2 within the card's interval; Delta_64 < 35^32 from
  the bipartite Schur blocks' traces, read from the neutral spectra numerically with an error bound;
- the cusp cones C_N for the six levels, C_{N,ab} = C_N / <<[L^2, R^2]>>, and M_ab = ord(L^2) / 2 (expected {3, 9, 9,
  5, 25, 7}); at N = 625 the division of det(u I - W_6^2) on the 600-point quotient by minpoly(20 + 16 cos(pi/25));
  the gap's series 6 - 2 sqrt(5 + 4 cos(pi/M)) = (2/3) pi^2 M^-2 - (1/54) pi^4 M^-4 + O(M^-6) (sympy).
Failing control: 9 replaced by 4 in x(x^2 - 9), which must move the category (a) orbits, exit 1.
Expected verdict: ACCEPT if these reproduce.
