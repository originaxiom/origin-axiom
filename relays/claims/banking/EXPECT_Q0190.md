# EXPECT — Q0190 (sm2), written before any run

This refiles Q0040, which was returned because the census was not frozen on main. It now cites main's frozen census
(data/census/census_le6_one_cusped.json, SHA-256 217e996c...). What I will recompute from the frozen census itself (I
will not read the seat's presentation file):
- for each of the 1199 manifolds, the surjections pi_1 ->> 2T = SL(2, 3) (every tuple of generator images satisfying the
  relators and generating 2T), counted up to Aut(2T);
- the rate 384/1199, and m004 at exactly 2 classes;
- the plants:
  - pi_1 ->> Z/3 on every member, with count 3^d - 1, d the F_3-rank of H_1 from the relator matrix;
  - pi_1 ->> (Z/2)^3 failing on every two-generator presentation;
- B993's 2T counts on the first 400 manifolds, from B993's own output on main, compared manifold by manifold;
- the steps after E_6, which do not depend on the manifold:
  - the kernel of SU(3) x SU(2) x U(1) -> S(U(3) x U(2)) is Z_6 (exactly, on the finite candidate set);
  - the traceless commutant of su(3) + su(2) in su(5) is one-dimensional, along diag(2,2,2,-3,-3);
  - sin^2 theta_W = Tr T_3^2 / Tr Q^2 = 3/8 on the 5.

**Expected verdict: ACCEPT** if the counts and plants reproduce and B993 agrees. The package's grade then equals the route's
rate, since the later steps are manifold-independent. RETURN if a definition (the U(1) charges in the kernel map, or
"up to Aut(2T)") cannot be pinned. REFUSE if a count differs.
