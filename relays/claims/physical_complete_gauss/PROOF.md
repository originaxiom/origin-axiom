# Global Gauss constraints for the two flat registers

Step 3, P-887. Use the complete hyperbolic metric of the marked
figure-eight exterior, a time-product electrostatic control, and the
two flat connections of Q0008. Use the real even coefficient bundle
with its invariant positive inner product. The normalization of the
electric term is fixed here. The metric, operator, and source state
are supplied.

## Common action and its domain

Write `d_A` for the flat covariant derivative on even adjoint scalars.
The potential `a` is in the closure of smooth compactly supported
sections for the norm `||a||² + ||d_A a||²`, and the electric variable
`E` is a square-integrable even adjoint one-form. For `rho in L²`
use the real constrained functional

    I(E,a) = ||E||²/2 - <d_A a,E> + <a,rho>.

Both variations are free in these spaces. Thus `E=d_A a` and
`<d_A b,d_A a>=<b,rho>` for all potential variations `b`. This is the
weak global Gauss equation. The electric Hessian is the positive
L² metric on fluxes. For a feasible source the energy-minimizing
flux is `d_A a`, since every other flux with the same divergence
differs by a field orthogonal to the range of `d_A`. The potential
Hessian of the equivalent Dirichlet problem has quadratic form
`||d_A b||²`. If matter supplies `rho`, these are its Gauss equations
at fixed matter state. The independent matter variation still has
to be solved to earn that state. There is no exterior flux term or
boundary charge in the declared variational problem.

The kernel `K` consists exactly of global parallel scalars. They are
in the stated domain because the volume is finite and exhausting
cutoffs have bounded gradients supported in tails of vanishing
volume. Consequently feasibility requires `rho` orthogonal to `K`.
This condition is also sufficient.

## The cusp estimate gives sufficiency

On the exact end `dt² + e^(-2t)g_T`, use parallel transport in `t`
and a flat unitary local gauge on the torus. A normalized twisted
torus eigenmode with transverse frequency norm `w` has electric
quadratic form `int (e^(-2t)|u'|²+w²|u|²)dt`. For a test field
supported away from the finite cut put `v=e^(-t)u`. Its L² norm is
`int |v|² dt`, and the quadratic form becomes

    int (|v'|² + |v|² + w² e^(2t)|v|²) dt.

The cross term in `|v'+v|²` integrates to zero. This gives a lower
bound by the physical norm square, uniformly in the character and
frequency, including `w=0`. Summing the modes or integrating the same
identity over the torus gives it for all tail test fields. The bound
also holds on the tail with zero trace at its finite cut by closure.

If the global Poincaré inequality failed on `K` perpendicular,
take unit vectors there with `||d_A a_j||` tending to zero. A weak
form-domain subsequence and local Rellich compactness give a locally
strong limit that is parallel. Weak L² convergence preserves
orthogonality to `K`, so this limit is zero. A fixed cutoff equal
to one sufficiently far out has gradient in a compact collar. The
tail estimate applied to its product with `a_j` bounds that product's
norm by a quantity tending to zero. The rest tends to zero locally.
This contradicts unit norm. The gradient inner product is therefore
coercive on `K` perpendicular in the form domain. The Riesz
representation theorem gives a unique solution there for any L²
source orthogonal to `K`. Restoring `K` gives all potentials and the
same unique minimizing flux. Its electric energy is positive for
every nonzero feasible source.

## Cut and join

Choose one smooth cusp cut. For a given `H^(1/2)` trace, minimize the
homogeneous covariant Dirichlet form separately on core and end. A
trace lift supported in a collar exists. The zero-trace Dirichlet
form is coercive on the core by compactness and on the end by the
tail estimate, so each minimizer exists and is unique. Their sum of
energies is the quadratic form of the sum of the two outward
Dirichlet-to-Neumann maps. The boundary first variation gives the
sum of their fluxes, with opposing outward normals at the seam.
A null trace has zero energy on each side and hence glues to a
global parallel scalar. Conversely such a scalar restricts to a
null trace. Its trace is injective by parallel transport. The same
stationarity prescription therefore imposes exactly the global
Gauss constraints on the seam, without imposing extra torus-only
neutrality conditions.

## Global versus peripheral holonomy

For the geometric connection the even Lie centralizer of the bulk
image is the spectator `so(3)`, of dimension three. To see this at
Lie algebra level, the real geometric thirteen is absolutely
irreducible and the spectator three is trivial. On the thirteen,
the Weil unipotent labels distinguish the basis, and the even
Fourier transform joins all labels to the zero label. Their joint
commutant is scalar. Thus the alternating endomorphisms fixed in
`so(13+3)` are precisely `so(3)` on the spectator three. For the
joint image the verified C8 central product contains the pure
geometric subgroup and the pure sheet lift. Its order-five rotation
fixes the spectator axis and only that axis. Inversion by the sheet
element negates the axis. There is no joint invariant scalar.
Thus the kernel dimensions are three and zero for the complete
Gauss problems, versus twelve and eight for the peripheral
invariants banked in Q0008.

For an explicit common source control, fix one contractible interior
ball and identify the flat bundles there using the same framing of
their underlying even representation. Choose a nonzero geometric
parallel generator `T` and a real nonnegative nonzero smooth bump
supported in the ball. In each local frame prescribe `rho=bump*T`
and extend by zero. The geometric source pairs positively with its
global `T` and is inadmissible. The joint source has a unique
potential and positive minimizing electric energy. The ball, local
comparison and bump specify a test source, not a matter derivation.

There is a concrete comparison to the discrete seam. Q0180 gives
nullities twelve and eight for its two full positive seam forms.
For any injective linear trace map `T_map` from a finite space into
the geometric trace space, positivity gives
`ker(T_map* S T_map) = T_map^(-1)(ker S)`, where `S` is the sum of
the geometric Dirichlet-to-Neumann forms. The dimension of this
kernel is at most three or zero respectively. The full Q0180
matrices cannot be an injective pullback of these unreduced smooth
seam forms. This comparison uses the fixed, declared operators.
It leaves altered frames, quotienting or replacing the discrete
core, and new boundary fields available for separate work.

The predicted check has three parts. It tests the half-density
operator identity on both zero and nonzero transverse frequencies,
recovers the spectator-invariant dimensions, and compares the
global upper bounds with the verified Schur nullities. Omitting the
sheet inversion must leave a spurious parallel axis and fail the
global comparison. The full-domain existence and matching are
proved above. The ordinary untwisted scalar cusp threshold agrees
with the spectral description in §2.1 of [Garoufalidis and Reid,
Constructing 1-cusped isospectral non-isometric hyperbolic
3-manifolds](https://web.ma.utexas.edu/users/areid/isospectral_final.pdf).
