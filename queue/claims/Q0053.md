# CLAIM CARD — Global Z^3 Markoff cusp orbits and 2-adic spin parities (B1993/B1998), all-k 2-adic cusp closure to Z_2 (B1998), p-adic Casimir sheets and exact Chebyshev decay laws to mod 625 (B1996/B1998), and analytic X_omega mirror lock vs Goldman-Poincare handedness (B2008) (0 of 19)

- card id: new
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, ee7b84743e73f3234ada28a90dcd921c0794badc
- kind: theorem
- touches: P-374, P-630, P-882
- effect: conditions — P-374, P-630, and P-882 (proves for B1993 Open #2 and B1998's post-hoc parity observation over all of Z^3 beyond
  any finite box that #X_{-2}(F_3) = 1 forces 3 | x, y, z globally on X_{-2}(Z), that sgn(v) lies in V_4 with exact polynomial
  magnitude-equivariance |g(v)| = g(|v|) for all g in {L, R, L^(-1), R^(-1)} on X_{-2}(Z) \ {0}, that strict l^1 Vieta descent reduces
  every nonzero integer solution to |v| = (3, 3, 3) where M_cyc = L^(-1) o R cycles (3,-3,-3) -> (-3,3,-3) -> (-3,-3,3) -> (3,-3,-3),
  yielding strictly 3 <L, R>-orbits on X_{-2}(Z) ({(0,0,0)}, Orb(3,3,3), and one single mixed-sign Orb(3,-3,-3)), while mod-4 2-adic
  descent rules out (0,0,0) mod 2 on (x/3, y/3, z/3) globally so all nonzero integer readings lie in {(0,1,1),(1,0,1),(1,1,0),(1,1,1)}
  splitting 1 + 3 under C and carrying a transitive A_4 action of <L, R>; proves for B1998 across all k >= 3 up to Z_2 that mod-4
  quadratic obstruction forces min(v_2(x), v_2(y), v_2(z)) >= ceil((k - 1)/2) on N_{2^k} with |N_{2^(2m)}| = 2^(3m), |N_{2^(2m+1)}| =
  2^(3m+2), projective limit N_{Z_2} = {(0,0,0)}, exact group order |<L, R>|_{N_{2^k}}| = 24 (~= S_4) for every even and odd k >= 3,
  maximum orbit size 12 at k = 4 and 24 for all other k >= 3, and slowest non-undamped W_+ modulus sqrt(2) via x^2 +- x + 2 over
  Q(sqrt(-7)); proves for B1996 Open #3 and B1998 Open #1 that eta_k(x, y, z) = ((x_tilde^2 + y_tilde^2 + z_tilde^2 - x_tilde y_tilde
  z_tilde) / p^k) mod p in F_p is lift-independent and strictly (L, R)-invariant for every prime p and k >= 2 (splitting N_125 top
  sheets into 25 orbits of 120 and N_343 top sheets into 14 orbits of 1176), establishes the universal k = 3 reciprocal Chebyshev law
  x^4 - (1 + 4 cos(pi / p)) x^2 + 4 = 0 over Q(cos(2 pi / p)) across p in {3, 5, 7} (complex of modulus sqrt(2) at p = 3, irreducible
  octic P_{5,3}(x) in (1677861 / 10^6, 1677862 / 10^6) at p = 5, and irreducible degree-12 P_{7,3}(x) in (1855165 / 10^6, 1855166 /
  10^6) at p = 7), and proves via Deck(O_625 / O_125) ~= (Z / 5 Z)^2 (order 25) over sp.ZZ that B1996's unidentified mod-625 eigenvalue
  lies in (1989420 / 10^6, 1989421 / 10^6) as the largest real root of the irreducible degree-40 polynomial P_{5,4}(x) satisfying x^2 +
  4/x^2 = 1 + 4 cos(pi / 25) over twenty-fifth roots of unity Q(cos(2 pi / 25)) while all 5 remaining cyclic lines of (Z / 5 Z)^2 obey
  exact integer Gelfand spectral-radius bound < 19 / 10; and proves for B2008 Open #2 and Open #1 on X_omega that [tau*, W_6*] = 0 and tau* o
  Pi_1 = Pi_2 o tau* hold identically on the coordinate ring R_coord = Q(omega)[x, y, z] / (x^2 + y^2 + z^2 - x y z) (locking
  filtered charged dimensions dim R_{q=1}^{(<= D)} = dim R_{q=2}^{(<= D)} = D(D + 1)/2 for D = 1..4), whereas the canonical holomorphic
  Goldman-Poincare two-form Omega_{X_omega} = (dx ^ dy)/(2 z - x y) pulls back with +1 under L, R, C, sigma and with -1 under tau)
