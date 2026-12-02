# Expectation, Q0173 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0173.md on the queue's branch (fam3-v1-high-01, agy/cusp-action-2026-11-20, a57706359b30; refiles
Q0154, which this seat returned because O_{3^k}, the moves on triples and K_27 were undefined; the refile writes them
out), read alone as M71 allows: the claim card only, with its queue record. D8: it rests on B1966, B2004, B2007, B2008,
B2011 and B2014 and touches P-630, P-882, P-887, S01; none is this seat's work.

This seat will compute, with its own code (relays/claims/banking/q0173_own.py), exactly (python-flint rationals, sympy
over Q(sqrt5)), from the card's definitions:
- E1: O_{3^k} for k = 3..6 (72, 648, 5832, 52488), Fix(C) on each (expected 3, the triples (3 + m 3^(k-1)) x 3) and its
  indices; K_27 from g_1, g_2 on O_243 (order 27, Z/9 x Z/3, free, normal under L, R, C, sigma; 216 orbits) and
  Q_216 with Fix_{Q_216}(C) at indices [0, 13, 24]; the 6-move distances from Fix(C) (expected diameters [4, 12, 24,
  24, 8] for O_27, O_81, O_243, O_729, Q_216); (7 I - W_6)^(-1)'s column at p_0 against (6/7)^dist on O_27, O_81, Q_216
  (expected 0 violations in 933 off-diagonal pairs);
- E2: the 3 x 3 Schur complements onto Fix(C): Sigma_DN(6 I - W_6) (conductances 32/33, 6988510688/10378932597,
  177497/223284), Sigma_eff(7 I - W_6) (the card's three values), Sigma_DN(6 I - Y_1) (O_27's row as written, O_81's
  vorticity 0, Q_216's row and vorticity 1093042274919803276/11143813408942530379), and Sigma_eff(10 I - Y_1) on
  Q_216 (the card's asymmetry ratio);
- E3: Sym^2((L R)^n) on the orthonormal basis: spectrum (phi^(4n), 1, phi^(-4n)) and the condition numbers at n = 1..4
  as written; the bidirectional Cesaro average's eigenvalues (Lambda_N, 2N + 1, Lambda_N)/(2N + 1) with Lambda_N - (2N +
  1) = sum (phi^(2k) - phi^(-2k))^2, checked for N = 1..6 exactly and in general symbolically where sympy closes it.
Not recomputed: E4's Haar scrambling (an invariance of exact quantities, not a value).
Failing control: Y_1 without its K_cusp terms, which must move Q_216's vorticity off the card's value, exit 1.
Expected verdict: ACCEPT if these reproduce.
