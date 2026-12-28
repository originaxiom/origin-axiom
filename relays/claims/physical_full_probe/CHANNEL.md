# The open channel from the complete interaction

Producer calculation, 2026-12-28. Read with HISTORIES.md. Every estimate is at one arbitrary global minimum of the stated infinite problem with k fixed. Both odd and even histories contribute. We work over the reals, complexifying in the Fourier calculation. The surface appears as a measuring space. No assumption that the equilibrium costs equal all its geodesic lengths.

## 1. Putting a mark on a run

Write \(N_n=R_n-R_{n+1}\) and \(d_n=\sum x_c N_n(c)\). For any fixed p and j the sum against \(x_c m(c)^p\) of the number of *ordered distinct positions* carrying prescribed digits \(a_1,\ldots,a_j\) is at most
\[
 C_{p,j}\prod_i d_{a_i}.
\]
Indeed overcount by ordered lists with marked positions. Cut them into single marked digits and intervening blocks. Each cut costs at most the constant in HISTORIES §3. Each single weight is bounded by its d, and the ordered block sums decay exponentially with length. The permutations of the marks and all polynomial length factors are harmless. This also holds for ordered lists weighted by w, including the empty list of weight one. Coincident indices on one position are **excluded** from this bound.

Use the map from digit space to history space, both with counting norm,
\[
 W_{cn}=\sqrt{x_c}N_n(c)/\sqrt{d_n}.
\]
The same-position part of \(W^*W\) is 1. The rest is bounded entrywise by \(C\sqrt{d_a d_b}\), hence Hilbert–Schmidt. In particular W is bounded.

## 2. Which operator escapes

In normalized variations \(\delta x/\sqrt{x}\) the Hessian is \(1+T\), where
\[
 T_{cd}=k\sqrt{x_c x_d}I(c,d),\qquad
 T=W D W^*+E,\qquad D_{ab}=2k\sqrt{d_a d_b}\min(a,b).
\]
Here \(E_{cd}=-k\sqrt{x_c x_d}\,L(c,d)\), with \(L=2K-I\) between 0 and \(m(c)m(d)\), is Hilbert–Schmidt. By HISTORIES §4, D is \(2/\max(a,b)\) multiplied on both sides by the bounded diagonal \(a\sqrt{k d_a}\to1\). The unmultiplied matrix is bounded by the weighted row test with weight \(a^{-1/2}\) (split the sum at a). Hence the multipliers change it by a compact operator. D is positive by the min Gram formula.

It follows that T is bounded self-adjoint and \(1+T\ge0\) by variations with finite support. Its kernel is finite dimensional and zero if present is isolated, since it is a compact perturbation of an operator bounded below by one. Let M invert \(1+T\) on the orthogonal complement of the kernel and vanish on the kernel. Write \(\Pi\) for the kernel projection. No gap uniform in the state is required. This is a projected linear response. For an actual differentiable minimum under log-activity increments b the first equation would be \((1+T)(\delta x/\sqrt{x})=\sqrt{x}b\). A kernel would require compatibility and choice of a tangent. We do not assert that nonlinear continuation.

There is an infinite fluctuation square already on histories. Indeed \(I^2\ge K^2\ge\sum_h(2h-1)R_h(c)R_h(d)\) by summing the individual squared minima. Thus \(\sum T_{cd}^2\ge k^2\sum_h(2h-1)b_h^2=\infty\). The finite-dimensional kernel cannot account for it.

For a function g on the full log line put
\[
 (U_H g)_n=\int_n^{n+1}t^{-1/2}g(\log(t/H))\,dt,\qquad V_H=W U_H .
\]
Cell averaging is contractive, asymptotically isometric and weakly escaping as \(H\to\infty\). Prove these last two facts first on smooth compact tests (squared error of cell means bounded by integrated squared derivative, support going to infinity), then by density. The same conclusions except exact contractivity hold for \(V_H\) by §1. In the following, \(\simeq\) denotes norm difference tending to zero for each fixed input.

