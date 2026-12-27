# A local return from the fluctuations of the geometry

2026-12-27, physical seat, proposed construction and proof for independent review. Data-free. Zero of nineteen. Main at 8eaa10216. No reliance on Q0281 or another unreviewed card.

**Question.** B2110 knows what to do with a small scalar p on a closed surface once someone gives it one. Can fluctuations of the scalar response itself generate p, with no prescribed profile, mode or starting bump? Here is a conditional answer. The continuation to the actual folded surface and its open end is in END.md.

**Reading limit.** The action below is a proposed rule. Its source is derived by variation. Neither the two moves nor the response evaluated at one metric fix the action. There is an explicit test of that distinction in §5. No use of the charged current on a three-dimensional end is made.

## 1. Why this particular trace

Finite motivation first. Take crossing matrix I, positive counts x, D=diag(x) and the B2111 Hessian H=D⁻¹+kI>0. Normalize by the counting part, so D^(1/2) H D^(1/2) = 1+T with T=k√D I√D. Consider the change in log Gaussian volume, subtracting the term linear in T,
\[
 F(T)=\tfrac12\operatorname{Tr}[T-\log(1+T)].
\]
For finite dimension this is also the relative entropy of the centred Gaussian of covariance 1 against the one of covariance (1+T)⁻¹, by integrating the log density ratio. Choosing the reverse order would change it. For simple types with zero diagonal the linear trace is zero. For other types removing it is a choice.

Let B=T²(1+T)⁻¹. Under log-count increments f, δT=(fT+Tf)/2, with f diagonal. Then
\[
 \delta F=\tfrac12\operatorname{Tr}(fB),\qquad
 \frac{\partial F}{\partial x_i}=\frac{B_{ii}}{2x_i}
       =\tfrac{k^2}{2}(IH^{-1}I)_{ii}.
\]
Indeed, differentiating trace log gives the trace against (1+T)⁻¹, then use cyclicity and H⁻¹=√D(1+T)⁻¹√D. This identity needs no statistical asymptotic. It gives a reason to try the same trace on the scalar part of B2109, where the negative of the return is 2/L at positive Laplace eigenvalue L. It does not identify these two spaces of variations.

## 2. Definition on a surface

Take a connected surface with reference metric g₀ of curvature −1. On one scalar sector fix the Dirichlet or Neumann walls of its reflection character. Use the energy form domain (Friedrichs realization, free on Neumann walls), no wall at infinity. Let \(g=e^{2u}g_0,\ w=e^{2u}\) with real bounded u. Use \(L_g=-\Delta_g\) positive, and suppose first that it has no kernel and a positive lower bound. Assume \(G=L_0^{-1}\) has L² kernel rows \(h_x=G(x,\cdot)\) with uniformly bounded norms and finite area. These properties are proved for the three nontrivial characters in END.md.

In two dimensions the Dirichlet integral is unchanged by a conformal factor. In the fixed space \(L^2(dA_0)\), the inverse at g is therefore represented by \(S=e^u G e^u\), using the unitary transport \(f\mapsto e^u f\) from \(L^2(dA_g)\). Choose T=2S. F is finite. For t≥0 one has \(0\le t-\log(1+t)\le t^2/2\), and S is Hilbert–Schmidt. Use the combined trace, never the two potentially divergent traces separately.

The derivative in log length v is
\[
 \delta F=\operatorname{Tr}(vB)=\int v(x) q_u(x)\,dA_g(x),\qquad
 q_u(x)=4\langle h_x,(e^{-2u}+2G)^{-1}h_x\rangle_{0}.
\]
In fact δT=vT+Tv. One justification of the derivative is to compress G to finite spectral rank, transport that compression by the same multiplier, then pass to the limit. The function inside the trace equals \(\int_0^1 s T^2(1+sT)^{-1}ds\); Hilbert–Schmidt convergence gives trace norm convergence of the squares, and norm convergence of the resolvents. The derivative formula in finite dimension extends to finite rank by differentiating the nonzero eigenvalue matrix (or its Gram matrix). The derivatives converge locally uniformly along bounded lines by the same ideal bounds, giving the asserted derivative. The row formula follows from B=4S(1+2S)⁻¹S, cancelling the outer w against the area measure. In the instantaneous normalized eigenbasis this reads
\[
 q_u(x)=\sum_{\lambda>0}\frac{4|\phi_\lambda(x)|^2}{\lambda(\lambda+2)}
\]
with full multiplicities. The row formula defines the diagonal without a cutoff or a choice inside any eigenspace.

For several independent real sectors sum their q and F once each. A complex or repeated field changes the multiplicity. The function q is local as a density in a variation. Its value depends on the global spectrum. In particular it is not a pointwise function of curvature.

For \(C=e^{-2u}+2G\) the derivative is
\[
 Dq_u[v](x)=8\langle C^{-1}h_x,e^{-2u}v C^{-1}h_x\rangle_0 .
\]
This is a positive map on nonnegative functions, and \(Dq_u[1]\le 2q_u\) because \(C\ge e^{-2u}\). The inverse and these derivatives exist in operator norm on bounded u balls, giving smooth dependence in L∞ by the uniform row estimate.

## 3. The coupled problem

