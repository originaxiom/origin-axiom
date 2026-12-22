# Expectation, Q0213 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0213.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, new), read alone as
M71 allows: the card and its queue record only. D8: its premises are P-882 and P-887 (main's roadmap); none is this seat's.

This seat will compute, with its own code (relays/claims/banking/q0213_own.py, standard library, exact integers and Fractions):
1. Every primitive mixed {L, R} necklace with trace <= T for T = 32, 64, 128, by two routes: a word tree pruned on the
   trace, and the positive matrices [[a, b], [c, d]] of SL(2, Z) with trace <= T decomposed by the Euclidean algorithm;
   the counts compared (the card: 1,883 necklaces and 45,212 positive matrices at T = 128; this seat reports what the
   second count counts).
2. ext(w) by single-letter insertion and deletion; C_6 = {LLLLR, LLRR, LRRRR}; |ext| = 4, 6, 4; P_stay = 1/3 and 1/4.
3. The tree w_s, m_s through depth 5: 94 distinct primitive vertices, 93 valid edges; the unit flow's energy, exact
   partial sums and the closed form 3.
4. Every clique C_t with m >= 2, t <= 128: the occupation d/b solves u(I - Q) = e/b exactly; the spectrum of Q has one
   eigenvalue in [1 - phi_t, 1) and m - 1 in [-1/(m - 1), 0) (exact sign counts on the characteristic polynomial).
5. The coarsest strongly lumpable partition refining the trace partition on the graph cut at T, each vertex beyond T
   kept as a block of its own trace (this seat's reading of "retaining exact outside exit traces > T"), on the full graph
   and on the extension-only graph, for T = 32, 64, 128; compared with the orbits of <reversal, L <-> R>, which are first
   checked to be graph automorphisms that preserve the trace (the card: [80, 245, 755] blocks).
Expected verdict: ACCEPT if every item reproduces; RETURN if item 5 holds only under a reading of the cut at T that the
card does not fix (both natural cuts are run: vertices beyond T as their trace's block, and the cut graph with exits
dropped), or if any other count rests on an object the card leaves undefined; REFUSE if a stated value fails.
Failing control: L <-> R left out of the automorphism group (reversal alone), so the orbit partition no longer matches
the coarsest lumpable partition; exit 1 with no traceback.
