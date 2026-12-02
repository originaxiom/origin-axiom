# Expectation, Q0185 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0185.md on the queue's branch (fam3-v1-high-02; refiles Q0178, which main settled RETURNED at
deac53304 because the SL(2, F_25) surjections and register weights were not given as replayable data), read alone as
M71 allows. The refile adds them: all PGL(2, F_25)-orbit representatives, the parabolic ones with (eps_m, eps_l, r),
the 64 spin weights, and the 248-mode multisets per root and sheet. D8: P-876, P-886, P-887 and Q0008; none is this
seat's.

This seat will run its own Q0178 code (relays/claims/banking/q0185_own.py) and, beside it, replay the card's data:
each listed (a, b) satisfies R(a, b) = I and generates SL(2, F_25), with the listed orbit counts (16, 16, 24 PGL-orbits;
the card's own orbit sizes); each parabolic rep gives the listed (eps_m, eps_l, r); the spin_weights multiset; and each
listed even_120 / odd_128 multiset equals this seat's weights at the stated (r, eps_m, sheet), with the counts (36, 12,
32, 8, 0), (36, 8, 32, 0, 0), (24, 12, 24, 8, 0), (24, 8, 24, 0, 0) and m015's. Expected: all replay, and the Q0178
results reproduce as before.
Failing control: the sheet lift omitted, exit 1 (as at Q0178).
Expected verdict: ACCEPT if the data replay and the results reproduce.
