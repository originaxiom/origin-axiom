# Expectation for Q0042 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: relays/claims/CLAIM_2026-11-27_two_fifths_class_one_bit_refiled.md on sm/cards at 38bfc9ad6a (queue commit).

What I will compute, exactly (fractions, standard library), from the card's definitions: all lines v = (a, b) of
(Q/Z)^2 up to sign of order <= 12; the cusps as orbits of <T, -I> with T(a, b) = (a, b - a); K = {(2/5, b) : b odd
tenths or 1/2}; whether K is one cusp; K's closure under the units of Z/N (N the order); the least level (the least
multiple of 5 at which (L, e) = (-3, 6) is not (Q, d) = (1, 2) transposed mod N); the sets selected by Pi (order the
least level and 3a = +-1/5 mod 1) and Pi_inv (3a any nonzero fifth). The decisive structural point I will test is
general, not a list of rules: a unit-invariant rule selects a unit-closed set, so if K's unit closure is larger than K,
no unit-invariant rule selects exactly K, whichever rules are listed.

What I expect: 266 lines of order <= 12 (36 of order 10); K has 5 lines and is one cusp; its unit closure has 10
lines (K and K' = 3K = (1/5, odd/10)); least level 10; Pi selects exactly K; Pi_inv selects K and K' (one bit).

What would count as the card not holding: K unit-closed, K not one cusp, Pi not exactly K, or a least level other
than 10. I do not check the twelve rules of B1934 one by one (they are not stated on the card); the general argument
covers every unit-invariant rule. The frame-C reading of a line as a cusp rests on SM-C23 (queue card Q0038), a
premise named by the card; my verdict on that reading is conditional on it.
