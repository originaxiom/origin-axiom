# Closing the proposed scalar response on the open triangle

2026-12-27. Producer proof pending independent review. Definitions in SOURCE.md §§2–3. No placement of a source lump, initial spectral truncation or end cap. No result from Q0281 is used.

## 1. Exact question and result

Use the triangle \(\Omega=\{0<x<1/2,\ x^2+y^2>1,\ y>0\}\) in the upper half plane with \(g_0=(dx^2+dy^2)/y^2\). All integrals and real mode counts are **on this triangle once**, including for an odd character. Squares of normalized odd fields are ordinary scalar densities. Take the ordinary Neumann form for the metric variable u. Use the stated reflection forms for the fluctuating fields and the energy domain at infinity, not a boundary at a finite height.

Let s denote the sign of an add and e that of exchange. On the vertical at zero the sign is se, on the vertical at 1/2 it is e, and on the circle it is e. Indeed inversion in the circle acts by exchange, reflection about zero by reversing a coordinate, and the last vertical reflection is the latter followed by translation. On the four characters given by products of determinant and parity on the three nonzero pairs modulo two, their signs are precisely those above. A minus is Dirichlet (D), a plus Neumann (N). This recovers B2124 §6. It does not identify a character with a particle.

| (s,e) | vertical walls, then arc | first horizontal frequency above y=1 | result for the proposed positive trace |
|---|---|---|---|
| (+,+) | N N N | 0 | infinite, even off the global constant |
| (+,−) | D D D | 2π | finite, unit coefficient proof |
| (−,−) | N D D | π | finite, unit coefficient proof |
| (−,+) | D N N | π | finite, small coefficient proof |

**Conditional theorem.** For either or both of the e=− sectors, once each, the action of SOURCE.md §3 has a stationary metric for every \(0<\epsilon\le 1\) with \(1\le e^{2u}\le2\), unique in this interval. The conformal second variation there is coercive. The metric has a complete end, finite area, strictly negative and nonconstant curvature, with \(K_g\to-1\) at infinity. The field spectrum entering the source is that of this same changed metric. For any finite nonempty collection of the three nontrivial sectors with fixed positive multiplicities the assertion holds for sufficiently small positive ε. Adding the trivial sector with positive weight makes the **unsubtracted diagonal q** have infinite mass and precludes a bounded conformal solution to that local equation. No result on cancellations with signed traces or renormalized relative end terms.

## 2. A bound without truncating the spectrum

First take e=−. Both sectors have Dirichlet arc. Extend comparison to the Euclidean strip \(0<x<1/2,\ -\infty<y<\infty\) with the same vertical conditions. This extension is for the Green kernel of the two-dimensional Dirichlet energy only. Horizontal Poincaré on the strip after extension by zero through the arc gives a positive spectral gap on Ω since \(y^{-2}\le4/3\) there.

The inverse G of the positive hyperbolic Laplacian has the Euclidean Green kernel **relative to hyperbolic area**: solving \(L_0 b=f\) amounts to solving \(-\Delta_{\rm E} b=y^{-2}f\). Positivity and the Dirichlet comparison principle give \(0\le G_\Omega\le G_{\rm strip}\) on Ω. For instance solve first on bounded domains cut off with Dirichlet ends, compare nonnegative compactly supported data to the full strip solution using the positive part of the difference, and take the increasing domain limit. Coercivity and density of end cutoffs in the form norm identify that limit with this inverse. No horizontal reflection factor is inserted.