Postulate, in a fixed conformal class, with the triangle area convention of END.md,
\[
 {\cal A}(u)=\tfrac12\int (|\nabla_0 u|^2+e^{2u}-1-2u)\,dA_0
              -\epsilon\sum F(2S_u).
\]
Take u in \(H^1\cap L^\infty\) with the ordinary scalar reflection (Neumann), and variations there. The first term has the restoring operator of B2110 at zero. Its nonlinear completion, the relative sign and the coefficient ε are supplied. This is a static scalar variational system. Its fluctuations are represented by a relative spectral functional. There are no physical particles or time coordinate in the definition.

The exact stationary equation is
\[
 L_0u+w-1=\epsilon w q_u,\qquad K_g=-1+\epsilon q_u.
\]
The curvature formula uses \(K_g=w^{-1}(-1+L_0u)\). Thus **the candidate in B2110 units is \(p=q_0/2\)** at first order, with the scalar source recomputed at g in the full equation. The matching is of the linearized differential equation only. B2110 does not prove the crossing rule on this noncompact surface, or its extension beyond first order. Integration gives \(A_g-A_0=\epsilon\int q_u\,dA_g\) by testing with 1, a permitted finite-energy function. The sign and mean are thereby checkable.

## 4. The closed-surface control

On a smooth **closed** hyperbolic surface let G now be the reduced inverse off constants. In the transported space the reduced inverse for g is \(S=Q e^u G e^u Q\), Q orthogonal projection off \(e^u\). This follows by first enforcing the g-mean-zero solvability condition and finally fixing the g-mean of the solution. The trace derivative is still \(\operatorname{Tr}(vB)\). Indeed \(Q'=-Qv(1-Q)-(1-Q)vQ\); compressing S' to Q gives \(Q(vS+Sv)Q\) and the differentiated trace function vanishes on the kernel. Omitting the projection or adding its artificial lifted eigenvalue to q would be wrong.

For completeness, the row evaluation of G is bounded into \(C^\alpha\), \(0<\alpha<1\), by the elliptic \(L^2\to H^2\) estimate and two-dimensional Sobolev embedding. The Riesz rows are therefore Hölder in L². After transport, factors \(e^{u(x)}\) on the outside of the two rows cancel w in the diagonal. More explicitly the row of S divided by \(e^{u(x)}\) is the row of \(G e^u Q\) minus its w-weighted spatial mean. Thus q is a smooth map of bounded u into bounded functions with local Hölder control. The bounded inverse of \(L_0+2\) and the implicit function theorem applied to
\[
 u=(L_0+2)^{-1}\{\epsilon wq_u-(w-1-2u)\}
\]
give a unique small branch near ε=0. Bounded solutions have local elliptic regularity. This handles the scalar constant by varying the area. Conformal class and shape directions are held fixed.

The full sum on closed surfaces need not be spatially flat. Fix genus and pinch one nonseparating pants curve to length l, holding all other pants lengths at one. A different simple geodesic either is a pants curve or crosses a collar of uniformly positive width. Every separating multicurve therefore has total length bounded below. The first positive eigenvalue stays bounded below by [Wu and Xue, theorem 1, collar lemma 2](https://arxiv.org/pdf/2103.12302). At the centre of a fixed-length collar the injectivity radius is uniformly positive. The local elliptic estimate and global gap bound the inverse row there uniformly. In contrast, in the thin collar take a smooth function b of signed distance only, equal to one on the core and zero beyond distance one. The area element is \(l\cosh r\,dr\,d\theta\) for period-one θ. Its mean is O(l), and its squared Laplacian norm plus twice its Dirichlet integral is O(l). The spectral Cauchy inequality
\[
 q_0(x)\ \ge\ \frac{4|b(x)-\bar b|^2}{\|L_0b\|_2^2+2\|\nabla b\|_2^2}
\]
follows by expansion off constants. Hence the diagonal grows at least like 1/l there. This example uses no singled-out eigenfunction. It is independent of the end proof.

## 5. Two ways to catch a false derivation

**Restricting first changes the source.** Take two types and normalized T with zero diagonal and off-diagonal 1/2. For a common log-count increment the full derivative is \(\tfrac12((1/2)^2/(1+1/2)+(1/2)^2/(1-1/2))=1/3\). Projecting first onto the symmetric mode gives 1/12. Both have the same symmetric linear return. Applying the same inverse 1+T screening on the symmetric part preserves the ratio. More explicitly, apply \((1+T)^{-1}\) to the two diagonal source vectors, then sum their entries. The values are 2/9 and 1/18. This discrepancy is visible even at the level of a symmetric measurement. Shape directions, which would make 1+T singular, require separate treatment. No limiting equivalence of the two calculations is presumed.

**The unperturbed spectrum does not prescribe its derivative.** Use the same functional at the metric \(g'=e^{2a(K_g+1)}g\), on smooth compactly supported variations, with fixed a. At every curvature −1 reference metric this gives exactly the same operator. At that metric the source against v becomes
\[
 \int q_0\,\{v+a(L_0+2)v\}\,dA_0 .
\]
For the nonconstant positive integrable q on the closed control this is not merely a change of units if a≠0. Proportionality would force q to be a single Laplace eigenfunction, and its mean forces the constant eigenspace. This is a rival first variation, with no claim that the modified action has the same nonlinear existence theorem.

**What would earn the choice.** Derive which variations of history populations represent a conformal change of place, and push the full quadratic fluctuation measure, its zero directions and the measuring operators through that map. Show that integrating the other modes out gives exactly this functional or determine the extra terms. Projecting first is an explicit extra postulate. Neither a successful scalar branch nor its normalization earns it.