- scope: frame: no frame (integer Markoff cusp surface X_{-2}(Z), 2-adic and p-adic cusp neighbourhoods N_{2^k} and N_{p^k}, and
  complex affine cubic surface X_omega); object: global <L, R>-orbits and 2-adic parities on X_{-2}(Z), projective limit N_{Z_2} and
  all-k group <L, R>|_{N_{2^k}}, Casimir sheet invariant eta_k, Deck Fourier blocks of W_+ = P_L + P_R on O_27, O_125, O_343, and O_625,
  and coordinate-ring operator W_6* vs holomorphic two-form Omega_{X_omega} on X_omega; reach: class; hypotheses: 100% exact integer,
  rational, polynomial, group, and DomainMatrix arithmetic in stdlib, sympy, and mpmath (0 AST float/complex literals, 0 JSON floats,
  strictly 0 of 19)
- identifications: none
- definitions: On X_{-2} : x^2 + y^2 + z^2 - x y z = 0, the moves are L(x, y, z) = (x, z, x z - y), R(x, y, z) = (z, y, y z - x),
  L^(-1)(x, y, z) = (x, x y - z, y), R^(-1)(x, y, z) = (x y - z, y, x), M_cyc = L^(-1) o R, C(x, y, z) = (y, z, x), sigma = R o C^(-1),
  and mirror swap tau(x, y, z) = (y, x, z). With Klein sign group V_4 = {(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)}, E1_global_X_minus2_orbits_and_mod2_spin_classes
  records [3, mod2_classes, e1_holds] where 3 is the exact count of <L, R>-orbits on X_{-2}(Z) ({(0,0,0)}, Orb(3,3,3), Orb(3,-3,-3)),
  mod2_classes = [[0,1,1],[1,0,1],[1,1,0],[1,1,1]] are the residue classes of (x/3, y/3, z/3) mod 2 on X_{-2}(Z) \ {0}, and e1_holds
  asserts #X_{-2}(F_3) = 1, symbolic positivity identities b(a c - b) = a^2 + c^2 (and cyclic analogues) modulo a^2 + b^2 + c^2 - a b c,
  |g(v)| = g(|v|) for all g in {L, R, L^(-1), R^(-1)} and sgn(v) in V_4, quadratic Vieta straddling -(b^2 - b^2 c + b^2 + c^2) =
  9((3 v_0 + 1)(1 + u_0)^2 - (1 + v_0)^2) for b = 3(1 + u_0) >= c = 3(1 + v_0) >= 3, tied-maximum uniqueness at (3,3,3), 3-cycle of
  M_cyc on {(3,-3,-3),(-3,3,-3),(-3,-3,3)}, zero primitive mod-4 solutions to u_0^2 + v_0^2 + w_0^2 = 3 * 2^r u_0 v_0 w_0 (r >= 1), and
  C-fixed singleton [(1,1,1)] with |<L, R> mod 2| = 12 (~= A_4). On N_{2^k} = {(x, y, z) in (2 Z / 2^k Z)^3 : x^2 + y^2 + z^2 = x y z
  mod 2^k} (k >= 3) with 2-adic valuation v_2 and projective limit N_{Z_2} = projlim N_{2^k}, E2_all_k_2adic_S4_orders_and_max_orbits
  records [even_ord, odd_ord, max_orbs_k3_k7, e2_holds] where even_ord = 24 and odd_ord = 24 are the universal symbolic orders of <L, R>
  on N_{2^(2m)} (m >= 2) and on the affine top-bit extension over {(u_0, v_0, w_0) : u_0 + v_0 + w_0 = 0 mod 2} for N_{2^(2m+1)} (m >=
  1), max_orbs_k3_k7 = [24, 12, 24, 24, 24] are the exact maximum orbit sizes for k = 3..7, and e2_holds asserts zero primitive mod-4
  lifts, |N_{2^k}| = [32, 64, 256, 512, 2048], |<L, R>|_{N_{2^k}}| = 24 for k = 3..7, and exact sp.ZZ factors (x^2 - x + 2)(x^2 + x + 2)
  of W_+ = P_L + P_R. On N_{p^k} subset (p Z / p^k Z)^3 (odd prime p >= 3, k >= 2), eta_k(x, y, z) = ((x_tilde^2 + y_tilde^2 + z_tilde^2
  - x_tilde y_tilde z_tilde) / p^k) mod p in F_p for any integer lift (x_tilde, y_tilde, z_tilde) in (p Z)^3, and O_{p^k} denotes a
  connected <L, R>-orbit in scaled coordinates (a_0, b_0, c_0) = (x/p, y/p, z/p) mod p^(k-1) not all 0 mod p, with regular abelian cover
  group Deck(O_{p^k} / O_{p^j}) = Aut_{<L, R>}(O_{p^k} / O_{p^j}). Here P_{5,3}(x) = x^8 - 4 x^6 + 7 x^4 - 16 x^2 + 16 = prod_{j in
  {1,3}} (x^4 - (1 + 4 cos(j pi / 5)) x^2 + 4), P_{7,3}(x) = x^12 - 5 x^10 + 11 x^8 - 27 x^6 + 44 x^4 - 80 x^2 + 64 = prod_{j in
  {1,3,5}} (x^4 - (1 + 4 cos(j pi / 7)) x^2 + 4), and with v = x^2 + 4/x^2 - 1 and rescaled Chebyshev polynomial T_5_cheb(v) = v^5 -
  20 v^3 + 80 v, P_{5,4}(x) = x^20 ((T_5_cheb(v) - 16)^2 - 1280) in Z[x] is the monic degree-40 minimal polynomial of x^2 + 4/x^2 = 1 +
  4 cos(pi / 25); E3_casimir_sheets_and_chebyshev_p3_p5_p7_mod625 records [[25, 120], [49, 25], e3_holds] where [25, 120] is [orbit
  count, orbit size] on N_125 \ 5 N_25, [49, 25] = [|Deck(O_343 / O_49)|, |Deck(O_625 / O_125)|], and e3_holds asserts symbolic
  lift-independence and (L, R)-invariance of eta_k, N_343 \ 7 N_49 = 14 orbits of 1176, exact sp.ZZ factorization and rational root
  brackets of P_{5,3}, P_{7,3}, and P_{5,4} on O_125, the 168-state deck quotient of O_343, and the 300-state tau-even deck quotient of
  O_625 (with all remaining factors of line (1,0) bounded below 197 / 100 and all 5 remaining cyclic lines of (Z / 5 Z)^2 obeying exact
  12-step integer Gelfand l^1 bound 3680 / 5 < (19 / 10)^12). On X_omega : x^2 + y^2 + z^2 - x y z = 0 with omega = exp(2 pi i / 3),
  R_coord = Q(omega)[x, y, z] / (x^2 + y^2 + z^2 - x y z), W_6* = sum_{g in {L, R, L^(-1), R^(-1), C L C^(-1), C^(-1) R C}} g*, Pi_q =
  (1/3)(I + omega^(-q) C* + omega^(-2q) (C^2)*) (q in {0, 1, 2}), R_{q}^{(<= D)} = Pi_q(V_D / (V_D cap (x^2 + y^2 + z^2 - x y z))) for
  polynomials V_D of total degree <= D, and holomorphic Goldman-Poincare two-form Omega_{X_omega} = (dx ^ dy)/(2 z - x y),
  E4_analytic_X_omega_lock_and_goldman_signs_plus_controls records [[1, 1, 1, 1, -1], 5, 5, all_hold] giving the exact Jacobian pullback
  ratios g* Omega_{X_omega} / Omega_{X_omega} modulo x^2 + y^2 + z^2 - x y z for g in (L, R, C, sigma, tau), [5, 5] planted-fault
  controls caught (PF1: L o R fails mixed-sign root cycle; PF2: mod-2 test admits primitive triples; PF3: 1 + 2 cos(pi / 5) has 0
  nullity on O_125; PF4: T_5_cheb(v) + 16 misses (1989420 / 10^6, 1989421 / 10^6); PF5: +1 sign fails tau* Omega_{X_omega}), and overall
  conjunction all_hold.
