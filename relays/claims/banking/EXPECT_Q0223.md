# EXPECT — Q0223 (sm2), written before any run

I will recompute from main's frozen census, with my own .tri parser:
- the 63 manifolds with at most 4 tetrahedra plus s447, s772, s779; shapes refined by Newton to 45 digits; the cusp torus developed
  from its 4N triangles, its lattice, and tau_M (area of the lattice = area of the triangles);
- at the largest 2-torsion value, the 2 x 2 Hessian from theta_1's second logarithmic derivative; expect 53 negative definite and
  the 13 listed with a positive eigenvalue; the product identity = 4;
- the maxima of those 13, by Newton: sqrt 3 on m003, 2.01466533 on s772;
- "global": a grid search does not prove it. -log D is the flat torus's Green function up to a constant, which has 3 or 5 critical
  points (Lin and Wang), so a strict 2-torsion maximum, or the extra pair, is global once the values are compared;
- for the 11 manifolds with at most 3 tetrahedra plus the three: face pairings, edge relators, the Fox matrix in Ad^3 and in every
  SL(2, C) lift. Expect J d_0 = 0, right nullity 4 and b_1 = 1 for Ad^3; 36 lifts, with no harmonic 0- or 1-cochain.

**Expected verdict: ACCEPT** if the counts, the list and the values hold. REFUSE if a manifold falls on the other side.
S01 is touched with "conditions"; I will say what is and is not conditioned.