The kernel \(2/\max(t,s)\) on \([1,\infty)^2\) differs from its lower-cell-endpoint kernel by a Hilbert–Schmidt error, bounded on cell a,b by \(2/\max(a,b)^2\). With \(t=H e^r\) and unitary weight \(\sqrt t\), the continuous operator is the compression to \(r\ge-\log H\) of convolution by \(2e^{-|r|/2}\), denoted \(\mathcal K\). Compressions converge strongly on each fixed input. Compact errors vanish on weakly escaping sequences. Hence
\[
 D U_H g\simeq U_H\mathcal K g,\quad
 T V_H g\simeq V_H\mathcal K g,\quad
 M V_H g\simeq V_H\mathcal M g,\quad
 \mathcal M=(1+\mathcal K)^{-1}=1-\tfrac23 e^{-3|r|/2}*.
\]
The middle step uses \(W^*W=1+\text{compact}\). The inverse step applies M to the preceding relation for \(\mathcal M g\), using \(\Pi V_H\mathcal M g\to0\). The Fourier multipliers are \(2/\lambda\) and \(\lambda/(\lambda+2)\), \(\lambda=\xi^2+1/4\). This is the radial operator of the free scalar since \(-y^2\partial_y^2\) on \(dy/(2y^2)\) conjugates to \(-\partial_r^2+1/4\) under \(r=\log(2y/H)\), \(f=\sqrt{2y}\,g\). This identifies the escaping channel, without asserting equivalence on the compact core.

## 3. Transport of an actual measurement

In the folded triangle of B2124 use the upper end \(y>1\) of width \(1/2\). Measure \(P_c f=\int_c f\,ds\) with multiplicity in the reference metric. For a fixed smooth compactly supported real function φ take
\[
 f_H=\sqrt{2y}\,\phi(\log(2y/H)),\qquad b^H=P f_H/\sqrt H.
\]
For large H the test is entirely upstairs in the end and has area L² norm \(\|\phi\|_2\).