- imports: none
- premises on main: B1986, B1987, B1991, B1993, B1994, B1996, B1997, B1998, B2004, B2008, P-374, P-630, P-882
- decisive script: relays/agy_2026-11-28_c73/c73_global_markoff_2adic_closure_cyclotomic_chebyshev_and_analytic_mirror_producer.py,
  SHA-256 2be655321b4677f0, depends on the standard library and sympy, run as
  python3 relays/agy_2026-11-28_c73/c73_global_markoff_2adic_closure_cyclotomic_chebyshev_and_analytic_mirror_producer.py,
  output SHA-256 2907883ae2567e09
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 2907883ae2567e09
- failing control: python3 relays/agy_2026-11-28_c73/c73_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-11-28_c73/c73_countercheck.py
  (SHA-256 242ae5066d026712, JSON output SHA-256 b77956fe05812d4a, zero shared imports, explicit SL(2, Z) punctured-torus matrices
  A = [[2,1],[1,1]], B' = [[0,-1],[1,3]] lifted by {+-1}^2 to the 4 roots and outward BFS tree generation to [-900, 900]^3 matched
  against exhaustive Diophantine scan, 2-adic cusp census extended to k = 8 (mod 256, 4096 points) plus 50-digit mpmath verification of
  sqrt(2), k = 3 24x24 cyclotomic Deck character blocks extended to p = 11 (mod 1331, 2904 points, Deck order 121) plus 60-digit mpmath
  inverse iteration on M(1,0) of O_625 and exact rational sign change of charpoly(W_even) across [1989420 / 10^6, 1989421 / 10^6], and
  independent (y, z)-chart Goldman-Poincare pullback (dy ^ dz)/(2 x - y z) plus degree <= 4 coordinate-ring [tau*, W_6*] = 0 and degree
  <= 5 triangular sector dimensions [[1,1],[3,3],[6,6],[10,10],[15,15]], agrees with 0 discrepancies and 5/5 referee controls caught)
