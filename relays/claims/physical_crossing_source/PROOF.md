# What one crossing tells the next

Physical seat, 2026-12-27. Producer derivation for independent review. No physical parameter credit.

## 1. Two different tests of a proposed source

Use the **counting** convention in B2110 §2, with Δ nonpositive, on a closed surface of curvature −1. A small log-weight increment ε times the orbit integral of p gives
\[
 (2-\Delta)u=2p,\qquad \delta K=(2-\Delta)u.
\]
The implication is conditional on B2110, including its normalization of the common size. For the nonconstant part the sign follows by writing Δu=2(u−p) as in B2109. Independently, the conformal change of curvature is the derivative of \(e^{-2\epsilon u}(-1-\epsilon\Delta u)\). This does **not** show that an arbitrary log-weight change comes from p. We test the input to that theorem, without needing its proof.

Tests: does the entire increment equal a period \(\int_c p\,ds\) on every closed history? Does at least its **first nonzero coefficient** have that form? These questions differ. An exact derivative along the flow integrates to zero and cannot change either test. Changes proportional to length pass the additivity test but need a separate scale convention. We do not quotient by an arbitrary constant per primitive orbit, which would be an extra activity.

At fixed labels the deterministic B2111 §1 functional is
\[
 E(x)=\sum_i x_i(\log x_i-1)+\tfrac{k}{2}x^TIx,\qquad
 \log x=-kIx.
\]
Here I is the symmetric nonnegative crossing matrix, k>0. This rest equation already uses the entire log weight for the size. Its extra counting source is zero. If one independently varies the marking metric while retaining just the intersection numbers and a fixed list, E has no explicit metric dependence either. Inserting a second length penalty into E would change the law. The question is whether retaining the fluctuating counts changes this answer.

## 2. One equilibrium determines both counts and size