The strip inverse separates in normalized real transverse functions \(\psi_n\), each bounded by 2. The frequencies are \(\omega_n=n\pi\), positive even n for DD (sines), positive odd n for ND (cosines). The longitudinal kernel is \(e^{-\omega_n|y-t|}/(2\omega_n)\), by the unit derivative jump. Its squared norm in t is \(1/(4\omega_n^3)\). By transverse orthogonality, for the rows \(h_z\) of the two actual inverses at the same point z,
\[
 \sum_{e=-}\|h_z\|^2_{L^2(dA_0)}
 \le \frac43 \sum_{n\ge1}\frac{4}{4(n\pi)^3}
 =\frac{4\zeta(3)}{3\pi^3}<\frac5{81}.
\]
Here \(\zeta(3)<1+1/8+\int_2^\infty t^{-3}dt=5/4\) and \(\pi>3\). The rows tend uniformly to zero in norm up the end: in the portion \(t\ge y/2\) replace 4/3 by \(4/y^2\), and in the remainder use exponential decay over at least y/2. This is a bound for every mode at once including the tail. Finite area now gives Hilbert–Schmidt inverses. The positive trace in SOURCE.md is finite.

For the third, DNN, sector at least one vertical is D but zero extension across its N arc is unavailable. The following suffices. Above y=2 horizontal Poincaré bounds the L² norm by the energy. On the compact part the positive-length D edge gives the corresponding bound by compactness. On the compact region through y=3 the inverse maps L² to bounded continuous functions by local H² estimates, using odd/even reflection at walls and the finite unfolding at corners (angles π/2 and π/3 with consistent characters). Above y=2 subtract the solution with zero data at y=2 and the same forcing. Its rows obey the same straight-strip estimate as before, now for DN. The remainder is harmonic, with L² trace at y=2 bounded by a constant times the forcing norm. Its transverse series has only the decaying factors \(e^{-\omega_n(y-2)}\) by finite energy and \(\omega_n\ge\pi\). Cauchy–Schwarz gives uniform decay for \(y\ge3\). This proves a bounded, vanishing row norm, with no explicit small constant claimed.

## 3. The source changes with the metric

Put \(W=2,\ U=\frac12\log W,\ C=4\). For \(0\le u\le U\), \(0<\epsilon\le1\), either or both e=− channels give by SOURCE.md
\[
 0\le \epsilon q_u\le4 W\sum\|h_z\|^2<40/81,\qquad
 0\le Dq_u[1]\le 2q_u.
\]
The bound on q uses \(e^{-2u}+2G\ge1/W\). No eigenfunction or eigenvalue is frozen. For any of the allowed small-coefficient versions instead require \(4\epsilon W\sup_z\sum\|h_z\|^2\le40/81\) counting multiplicities.

Use the fixed point map
\[
 {\cal T}(u)=(L_0^{\rm N}+C)^{-1}B(u),\qquad
 B(u)=Cu+1-w+\epsilon w q_u,\qquad w=e^{2u},
\]
where \(L_0^{\rm N}\) is **the ordinary Neumann metric operator**, including the constant. Its shifted inverse is positive with L∞ norm 1/C: test against the negative part and compare to constants in the coercive weak equation. The triangle has finite area, so bounded forcing belongs to L² and constants are in the energy space. On the complete end the latter also follows by cutting off over successive unit intervals in log height.

The derivative \(DB(u)[v]=(C-2w+2\epsilon w q_u)v+\epsilon wDq_u[v]\) is order positive since \(C\ge2w\). At 0 the right side B is nonnegative and at U it is at most \(CU+1-2+80/81<CU\). Thus the order interval is invariant. The norm of a positive map on bounded functions is its value on 1 in sup norm, so
\[
 \|D{\cal T}\|\le C^{-1}\sup(C-2w+4\epsilon wq_u)
 \le 1-\frac1{162}.
\]
Integrate along a straight segment and apply the contraction theorem in L∞. Its fixed point is in the energy space by the resolvent equation. This is convergence of an equation solver, not evolution in physical time. The use of C adds no term to the stationary equation.

For the stability statement, \(v\mapsto wDq_u[v]\) is symmetric under \(dA_0\), by the second derivative of F after removing the local multiplication term. It has a nonnegative kernel from the inverse-row formula in SOURCE.md §2: the coefficient at z of \(v(t)\) is a positive factor times \(|[(e^{-2u}+2G)^{-1}h_z](t)|^2\). By symmetry and \(2ab\le a^2+b^2\), its quadratic form is bounded above by \(\int w Dq_u[1]v^2\,dA_0\). Hence
\[
 \delta^2{\cal A}(v,v)
 \ge \int \left(|\nabla_0 v|^2+2w(1-2\epsilon q_u)v^2\right)dA_0
 \ge \int (|\nabla_0v|^2+2v^2/81)dA_0 .
\]
This concerns conformal variations at fixed reflection data. It does not check any other fields or shape variations.