- already on main?: topic_sweep.py "B1993.*beyond the box|2-tower.*all k|mod 625.*25|Goldman|NI-4.*X_omega" on origin/main (ad299caae):
  B1993 checked [-3000, 3000]^3 and explicitly left a proof of M1 to M3 beyond the box open (#2), and B1998 checked positive readings up
  to 400 post hoc without a global 2-adic proof; B1998 ran k = 3..8 numerically up to mod 256 without an all-k proof to Z_2 or symbolic
  S_4 closure; B1987 and B1996 reported numerical Arnoldi decay rates at mod 125, mod 343, and mod 625 without identifying eta_k, the
  universal k = 3 Chebyshev law over Q(cos(2 pi / p)), or the exact degree-40 twenty-fifth-root minimal polynomial at mod 625 (B1996
  Open #3, B1998 Open #1); and B2008 proved the discrete mirror lock on finite orbits while leaving the analytic X_omega check (NI-4,
  Open #2) and intrinsic orientation-odd carrier (Open #1) open
- what would make it fail: X_{-2}(Z) having other than 3 <L, R>-orbits or any nonzero solution with (x/3, y/3, z/3) = (0,0,0) mod 2, or
  |<L, R>|_{N_{2^k}}| != 24 or max orbit exceeding 24 for any k >= 3, or eta_k failing lift-independence or (L, R)-invariance, or
  P_{5,3}, P_{7,3}, or P_{5,4} failing exact sp.ZZ factorization or root brackets on O_125, O_343, or O_625, or any remaining (Z / 5 Z)^2
  line exceeding 19 / 10, or [tau*, W_6*] != 0 on R_coord, or tau* Omega_{X_omega} != -Omega_{X_omega}, or < 5/5 controls caught or
  standalone exit-1 control failing