Finite list of types, all occupations \(n_i\ge0\) integral. Fix N>0, d the diagonal of I. Give a configuration weight
\[
  \pi_N(n)=Z_N^{-1}\frac{N^{\sum n_i}}{\prod_i n_i!}
  \exp[-k(n^T I n-d\cdot n)/(2N)] .
\]
This extends the unit activity, simple-ring example of m147_hostile_b2111 §5.1. The factorial law, distinct-copy contact convention and N scaling are **hypotheses**. They are not deductions from the two moves. The pair energy is nonnegative and the empty state weighs one before division, so \(1\le Z_N\le e^{N\,\#types}\). Every configuration has positive probability. The ratio
\[
 (n_i+1)\pi_N(n+e_i)=N\pi_N(n)\exp[-k(I n)_i/N]
\]
also specifies the law uniquely by induction. The same identity realizes a reversible birth and death process with these two rates if a dynamics is wanted. The equilibrium alone fixes no clock or unique rates.

For a test path with contact row a define \(X_a=k a\cdot n/N\), \(W(a)=E_\pi e^{-X_a}\), \(R(a)=\log W(a)+E_\pi X_a\). Write \(m=E_\pi n/N,\ s=kIm,\ a_i=I_{i*}\). Summing the ratio, and inserting twice, gives
\[
 m_i=W(a_i)=\exp[-s_i+R(a_i)],\qquad
 E_\pi[n_i(n_j-\delta_{ij})]/N^2=e^{-k I_{ij}/N}W(a_i+a_j).
\]
Thus the counts generating the sizes also generate the correction to those counts. This is a finite statistical self-consistency, closed by the distribution above. The means alone do not specify the second equation. Two inserted copies pay their mutual cost. A single probe traversing its track twice has row 2a with no such mutual cost. If one uses \(n^T I n\) including self energy, the first right side acquires \(e^{-kd_i/(2N)}\) with expectations under that changed law, and the double insertion gets both self factors. This matters even at order 1/N.

This ratio is a discrete instance of the Gibbs insertion identity, compare Betsch, [eqs. (1)–(3)](https://arxiv.org/pdf/2201.11415). The calculation here is self-contained.

## 3. The source retains a record

For cumulative exposure a the state conditional on accepting the probe with factor \(e^{-X_a}\) is \(\pi_a=e^{-X_a}\pi/W(a)\). Inserting the next portion b multiplies by \(E_{\pi_a}e^{-X_b}=W(a+b)/W(a)\). This is a reweighting within one equilibrium. It makes no claim about physical time. More explicitly,
\[
 R(a)=\int_0^1(1-t)\operatorname{Var}_{\pi_{ta}} X_a\,dt,\quad
 D_b R(a)=E_\pi X_b-E_{\pi_a} X_b,\quad
 D_bD_c R(a)=\operatorname{Cov}_{\pi_a}(X_b,X_c).
\]
Differentiate the log partition ratio and use \(R(0)=DR(0)=0\). Covariance is symmetric, the diagonal strictly positive for a nonzero test in the full-support gas. A mixed entry need not be positive. For a sequence of portions, the increment in R is the unconditioned mean cost of the next portion plus the log of its conditional factor. Thus there is an exact update from the existing record, without selecting a particular field function. Contact totals commute here. This equilibrium remembers accumulated exposure, not the ordering of exposures that yield the same total.

For any law with a finite mean,
\[
 R(2a)-2R(a)=\log\{1+\operatorname{Var}(e^{-X_a})/W(a)^2\}.
\]
It is zero exactly when the measured contact cost is constant almost surely. Then R(a)=0. Redrawing an independent crowd for every lap would replace W(2a) by W(a)² by assumption. Even a fresh draw per lap does not by itself give locality within a lap.

## 4. A nonuniform feedback coefficient without choosing a field

Three simple curves on a one-holed torus, slopes (1,0), (0,1), (1,2), give
\[
 I=\begin{pmatrix}0&1&2\\1&0&1\\2&1&0\end{pmatrix}.
\]
Straight representatives on a flat torus avoid a small deleted disc and realize the absolute algebraic intersection bounds. The same configuration embeds in a closed surface of genus at least two. This is a witness, not a proposed preferred catalogue.

At fixed N expand at \(k=0^+\). The coefficient of k² in R(a) is \(\sum_j a_j^2/(2N)\), since the reference counts are independent Poisson(N). The dependence of their law on k cancels in the linear cumulant. This also follows from §3 by dominated convergence after removing k². All needed right derivatives exist by domination by Poisson moments. For \(b=I{\bf1}\) and \(h_i=\sum_j I_{ij}^2\), the deterministic branch x near the free state has
\[
 x={\bf1}-kb+k^2(Ib+b^{\circ2}/2)+O(k^3).
\]
In the count equation of §2 the same expansion has the additional \(k^2 h/(2N)\). Thus
\[
 m-x=\tfrac{k^2}{2N}(5,2,5)+O(k^3),\qquad
 s-kIx=\tfrac{k^3}{2N}(12,10,12)+O(k^4).
\]
The initial sizes divided by k tend to (3,2,3). The shift changes their ratios for sufficiently small k>0. No three-dimensional spacetime, species count or matter assignment is inferred. A fixed finite set of periods alone cannot settle the existence of a smooth p.

## 5. The first correction at fixed contact strength

Changing k in §4 also changes the original mean geometry. To isolate fluctuations, keep k fixed and let N grow. Assume E has one global minimum x with positive definite Hessian \(H=\operatorname{diag}(1/x)+kI\). For example, \(k\max_i\sum_j I_{ij}<1\) suffices. A minimum exists by coercivity on the nonnegative orthant, has no zero coordinate by the entropy slope, and lies in the unit cube by stationarity. The displayed bound makes the Hessian strictly positive throughout the positive cube.

For **each fixed row** a,
\[
 NR_N(a)\longrightarrow r(a)=\tfrac{k^2}{2}aH^{-1}a^T,\qquad
 N(m-x)\longrightarrow H^{-1}(r(a_i))_i .
\]
Here is the saddle justification. For \(y=n/N\) the weights before division are bounded by \(\exp[-NE(y)+k d\cdot y/2]\) using \(n!\ge(n/e)^n\). Outside a large fixed box E grows faster than any linear function, so after factoring out \(\exp[-NE(x)]\) the tail there is exponentially small even with any fixed polynomial moment (bound by \(\exp[-N-\sum n_i]\) on enlarging the box). Inside the box outside a small ball the minimum has a positive gap, with only polynomially many terms. In the ball all coordinates stay positive. Stirling gives the prefactor \((2\pi N)^{-D/2}\prod y_i^{-1/2}\) times \(e^{k d\cdot y/2}\) up to uniform relative \(O(1/N)\), D the number of types. In \(v=\sqrt N(y-x)\) the mesh is \(1/\sqrt N\) with a possible translation. The rescaled weights are bounded by that mesh volume times a fixed Gaussian by positivity of H and converge after division by the mesh volume to a constant times \(e^{-v^THv/2}\). Riemann sums on compact sets and the Gaussian bound give the same limit with all fixed polynomial moments. Tilting by \(e^{-tk a\cdot y}\), \(0\le t\le1\), changes only a common factor at x, uniformly. Thus the limiting covariance of v is \(H^{-1}\) also under those tilts. Section 3 now gives r. Since \(m\to x\) and \(\log m+kIm=R_N\) componentwise, the inverse function theorem at x gives the second limit.

This derives the first return from the same Hessian that governs stability. The limit does not commute by assumption with increasing the catalogue. At a zero mode or competing minima this argument does not apply.

## 6. Even primitive histories test locality

Take a **closed** hyperbolic surface. A geodesic current here is a positive measure on geodesics, not a gauge current. Write \(i(c,\mu)\) for its intersection with a closed geodesic c. Use the usual correspondence with flip-invariant flow measures, weak convergence, continuity of intersection and density of positive multiples of single closed curves. See Erlandsson and Mondello [§1.1, Remark 2.7 and Theorem 2.17](https://arxiv.org/pdf/1807.02144), and Bonahon [§4.3](https://dornsife.usc.edu/francis-bonahon/wp-content/uploads/sites/205/2023/06/Bouquin.pdf#page=82). Flow boxes give the same weak topology by taking the product of transverse measure with flow time. A continuous scalar period is a continuous linear functional on currents, by integration on the compact unit tangent bundle.

**Approximation.** For every primitive c there exist primitive \(c_j\) and \(t_j\downarrow0\) with \(t_j c_j\to c\). Indeed the length-normalized ray of c is not isolated in the space of normalized currents, as one sees by adding a small multiple of another ray and renormalizing. By density approximate by distinct closed rays approaching it, and absorb powers into the weights. There are finitely many primitive geodesics up to any length bound (conjugate an axis to hit a compact fundamental set and use proper discontinuity). Thus their lengths tend to infinity. Take \(t_j=\ell(c)/\ell(c_j)\), passing to a subsequence. This uses only primitives, without prescribing any weight for powers.

**Exact test.** Let μ be a random positive current with finite mean current, so the mean period is finite and continuous. Set \(X_c=i(c,\mu)\) including the contact scale, \(F(c)=-\log E e^{-X_c}\), \(R(c)=E X_c-F(c)\). If R agreed on all primitive orbits with any continuous homogeneous degree-one functional, so would F. For any \(b>\operatorname{ess\,inf}X_c\), continuity for each μ gives
\[
 \liminf_j \Pr(t_j X_{c_j}<b)\ge\Pr(X_c<b)>0 .
\]
Consequently \(t_jF(c_j)\le b-t_j\log\Pr(t_j X_{c_j}<b)\) eventually. Taking limits yields \(F(c)\le\operatorname{ess\,inf}X_c\). The reverse inequality always holds, strictly unless \(X_c\) is constant almost surely. Hence R vanishes on every primitive. One random period rules out a continuous scalar representation of the entire correction. Finite catalogues fit by taking \(\mu=(k/N)\sum n_j c_j\) and asking about all test paths through that **same** crowd. Only asking about the occupied finite list is a weaker question.

**First-order test.** The first nonzero fluctuation coefficient of §4 or §5 is a continuous quadratic functional of the crossing row of a probe. For any such functional Q, if \(Q(c_j)=\int_{c_j}p\) for all primitive orbits, then
\[
 Q(c)=\lim t_j^2 Q(c_j)=\lim t_j\int_{t_j c_j}p=0 .
\]
The same argument covers any continuous covariance quadratic form on currents. For finite lists it applies whenever the probe has a nonzero crossing row. In §5 take the derivative coefficient at each fixed probe **before** the sequence, so no uniform asymptotic in its length is used. The geometry correction \(kI(m-x)\) itself is linear on probes. Moving such a term to the other side cannot remove this quadratic obstruction.

This is a test of equality of log weights, not of equality after a projection onto fewer observables. Passing the period test would still not prove that a metric solves the full equations. The exact argument alone would not imply the coefficient argument. E.g. choose the zero current except with probability ε² when the current is the hyperbolic length current divided by ε. Then \(R(c)=\epsilon\ell(c)+O(\epsilon^2)\) at fixed c. It has a scalar first coefficient and a nonadditive exact correction. This is a deliberately supplied singular law, not the finite Gibbs limit.

## 7. Removing the list and what remains

At fixed positive contact cost and equal positive activity, do not silently use this integer law on all primitive histories on a closed surface. Every singleton has the same positive bare weight, so the finite-configuration normalizer diverges. Even a law on infinite configurations satisfying the one-copy insertion ratios and finite total crossings against each test curve is impossible here. Choose finitely many simple test curves filling the surface so every closed geodesic meets at least one transversely (a pants decomposition with transversals suffices). Finite integer sums against all those tests imply finitely many copies almost surely. This is a countable configuration space. Some atom has positive mass, deletion gives positive empty mass and insertion forces equal positive mass on every singleton, a contradiction. The decreasing-coupling, rescaled current limit of B2107 is a different question.

**Outcome.** One supplied equilibrium gives a closed count-to-size-to-count feedback and a precise source on the record of a path. It does not supply the nonzero point function required by B2110 via equality on all primitive histories. To weaken the requirement one must show independently which part of a change of weight the crossing response actually sees. No obstruction to a scalar **projection**, a different local dynamics, the modular cusp, the charged matter field or spacetime follows here. A contact strength, statistics, list or limiting prescription, and the step from an induced size to a metric all remain visible. Zero of nineteen.
