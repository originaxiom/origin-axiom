# Two existing ways of counting force a test, with no singled-out probe

Independent existence argument for the registration claim. It reuses the finite-block observation in the earlier full-probe work but avoids any strong-convergence assumption on the tail of the minimizing energy. Read REGISTER §1 and SPREAD §§1–2 for the elementary bounds.

**Corollary.** At every fixed k>0 the two conventions \(z_c=1\) and \(z_c=1/j(c)\), with j the repetition count, admit global minima. Compare *any* such pair of minima. Their activities agree on every primitive. Nevertheless for each fixed log threshold, in both populations a positive proportion of the mass at every sufficiently large digit count must be carried by primitive lists which differ across the two solutions by more than that threshold in absolute log population. Powers can be negligible at those digit counts and still affect the whole through the common cost.

## Existence

More generally let \(c_0/j(c)\le z_c\le c_1\) for positive constants. This includes a change at any one type. Work on the nonnegative cone with finite interaction. Write \(b_h=\sum_c x_c R_h(c)\), so
\[
 \|b\|_2^2\le x^t I x\le 2\|b\|_2^2.
\]
Minimize \(E=\sum_c x_c(\log(x_c/z_c)-1)+k x^t I x/2\). At zero use the continuous extension of each summand. Put \(V(c)=\sum_{a\in c}(A+2\log a)\) with A large so \(\sum_{a\ge1} e^{-A}a^{-2}<1\). Then \(Z=\sum z_c e^{-V(c)}<\infty\) by comparison with ordered strings. For \(v_1=A\) and \(v_h=2\log(h/(h-1))\) otherwise, \(v\in\ell^2\), \(\sum x_c V(c)=\langle b,v\rangle\). The exact identity
\[
 E(x)=\sum_c\left[x_c\log\frac{x_c}{z_c e^{-V(c)}}-x_c+z_c e^{-V(c)}\right]
 -\langle b,v\rangle-Z+\frac{k}2 x^t I x
\]
has nonnegative bracket terms. The original entropy has summable negative part by the same identity and summable positive part since \(x_c\le b_1,\ 1/z_c\le m(c)/c_0\).

In finite boxes of maximum digit and digit count ≤N, minima exist by coercivity, are positive by the entropy slope, and satisfy the stationary equations there. Extend by zero and write superscript N. Comparing with zero in the identity bounds \(\|b^N\|_2\le B\) uniformly. Pass to a subsequence with each coordinate converging. Set \(w_N(c)=\exp(-k\sum I(c,d)x_d^N)\), defined also on probe types outside the box. SPREAD §2 gives
\[
 w_N(uv)\le C w_N(u)w_N(v),\qquad C=\exp(4kB).
\]
For ordered words of m digits each ≤N, let \(Z^N_m\) be the sum of their w. Since every orbit of repetition count j has m/j rotations,
\[
 \sum_{m\le N}Z^N_m\le b_1^N/c_0,\qquad
 \sum_{a=H}^N w_N((a))\le b_H^N/c_0\le B/(c_0\sqrt H).
\]
For fixed m, splitting into single digits dominates by a product with uniformly small tails. Thus each \(Z_m^N\) tends to a limit \(Z_m\) on the same subsequence, with \(\sum Z_m\le B/c_0\). Choose l so \(C Z_l<1/2\). Eventually \(C Z_l^N<3/4\). Repeated l-block splitting and bounded sums on the finitely many remaining lengths give a uniform exponential bound for \(Z_m^N\). As \(z_c\le c_1\), the populations are tight even weighted by \(m(c)\). This step prevents loss in an unbounded number of short digits.

Consequently \(b_h^N\to b_h(x)\) for each h. The uniform norm bound implies weak convergence in \(\ell^2\) by testing finite sequences first. In particular \(\langle b^N,v\rangle\to\langle b,v\rangle\). Apply Fatou separately to the nonnegative bracket and the interaction. This yields \(E(x)\le\liminf E(x^N)\). The right side equals the full infimum by truncation of each finite-energy competitor. This sign of the inequality uses the unreduced energy. Using the reduced stationary energy with its negative quadratic term instead would lose the needed sign. The limit is a minimum. Its one-coordinate cost is finite by \(I(c,d)\le2\ell(c)m(d)\). The entropy slope then forces positivity and the stationary equations. This proves existence without uniqueness or a spectral gap.

## Why the two populations have to register one another's difference

If all returned costs agreed, stationarity would give \(x'_c=x_c/j(c)\) at every type. Positivity gives a strict decrease on every proper power, with no compensating increase. All rows of I are strictly positive. Hence every cost at the second state would be strictly lower, a contradiction. SPREAD therefore applies. Only the *absolute* log change is bounded below on the resulting subset. No fixed sign for the response has been proved.

The comparison holds between two alternative counting laws. It does not assert that both are simultaneously occupied or that a system switches from one to the other in time. Both rest laws are supplied. It isolates a real effect of the counting choice on histories whose own activity never changed, at fixed k and without a chosen run. It does not derive the counting convention.
