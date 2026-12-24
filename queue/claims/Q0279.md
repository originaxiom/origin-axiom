# CLAIM CARD — Exact Q-closure of all 41 remaining B2017 orbits at mod 27 and mod 49, exact mod-9 census, and complete exact mod-81 489-orbit census finding 15 off-cusp-leaf halving orbits inside the 3-adic core (Q0104 E1 split) (0 of 19)

- card id: refiles Q0274
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, 4bf89707e57e317dfceb9b84d9660efcbb97f87d
- kind: theorem
- touches: P-630, P-882
- effect: conditions — P-630 and P-882 (refiles the E1 census theorems of Q0104 per M51 on their own fast single-focus card
  completing well within 1800 seconds: proves over Q via exact rational Newton-trace identities that all 41 non-exact or left-out
  orbits of B2017 — 6 numerical orbits at mod 27, 14 numerical orbits at mod 49, and 21 left-out orbits at mod 49 (with |Fix(C)|
  in {0, 1}) — lie strictly in Category (c); proves across all 729 mod-9 residues that all 24 orbits lie in Category (c) (0 halving);
  and completes the exact Z[x] / Q census of all 489 orbits across all 531,441 residues of (Z / 81 Z)^3, proving 471 orbits in
  Category (c) (63 large orbits of size > 2400 refuted exactly over Q + 408 smaller orbits in (c)), 0 in strict Category (b), and
  exactly 18 exact halving orbits — 6 in Category (a) on leaves k in {0, 54} (size 648, |Fix(C)| = 3) and 12 in Category (a')
  (3 of size 648 on k = 27 + 9 newly emerging orbits of size 216 on k in {9, 36, 63}, |Fix(C)| = 0) — proving that 15 of the 18
  mod-81 halving orbits lie off the cusp leaf k = 0 while all 18 lie strictly inside the 3-adic core 3 | x, y, z)
- scope: frame: no frame (unweighted 6-move weave operator W_6 on finite Markoff orbits on (Z / N Z)^3); object: all 41 remaining
  B2017 orbits at N in {27, 49}, all 24 orbits across (Z / 9 Z)^3, and all 489 orbits across (Z / 81 Z)^3; reach: class; hypotheses:
  100% exact integer, rational, and CRT-reconstructed Z[x] arithmetic in stdlib and sympy (0 AST float/complex literals, 0 JSON
  floats, strictly 0 of 19)
- identifications: none
- definitions: On (Z / N Z)^3, F(x, y, z) = x^2 + y^2 + z^2 - x y z mod N is preserved by L(x, y, z) = (x, z, x z - y), R(x, y, z)
  = (z, y, y z - x), C = R^(-1) o L : (x, y, z) -> (y, z, x), and sigma = R o L^(-1) o R : (x, y, z) -> (y, x, x y - z) (C and
  sigma lie in <L, R>). On any finite <L, R>-orbit X with leaf value k_leaf = F(v) mod N, real symmetric W_6 = sum_{j=0}^2 C^j (L + R)
  C^(-j) commutes with real permutation C and splits l^2(X) into C-neutral H_0 (dim d_0) and conjugate C-charged H_1 (+) H_2 (dim d_1
  each, d_0 - d_1 = f := |Fix(C)|) with monic p_neu(x) = det(x I - W_6|_{H_0}) in Z[x], S(x) = det(x I - W_6|_{H_1}) =
  det(x I - W_6|_{H_2}) in Z[x] (deg d_1), and h(x) = 2^(-d_0) p_neu(2 x). Category (a) means h(x) = x (x^2 - 9) S(x) in Z[x],
  Category (a') means d_1 > 0 and h(x) = S(x) in Z[x] (f = 0), strict (b) means d_1 > 0 and S(x) divides h(x) in Z[x] with neither
  (a) nor (a'), and (c) means d_1 = 0 or S(x) does not divide h(x) in Z[x]. Exact rational Newton-trace screening criterion: if
  S(x) divides h(x) in Z[x], then q(x) = h(x) / S(x) is monic in Z[x] of degree f = d_0 - d_1 whose exact rational power sums
  P_m(q) = 2^(-m) tr(W_6|_{H_0}^m) - tr(W_6|_{H_1}^m) (m >= 1) must be integers (identically 0 when f = 0) whose Newton-reconstructed
  elementary symmetric coefficients e_1, ..., e_f lie in Z and satisfy the degree-f Newton recurrence for all m > f; failure at any
  m refutes S(x) | h(x) over Q exactly without computing full characteristic polynomials, while every surviving candidate is certified
  by exact Z[x] characteristic polynomials p_neu(x) and S(x) (CRT-reconstructed from mod-p Hessenberg reductions). The 18 exact
  mod-81 halving orbits are: 6 Category (a) of size 648 (d_0 = 218, d_1 = 215, f = 3) with reps (3, 3, 3), (3, 3, 30), (3, 3, 33) on
  k = 0 and (3, 3, 12), (3, 3, 24), (3, 3, 39) on k = 54; 3 Category (a') of size 648 (d_0 = d_1 = 216, f = 0) with reps (3, 3, 15),
  (3, 3, 21), (3, 3, 42) on k = 27; and 9 newly emerging Category (a') of size 216 (d_0 = d_1 = 72, f = 0) with reps (3, 9, 9),
  (9, 9, 24), (9, 9, 30) on k = 9, (6, 9, 9), (9, 9, 21), (9, 9, 33) on k = 36, and (9, 9, 12), (9, 9, 15), (9, 9, 39) on k = 63
  (all 9 reduce mod 27 to 24-point Category-(c) orbits on k = 9 mod 27). M51 split disclosure: refiles the E1 census part of Q0104
  (AGY-C85, which timed out > 1800s on V2 when all four parts ran together) alongside sibling cards AGY-C116 (E2+E4) and AGY-C117 (E3).
- imports: none
- premises on main: B2002, B2004, B2006, B2009, B2011, B2014, B2017, P-630, P-882
- decisive script: relays/agy_2026-12-24_c118/c118_b2017_exact_closure_and_mod81_census_producer.py,
  SHA-256 ddb3b3a73d0bfa7c, depends on the standard library and sympy, run as
  python3 relays/agy_2026-12-24_c118/c118_b2017_exact_closure_and_mod81_census_producer.py,
  output SHA-256 70192bf369c720d4
- decisive lines: 1 line marked "DECISIVE:", SHA-256 70192bf369c720d4
- failing control: python3 relays/agy_2026-12-24_c118/c118_control_standalone.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-12-24_c118/c118_countercheck.py
  (SHA-256 0aaacfbd35bb8d2a, stdout SHA-256 a9d08f4cade81ddf, JSON output SHA-256 f2dbe93bceda271f, zero shared
  imports, independently partitioning all (Z / N Z)^3 orbits for N in {9, 27, 49, 81}, verifying all 41 B2017 eliminations via
  direct sparse walk traces + rational Newton identities, certifying all 18 mod-81 halving orbits by independent multi-prime CRT
  exact Z[x] charpolys above 2 * 12^d0 (disjoint primes p > 2^61) and all 471 mod-81 Category-(c) orbits over Q, plus 2/2
  planted-fault checks, agreeing with 0 discrepancies)
- already on main?: git grep sweep for "off_cusp_halving|mod81_categories|B2017_gaps_eliminated" on origin/main (c44f33ee8) returns
  0 hits in docs/: refiles Q0104's E1 census theorems per M51 on a fast split card; B2017 left 6 mod-27 and 14 mod-49 orbits checked
  only numerically, left 21 mod-49 orbits uncomputed, and had not run the mod-81 full-cube census
- what would make it fail: any of the 41 remaining B2017 orbits at mod 27 or mod 49 surviving rational Newton-trace elimination, any
  mod-9 orbit halving, mod-81 total orbits != 489 or category counts differing from {'a': 6, "a'": 12, 'c': 471}, any strict (b)
  orbit appearing, or any of the 18 mod-81 halving orbits having a coordinate not divisible by 3; standalone c118_control_standalone.py confirms replacing
  x^2 - 9 by x^2 - 4 breaks exact Z[x] Category (a) on (3, 3, 3) mod 27 (dropping 'a' to 'b'), exiting 1