Here are details on the coding used in this measurement. In the frame of a digit n the axis endpoints are \(-[0;\text{preceding digits backwards}]\) and \(n+[0;\text{following digits}]\) with periodic continuation. This follows by iterating \(x\mapsto a+1/x\) forwards along the tail, and backwards on the negative endpoint. Its Euclidean radius h satisfies \(2h=n+\theta+\theta'\) with both fractions in (0,1). Each digit accounts for one possible high arc. In the Farey fan at infinity the line crosses verticals 0 through n in order between the two bounding semicircles of diameter one. These n successive triangle turns share the vertex infinity. Moving to the next fan by translation and reciprocal resets the endpoint pair by the digit rule. The parts above height one are inside this fan. Distinct rational translates of the open horoball have disjoint interiors (a nonvertical translate has top height \(1/c^2\) for lower-left entry c). When an axis enters this horoball its full endpoint span is greater than two. Translate the negative-side endpoint into (−1,0) to put it in the digit frame, choosing the direction by reflection if needed. Assign by the verticals crossed by the *full* axis in the fan, even if the short arc above one misses every vertical. This counts each visit once. Reflection into the half strip preserves arc length. An odd period closes by reflection, with one traversal, as in the normalized lift. For background on this cutting sequence see [the continued fraction description, §§4–5](https://arxiv.org/pdf/2001.06073). Only the high part of an arc is used.

Along both halves of an arc \(ds=|dy|/(y\sqrt{1-y^2/h^2})\) on each half. Thus one digit contributes \(\sqrt{2h}\,A\phi(\log(2h/H))\) to \(P_c f_H\), with
\[
 A\phi(r)=2\int_0^\infty \frac{e^{-t/2}}{\sqrt{1-e^{-2t}}}\phi(r-t)\,dt .
\]
This integrable convolution is a genuine extra map. It cannot simply be replaced by identity. In particular
\[
 \sqrt{kx}\,P f_H\simeq V_H A\phi,\qquad
 M\sqrt{kx}\,P f_H\simeq V_H\mathcal M A\phi.
\]
Indeed \(A\phi\) and its first derivative vanish on a left half-line and are \(O(e^{-r/2})\) at the right. Replacing 2h by n costs \(O(n^{-1/2})\) on digits above a fixed multiple of H and zero below, adjusting that multiple downwards. The squared population error is bounded by \(C\sum d_n\,\mathrm{error}_n^2\) by the marked bound with one extra m. Sampling the cell integral at n costs \(O(n^{-3/2})\) there in digit space. Finally \(n\sqrt{k d_n}\to1\) uniformly on the escaping support. This proves the first assertion and §2 the second. In particular the measured bilinear form on two probes tends, after multiplication by k, to \(\langle A\psi,\mathcal M A\phi\rangle\). The induced size part is transported with \(1-\mathcal M\), which commutes with A.

The mean path measure \(\rho=\sum x_c ds_c\) is finite. The length is bounded by a constant times \(\sum_{a\in c}\log(a+1)\) by the product matrices and the logarithm of their expanding eigenvalue. The measure is singular, supported on countably many curves. Yet
\[
 \rho(y>Y)\sim\pi/(2kY)
\]
since each high arc gives \(2\operatorname{arcosh}(h/Y)\) above Y or zero below. Squeeze 2h between n and n+2, use \(d_n\sim1/(kn^2)\), and integrate \(\int_1^\infty\operatorname{arcosh}(v)\,dv/v^2=\pi/2\) by parts. This recovers a mean tail ratio \(\pi/k\) to area without assigning a smooth point density.

## 4. What produces the coefficient

For a finite positive Hessian the first variation of \(\tfrac12\operatorname{Tr}[T-\log(1+T)]\) under changes u of log population is \(\tfrac12\sum_c (TMT)_{cc}u_c\). Indeed \(\delta T=(uT+Tu)/2\) with u diagonal, and differentiation of the log determinant gives the trace against M. On the infinite catalogue **define** \(B=TMT\). We will test its full diagonal response. B is positive and has infinite trace by §2, since M is bounded below off the finite kernel. There is no claim here that a finite determinant exists, nor that the integer ensemble has this expansion at infinite catalogue size.

For a history c and its coordinate vector \(e_c\),
\[
 T e_c/\sqrt{x_c}=\sum_{a\in c}W v_a+\epsilon_c,\quad
 v_a(n)=2k\sqrt{d_n}\min(a,n),\quad \|\epsilon_c\|\le C m(c).
\]
We have \(\|v_a\|\le C\sqrt a\) and \(v_a/\sqrt a\simeq U_a(2\sqrt k\,e^{-|r|/2})\). For the latter, substitution gives the cell left endpoints times \(n\sqrt{k d_n}\). On \(n\in[\delta a,a/\delta]\) the factor tends uniformly to one and the cell error vanishes. Both outer squared tails cost \(O(\delta)\). Thus
\[
 D_0(a):=\langle Wv_a,M Wv_a\rangle,\qquad
 \frac{D_0(a)}a\longrightarrow k\int_{\mathbb R}\frac{4\,d\xi}{2\pi\,\lambda(\lambda+2)}
 =\frac{4k}{3}.
\]
The last integral uses \(2(1/\lambda-1/(\lambda+2))\). In particular
\[
 B_{cc}/x_c=\sum_{a\in c}D_0(a)+E_c,\quad
 |E_c|\le C\left(m^2+m\sum_i\sqrt{a_i}+\sum_{i\ne j}\sqrt{a_i a_j}\right).
\]
All terms on the right are summable against \(x_c m(c)^p\) for every fixed p by §1. The leading term is not. This distinction is what permits a full response with a specified order. See ORDER.md.
