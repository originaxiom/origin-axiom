# The geometric connection also admits a self-generated electric field

Step 3, P-887. Keep the supplied complete hyperbolic m004 metric,
the geometric Q0008 connection, and the fixed-background classical
electrostatic Dirac action. Use the extending spin structure with
antiperiodic meridian and bounding longitude. The matter norm is
small and prescribed. The proof supplies at least one charged
stationary state at each sufficiently small positive norm in this
model. It does not choose the norm, give a stable ground state, or
vary the spatial gauge connection and metric.

## Gauss neutrality is a Gram constraint

The geometric connection acts on the `S13` factor of the odd
coefficient bundle `S13 tensor C²`. The spectator `Spin(3)` acts on
the second factor. Let `H` be the spatial spinor Hilbert space
twisted by `S13` and `D` its free Dirac closure. The full free
operator is `D tensor I_2` and the global parallel temporal gauge
algebra is exactly the spectator `su(2)`. Thus a matter profile
with components `psi_1,psi_2 in H` has compatible Gauss charge if
and only if its integrated two-by-two Gram matrix is scalar.
This follows by testing against the three traceless Hermitian
spectator generators. At total norm `epsilon`, write

    psi = (epsilon/sqrt(2)) (Q_1 tensor e_1 + Q_2 tensor e_2),
    Q*Q = I_2.

This parametrizes the entire neutral fixed-norm set of pure
profiles, where `Q:C² -> H` has the orthonormal columns `Q_j`.
Testing local instead of integrated charges would not give this
constraint.

For either Q0008 connection the electric form has a bounded
inverse `G` on the complement of its parallel scalars. This
follows from the half-density tail lower bound by the L² norm,
local compactness and orthogonality to the parallel modes. On the
geometric antiperiodic odd sector the torus has no compensated
zero character (Q0008). The twisted graph norm therefore controls
both `||nabla psi||_2` by flat-twist Lichnerowicz and
`||exp(t)psi||_2` by the angular gap. Local Rellich compactness
with the resulting tail bound gives compact resolvent for `D`.
It acts on an infinite-dimensional space, so it has infinitely
many distinct finite-multiplicity eigenvalues.

The nonlinear estimates needed for the reduction are the same
for the joined and geometric gapped spin sectors. Partition each
cusp shell at `t=n` into radial cells of length comparable to
`exp(-n)` and apply the dimension-three Sobolev inequality after
scaling each cell to fixed size. The squared L6 norm is bounded by
the cell gradient norm square plus `exp(2n)` times the L² norm
square, uniformly in `n`. Summing and using the angular gap gives
L6 and L4 for graph-domain spinors. For the even covariant H¹
potential, the nonparallel angular part obeys the same L6 estimate
and the torus-parallel part is bounded by `C exp(t)` by the ordinary
radial H¹ estimate after half-density transport. Thus the charge
is a smooth quadratic from the graph domain to L² and
`T(G P_perp rho(q))q` is smooth from that domain to L². Here
`P_perp` projects onto the complement of global parallel scalars;
on neutral profiles it leaves the charge unchanged. This extension
can be used in differentiating the reduced functional.

After eliminating the electric field and putting `eta=epsilon²`,
the reduced energy divided by `epsilon²` on orthonormal frames is

    H_eta(Q) = (1/2) tr(Q* D Q) + eta C(q_Q),
    q_Q = (Q_1 tensor e_1 + Q_2 tensor e_2)/sqrt(2),
    C(q) = <rho(q),G rho(q)>/2.

It is invariant under rotating the two columns by a unitary
two-by-two matrix: its special unitary part acts as a globally
parallel internal gauge transformation, and the scalar part is
an overall phase. The Gauss inverse commutes with the parallel
gauge action since its quadratic form and domain do. Thus the
functional descends to the Grassmannian of two-dimensional complex
planes in `H` whose columns are in the graph domain.

## Two distinct free eigenvalues give a compact critical manifold

