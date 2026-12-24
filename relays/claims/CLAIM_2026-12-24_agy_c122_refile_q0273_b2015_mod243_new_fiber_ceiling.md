# CLAIM CARD — Exact algebraic proof of B2015 R2 at mod 243: abelian order-9 fiber kernel K, irreducible degree-36 new-fiber minimal polynomial, {-1, 0, +1} witness vector, and exact trace ceiling Delta_64 < 35^32 (Q0104 E3 split) (0 of 19)

- card id: refiles Q0273
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, 4bf89707e57e317dfceb9b84d9660efcbb97f87d
- kind: theorem
- touches: P-630, P-882
- effect: conditions — P-630 and P-882 (refiles the E3 theorem of Q0104 per M51 on its own fast single-focus card completing well
  within 1800 seconds: proves over Z and Q for B2015 R2 on the 5832-point mod-243 Markoff orbit O_243 -> O_81 that the normal
  closure K = <<[C^(-1), sigma]^3>>_{G_5} has order 9, is abelian, preserves all 648 mod-81 fibers, and acts freely with orbit size
  9 on every fiber; proves that the top W_6 eigenvalue x_max on the 5184-dimensional mod-243 new-fiber complement has irreducible
  degree-18 minimal polynomial g_new(v) in Z[v] (v = (x / 2)^2) and irreducible degree-36 minimal polynomial f_new(x) =
  4^18 g_new((x / 2)^2) in Z[x], certified by a constructive nonzero {-1, 0, +1} witness vector z_0 in Z^513 (38 nonzeros in the
  tau_+ block, vanishing identically on all 108 mod-81 fibers) satisfying exact Z-kernel vanishing g_new(S_243 / 4) z_0 = 0 and a
  unique Sturm root bracket 321725642458145 / 10^13 < x_max^2 < 321725642458146 / 10^13 with 0 roots above; and proves by exact
  integer closed-walk traces that Delta_64 = tr(S_243^32) - tr(S_81^32) < 35^32 < (20 + 16 cos(pi / 9))^32, with Sturm proof of
  cos(pi / 9) > 15 / 16)
- scope: frame: no frame (unweighted 6-move weave operator W_6 on the mod-243 covering orbit O_243 -> O_81); object: normal fiber
  kernel K <= G_5, bipartite Schur block S_243 of (W_6|_{H_0})^2 on the mod-243 new-fiber complement, irreducible degree-36 minimal
  polynomial f_new(x), constructive Z^513 witness z_0, and exact 64-step trace difference Delta_64; reach: class; hypotheses: 100%
  exact integer, rational, and Sturm-sequence arithmetic in stdlib and sympy (0 AST float/complex literals, 0 JSON floats, strictly
  0 of 19)
