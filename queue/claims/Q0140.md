# CLAIM CARD — Frozen-triangulation shape fields, arithmeticity-vs-Mostow-chirality, rational Ad(2T) parabolic rigidity, and mod-5 cusp reflection breaking across the lock_248_2T census survivors (0 of 19)

- card id: refiles Q0047
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, 087131d2f2cdf5b915d255685ae59da4320d1433
- kind: theorem
- touches: P-876, P-581, I-9, P-374
- effect: conditions — P-876, P-581, I-9, and P-374 (proves directly from the 12 verbatim frozen triangulations and
  presentations of m003, all 10 two-generator lock_248_2T survivors m004, m247, m266, s070, s099, s136, s447, s560,
  s820, s850, and three-generator s754 in origin/main:data/census/census_le6_one_cusped.json at commit 5b3f8ecfb, with
  zero SnapPy heuristics or external flags: (1) parsing all edge and peripheral gluing equations and initial shapes
  from the frozen .tri strings, refining to 420-digit Newton residual < 1e-250, and certifying exact zero gluing
  residuals symbolically in QQ[X]/(P_M(X)) proves that m004 (deg = 2, P = X^2 - X + 1, Sturm r_1 = 0, unit shapes in
  O_{Q(sqrt(-3))}) is the UNIQUE arithmetic manifold among both the 10 two-generator lock_248_2T manifolds and all 7
  H_1 = Z + 2T + lock_248 survivors, while all 6 H_1 = Z siblings carry high-degree non-arithmetic shape fields
  (m266: 15, s136: 13, s447: 14, s560: 14, s850: 10, s754: 27); (2) developing the exact Euclidean cusp torus from the
  frozen .tri strings and reducing tau_cusp to the half-fundamental domain {0 <= Re <= 1/2, |tau| >= 1} proves by
  Mostow-Prasad rigidity that all 10 of 10 non-m004 survivors (all 9 other 2-gen lock_248_2T manifolds plus s754) are
  strictly chiral with boundary gap min(Re(tau_FD), 1/2 - Re(tau_FD), |tau_FD| - 1) > 1/100 (admitting zero
  orientation-reversing isometries), whereas m004 (tau_FD = 2 i sqrt(3)) and m003 (tau_FD = 1/2 + i sqrt(3)/2) lie on
  the mirror boundary to < 1e-100; (3) exact rational Fox calculus on Ad(2T) = A_4 subset SO(3), invariant under 10
  unimodular SL(3, Z) basis scramblings, proves (h^0, h^1, h^1_par) = (0, 1, 0) on every Aut(2T)-orbit of all 11
  two-generator manifolds (10 survivors plus m003), with basis-invariant peripheral image subgroup orders
  |im(pi_1(T^2) -> 2T)| equal to [6, 3] on s447 and s850 versus [6, 6] on m004, m266, s136, and s560; and (4) on the 6
  two-generator H_1 = Z survivors, exact finite-field cusp reflection tau -> -tau^5 over F_25 is preserved on m004 and
  m266 and broken on 4 of 6 (s136, s447, s560, s850))
- scope: frame: exact shape fields k(M) = Q(z_0, ..., z_{t-1}), Mostow cusp developing map, rational Ad(2T) Fox
  cohomology, and F_25 parabolic cusp spectrum over main's M81 frozen triangulations (split from Q0047); object:
  verbatim 12-manifold subset (m003, 10 two-gen lock_248_2T survivors, and s754) from
  origin/main:data/census/census_le6_one_cusped.json; reach: class; hypotheses: rests strictly on origin/main
  (5b3f8ecfbd4f171a74219032903ae893b0d81587) data/census/census_le6_one_cusped.json (SHA-256
  217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d), exact 12-manifold verbatim subset in
  relays/a2_m81_frozen_census_refiles/a2_frozen_12_triangulations.json (SHA-256 c3e0236c6163481a), 420-digit mpmath
  Newton refinement, sympy DomainMatrix.lll and QQ[X]/(P(X)) symbolic gluing certifier, 10-matrix SL(3, Z) scrambling,
  2 planted controls plus standalone --control exit-1 check, zero AST/JSON float literals, strictly 0 of 19
