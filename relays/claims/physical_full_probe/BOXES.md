# Re-equilibrate before taking the limit

Producer supplement to the same theorem, 2026-12-28. This addresses a change of procedure that ORDER by itself does not cover. In that proof **only the outer measurement** was cut. Here every population, interaction, return and trace is calculated inside the finite catalogue. No population from outside the box supplies a boundary value.

## 1. A derivative of finite actions

Let \(\mathcal C_N=\{c:m(c),\max c\le N\}\) and take global minima \(x^N\) of the rest law there along any converging subsequence as obtained in HISTORIES §3, with limit x. Put \(T_N=k\sqrt{x^N} I\sqrt{x^N}\) on this box, extended by zero outside. First suppose \(1+T\) at x has no null vector. For every sufficiently large N the minimum has positive Hessian. Change the rest energy by \(-\tau\sum_c b_c^H x_c\), and follow its local stationary continuation \(x^N(\tau)\) from this minimum. The \(\tau\) interval may depend on N. Evaluate the finite cycle functional
\[
 F_N(\tau)=\tfrac12\operatorname{Tr}\{T_N(\tau)-\log(1+T_N(\tau))\},\qquad
 T_N(\tau)=k\sqrt{x^N(\tau)} I\sqrt{x^N(\tau)}.
\]
Then **the values diverge at zero but the derivatives have a limit**:
\[
 F_N(0)\to+\infty,\qquad
 \lim_{N\to\infty}F_N'(0)=\lim_{j\to\infty}J_H(\max c\le j)
\]
for each fixed sufficiently high H along the subsequence. The outer high-H limit is therefore the one in ORDER §1, independent of the limiting minimum. This is the derivative **before** taking N large. It does not interchange those operations or derive the use of the cycle action in a many-particle expansion.

If the limiting Hessian has null vectors there is the following precise *conditional substitute*. Choose δ with \(0<3\delta<1\) below the rest of its spectrum in the sense \(\sigma(1+T)\cap(0,3\delta]=\varnothing\). In each box freeze variations in the eigenspaces of \(1+T_N\) below δ, using linear constraints in the coordinates \((x^N(\tau)-x^N)/\sqrt{x^N}\) at the base. In the trace freeze the spectral function near those small eigenvalues as specified below. Then the same conclusion holds with the projected response of ORDER. This is an explicit treatment of a possible finite-dimensional degeneracy. It does **not** remove the escaping positive channel. No claim on an unrestricted derivative in the degenerate case.

## 2. Uniform control without assuming the finite tail is exact

Write \(d_n^N\) for the digit mass and \(v_n^N=\exp(-2S_n^N)\). For all n≤N on this subsequence
\[
 c/n^2\le d_n^N\le C/n^2 .
\]
Indeed HISTORIES §3 gives \(d_n^N\asymp v_n^N\), \(b_n^N\le C/n\) and \((b_n^N)^2\le C v_{n-1}^N\) for the population tail. Thus consecutive increments of \(1/\sqrt{v_n^N}\) are bounded since they are \((e^{k b_n^N}-1)/\sqrt{v_{n-1}^N}\). This gives the lower bound. Sum \(d_i^N\) from \(\lceil n/2\rceil\) to n using decreasing v and the tail bound to get the upper one. The coefficient near the terminal digit is *not* assumed equal to its infinite value.

The marked estimates of CHANNEL §1 hold uniformly using the subsequence's ordered block sums and the same cuts. The law of remainders for a mark n≤N uses ordered t of length <N with entries ≤N. It differs by \(O_p(1/n)\) in the weighted variation of ORDER §2 from a **box-dependent** comparison law independent of n on this same remainder set. Use in that proof the limiting defect against \(x^N\), the box values \(S_a^N\), and repetition factor one. For the seam bound on the scaled weight at an arbitrarily large marked digit, w is defined by the row sum also outside the box and the one-digit bound holds there. Normalize the comparison on the stated set. All domination constants are uniform. The comparison requires no orbit outside the box to have positive population.

The positive part \(W_N D_N W_N^*\) in the decomposition of CHANNEL §2 (meaning the min term) is uniformly bounded and converges strongly to \(W D W^*\). Indeed \(W_N,W_N^*\) converge on fixed basis vectors by m-weighted tightness and fixed-coordinate convergence, and are uniformly bounded by the marked estimate. \(D_N\) converges on fixed columns by the square summable majorant \(C/\max(n,a)\), with uniform operator bound as before. Pad missing indices by zeros. The defect part converges in Hilbert–Schmidt norm by the m-squared tightness. Therefore \(T_N\to T\) strongly.

