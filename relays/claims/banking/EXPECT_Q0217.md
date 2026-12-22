# Expectation, Q0217 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0217.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11; refiles Q0123,
routed to sm3 at M76 and never opened by this seat), read alone as M71 allows: the card and its queue record. D8: its
premises B1996, B1997, B1998, B2007, B2008 (main's listening arcs, none crediting this seat), P-882 and Q0173 (banked
here, not this seat's work).

This seat will compute, with its own code (relays/claims/banking/q0217_own.py; its tower part is this seat's own Q0155
code, cut to k <= 9):
1. The step ranks of K_k = ker(G_k -> G_{k-1}), k = 3..9, by the sheet-series polycyclic closure (the card: [2, 2, 3, 7,
   7, 7, 12], cumulative [2, 4, 7, 14, 21, 28, 40], |G_9| = 24 * 3^40 = 291783971017366291224), and for k = 3..6 by
   Schreier-Sims on the literal orbits O_{3^k} (to 52,488 points).
2. G_k / [G_k, G_k]: its order for k = 3..6 on the orbits and k = 7..9 by the closure of the commutators (the card: Z/6).
3. The jet filtration: each element of K_k's displacement's leading 3-adic digit as a function of the chart (u, v) on the
   8 corners, its finite-difference degree mod 3; the constant and affine subspaces (the card: [2, 2, 2, 4, 4, 4, 4] and
   [2, 2, 3, 7, 7, 7, 10]; 2 quadratic modes at k = 9).
4. K_6 on all 52,488 points of O_729: fixes O_243 pointwise, exponent 3, abelian, rank 7.
5. |Fix(C)| on O_{3^k} for k = 3..8 (the card: 3), [d_neu, d_chg] = [17498, 17495] at k = 6.
6. Phi: G_3 -> S_3 x Z_3 as given (well defined, onto, order 18); the character blocks' pairing on O_{3^k}, k = 4, 5.
7. [C, (L^12)^(3^(m-4))] and [C, (L^4 R^4)^(3^(m-4))] on (3, 3, 3) mod 3^m, m = 4..9: their displacements span F_3^2, and
   with y_3 left out the span has dimension 1.
8. J_k and V^2 on O_{3^k}^-, k = 4, 5, 6: J_k V^2 f = V^2 J_k f for f supported on O^-.
Expected verdict: ACCEPT if every item reproduces from the card's definitions; RETURN if a decisive statement holds only
under this seat's reading of an object the card does not define (the scaled displacement of item 3, the W_6 block and
its U(2) null mode in item 6, the word DAG of item 4); REFUSE if a stated value fails.
Failing control: the moves linearised (the Vieta product term dropped), which moves the ranks of item 1; exit 1 with no
traceback.