- identifications: I-9 (Ad(2T) parabolic rigidity evaluated on the E_6/2T route survivors)
- definitions: Each manifold entry is taken verbatim from origin/main (5b3f8ecfb)
  data/census/census_le6_one_cusped.json (SHA-256 217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d).
  From each .tri text, edge classes yield gluing equations prod_j z_j^{a_j} (1 - z_j)^{b_j} = sgn with a_j =
  c_{j,0} - c_{j,2}, b_j = c_{j,2} - c_{j,1}, sgn = (-1)^{sum_j c_{j,2}}, and peripheral curve arrays arr[4v+f] yield
  a_t = sum_v (-sgn(v, u_0, u_1, u_2)) arr[4v+u_1], b_t = sum_v (-sgn(v, u_0, u_1, u_2)) arr[4v+u_0], sgn =
  (-1)^{L + sum_t (a_t + b_t)} with L = (sum |arr|)/2. By Maclachlan-Reid Thm 8.2.3, a 1-cusped finite-volume
  hyperbolic 3-manifold is arithmetic iff its invariant trace field (= shape field k(M)) is imaginary quadratic
  (deg = 2, r_1 = 0) and pi_1(M)^{(2)} traces are algebraic integers (guaranteed when all z_j in {X, 1 - X} for
  X^2 - X + 1 = 0, units of O_{Q(sqrt(-3))}). Developing the 4*n_tet cusp triangles via BFS spanning tree with CCW
  corner ratio (p_2 - p_0)/(p_1 - p_0) = z_{v, u_0} gives exact Euclidean translations H_m, H_l across non-tree faces
  and cusp modulus tau = -conj(H_l / H_m) (Im tau > 0), reduced under SL(2, Z) and tau -> -conj(tau) to tau_FD in
  {0 <= Re(tau) <= 1/2, |tau| >= 1}; by Mostow-Prasad rigidity, any orientation-reversing isometry induces an
  orientation-reversing cusp similarity fixing tau_FD mod SL(2, Z), which forces tau_FD onto the boundary
  Re = 0, Re = 1/2, or |tau| = 1, so gap = min(Re(tau_FD), 1/2 - Re(tau_FD), |tau_FD| - 1) > 0 proves strict
  chirality. Ad(2T) = A_4 subset SO(3) acts on su(2) = Q_8/{+-1} via exact 3x3 integer conjugation matrices; rational
  Fox derivatives yield H^0 = ker(d^0), H^1 = ker(d^1)/im(d^0), H^1_par = ker(H^1(M) -> H^1(partial M)), and
  basis-invariant peripheral image subgroup order |im(pi_1(T^2) -> 2T)| = |<rho(m), rho(l)>| per Aut(2T)-class. Over
  F_25 = F_5[d]/(d^2 - 2), Frobenius is Frob(a + b d) = a - b d and mod-5 cusp reflection is tau -> -Frob(tau).
- imports: frozen census triangulations and presentations on origin/main (5b3f8ecfbd4f171a74219032903ae893b0d81587)
  data/census/census_le6_one_cusped.json (SHA-256 217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d),
  verbatim 12-manifold subset stored in relays/a2_m81_frozen_census_refiles/a2_frozen_12_triangulations.json
  (SHA-256 c3e0236c6163481a; standard library, mpmath and sympy only at rerun time)
- premises on main: B993, B2008, Q0019, P-374, P-581, P-876, I-9
- decisive script: relays/a2_m81_frozen_census_refiles/a2_q0047_frozen_fields_and_chirality.py, SHA-256 35ebc8fc084dce34,
  depends on the standard library, mpmath and sympy, run as python3
  relays/a2_m81_frozen_census_refiles/a2_q0047_frozen_fields_and_chirality.py, output SHA-256 aeab2a01c22e9ece
- decisive lines: 2 lines marked "DECISIVE:", SHA-256 aeab2a01c22e9ece
- failing control: python3 relays/a2_m81_frozen_census_refiles/a2_q0047_frozen_fields_and_chirality.py --control
- second computation: none
- already on main?: origin/main (cce748b99) has B993, B2008, Q0019, and the frozen census (M81); Q0047 ran before M81
  froze the census, bundled the 3-gen search, relied on SnapPy flags, and left J2* peripheral subgroup order phrasing
  ambiguous (noted by peer PEER_Q0047); this atomic refile rests 100% on main's frozen triangulations, upgrades
  chirality to a pure Mostow cusp-gap theorem, and states J2* explicitly as |im(pi_1(T^2) -> 2T)|
- what would make it fail: any symbolic gluing residual != 0 in QQ[X]/(P_M(X)) across all 12 manifolds, shape-field
  degrees deviating from [2, 15, 13, 14, 14, 10, 27] on the 7 H_1 = Z survivors, any non-m004 survivor proving
  arithmetic or having Mostow chirality gap <= 1/100, m004 or m003 having gap >= 1e-100, any Ad(2T) orbit violating
  (h^0, h^1, h^1_par) = (0, 1, 0), any SL(3, Z) basis-scrambling drift, J2* peripheral subgroup orders deviating from
  [6, 3] on s447/s850 or [6, 6] on m004/m266/s136/s560, mod-5 reflection breaking deviating from 4/6 (s136, s447,
  s560, s850), any AST/JSON float literal, or the --control exit-1 check failing
