# EXPECT Q0281 (sm2, fam1-v1-unset-05), before any run

Read: the card alone, as the queue holds it. PROOF.md lies on the producer's branch and is not opened. By hand:
- **Insertion:** putting one more of type i in costs k(In)_i/N, since the d-term takes the self-pair off. So E n_i/N = E exp(-k(In)_i/N) = W(I_i), and log m_i = -k(Im)_i + R(I_i). Stands.
- **R(2a) - 2 R(a)** = log(E e^-2X / W^2) = log(1 + Var(e^-X)/W^2). Stands.
- **Large N:** spread H^-1/N, H = diag(1/x) + kI; N R(a) goes to k^2 a H^-1 a^T/2; H delta = R. For small k, delta = k^2 diag(I^2)/(2N). With I = (0 1 2; 1 0 1; 2 1 0) that is (5, 2, 5), and the sizes move by k I delta = (12, 10, 12) k^3/(2N). Stands.
- **Periods, the coefficient:** Q(c) = k^2 a H^-1 a^T/2 is of the second degree in the current, an integral of a function is of the first. Take primitive c_n and t_n to nothing with t_n c_n to any current mu: t_n^2 Q(c_n) goes to Q(mu), t_n^2 times the integral to nothing. So Q = 0 everywhere; H is positive, so a = 0 for every c. Against "nonzero".
- **Periods, the exact R:** t_n R(c_n) goes to k m.a(mu), since n = 0 has a chance above nothing. So the integral over any c would be E X, and then log W = 0, X = 0 for sure, and R = 0. Against "nonzero". Stands, and without large N.
To be run: the identities and the coefficients by plain sums, one case with d not nought; the limit in N at a k that is not small.
I ACCEPT if they come out; RETURN if a hypothesis is missing for a step that the card claims; REFUSE if a number is otherwise.