## 3. Keep track of any small eigenvalues

Write \(1+T_N=A_N+E_N\) where \(A_N\ge1\) is 1 plus the min term and \(E_N\) is the compact defect above. Any sequence of normalized eigenvectors with eigenvalues \(\mu_N\to\mu<1\) has a convergent subsequence: use
\[
 v_N=-(A_N-\mu_N)^{-1}E_N v_N .
\]
The defect images are precompact and the uniformly bounded inverses converge strongly by the resolvent identity. Thus the limit is a unit eigenvector of \(1+T\). In particular for large N there is no spectrum in \([\delta,2\delta]\), and if the limit has no kernel there is none below δ either. The number below δ is uniformly bounded, since a subspace of arbitrarily large dimension would contradict the uniform bound on \(\|E_N\|_{\rm HS}^2\) by testing on orthonormal low eigenvectors.

Take continuous nonnegative \(\rho(a)\) zero through δ and \(1/a\) from \(2\delta\) upwards, interpolated linearly between. Let \(M_N=\rho(1+T_N)\). It converges strongly to M by uniform polynomial approximation on a common spectral interval. On the boxes it is exactly the inverse on the unfrozen subspace, zero on the rest. The constrained stationarity derivative and trace derivative are
\[
 u_N=(x^N)^{-1/2}M_N\sqrt{x^N}\, b^H,\quad
 B_N=T_N M_N T_N,\qquad F_N'(0)=\tfrac12\sum_{c\in\mathcal C_N}(B_N)_{cc}(u_N)_c.
\]
Indeed the positive restricted Hessian gives the local stationary branch by the finite implicit function theorem. For the frozen trace use \(F_N=\operatorname{Tr} f(T_N)\) where \(f(t)=\tfrac12\int_0^t v\rho(1+v)\,dv\). This equals the original function on the retained spectrum. Differentiating the spectral trace, including multiple eigenvalues by tracing on each eigenspace, gives the formula. The same f works when the gap permits the ordinary derivative. It dominates a positive constant times \(t^2\) on the common bounded interval \([-1,C]\), by continuity of the quotient at zero and positivity elsewhere. Since the limiting T is not Hilbert–Schmidt, Fatou on its matrix entries proves the asserted divergence even with this convention.

For fixed H we have \(\sqrt{x^N}\,u_N\to\sqrt{x}\,u^H\) strongly by tightness and the bound \(|b^H|\le C m\). This alone would not give convergence of the differentiated trace.

## 4. Uniform far-end cancellation in actual boxes

For clarity denote the returned scalar sequence in ORDER §3 by \(t_n\) also in a box. All that section's estimates up to the maximum principle are uniform here for bounded input per digit and bounded population norm. The far boundary is now \(t_{N+1}=t_N\) directly from min. The same maximum bound follows by checking the last point using this condition. First apply this observation to each low normalized eigenvector in population coordinates: the equation is the homogeneous one with \(k'=k/(1-\mu_N)\) instead of k. These strengths stay in a compact positive interval. This yields the uniform m bound for those vectors.