Choose two distinct free eigenvalues `lambda_1,lambda_2` and let
`M_j` be their full eigenspaces. The planes `S=ell_1 direct sum
ell_2` with `ell_j` a complex line in `M_j` form a compact product
of projective spaces. Each is stationary for the free kinetic
trace because its plane is `D`-invariant. In the graph chart at
`S`, a plane is the image of `I+L` for `L:S -> S-perp`, with
target in the graph domain. Its orthonormal columns come from
`(I+L)(I+L*L)^(-1/2)`. Its kinetic trace is exactly

    (1/2) tr[(I+L*L)^(-1)(D_S+L*D_perp L)].

The Hessian operator at zero, in the real Hilbert-Schmidt pairing,
is `L -> D_perp L - L D_S`. On column `ell_j` its kernel is
`M_j intersect S-perp`, exactly the tangent directions of the
product of projective spaces. Choose as normal fiber the maps
whose column on `ell_j` is orthogonal to `M_j` and `S`.
On that fiber the Hessian is invertible from its graph norm to
its L² target, with bound given by the fixed spectral gaps.

Use the graph charts in the normal fibers over the compact
product of projective spaces. At zero the base derivatives and
the normal derivatives span the entire Grassmann tangent with
graph norm, and the chart differential is an isomorphism. That
continues for sufficiently small normal maps by local Banach
inversion and compactness. For each base plane the equation for
the normal derivative of `H_eta` has a unique small solution by
the Banach implicit function theorem. The derivative is valued in
the corresponding L² normal fiber: in the graph formula its
kinetic part uses `D L`, and the matter term has the L² gradient
from the product estimates. Local smooth choices of frames give
the same solutions on overlaps because the normal equation is
intrinsic to the base plane and the solution is unique. The
normal maps are `O(eta)` uniformly. The resulting function on the
compact base has expansion

    (lambda_1+lambda_2)/2 + eta C(q_S) + O(eta²).

Its maxima and minima are stationary on the full constrained
space because the normal derivative vanishes and the chart has
full rank. At such a stationary plane, a frame solves the matter
equation with a Hermitian two-by-two multiplier. Explicitly, the
real derivative on the Stiefel manifold gives
`(D+T(G rho(psi)))psi = Lambda psi` on the spectator factor,
with the normalization factors implicit in the column notation.
The trace part of this Hermitian multiplier is the common
frequency. Its traceless part is absorbed with the opposite sign
by the parallel scalar potential `a_K`: its action on the
spectator factor spans the traceless Hermitian matrices. This
is the Gauss constraint multiplier already in the full action.
It has zero electric derivative and supplies no prescribed charge
or electric energy. In the fixed stationary gauge it permits a
common time frequency for the two different free components.

## Some such plane must be locally charged

For a frame of two eigenfunctions the pointwise spectator charge
vanishes precisely when their pointwise Gram matrix is scalar.
This requires equality of their pointwise norms and orthogonality
at every point. Take one normalized eigenfunction from each of
129 distinct eigenvalues of `D`. The pointwise two-component spinor
times `S13` coefficient space has complex dimension 128. If all
pairs had scalar pointwise Gram matrix everywhere, choose a point
where the first eigenfunction is nonzero. All 129 would have its
same positive norm there, and would be pairwise orthogonal. This
is impossible. Some pair from distinct eigenvalues therefore has
a nonzero local spectator charge and zero integrated Gauss charge.
Choose its two eigenvalues for the compact critical manifold above.
Then `max C(q_S)>0` by injectivity of `G` on the neutral source
space. At reduced maxima the `O(eta)` correction leaves a nonzero
source for every sufficiently small positive norm. The minimizing
electric flux for that source is nonzero. This proves charged
stationary solutions in the geometric antiperiodic sector without
computing individual eigenfunctions.

The result uses the parallel temporal multipliers rather than
removing them before varying the charged matter. It leaves the
periodic geometric sector, state selection, the discrete-core
transport, magnetic variation and gravity open. The signed
high-frequency second variation from the coupled electrostatic
calculation still applies. The planned check uses a finite
two-column example with two distinct eigenvalues, exact integrated
neutrality, a locally charged evaluation, the traceless frequency
multiplier and the off-plane Hessian. Omitting the parallel
potential must fail the common-frequency equation.
