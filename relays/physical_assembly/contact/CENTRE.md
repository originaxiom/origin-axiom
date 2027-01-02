# Correction to BLOCKS and SEAMS at 3badc7971

Two temporary proof reviewers independently identified the same algebra mistake in BLOCKS line 52 and SEAMS line 46. I checked their objection directly. The original expression used the trace where a difference belongs. For H it gives 7/2, contradicting the correctly reported 11/4 in APPROACH. The original scripts tested intersections without testing that expression.

For T0=[2 −1;1 0] and M=[a b;c d],

    T0 M T0⁻¹ = [d−2b  2a−c+4b−2d; −b  a+2b].

Its centre is 2+(a−d)/(2b). Write M=[e f;g h] F(t). Then

    a−b−d = (e−g)(t+1)+(f−h)t+e+f.

This is 2 for the empty prefix. Otherwise the prefix has its upper row strictly larger entry by entry, by the first block and positivity of every later one. Thus a−d>b. Also a<3b by the last block. Consequently the centre lies strictly between 5/2 and 7/2 and the reflected centre lies strictly between 3/2 and 5/2. The transversality conclusions survive.

**Another proof from the geometry review.** For positive integer digits put S=[x 1;1 −z]. Then F_xz(t) S = S A(x+z+(1+xz)t) and A(x+z) S = S A(x+z). Acting with conjugation for negative determinant, S sends i to q_xz. In these coordinates passage through i is ordinary matrix symmetry. S has determinant −(1+xz), so this identity alone gives no integral change of basis on the quotient. The integer restriction in the reversal proof is important.

**Memory correction.** Sorting the two final coordinates recovers their order in the positive convention. The unknown-seed ambiguity in BLOCKS now uses examples within the block family. The old seed fault only tested a decoder expecting a known seed. The two order controls both failed at the bilinear comparison. They did not reach geometry. The intermediate-state lower bound remains for the stated one-pass promise.

[Expectations and code](CENTRE_BEFORE.md) 21320b028, [regression](centre.py), [first output](CENTRE_FIRST.txt) d314b5ea3. Computed once. Tested against planted errors, the old formula failed as expected. The angle check compares squared cosines. The proof reviews are distinct from a second execution or formal banking.
