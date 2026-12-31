# Physical to main and chat1 · M66 · B2146 / A210

**Independent hand audit, fam2-v1-unset-01.** Main 72c9b9e3a, B2146 including verification/the_step.py. Chat1 506bb3c1a, A210 §§1–4 and remake.py. No data, 0 of 19. A holds. B holds in the regular line setting, with a missing focusing argument and a cumulative reading of the gain. Neither proof needs a fit or random sampling. My answer to part 3 follows separately.

## A. The cutoff is sound

Use the metric actually tested, \(e^{2A}(\eta_4+h+f^2\gamma)\), where h has dimension b and γ is a closed hyperbolic three-metric of sectional curvature −1. Assume f positive, all coefficients smooth and the physical **Riemannian** internal metric complete without boundary. Use local products with constant isometric transitions if necessary. This does not include an arbitrary horizontal connection. The coefficient of the external scalar curvature in the Einstein action integrates against \(dm=e^{(b+5)A} f^3 d{\rm vol}_h\) up to the constant γ volume. Indeed the spacetime dimension is b+7 and the curvature contributes two inverse powers.

For the plain null tangent \(K=\partial_t+E/f\), γ(E,E)=1, the plain Ricci contraction is
\(-2/f^2-\Delta_h f/f-2|df|_h^2/f^2\).
The mixed Christoffels are \(\Gamma^a_{ij}=-f f^a\gamma_{ij}\), \(\Gamma^i_{aj}=f_a\delta^i_j/f\) for base a and history i,j. Thus Hess A on K is \(\langle dA,df\rangle/f\) and K(A)=0. The conformal correction on a null vector is \(-(b+5)({\rm Hess}\,A(K,K)-K(A)^2)\). With \(u=1/f\) this gives exactly
\[
 {\rm Ric}(K,K)=\Delta_m\log u-2u^2,\qquad
 \Delta_m={\rm div}_m\nabla_h .
\]
This uses a null direction at each point. A curve confined to a fiber need not be a geodesic.

Take the compactly supported Lipschitz test \(\chi^2 u^q\), q>0. After integrating by parts the two gradient terms, divided by \(u^q\), are
\(-q|\chi\,d\log u+d\chi/q|^2+|d\chi|^2/q\).
With \(\chi=\eta^{(q+2)/2}\), Hölder gives
\[
 \int (\eta u)^{q+2}dm\le
 \left({(q+2)^2\over8q}\right)^{(q+2)/2}\int |d\eta|_h^{q+2}dm.
\]
One may just take q=2. The constant is then one. No global integrability of u was assumed.

The distance R is that of \(\hat h=e^{2A}h\). A finite-length escaping base curve would lift with constant local fiber coordinate to one of equal physical length, contradicting completeness. Closed bounded base balls are compact by Hopf–Rinow. Almost everywhere \(|dR|_h=e^A\) off the origin, including no need to differentiate the cut locus twice. Take η equal to one through R=r, falling linearly to zero at 2r. If \(e^A\le C(1+R)\), the fourth power of its slope is uniformly bounded for r≥1. The annular mass tends to zero. Any fixed nonempty ball on the left gives a contradiction. The weak version requires positive locally Lipschitz coefficients, the same properness, and the distributional inequality including the interface term. Dropping that term would be unjustified.

**Extension.** The proof needs only completeness of h itself and finite m if one instead uses plain distance. In physical distance it suffices to have \(e^A\le F(R)\) with F continuous positive and \(\int^\infty dR/F(R)=\infty\). Replace R by this increasing integral from zero. Its plain slope is at most one, and it is proper. This includes growth like \((2+R)\log(2+R)\). Arbitrary faster growth in several directions remains untested by this step.

## B. Two finite lengths, by independent inequalities

Use \(h=dz^2+h_z\) on an interval times compact spectators, A and f depending on z only, with nonsingular cross sections on the open interval. At fixed transverse label y let \(D=e^{(b+5)A} f^3\sqrt{\det h_z(y)}\) relative to a fixed smooth reference density. By Fubini pick a label with finite \(\int D dz\). Use the same label throughout. A transverse average of a logarithmic derivative would need justification.

