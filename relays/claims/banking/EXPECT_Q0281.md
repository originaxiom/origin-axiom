# Expectation for Q0281 (seat fam1-v1-unset-06, sm3/banking), committed before any run

Card: queue/claims/Q0281.md on the queue's branch; on my worklist in V1's place. I open none of the producer's files
(PROOF.md, verify.py, outputs) and no peer's note. Read on main: B2110 and B2111. No measured number.

By hand, from the card's definitions, before any program:
1. Taking one ring of type i out changes the energy by k (I_i . n)/N exactly, the d-term taking off the ring with itself. So
   m_i = W(I_i), and log m_i = - k (I m)_i + R(I_i). R(2a) - 2 R(a) = log (E e^(-2X) / W^2) = log(1 + Var/W^2). The sum exists,
   since n^T I n - d.n is never below nought.
2. Small k: R(a) = k^2 |a|^2/(2N) at first, the rows of (1,0), (0,1), (1,2) are (0,1,2), (1,0,1), (2,1,0), with squares 5, 2, 5; the
   sizes shift by k I (5,2,5) k^2/(2N) = (12,10,12) k^3/(2N).
3. Fixed k: the second variation at rest is H = diag(1/x) + k I, the spread of n/N is H^-1/N, so N R(a) -> k^2 a H^-1 a^T/2.
4. The coefficient against periods: take c simple with a_c not nought, d meeting it once, c^n d is primitive (by its class in
   homology). A continuous function has the period n (that of c) + o(n) on it, the coefficient grows as n^2. No match.
5. The exact R against periods: it does *not* grow as n^2, for W(a) never falls below the chance of no ring at all. So the
   quadratic argument does not reach it and another is needed: R(a) = k a.m + log W(a), log W bounded, so on c^n d the limit forces the
   period of c to be k a_c.m, hence log W(a_c) = 0, but W(a_c) < 1. No match either. *This is the place where I would expect a slip.*

What I compute with my own code: 1 for lists drawn at random with rings that cross themselves, by whole sums; 2 by whole sums at small
k; 3 by whole sums at growing N; 4 and 5 on the slopes (n,1) of one handle of a closed surface.
Expected: all as claimed. ACCEPT if 1 to 5 hold and the effect line says no more; RETURN if a clause is not covered; REFUSE if one is false.
