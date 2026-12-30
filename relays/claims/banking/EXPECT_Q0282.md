# Expectation for Q0282 (seat fam1-v1-unset-06, sm3/banking), committed before any run

Card: queue/claims/Q0282.md on the queue's branch; on my worklist in V1's place. I have read its text with the decisive lines and the
line after them hidden. I open none of the producer's files (CYCLES.md, cycles.py, outputs) and no peer's note. No measured number.
Exposure: I banked Q0281 and Q0283, whose rest laws are near this one.

By hand, from the card's definitions, before any program:
1. exp(-n^T A n/2N) is the mean of exp(i phi.n) with phi of spread A/N (as an identity of series, so that A need not be positive).
   Then the diagonal correction puts exp(A_ii/2N) beside z_i. Rest: x = z exp(-A x), height N (sum x + x^T A x/2). Next order:
   - log det(1 + D A)/2 from the spread and + sum x_i A_ii/2 = Tr T/2 from the diagonal. So Tr[T - log(1+T)]/2, and with self
   costs kept Tr T/2 is gone. First term Tr T^2/4: in graphs it is the second order of one edge, the "marked edge".
2. Derivative: dx/dh = H^-1 (from H dx = dh); d/dx of the constant is (A - A (1 + D A)^-1)_ii/2 = (A H^-1 A)_ii/2 = r_i. So the mean
   count is N x + H^-1 r + O(1/N). With h = P y: metric P^T H^-1 P, source P^T H^-1 r, as the card says; p is unique only if P has
   no kernel, and there is a p in any case, since H^-1 is positive.
3. H is positive: the norm of T is at most max A times sum x <= max A times sum z < 1/e.
4. Remainder: 1 - exp(-A/N) <= A/N gives the tree bound, sum of v^(v-2)/v! (max A sum z)^v, convergent below 1/e. A derivative in
   log z costs v, one in 1/N at most v^2 max A, so F(1/N) = log Z/N has bounded derivatives up to 1/N = 0. Hence O(1/N), also after
   one derivative. *This is the clause where I would expect a gap:* the strict inequality is needed.
5. If max A sum z passes the bound but the lists stay finite, nothing need break; the card does not claim that it does.

What I compute with my own code: Z by whole sums for one to three labels, A with and without a positive form, at growing N, the
constant and its derivative by extrapolation; connected graphs through five vertices by my own listing; the solved source against
the shift of the rest place in the field.
Expected: all as claimed. ACCEPT if 1 to 4 hold and the effect line says no more than the proof; RETURN if a clause is not covered;
REFUSE if one is false.
