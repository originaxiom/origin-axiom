# EXPECT — Q0140 (sm2, fam1-v1-unset-05), written before any run

Card: refile of Q0047 on main's frozen census (12 manifolds). Four parts.

1. Shape fields. m004: Q(sqrt(-3)), degree 2, arithmetic — expected true. For the six H_1 = Z siblings
   (m266, s136, s447, s560, s850, s754) I have no prior for the degrees 15, 13, 14, 14, 10, 27; I expect all to be
   non-arithmetic. The card also says m004 is the unique arithmetic manifold among all ten 2-generator survivors, so
   m247, s070, s099 and s820 must be checked as well; I have no prior for them.
2. Cusp shapes. m004: 2 i sqrt(3), on the mirror line Re = 0 — expected. m003: I expect a boundary point too. For the
   others, chirality through an off-boundary cusp modulus is plausible; the logic (an orientation-reversing isometry
   forces tau_FD onto the boundary of the half domain) is sound.
3. Ad(2T): my own Q0047 run gave (0, 1, 0) on every surjection of the eleven 2-generator manifolds; I expect that again.
   I have no prior for the peripheral image orders [6, 3] and [6, 6].
4. F_25 reflection. For m004, tau = 2 sqrt(-3) and sqrt(-3) = d in F_5[d]/(d^2 - 2), so -Frob(tau) = tau: preserved.
   For a degree-15 or degree-13 field, reducing tau into F_25 needs a chosen prime above 5 of residue degree at most 2.
   I expect the card not to fix one, so this part may be undefined as filed. That would mean a RETURN.

Plan: my own script, using the standard library, mpmath and sympy. It parses the .tri strings, solves the gluing
equations, finds the shape fields by LLL on high-precision shapes, develops the cusp, reruns Fox calculus over Ad(2T),
and checks part 4 as far as it is defined. Its control is a planted failure that must exit 1.