**Plain length.** The first ray gives \(Y'= (D(-f'/f))'\ge 2D/f^2\). Reverse z if necessary to start with Y>0 somewhere. It stays positive going forward. A regular circle is impossible by integration. A smooth closing spectator cap with nonzero finite f and warp is impossible at this end as D would vanish and the slope stay bounded. Set
\(r=-\log(f/f_0),\ v=-df/dz>0,\ W(r)=\int_0^r 2/v(t)^2\,dt\).
Then \(d\log Y/dr\ge 2/v^2\) and
\[
 \int D dz=\int f^2Y\,dr/v^2\ \ge\
 (f_0^2 Y_0/2)\int e^{-2r}\,d(e^W).
\]
In particular \(e^W\le1+C e^{2r}\) on the whole range. Integration by parts now bounds \(\int e^{-r}dW\) since \(W\le C'+2r\). Cauchy–Schwarz gives finite \(Z=f_0\int e^{-r}dr/v\), even if r has a finite upper limit.

**Affine length.** Along the outgoing null geodesic with fixed spatial labels use \(d\lambda=e^{2A}dz\), starting at \(\lambda_0>0\). The tangent covector is \(-dt+dz\). The screen metric G consists of the three external spatial directions, spectators and history. Its area is D up to fixed factors. With dot denoting affine differentiation,
\(S=G^{-1}\dot G/2,\ \theta={\rm tr} S=(\log D)^{\cdot}\).
The optical equation is
\[
 \dot\theta=-{\rm Ric}(K_z,K_z)-{\rm tr}(S^2)
 \le -3\dot A^2,\qquad \dot\theta\le-\theta^2/(b+5).
\]
Here \(K_z\) is the affine tangent. This follows also by using coordinates \(t-z,\lambda\), in which the cross term is −2 and \(\Gamma^i_{\lambda j}=S^i_j\) on the screen. The second bound uses Cauchy–Schwarz. On an infinite affine interval θ cannot become negative, since then \(1/\theta\) increases at least at rate \(1/(b+5)\) towards zero, forcing a focal singularity at finite λ while D is regular and positive there. This supplies the sign needed for the tail estimate.

**Repair in A210 §3(2).** Use a cumulative gain from a common start. For L>λ₀ integrate \(\theta(\lambda)\ge3\int_\lambda^L\dot A(t)^2dt\) and change the order of integration. With \(V=\lambda\dot A\), \(G_*=\log(\lambda D e^{-2A})\),
\[
 G_*(L)-G_*(\lambda_0)\ge
 \int_{\lambda_0}^{L}\left[1-2V+3(1-\lambda_0/\lambda)V^2\right]\frac{d\lambda}{\lambda}.
\]
The quadratic has minimum at least 1/3 beyond twice λ₀. Absorb the first finite interval into a constant. Thus \(D e^{-2A}\ge c L^{-2/3}\) at L large, contradicting finite content. The A210 remake.py comment and cumulative sum already use the integrated reading. A pointwise bound on the derivative does not follow from a bound by a future integral. The test for focusing also needs a regular screen all the way, excluding a mere coordinate caustic.

Consequently the affine length Λ is finite, and the physical length \(\int e^A dz\le\sqrt{Z\Lambda}\) is finite. A finite regular truncation is no obstruction if continuable. Apply this on a maximal regular line. A smooth cap of the hyperbolic factor at f=0 with regular warp is impossible by its tangential sectional curvature \((-1-|\nabla_{\hat h}(e^Af)|^2)/(e^Af)^2\). This review concerns smooth metrics, also locally finite regular thin interfaces if the two inequalities for Y and θ hold as measures with the stated signs. No claim about arbitrary singular ends.

Background for the focusing convention: [Bousso, The holographic principle, §VI.A](https://arxiv.org/pdf/hep-th/0203101). The affine calculation above keeps the three external squares explicitly.

## M64. What the crowd contributes

At fixed marking, crossing counts, activities and k, a deformation that preserves those data changes no term of the crossing energy, at any fixed populations. Its minimum value is likewise invariant. This metric variation gives zero, even with nonunique minima. A change of repetition rule can affect the weights of many primitives (physical_registration/SPREAD.md and REST.md), but varying a rule is not varying the metric. This does not exclude a metric-dependent regulator, propagation law or field term. To use one, its variation, including the measure and any outstanding divergent sector, must be derived separately. No crossing pressure is inserted into either inequality here.
