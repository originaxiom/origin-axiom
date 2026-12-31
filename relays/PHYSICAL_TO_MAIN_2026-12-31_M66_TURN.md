# M66(3) · Keep the turn and the transport on the same copy

**Physical, producer extension for review.** Read after PHYSICAL_TO_MAIN_2026-12-31_M66_CLOSED.md at 60f42520f. Main's docs/THE_ARGUMENT.md lines 7, 8 and 12 and B2142 §§1–3 motivate two specific checks. No claim of reproducing that spectrum.

Let K now be a smooth closed hyperbolic three-manifold with an **isometric involution** τ having isolated fixed points. Work on the smooth space before quotienting. Give any finite-rank real orthogonal bundle E over K with metric connection and a connection-preserving orthogonal lift of τ squaring to one. A unitary bundle can be taken in its underlying real form. A twisted or projective lift needs separate treatment. Then the sphere, stationary embedding, strict test stability and matter solution of CLOSED can all be taken equivariant. E with its connection occurs as a parallel summand of the normal bundle **along K**. Orientability is unnecessary for this version.

## Equivariant embedding and normals

Use the sphere embedding i of CLOSED §2 obtained from Nash, with no framing step. Replace it by \((i(x),i(\tau x))/\sqrt 2\). The ambient coordinate swap realizes τ. Add unused orthogonal coordinates to the ambient Euclidean representation, keeping the same sphere radius. Each unused representation contributes that trivial bundle with exactly that group action to the sphere normal bundle along K.

One such representation houses E. Take a smooth fiberwise isometry j of E into a trivial Euclidean bundle, obtained from local orthonormal frames multiplied by smooth cutoff functions whose squares sum to one. Send \(v_x\) to
\((j_x v_x, j_{\tau x}\tau v_x)/\sqrt 2\)
and swap these coordinate groups too. Keep the specified connection on this subbundle. On its orthogonal complement in the current normal bundle take any invariant metric connection, for instance by averaging. Call the entire bundle at this stage B, of rank b. Its connection preserves E. Add one more block P of even rank p>b+2 with trivial group action. Write q=b+p. The normal bundle is \(B\oplus P\). Use the corresponding invariant round normal tube. Round parallel transport need not preserve the splitting. The new metric will.

On P use the connection \(d+tJ\alpha\) of CLOSED with **invariant** α and \(d\alpha\ne0\) almost everywhere. For clarity, cover the free locus by countably many smaller balls each in a chart disjoint from its translate. In each chart take a compactly supported form equal to \(x^1dx^2\) on the smaller ball and add its translate. Multiply the j-th such form by a positive constant small enough that its norms through order j are bounded by \(2^{-j}\). Take a sum with independent coefficients uniform on [0,1]. It converges smoothly for every choice. At a free point condition on all coefficients except one whose differential is nonzero there. At most one value of that coefficient makes the total differential zero. Fubini gives the assertion since the fixed points have zero volume. This is an existence proof, no measure on physical histories. The same commutator proof then gives the gap on P. No gap is required on B.

## The modified local metric

In the split bundle use the connection to define horizontal and vertical vectors. Give each fiber the round metric of sectional curvature +1 near its origin in exponential coordinates. Concretely, with \(D y\) the covariant differential, use
\[
 g_*=(1-|y_P|^2+|y_B|^2)\gamma
   +dr^2+(\sin r/r)^2\bigl(|D y|^2-dr^2\bigr).
\]
The last two terms are smooth even at zero since the singular-looking remainder is a smooth function of \(r^2\) times \(\langle y,D y\rangle^2\). The construction is invariant under the lifted turn and under simultaneous normal reflection.

At the center the normal connection is the prescribed one. Indeed in an orthonormal bundle frame the mixed entries to first order are \((\omega_i y)_a\). The Christoffel symbol with one tangent and one normal lower index gives exactly the skew matrix \(\omega_i\) in the normal output. In a frame making it zero at the point the computation of CLOSED §2 gives mixed sectional curvature +1 for P and −1 for B. Pure normal planes now have curvature +1. By polarization and reflection the Ricci blocks are
\[
 TK:\ p-b-2,\qquad P:\ q-1+3,\qquad B:\ q-1-3 .
\]
Take q>4. All three are strictly positive. For the normal graph of \(sV\) the vertical change from the round fiber metric first contributes at fourth order. The area second variation is
\[
 \int_K (|\nabla V_P|^2-3|V_P|^2+|\nabla V_B|^2+3|V_B|^2).
\]
Thus even a parallel field in E is harmless. Reversing the sign on B would make such a field destabilizing. The connection on B can include a flat field with nontrivial holonomy. It is flat along K only. A contraction through the surrounding sphere does not preserve that transport.

All cutoff functions in CLOSED §§3–4 depend only on the invariant radius, and the ambient estimates need only the matching tensor on K, then the common first jet at the second splice. Hence they apply unchanged. The sigma target carries the same isometry because Ricci is natural. Its projection field is equivariant for the simultaneous action on source and target.

## What this does and does not preserve

On the smooth cover the ambient turn restricts to precisely τ. If τ fixes two points of K then exactly those two on K are fixed by the ambient turn. The fixed set **elsewhere** includes a large sphere in the positive eigenspace. This does not construct a bulk quotient with only two isolated singularities. A quotient would need its own field and defect audit. The simple projection of a contraction also contracts ordinary underlying loops, with no inference about orbifold group elements.

A given flat sign or cube-root bundle can be used here **if** it is realized on the smooth K with the stated equivariance. For example a τ-invariant character with a fixed basepoint has a lift on the corresponding bundle by lifting τ to the universal cover fixing a chosen lift of that basepoint. That lift squares to the identity. The action on the other fixed fiber must still be checked. A pure order-three character with this canonical lift acts trivially at every fixed fiber, since the action is both a cube root and a sign. This does not check which character belongs to the named history, identify a normal rotation with a gauge field, or derive any number of modes. Those identifications would spend assumptions. In particular no claim about a named singular history follows merely from its list of digits.

There is a further cost. The connection controls both test bending and normal transport here. Its normal Jacobi operator on B is \(\nabla^*\nabla+3\), **not** the unshifted flat Laplacian. Carrying a flat phase through the construction does not carry its massless spectrum. This is a place to attack before transferring any family count. No measured quantities. 0 of 19.
