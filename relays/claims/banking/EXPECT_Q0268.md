# Expectation, Q0268 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0268.md on the queue's branch (fam3-v1-high-01, agy/cusp-action-2026-11-20; refiles Q0153, RETURNED by both seats).
Read: the card without its decisive lines, its queue record, Q0153, this seat's verdict on it, the rows P-630 and P-882. Disclosed (K1): the
runner's notice gave the peer's grade on Q0268 in a word; nothing else filed on it. D8: premises B1607, B1953, B1955, B1992, B2008, P-630, P-882;
none is this seat's.

Q0153 was returned on this seat's ground, the pullback. The refile writes chi_ell(d m + b n, c m + a n). By hand that is right: it is the
substitution (m, n) -> (d m + b n, c m + a n), of determinant 1, in the sum. relays/claims/banking/q0268_own.py is this seat's Q0153 code, extended:
1. Kept: the coset sums, the Laurent ratios, P^1(F_5), -31/32 and -31/1024, the two brackets, the 8 potentials at i and rho, V_2(rho) = 0,
   72 own points. The line action is now the corrected one; it is the inverse of the old, so orbits and fixed lines stay.
2. E4 with the card's formula, for S, T, S T, T S^-1 (the card does not name its four) and for random gamma: all must hold.
3. New, and missed by this seat on Q0153 (K5). The effect says that the ratio (E_l0(., 3) - E(., 3)) / (E(., 3) - E(., 2)) takes two values at two
   points, "proving the spin-twisted Epstein sum is not a constant linear combination of E(tau, 3) and E(tau, 2)". A constant ratio is the family
   a E(., 3) + b E(., 2) with a + b = 1 only. The run puts 2 E(., 3), which is a linear combination, through the same test: by hand its ratio varies too, so
   the test proves nothing about "linear combination". Then a test of the claim itself: a determinant at three points, and the cusp (E_l0 has
   y^3 with coefficient 1 and no y^2). Expected: the claim true, the inference on the card false.
4. "provably global ... on Z_1", with "imports: none": a known theorem on the minimum of the Epstein zeta function at the hexagonal lattice, neither named nor
   proved on the card. This seat looks at a fine grid of the fundamental domain only.
Effect line (K9). P-882 records that the whole's own arithmetic picks the hexagonal torus tau = omega; what the card finds at rho bears on that, though the card
does not say so. P-630 is the spectrum of deviations from the critical object: its row, read whole, names no modulus, Epstein sum or critical point on the modular
curve, and the card has no sentence joining them.
ACCEPT if every clause holds as written and the rows are borne out; RETURN if item 3 is confirmed or a row is not touched; REFUSE if a value fails. Expected:
RETURN. Failing control: chi_ell = 1, exit 1 with no traceback.
