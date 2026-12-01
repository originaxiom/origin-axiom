# CLAIM CARD — All-odd-prime branchless quadratic-character point-count law #X_kappa(F_p) = p^2 + ((kappa - 2)/p)(3 + ((kappa + 2)/p)) p + 1 via affine conic fibration (B1990) (P-755, P-882) (0 of 19)

- card id: refiles Q0051
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, 401153272a929a9b74fc0fc03499159c9baa19bc
- kind: theorem
- touches: P-755, P-882
- effect: conditions — P-755 and P-882 (refiles Statement 2 of Q0051 as a single-theorem card per M36: proves for B1990 Open #1 via the
  exact polynomial conic-fibration identities (2 z - x y)^2 - (x^2 - 4)(y^2 - 4) - 4(kappa - 2) == (2 z - x y)^2 - (x^2 - 4) y^2 - 4(kappa +
  2 - x^2) == 4(x^2 + y^2 + z^2 - x y z - (kappa + 2)) in Z[x, y, z, kappa] that for every odd prime p >= 3 and every kappa in F_p, the
  affine cubic surface X_kappa = {x^2 + y^2 + z^2 - x y z = kappa + 2} subset A^3(F_p) obeys the branchless quadratic-character point-count
  law #X_kappa(F_p) = p^2 + ((kappa - 2)/p)(3 + ((kappa + 2)/p)) p + 1, unifying generic smooth fibers kappa != +-2, cuspidal kappa = 2
  (p^2 + 1), nodal kappa = -2 at p >= 5 (p^2 + 3((-4)/p) p + 1, where ((kappa + 2)/p) = 0 unmasks the bare coefficient 3), and
  characteristic-3 p = 3 ([16, 1, 10] across kappa = 0, 1, 2, with #X_1(F_3) = 1), verified exhaustively across all 499 (p, kappa) sectors
  for the 17 odd primes 3 <= p <= 61 with 0 failures)
- scope: frame: no frame (affine cubic surface pencil X_kappa = {x^2 + y^2 + z^2 - x y z = kappa + 2} over F_p for odd primes p >= 3);
  object: polynomial conic-fibration identity in Z[x, y, z, kappa] and exact F_p point counts #X_kappa(F_p); reach: general; hypotheses:
  exact symbolic Z[x, y, z, kappa] algebra and exhaustive finite-field enumeration in stdlib and sympy (0 AST float/complex literals, 0 JSON
  floats, zero Standard-Model nouns, strictly 0 of 19)
- identifications: none
- definitions: For an odd prime p >= 3 and kappa in F_p, X_kappa(F_p) = {(x, y, z) in F_p^3 : x^2 + y^2 + z^2 - x y z == kappa + 2 mod p},
  and (a / p) in {-1, 0, +1} denotes the Legendre symbol ((0 / p) = 0, and a^((p - 1)/2) mod p in {+-1} for p not dividing a). Setting u = 2
  z - x y (invertible for p >= 3 since gcd(2, p) = 1) identifies X_kappa(F_p) with the affine conic bundle u^2 - (x^2 - 4) y^2 == 4(kappa +
  2 - x^2) over x in F_p, whose fiber counts over non-singular x != +-2 and singular x == +-2 sum by Jacobsthal/Legendre orthogonality to
  p^2 + ((kappa - 2)/p)(3 + ((kappa + 2)/p)) p + 1. Custody disclosure: EXPECTATIONS_C100.md (495aa72e6) stands unedited and forward-remediates unpushed AGY-C96 (403040917..d9437ab8b, kept unrewritten in git history, adding the symbolic Z[p, chi_2, chi_{-2}] all-odd-prime fiber-sum proof via (x - w)(x + w) = 4 and syncing the 710-sector countercheck gate name). The 2 decisive
  lines report E1 (conic_id, fixed_x_id, sym_all_p) and E2 (primes 17, sectors 499, failures 0, p3_counts [16, 1, 10], flip_caught).
- imports: none
- premises on main: B1990, B2001, P-755, P-882
- decisive script: relays/agy_2026-11-30_c100/c100_b1990_branchless_point_counts_producer.py,
  SHA-256 7c5697195eeaea93, depends on the standard library and sympy, run as
  python3 relays/agy_2026-11-30_c100/c100_b1990_branchless_point_counts_producer.py,
  output SHA-256 0a406074b6559c4e
- decisive lines: 2 lines marked "DECISIVE:", SHA-256 0a406074b6559c4e
- failing control: python3 relays/agy_2026-11-30_c100/c100_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-11-30_c100/c100_countercheck.py
  (SHA-256 0f86558bdfcd4dbd, stdout SHA-256 b26072d539760c07, JSON output SHA-256 22ec5587c01541d7, zero shared
  imports and zero sympy dependency, verifying the degree-3 Z[x, y, z, kappa] polynomial identity on a 5^4 = 625-point Vandermonde integer
  grid and recomputing #X_kappa(F_p) via O(p) 1D affine conic-bundle character sums across 20 odd primes 3 <= p <= 73 (499 producer sectors
  plus 211 out-of-sample sectors at p = 67, 71, 73 = 710 sectors total) with 0 discrepancies and 3/3 RPF gates passed)
- already on main?: git grep sweep for "conic_fixed_x_identity_exact|p3_sector_counts_kappa_0_1_2" on origin/main (cce748b99) returns 0
  hits: splits and refiles Statement 2 of returned Q0051 per M36, resolving B1990 Open #1 with the exact polynomial conic-fibration proof
  and unified all-odd-prime branchless Legendre law
- what would make it fail: conic-fibration identity failing in Z[x, y, z, kappa], any (p, kappa) sector count disagreeing with p^2 + ((kappa
  - 2)/p)(3 + ((kappa + 2)/p)) p + 1, or sum_{kappa in F_p} #X_kappa(F_p) != p^3; standalone c100_control.py verifies that flipping 3 +
  ((kappa + 2)/p) to 3 - ((kappa + 2)/p) or omitting the x == +-2 singular fibers breaks the point counts on every tested prime, exiting 1
