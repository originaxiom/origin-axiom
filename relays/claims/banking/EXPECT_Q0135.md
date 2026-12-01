# Expectation for Q0135 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: queue/claims/Q0135.md on the queue's branch (queue record commit 224247acda); routed to me in V1's place (M5).

What the card defines and I will compute with my own code (sympy, numpy, standard library), E2 only: the symbolic
identity det A(h, u, w) = (h . h)(u . h)(u . u + w^2) and tr(S_sym^dag (w [h]_x)) = 0 over generic (h, u, w); at h . h = 0
the determinant of A restricted to span{conj(h), h x conj(h)} in orthonormal bases against -(h^dag h)(u . u + w^2), and
sigma_2 sigma_3 = (h^dag h)|u . u + w^2|; the floor sigma_2 / sigma_3 >= max(0, (sqrt(1 + r) - 3 sqrt 2 sqrt(1 - r)) /
(3(sqrt(1 + r) + sqrt 2 sqrt(1 - r)))) on random (r, u, w) with h = cos(alpha) e_1 + i sin(alpha) e_2, its threshold
17/19 and its value 1/3 at r = 1; the bounds N <= sigma_3(A(e, u, w)) <= sqrt 2 N for real unit e; the Pauli map's
u . u + w^2 = -det M and ||A(h_0, M)||_op <= sqrt 2 ||M||_op.

What I expect, from the card: all of these hold.

What the card does not define: the 72-dimensional curved block B_{0,1}^act over Q_216 = O_243 / K_27 (by reference),
on which E1 (Omega^Q, V_3, B(V_3)^2 = 243/293300, the q = 2 overlap), E3 (the dressed systoles) and E4 (the scrambling)
are taken; and, in E2, the 'overlap' of the ceiling and the 270 configurations, and K_L, K_R. Under the settled reading
of K4 I expect to RETURN, with the E2 parts confirmed or refuted.
