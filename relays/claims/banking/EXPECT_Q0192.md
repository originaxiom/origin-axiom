# EXPECT — Q0192 (sm2), written before any run

The card claims that frame C's invariants are covariant under T, S and the act M = [[2, 1], [1, 1]], with the modulus
and the point moving together:
- the invariants are the sorted singular-value ratios per sector and |V| for V = U_up^H U_down;
- at (g tau, v g^-1, L + log|c tau + d|) they equal those at (tau, v, L), at three moduli and twenty points;
- the plants (point unmoved, or end unshifted) fail.

**The frame.** Frame C is main's pinned code: B1945's parts(...)["S"] on B1940's frame_mp, with the triplet direction
D_{-1/2} R and the closed-form channel norm F_u. I read those files on main, as named, and nothing of the producer's
branch. I will write my own evaluator of frame C from them in mpmath at 50 digits:
- the theta functions as b1656's th_mp and thc_mp;
- the residues, a0, the closed-form c_s with Theorem 90's term, u_s, the dual basis and the coupling;
- the direction DR by mpmath theta constants and Eisenstein series, as in my Q0171.
I will check it against main's own parts() at a few points, run once outside the script, and pin those reference values
in the script.

**The base end.** L(tau) at the three moduli is main's canonical end (B1927's canon, run once outside the script, its
values pinned). I will also test with arbitrary L, to see whether the covariance needs the canonical value.

**Points.** The card does not say which four order-6 points it uses, so I will test all 24 points of exact order 6,
besides the act's orbit of (4/15, 1/30) and the four order-5 points on the act's line.

**Expected verdict: ACCEPT** if every invariant agrees to 1e-15 under T, S and M with the end shifted, and the plants
fail. REFUSE if an invariant moves. RETURN if my evaluator cannot be made to match main's parts().
