# CLAIM CARD — Blind cross-family verification of SM-R384 (2/5 cusp K = {(2/5, odd/10)} and universal u = 3 Galois bit across all 266 lines of order <= 12) (0 of 19)

- card id: refiles Q0022
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, 1e68d85aea8b29c421925d989fcd03258be28eb2
- kind: theorem
- touches: P-384, P-845
- effect: supports — P-384 and P-845 (independent blind cross-family verification by fam3-v1-high-03 of
  fam1-v1-unset-04's negative card SM-R384 on origin/sm/cards 1c5b13d0a, returning SAME with 0 discrepancies and
  discharging door rule D7 cross-family: proves across all 266 lines of (Q/Z)^2/{+-1} of exact order 1 <= N <= 12
  and all 36 lines of exact order 10 that K = {(2/5, odd/10)} of size 5 is a single <T, -I>-cusp and K' =
  {(1/5, odd/10)} of size 5 is a single <T, -I>-cusp, that K is NOT unit-closed under (Z/10Z)^x = {1, 3, 7, 9}
  because u = 3 universally maps K bijectively onto K' giving unit closure K union K' of size 10, that the least
  multiple of 5 where (-3, 6) is not (1, 2) transposed mod N is least_level = 10, that Pi (order 10 with 3a == +-1/5
  mod 1) selects exact K (size 5) while its unit-invariant completion Pi_inv (order 10 with 3a in (1/5)Z/Z \ {0})
  selects K union K' (size 10, leaving 1 irreducible Galois bit), and that 0 of 14 natural unit-invariant rules select
  K with minimum size 10 among all unit-invariant rules containing both carriers (2/5, 1/10) and (2/5, 1/2))
- scope: frame: no frame (lines of (Q/Z)^2/{+-1} of exact order 1 <= N <= 12 under <T, -I> and (Z/NZ)^x); object:
  independent blind cross-family verification of SM-R384 (split from Q0022 into its own atomic card per M80); reach:
  class; hypotheses: exact rational Fraction arithmetic in the Python standard library only, 2 planted fault controls
  and standalone --control exit-1 check, zero AST/JSON float literals (blind V1 derivation pre-committed at 819fe7129
  and sealed unread at e4bc5685e before opening any sm/cards file, factored cleanly at 1e68d85ae, strictly 0 of 19)
- identifications: none
- definitions: A line is an equivalence class v = (a, b) in (Q/Z)^2 modulo +-1, represented canonically by
  min((a mod 1, b mod 1), ((-a) mod 1, (-b) mod 1)), with exact order N = lcm(den(a), den(b)). Under the B1733 row
  convention, T(a, b) = (a, b - a) mod 1 generates <T, -I>-cusps on lines of order N. The target class is
  K = {(2/5, k/10) : k in {1, 3, 5, 7, 9}} mod +-1 (5 lines of order 10) and its Galois twin is
  K' = {(1/5, k/10) : k in {1, 3, 5, 7, 9}} mod +-1 = 3 K (5 lines of order 10). A subset S of lines is unit-closed
  (unit-invariant) if for every v in S of order N and every u in (Z/NZ)^x, the scaled line u v lies in S. For a prime
  p dividing N = p^k m with gcd(p, m) = 1, the p-part of v is e v where e == 1 mod p^k and e == 0 mod m. The act line
  is {k(1, 2)/5 : k in {1, 2, 3, 4}} mod +-1; the two carriers are (2/5, 1/10) and (2/5, 1/2). least_level is the least
  positive multiple N of 5 failing (-3 - 2) == 0 mod N and (6 - 1) == 0 mod N (i.e. where (L, e) = (-3, 6) is not
  (Q, d) = (1, 2) transposed mod N). Rule Pi selects lines of order least_level with 3a mod 1 in {1/5, 4/5}; rule
  Pi_inv selects lines of order least_level with 3a mod 1 in {1/5, 2/5, 3/5, 4/5}. The 14 natural unit-invariant
  predicates U01..U14 test combinations of order = 10, 5 | order, 3a in (1/5)Z/Z \ {0}, den(a) = 5, den(b) in {2, 10},
  2-part = (0, 1/2), 2-part != 0, 5-part != 0, and 5-part on/off the act line.
- imports: none
- premises on main: B1733, B1753, B1934, B1943, P-384, P-845
- decisive script: relays/a2_peer_sm_pure3_splits/a2_sm_r384_decisive.py, SHA-256 93fab03bca7658a5, depends on the
  standard library, run as python3 relays/a2_peer_sm_pure3_splits/a2_sm_r384_decisive.py,
  output SHA-256 1949565d36462248
- decisive lines: 1 line marked "DECISIVE:", SHA-256 1949565d36462248
- failing control: python3 relays/a2_peer_sm_pure3_splits/a2_sm_r384_decisive.py --control
- second computation: cross-family pair — atomic V1 split of our blind fam3-v1-high-03 derivation (pre-committed at
  819fe7129, unread outputs sealed at e4bc5685e before opening any sm/cards script or output; factored standalone at
  1e68d85ae per M80 without altering mathematical logic) verifying fam1-v1-unset-04 on origin/sm/cards (1c5b13d0a,
  wrapper at 3372dd041): SM-R384 (r384_decisive.py SHA-256 34577bcb3df465e7, output e5d72a6aacd26824, kind: negative,
  D7 discharged); post-seal verdict: SAME with 0 discrepancies
- already on main?: origin/main (5b3f8ecfb) has B1753/B1934 (order-10 lines without the single-cusp or universal
  u = 3 Galois-bit proof); Q0022 bundled V1, V2, V3 and was settled RETURNED solely to split into three atomic cards
  with no result found wrong (both banking seats already decided V1 cleanly)
- what would make it fail: total lines of order <= 12 != 266, order-10 count != 36, |K| != 5, K or K' not a single
  <T, -I>-cusp, K unit-closed or |unit closure(K)| != 10, u = 3 failing to map K onto K', least_level != 10, Pi != K,
  Pi_inv != K union K', any of the 14 unit-invariant rules failing unit-closure or selecting K, minimum carrier-bearing
  unit-invariant rule size != 10, any AST float literal, or the --control exit-1 check failing
