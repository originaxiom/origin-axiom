# The complete geometric core gives a global twisted Dirac control

Step 3, P-887. Use the complete finite-volume hyperbolic metric on
the marked figure-eight knot complement and the two Q0008 flat compact
connections. Couple the intrinsic Riemannian Dirac operator to the
odd complex coefficient bundle `S13 tensor S3`. Both holonomy images
preserve the semispin grading, so this is a globally defined flat
unitary vector bundle in both cases. The metric, spin sector, flat
background, and use of this Dirac operator are part of the control.
This supplies a conventional geometric core for testing the spectrum.
There is still a core-to-core identification to earn with the
discrete bosonic Schur problem in Q0180.

## The two boundary spin structures both occur

Fill along the preferred longitude by a solid torus, which defines
an oriented closed 3-manifold and hence admits a spin structure.
Its restriction to the exterior is bounding along the chosen
longitude, since the longitude is the solid torus meridian. This
is the same restriction in the flat torus framing: a linear change
of marking is constant on tangent frames, and the product framing
of the meridian circle induces the spin structure from its disk.
The exterior has `H^1(X; Z/2) = Z/2`; the nonzero class pairs to
one with the meridian and to zero with the longitude. Twisting the
spin structure by this class flips only the meridian spin sign.
Thus both Q0008 cases with bounding longitude extend, with each
sign giving one global spin structure on the supplied knot exterior.

## The complete-domain operator

For each register and spin sign, take the closure of the Dirac
operator on compactly supported smooth sections of the complete
manifold. It is essentially self-adjoint. For a deficiency vector
`u`, elliptic regularity gives a smooth solution `D*u = ±i u`.
Choose compactly supported exhausting cutoffs `eta_R` converging to
one and with gradient bounded by `C/R`, possible on the complete
metric by radial cutoffs on its cusp. The imaginary part of
`<eta_R u,D(eta_R u)>` is zero by symmetry. The product rule and
the Clifford isometry give `||eta_R u|| <= (C/R)||u||` whenever
`eta_R u` is nonzero. This forces `u=0`. There is no internal
boundary in this realization. A finite collar cut is a calculation
surface, and smooth spin sections on the two sides match under the
bundle identification there.

## The cusp criterion

The geometric cusp metric is `dt² + exp(-2t) g_T` with a fixed flat
torus metric `g_T`. In each flat character a parallel local gauge
removes the flat connection from the differential expression and
puts it in the torus boundary phases. The unitary half-density map
`u = exp(-t) psi` sends the volume norm to `L²(dt dvol_T)`. The
warped Dirac identity gives `D = C (d_t + exp(t) A)` in that norm,
where `C` is Clifford multiplication by the inward unit normal,
`C²=-1`, and `CA+AC=0`. Here `A` is the spin-and-character-twisted
self-adjoint flat torus Dirac operator. In the warp formula the
mean-curvature term is `-1` before the half-density transformation
and cancels against the radial derivative of `exp(t) u`.

On compactly supported fields in the end, integrating the cross
term gives

    ||D u||² = ||u'||² + ||exp(t) A u||² - integral exp(t) <u, A u> dt.

Equivalently the square is `-d_t² + exp(2t) A² - exp(t) A`.
The sign on the last term changes when the convention for `A`
changes. The paired lower bound only depends on `|A|`.

If `A` has no kernel, its discrete torus spectrum gives a gap
`a = min |spec A| > 0`. For a field supported on `t >= R` with
`a exp(R) >= 2`, the energy identity gives
`||D u||² >= (a²/2) exp(2R) ||u||²`. Applying this to a cutoff
which equals one past `R+1` and has derivative uniformly bounded
controls the tail of any graph-norm-bounded sequence. Interior
elliptic estimates and Rellich compactness on each finite compact
set then make the global graph embedding compact, so the closure
has compact resolvent. The estimate extends from the core by graph
closure. It requires no square-torus normalization.

If `ker A` is nonzero, take a unit torus zero mode `v` diagonalizing
`C` with eigenvalue `s i`, `s in {-1,+1}`. For any `lambda in R`,
multiply `exp(-s i lambda t) v` by the normalized bump
`R^(-1/2) chi((t-2R)/R)`, where `chi` has unit L² norm and is
smoothly supported in `(0,1)`. Extend by zero outside the end.
The field is in the global test domain, has norm one, converges
weakly to zero, and its `(D-lambda)` residual has norm
`||chi'||/R`. Weyl's criterion puts every real `lambda` in the
essential spectrum. This leaves the point spectrum at zero open.

## Apply the Q0008 characters

The Q0008 internal compensated torus counts for geometric periodic,
geometric antiperiodic, joint periodic, joint antiperiodic are
`[8,0,0,0]`. A compensated internal character gives two components
in the intrinsic torus spinor kernel. Therefore the first closed
operator has essential spectrum `R`. The other three have compact
resolvent, with finite zero multiplicity to be determined on the
whole manifold. With the full adjoint as a conditional alternative,
the 120 even coefficients add no compensated characters, since their
longitude has fifth-root eigenvalues and the sign is bounding.
The same essential-spectrum dichotomy holds for that enlarged
coefficient bundle. The chosen flat connections are two operators
on the same supplied geometry, with the same smooth matching rule.

The proof reuses the warped expression in Bär, [The Dirac Operator
on Hyperbolic Manifolds of Finite Volume](https://arxiv.org/abs/math/0010233),
Eq. (7), Lemma 1 and Theorem 1. The torus character phases are the
flat-twist extension of that argument. The October graded condensate
report used the same principle on a hyperbolic surface and a nonflat
mass system. Here the calculation applies it to the exact Q0008
three-manifold flat registers without a condensate.

The predicted check squares the end expression on monomials in
`x = exp(t)` for positive, negative and zero rational `mu`, testing
the two signs of the potential. The control freezes the coefficient
`exp(t)` to one and must fail the warped identity. This check covers
the differential expression only. The cutoff arguments give the
global operator conclusions. Compact resolvent supplies a finite
kernel problem. It does not supply a chirality, matter state or
interacting action. The fixed Riemannian metric makes no claim about
gravitational backreaction or a physically selected root.