- identifications: none
- definitions: On (Z / N Z)^3 (N in {81, 243}), O_N = <L, R> . (3, 3, 3) mod N under L(x, y, z) = (x, z, x z - y), R(x, y, z) =
  (z, y, y z - x), C = R^(-1) o L : (x, y, z) -> (y, z, x), and sigma = R o L^(-1) o R : (x, y, z) -> (y, x, x y - z), with
  G_5 = Im(PSL(2, Z) -> Sym(O_243)) and K = <<[C^(-1), sigma]^3>>_{G_5} (normal closure in G_5 of [C^(-1), sigma]^3 =
  (C^(-1) o sigma o C o sigma^(-1))^3). Real symmetric W_6 = sum_{j=0}^2 C^j (L + R) C^(-j) acts on the C-neutral subspace H_0 of
  l^2(O_N); because O_N is bipartite (d_-^{(0)} = 108 at N = 81 and 972 at N = 243, with swap involution tau splitting the 972-dim
  bipartite Schur block S_243 = Q_{-, +} Q_{+,-} of (W_6|_{H_0})^2 into 513-dim tau_+ and 459-dim tau_- blocks), eigenvalues of S_N
  are u = x^2 = 4 v satisfying 2 tr(S_N^32) = tr((W_6|_{H_0})^64). Define Delta_64 = tr(S_243^32) - tr(S_81^32) (exact 164-bit
  integer, 32^32 < Delta_64 < 35^32), g_new(v) = v^18 - 63 v^17 + 1809 v^16 - 31359 v^15 + 366453 v^14 - 3053187 v^13 +
  18711432 v^12 - 85809456 v^11 + 296843940 v^10 - 775628381 v^9 + 1524253446 v^8 - 2231533503 v^7 + 2396964081 v^6 -
  1846648809 v^5 + 986438304 v^4 - 346325130 v^3 + 72709677 v^2 - 7444224 v + 180361, and f_new(x) = 4^18 g_new((x / 2)^2) in Z[x].
  witness_exact asserts that a nonzero vector z_0 in {-1, 0, +1}^513 (38 nonzeros in tau_+) sums to 0 on every one of the 108
  mod-81 fibers and satisfies g_new(S_243 / 4) z_0 = 0 identically over Z; delta_u32_lt_35_pow_32 asserts Delta_64 < 35^32 together
  with the exact Sturm proof of cos(pi / 9) > 15 / 16 (so 35 = 20 + 16 * (15 / 16) < 20 + 16 cos(pi / 9)). M51 split disclosure:
  refiles the E3 theorem of Q0104 (AGY-C85, which timed out > 1800s on V2 when all four parts ran together) alongside sibling cards
  AGY-C116 (E2+E4) and AGY-C118 (E1).
- imports: none
- premises on main: B2004, B2006, B2009, B2011, B2014, B2015, P-630, P-882
- decisive script: relays/agy_2026-12-24_c117/c117_b2015_mod243_new_fiber_ceiling_producer.py,
  SHA-256 6ee36bd7020caa95, depends on the standard library and sympy, run as
  python3 relays/agy_2026-12-24_c117/c117_b2015_mod243_new_fiber_ceiling_producer.py,
  output SHA-256 cf47fad82d3ecf54
- decisive lines: 1 line marked "DECISIVE:", SHA-256 cf47fad82d3ecf54
- failing control: python3 relays/agy_2026-12-24_c117/c117_control_standalone.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-12-24_c117/c117_countercheck.py
  (SHA-256 b23238981329040e, stdout SHA-256 a9d08f4cade81ddf, JSON output SHA-256 35a272279504a17f, zero shared
  imports, independently rebuilding O_243 and O_81 from scratch, constructing K = <<[C^(-1), sigma]^3>>_{G_5} and verifying
  |K| = 9, abelian, and free on all 648 fibers, computing Delta_64 by independent full 972 x 972 and 108 x 108 DomainMatrix
  repeated squaring, verifying exact Z-irreducibility and Sturm root isolation of g_new(v), f_new(x), and cos(pi / 9) > 15 / 16,
  reconstructing an exact nonzero Z^972 new-fiber witness w_972 satisfying f_u(S_243) w_972 == 0 identically over ZZ, running an
  independent 50-digit mpmath Lanczos eigenvalue check inside (321725642458145 / 10^13, 321725642458146 / 10^13), and verifying
  2/2 planted-fault checks with 0 discrepancies)
- already on main?: git grep sweep for "321725642458145|g_new_v|Delta_64" on origin/main (c44f33ee8) returns 0 hits: refiles
  Q0104's E3 theorem per M51 on a fast split card; B2015 R2 gave only a double-precision numerical ceiling at mod 243 without the
  order-9 abelian kernel K, the irreducible degree-36 minimal polynomial, the Z^513 witness, or the exact integer Delta_64 < 35^32
  proof
- what would make it fail: |K| != 9 or K non-abelian or non-free on mod-81 fibers, g_new(v) or f_new(x) reducible over Q, the
  witness z_0 failing exact Z-kernel vanishing or failing to vanish on any mod-81 fiber, Sturm bracket failing to isolate the unique
  top root of g_new(v), or Delta_64 >= 35^32; c117_control_standalone.py confirms tightening the ceiling 35 -> 32 fails against the exact trace
  (32^32 < Delta_64 < 35^32) and perturbing 180361 -> 180360 collapses tau_+ nullity from 18 to 0, exiting 1