If \(|F_n-F_*|\le C_H n^{-\alpha}\) on the box, for a bounded box-dependent number \(F_*\), the comparison of ORDER §4 now uses
\[
 g_n=n^{-\alpha}+n/N^{1+\alpha}.
\]
Choose \(0<\alpha<1\) so small that \(\alpha(1+\alpha)<\inf_{n,N}2k n^2 d_n^N\) along the tail of this subsequence. For n large the difference operator with potential \(2k'd_n^N\) applied to g dominates \(c n^{-2-\alpha}\), since the linear addition has zero second difference. At the last point \(g_{N+1}>g_N\) by the mean value theorem. Thus replacing its exterior value by its value at N only increases the barrier's left side. Compare with a large multiple of g on the remaining interval and enlarge constants on the finitely many initial indices. This yields \(|U_n|\le C_H' n^{-\alpha}\) uniformly, using \(g_n\le2n^{-\alpha}\).

For each low eigenvector the hypothesis on F holds with error \(O(1/n)\) by §2, the limiting defect, and the bounded returned values on each remaining digit, just as in ORDER §4. This first proves the power bound on its marked mean. For \(u_N\) the right side is \(b^H\) minus its low projection. The coefficients are uniformly bounded, there are boundedly many, and their marked means now have the required decay. The arc and defect estimates of ORDER §4 with the comparison law of §2 give the hypothesis on F for this equation, with constants allowed to depend on fixed H. We obtain both
\[
 |(u_N)_c|\le C_H m(c),\qquad |\mathbb E_n^N u_N|\le C_H n^{-\alpha}.
\]
This deals with the true terminal distortion without an exchange of the height and catalogue limits.

## 5. Passing the derivative

Decompose \((B_N)_{cc}/x^N_c\) exactly as in CHANNEL §4 into single-digit terms \(D_0^N(a)\le C a\) and a remainder with the same bound there. Each single-digit term tends to \(D_0(a)\) for fixed a by convergence of the columns \(v_a^N\) in norm and strong convergence of the operators. For each fixed n the marked means converge by the strong population convergence and convergence of \(W_N\). Consequently the principal sum passes by domination by \(C_H n^{-1-\alpha}\). The remainder converges termwise. Its sum against \(x^N u_N\) is uniformly tight: for a large digit on one of its marked positions use \(\sum_{a>J}\sqrt a\,d_a^N=O(J^{-1/2})\), for a large digit elsewhere use one further distinct mark, and for large m use one higher moment. This proves §1 by the exact decomposition in ORDER §5. No relation between the rates of growth of two cutoffs was fitted.

**Checks.** boxes.py at d45eb8942 compares direct finite re-equilibration plus a Cholesky log determinant with the implicit inverse-Hessian derivative on two small complete boxes for both activity conventions. Its probe is a bounded additive cost and its k ensures contraction only for those checks. A separate barrier control checks distorted endpoints and fails with --no-terminal-correction. First receipts at fa84bcc3f. These finite tests do not decide spectral nondegeneracy at a given infinite rest state or certify this limiting proof.

## 6. Where the finite derivative comes from under distinct-copy counting

This corollary requires a stable branch as in the first paragraph of §1. It supplies an interpretation under an additional factorial counting law. It is useful because otherwise even the finite trace derivative could be an arbitrary choice. Earlier finite work uses insertion and tilted covariance, or connected graphs at weak strength. Here is a direct derivation from the shift of the Gaussian mean, so the limiting argument has no pending dependency.

Fix N first and use a separate population scale J. Write \(A=kI\), \(d=\operatorname{diag} A\) (only in this section), \(X=x^N\), \(D=\operatorname{diag}(1/X)\), \(G=(D+A)^{-1}\). Give nonnegative integer counts n weight
\[
 \prod_i (Jz_i)^{n_i}/n_i!\ \exp[-(n^T A n-d\cdot n)/(2J)] .
\]
This charges distinct copies, even when of the same type. Assume a unique global rest minimum in each sufficiently large box, or condition **explicitly** on \(n/J\) lying in a fixed small neighborhood of the chosen strict minimum in that box. The second option is a state choice. For fixed N with positive Hessian,
\[
 \lim_{J\to\infty}\sum_i b_i^H(\mathbb E n_i-J X_i)=F_N'(0).
\]

Indeed set \(v=(n-JX)/\sqrt J\). Relative to the common leading factor and mesh volume, Stirling and Taylor give the centered Gaussian of covariance G times
\[
 1+J^{-1/2}\sum_i\left[(d_i-1/X_i)v_i/2+v_i^3/(6X_i^2)\right]
 +O\big(J^{-1}(1+\|v\|^8)\big)
\]
on \(\|v\|\le J^{1/16}\). The cubic comes from the entropy and the linear terms from self-exclusion and the factorial prefactor. All constants here may depend on N. Outside this inner region in a small fixed ball of n/J use the positive Hessian Gaussian bound. On the remaining bounded set the energy gap gives exponential decay, and beyond a sufficiently large box the factorial bound \(n!\ge(n/e)^n\) and superlinear entropy dominate any fixed moments. For the conditioned version choose the neighborhood inside the positive Hessian ball. Replacing lattice sums of the Gaussian times each polynomial by integrals costs \(O(J^{-1})\) even for a translated mesh: integrate the Taylor expansion on centered cubes of side \(J^{-1/2}\), bounding the summed second derivative errors by Gaussian decay. This precision matters for the odd first moment.

Using \(\mathbb E_G v_i v_j^3=3G_{ij}G_{jj}\), the mean shift is
\[
 \mathbb E n-JX\longrightarrow
 \tfrac12 G\operatorname{diag}(A-D+DGD)
 =\tfrac12 G\operatorname{diag}(A G A).
\]
This agrees with §3 since the response of X is \(G b^H\) and \((B_N)_{ii}/X_i=(AGA)_{ii}\). Thus the same coefficient follows from the integer histories **in the order J first, boxes second, high probe last**, under the stated stability and state assumptions. A free singleton for each one-digit type still makes the reverse order at fixed J divergent. No estimate of uniformity in J and N, no uniqueness of the state, and no integer interpretation of a frozen null space is asserted.
