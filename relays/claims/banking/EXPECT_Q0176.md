# Expectation, Q0176 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0176.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, 7e40848f9e35;
refiles Q0068, which this seat returned because parts B and C used objects the card did not define), read alone as M71
allows, with its queue record. The refile now writes the Markoff moves, C, H_0 and H_1, W_6, the categories, O_N, its
colouring, the mirror split and P_new into its definitions. D8: premises B2001, B2004, B2011, B2012 and register rows;
none is this seat's work. Nothing compared with data.

This seat will compute with its own code (relays/claims/banking/q0176_own.py, from its q0068_own.py and q0104_own.py):
 1. part A as at Q0068: W_{6,omega} in each Ind_B(chi_d), d | p - 1, all 53 odd p <= 251; the golden kernels; d = 2 golden
    only at p = 5; pure-ray golden primes [5, 31] (d = 5 at 31); exact dim ker_Q(W^2 - 3W + I) on Rays(p) less on
    P^1(F_p) for p = 5, 7, 23, 31 against [4, 0, 0, 8];
 2. the census: every <L, R>-orbit on (Z/NZ)^3, N in {5, 7, 9, 11, 13, 25, 27, 49, 81}; first that each orbit is closed
    under C (else W_6 is not defined on it); p_neu and S_1 exactly over Z; h(x); the categories (a), (a'), strict (b),
    (c) as written; counts at N = 49 against (0, 0, 0, 149) and at N = 81 against (6, 12, 0, 471), with the (a) and (a')
    leaves;
 3. O_81 and O_243 from (3, 3, 3) under the six moves (648 and 5832 points), the bipartite colouring (exists, unique),
    the odd half and its free C-orbits, the tau split (81 + 27 and 513 + 459), P_81, P_243, P_new = P_243 / P_81 exactly
    (degree 864, its number of irreducible factors), and the roots of P_new with multiplicity in [a/10^13, 36] for
    a = 321725642458145 and 321725642458146, against [2, 0].
Expected: every count as the card states.
Expected verdict: ACCEPT if every item reproduces; RETURN if a definition still fails (an orbit not C-closed, a colouring
that does not exist) or a count differs, naming it.
Failing control: R replaced by L in W_{6,omega} (the d = 2 classification or [4, 0, 0, 8] changes), exit 1, no traceback.
