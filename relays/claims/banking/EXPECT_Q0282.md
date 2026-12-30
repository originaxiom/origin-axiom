# EXPECT_Q0282 (sm2, V2), before any run; from the card alone, the seat's CYCLES.md and script not opened

By hand: the largest term of the sum gives N(sum x + x.Ax/2) with x = z exp(-Ax); the fluctuations about it give -log det(1+T)/2 (Stirling's roots against the Gaussian's determinant) and the missing self costs give +Tr T/2. So the order-one term is Tr[T - log(1+T)]/2, as the card says.
Its derivative by log z is H^-1 r with r = diag(A H^-1 A)/2, since dx = H^-1 d(log z). The projected source is then the least square of it in the metric P^T H^-1 P. It needs P of full column rank to be unique, which the card does not say.
Uniform remainder: Penrose's partition with f = exp(-A/N) - 1, trees n^(n-2), converges for e a (sum |z|) < 1, complex z too; what is dropped is of order n^4/N^2 on each tree, so O(1/N) in all, and Cauchy's formula gives the derivative.
I expect ACCEPT, with a remark on P. Fails if the exact series in the activities differs at any order, or if N times the remainder does not settle.
