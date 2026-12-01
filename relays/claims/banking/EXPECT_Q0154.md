# Expectation, Q0154 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0154.md on the queue's branch (fam3-v1-high-01, agy/cusp-action-2026-11-20, a57706359b30), read alone
as M71 allows: the claim card only, with its queue record.

This seat will compute, with its own code (relays/claims/banking/q0154_own.py), the part the card defines in full (E3),
exactly over Q(sqrt(5)) (sympy): with U_1 = L R = [[1, 1], [1, 2]] and rho_Sym2(g)(M) = g M g^T in the orthonormal basis,
the spectrum of Sym^2((L R)^n) (expected (phi^4n, 1, phi^-4n)) and its condition number phi^8n with the card's values at
n = 1..4, for n = 1..12 exactly and for general n through the eigenbasis; the bidirectional Cesaro average's eigenvalues
(Lambda_N, 2N + 1, Lambda_N)/(2N + 1) with Lambda_N - (2N + 1) = sum_k (phi^2k - phi^-2k)^2 > 0, so sigma_2/sigma_3 = 1, for
N = 1..12.
Not computed: E1, E2 and E4. They act on O_{3^k} and Q_216 = O_243 / K_27 through L, R and X = C L C^-1 as moves on triples,
and the card does not define those moves on triples, the orbit O_{3^k} (its base point) or K_27, nor pins a file that does
(main's M73), the same defect this seat returned in Q0068.
Failing control: (L R)^n replaced by L^n (parabolic), whose Sym^2 spectrum is (1, 1, 1), exit 1.
Expected verdict: RETURN for E1, E2 and E4, with E3 reported as reproduced if it is.
