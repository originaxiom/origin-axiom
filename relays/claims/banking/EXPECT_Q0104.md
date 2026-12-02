# EXPECT — Q0104 (sm2), written before any run

A "theorem" card refiling Q0027, in four parts, each recomputable from the card's definitions:
1. **The census.**
   - Every <L, R>-orbit on (Z/N)^3 for N in {9, 27, 49, 81}.
   - For each orbit: W_6, p_neu and S, and the category (a), (a'), (b) or (c) as the card defines them.
   - The count of 489 orbits mod 81, and the 18 halving orbits (15 of them off F = 0, on F = 9, 27, 36, 54, 63).

   Large orbits I may only test mod primes: an identity that fails mod p fails, and one that holds mod several p is
   evidence, not proof. The "41 non-exact or left-out orbits of B2017" need B2017's own list, a premise I may read.
2. **The subgroup classes.** All conjugacy classes of subgroups of G_3 (|G_3| = 216, 45 classes) and G_4 (1944, 100
   classes), from my own enumeration. On each coset space: the category, H <= ker(rho) <=> (a'), [<C>, M_6] <=> (a), and
   no strict (b).
3. **mod 243.**
   - g_new irreducible.
   - f_new dividing W_6's characteristic polynomial on O_243 (mod primes, or exactly if feasible).
   - x_max^2 inside the card's bracket.
   - Delta_64 < 35^32 (numerically, with its margin stated).
4. **The cusp cones.**
   - M_ab = ord(L^2)/2 on C_N / <<[L^2, R^2]>> for the six levels, which should give {3, 9, 9, 5, 25, 7}.
   - At 625, the minimal polynomial of 20 + 16 cos(pi/25) dividing det(u - W_6^2) on the 600-point quotient.
   - The gap's series.

**Expected verdict: ACCEPT** if every part reproduces, exactly where the card says exact. RETURN if a part can be checked
only mod primes where the card claims exactness and no exact route is feasible, or if a term (for example "non-exact or
left-out", or the leaf k of an orbit) cannot be pinned. REFUSE if a computed claim fails.
