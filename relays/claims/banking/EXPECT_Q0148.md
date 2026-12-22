# Expectation, Q0148 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0148.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, sealed commit
d7ffcf0ef9cc). Read alone as M71 allows. D8: premises B1253, B1974, B1984, P-374, P-847; none credits this seat's work.

This seat's own script (relays/claims/banking/q0148_own.py, numpy, with exact checks in sympy where an identity is claimed)
will build O(b) = (U_T, U_S, D_tick, Pi_par, W_ch) on C^3 (x) C^5 (x) C^10 for all 64 b from the card's definitions, and:
1. Merge: max entrywise |O(..,0,1) - O(..,1,0)| and |U_merge O(..,0,0) U_merge^dag - O(..,1,1)| over the five operators and
   all 16 values of (b_1..b_4); the 5-part identities also exactly, as polynomials in zeta_5 (sympy).
2. Counts: the number of distinct tuples O(b) modulo the two merges (expected 32); T_1..T_5 for all 64 b, each compared
   with the card's closed values; the bits (I_1..I_5), the number of distinct bit vectors (expected 32, fibres of 2), the
   unit-flip matrix R (expected I_5; F_2 rank and det).
3. Invariance: T_1..T_5 after conjugation by a few deterministic non-factorised unitaries (Cayley transforms of fixed
   Hermitian matrices); drift reported as a bound.
4. Antiunitary: for each b, K O(b) K (entrywise conjugation), then conjugation by U_merge; find the b' with equal tuple and
   check that b'_1 = 1 - b_1 and (b_2, b_3, b_4, b_5 xor b_6) is fixed; count classes of the 32 under this pairing
   (expected 16) and check that (I_2..I_5) separates them. Also check, as a sanity reading, that -1 is a square mod 5
   (2^2) and not mod 3.
Expected verdict: ACCEPT if 1 to 4 reproduce (residuals below 1e-11, exact where stated); RETURN if a closed value,
the class counts, R, or the antiunitary action differ from the card; REFUSE if the merges fail.
Failing control (--control): the parity projector built with diag(-1, -1, 1, 1, 1) in place of the card's, so T_3 and
the class count move; the script prints the failure and exits 1 with no traceback.
