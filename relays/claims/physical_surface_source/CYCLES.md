# Where the subtracted trace comes from, before taking a surface limit

Physical lane, 2026-12-27, supplementary producer derivation for review. Neither the shared-crossing submission nor the proposed surface action is assumed. This independently computes a term used as a candidate in both. Zero of nineteen.

## 1. Assumptions and statement

Take finitely many types with symmetric finite entrywise nonnegative repulsion matrix A (for crossings, kI), positive activities z_i and scaling N>0. Interactions cost A_ij/N **between distinct copies only**, including two copies of one type. Use
\[
 Z_N=\sum_{n\ge0}\left(\prod_i\frac{(Nz_i)^{n_i}}{n_i!}\right)
 \exp[-(n^T A n-\sum_i A_{ii} n_i)/(2N)].
\]
The counting law and scaling are inputs. Put \(a=\max A_{ij},\ z_*=\sum z_i\). In this note assume \(e a z_*<1\), sufficient and deliberately restrictive. With \(x_i=z_i\exp[-(Ax)_i]\), \(D=\mathrm{diag}(x),\ H=D^{-1}+A,\ T=\sqrt D A\sqrt D\), the expansion is
\[
 \log Z_N=N({\bf1}^T x+\tfrac12 x^T A x)
    +\tfrac12\operatorname{Tr}[T-\log(1+T)]+O(N^{-1}).
\]
The error is still \(O(N^{-1})\) under one log-activity derivative on compact subsets of this regime. Thus this particular trace, sign, factor of one half and subtraction are forced **within the stated statistics**. If each copy also pays \(A_{ii}/(2N)\) for itself, the constant term changes by \(-\operatorname{Tr} T/2\).

## 2. Why the expansion is controlled

Write y=1/N. Expand each pair factor as \(1+f_{ij}\) with \(f_{ij}=e^{-y A_{ij}}-1\). On m labelled vertices sum over types, with the product of z's. The factor \(N^m/m!\) gives the factorial law by multinomial counting. Splitting graphs into connected components and exponentiating gives the log as the sum over connected graphs. First regard this as a series in a common activity marker.

Here is the convergence argument, a fixed-edge-order version of the tree partition in [Procacci and Yuhjtman, §3, Lemma 1](https://arxiv.org/pdf/1508.07379). Order the edges strictly and greedily take each available edge joining two different components. Graphs producing tree t contain t and may independently include exactly the extra edges later than every edge on their path in t. Indeed an extra edge must have found its endpoints already joined, and adding any such edges does not change the greedy choices. Thus the connected sum times \(y^{1-m}\) equals the sum over trees of
\[
 \prod_{ij\in t}\left(-A_{ij}\int_0^1 e^{-s y A_{ij}}ds\right)
 \prod_{ij\ {\rm optional}} e^{-y A_{ij}}.
\]
Its absolute value per tree is at most \(a^{m-1}\). Two y derivatives cost at most \((m^2 a)^2\) more, and one log-activity derivative at most m. The \(m^{m-2}\) trees (by the labelled tree code), \(z_*^m\) from types and \(1/m!\) make every such series summable under the displayed hypothesis. The single vertex is counted once. The log identity now holds at marker one by convergence of the connected series and exponentiation, since the original partition series converges absolutely there. Hence \(y\log Z_{1/y}\) has a uniform first-order Taylor expansion with quadratic remainder as y decreases to zero, also after the stated derivative.

## 3. First two coefficients

At order zero only trees contribute, with edges −A. A rooted tree of type i is a root of weight z_i and an unordered set of rooted trees attached by edges. The exponential generating rule gives \(x_i=z_i e^{-(Ax)_i}\) since distributing the remaining labels yields the factorial denominators. This solution is positive by that equation and lies in \([0,z]\). The map on this box is contractive in the 1-norm with bound \(az_*\), so the solution is unique. A tree has one more vertex than edges. Subtracting the edge-marked from the vertex-marked count gives \(\sum x_i-(-x^TAx/2)\), including the reversal factor on the edge.

At order y there are only two possibilities.

* A tree edge takes the next term \(+A_{ij}^2/2\). Cutting that marked edge leaves two rooted trees, unordered, contributing \(\sum x_i A_{ij}^2 x_j/4=\operatorname{Tr}(T^2)/4\) with the sum over i,j. This is the length-two term despite the graph being simple.
* A connected simple graph with m edges on m vertices consists of one cycle of length r≥3 with rooted trees at its vertices. The oriented starting choices on the labelled cycle give divisor 2r. Summing the types yields \((-1)^r\operatorname{Tr}(T^r)/(2r)\).

There is **no cycle of length one**. Since \(\|T\|\le a\sum_i x_i<1\), these terms sum to the displayed trace. Charging self interactions instead is exactly the replacement \(z_i\mapsto z_i e^{-y A_{ii}/2}\). The derivative of the tree term with respect to log z_i is the rooted tree x_i. This proves the change claimed in §1.

## 4. Which variation a geometric probe sees

Apply a weak log-activity increment b. Then \(H\delta x=b\) and the trace derivative with respect to x_i is
\[
 r_i=\tfrac12(AH^{-1}A)_{ii}.
\]
Indeed \(\delta T=(vT+Tv)/2\) with \(v_i=\delta x_i/x_i\); the trace derivative is \(\tfrac12\operatorname{Tr}(v T^2(1+T)^{-1})\). Direct substitution gives r. Consequently the mean count per N is \(x+H^{-1}r/N+O(N^{-2})\). This checks the large-occupation coefficient by a different method on the weak subdomain. It does not certify a statement outside that subdomain or replace another reader.

For a matrix P of integrals of candidate scalar basis functions along the histories, the probe is b=Pf. The correction observed in those measurements is \(P^T H^{-1}r\). A compensating local driver \(Pp\) reproduces it for every f exactly when
\[
 (P^T H^{-1}P)p=P^T H^{-1}r.
\]
This is a consequence of the response and the measurement, with the same H in both places. H is positive by the norm bound on T. The equation is solvable and unique modulo ker P since the left matrix has that kernel and the right side is orthogonal to it. Equivalently it minimizes the squared residual in the inverse Hessian metric. For a finite catalogue of distinct primitive curves up to reversal, unrestricted smooth point tests separate all entries: each curve has a short arc free from the others and from its own transverse intersections. A bump about such an arc, normalized on that curve, produces one coordinate. Thus unrestricted tests leave no invisible residual in this finite model, but infinitely many smooth interpolants. A finite fit does not derive a point function on a continuum.

**What this changes.** The subtracted trace need not be introduced by taste at finite N's first subleading order. What is still supplied in the surface model is the replacement of the full interaction and the actual probe map by a scalar inverse Laplacian varied conformally. Equality of eigenvalues at one metric cannot justify that replacement. The smallness bound here is not uniform as a unit-activity list grows. The projected equation gives a test for an eventual limit, not permission to exchange limits or remove modes.

## 5. Checks and limits

Sealed at 0f22929ae. cycles.py compares connected graph enumeration through five labelled vertices with the rooted-series and matrix-cycle answer. It checks both distinct and self-charging conventions. COUNT_RUN.txt and COUNT_CONTROL.txt are the first outputs. The failing control inserts a forbidden length-one term. Main's topic sweep for Mayer expansion, tree.graph bound, unicyclic, Penrose tree, cluster expansion and connected graphs at 5e2e238dc gave zero of 1865 and zero register rows. The graph expansion itself is established mathematics. This note is outside the two earlier claim scopes and requests no change of their status.