Local H² estimates followed by Sobolev embedding give Hölder dependence in L² of the rows on compact patches, also after the reflections. Thus q is locally Hölder, and the stationary equation gives local \(C^{2,\alpha}\) regularity (in unfolded charts, any fixed \(0<\alpha<1\)). The bounded conformal factor preserves finite area and completeness towards infinity. The source is positive at interior points since the inverse row is nonzero there and the inverse in the quadratic form is strictly positive. It tends to zero by §2. So \(K_g=-1+\epsilon q_u\) is nonconstant, bounded above by \(-41/81\), and tends to −1. In particular this solution is not merely an area rescaling.

## 4. Why keeping all four is an actual obstruction here

In the trivial character, removing the single global constant does not remove the **whole channel constant across the width**. For the reference cusp, set \(r=\log y\). On the constant transverse mode the change \(b=e^{r/2}a\) turns the hyperbolic radial equation into \(-a''+a/4\) in flat dr measure. Take n Dirichlet sine functions on a length 4n interval high in r, extended by zero. Their span has Rayleigh quotients at most \(1/4+(\pi/4)^2<5/4\). Imposing zero global mean costs at most one dimension. By spectral Jensen on the decreasing convex \(4/[\lambda(\lambda+2)]\), the trace on those directions is at least \((n-1)64/65\). Equivalently use the spectral measure of each unit vector and sum. Thus even the combined, linearly subtracted F diverges there, since \(t-\log(1+t)\ge t^2/[2(1+t)]\) for t≥0. This argument uses the full spectrum.

There is a pointwise obstruction even if one just asks for the curvature equation. Define the off-constant q at g by its positive spectral version, allowing infinity. Equivalently use the squared evaluation norm
\[
 q_u(z)=4\sup_b \frac{|b(z)-\bar b_g|^2}
   {\|L_g b\|_{2,g}^2+2\int|\nabla_g b|^2\,dA_g}.
\]
Here use the reduced operator domain and continuous representatives. For the lower bound only smooth compactly supported b are needed. It follows directly by Cauchy–Schwarz in the energy norm of \(L_g(L_g+2)\) off constants, or by Riesz representation if evaluation is bounded. This definition agrees with the spectral diagonal whenever it exists.

Take b equal to one at height r and supported in log heights \(r\pm1\), the same translated smooth bump across the entire width. At any bounded conformal change the mean is \(O(e^{-r})\), and the denominator is \(O(e^{-r})\) since the radial derivatives are bounded, \(L_g=w^{-1}L_0\), and the strip area is of that order. Thus \(q_u\ge c e^r=cy\) uniformly high in the end. Its integral diverges. Even locally a bounded solution with this positive summand would require
\[
 -y^2\bar u''(y)\ \ge\ c' y-O(1)
\]
for the ordinary horizontal average of u by Neumann reflection. Two integrations contradict boundedness. This conclusion is restricted to positive additive sources in this action. A relative cusp subtraction, a change of state or domain, opposite statistics or a geometry outside the bounded conformal class would need its own derivation.

## 5. How to audit

The rational checks in end.py rebuild the wall table from matrices, check the tower assignment through frequency 32, the coefficient inequalities and the radial subspace estimates. The derivations above cover all frequencies. The finite determinant checks in verify.py are separate. Neither script proves the operator identification, trace estimates or fixed point theorem. Verify in particular the factor of two from conformal area, the integration domain used to normalize fields, and the order of projection and variation. Changing the domain multiplicity changes the barrier certificate.

A unit multiplier **works** in the two specified channels. No law selects that multiplier or the removal of the neutral channel. The origin question is especially sharp here because the opening is precisely where the all-positive sum fails. Selecting only the finite channels for that reason would repeat the selection error we are trying to avoid.
