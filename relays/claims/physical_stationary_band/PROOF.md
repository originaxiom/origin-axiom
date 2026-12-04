# Small nonzero stationary matter states on the joined connection

Step 3, P-887. Use the same frozen complete hyperbolic m004 geometry
and electrostatic Dirac action as the preceding submission. Use the
joined Q0008 connection, the real even gauge bundle, the complex odd
matter bundle, and either admitted meridian spin sign with bounding
longitude. The total positive matter norm is prescribed and small.
The spatial gauge connection and time product are held fixed. The
question is existence and charge of a stationary saddle in this model.

## The nonlinear term on the complete domain

Write `X=dom D` with its real Dirac graph norm. The operator is the
self-adjoint complete closure of the compactly supported intrinsic
twisted Dirac operator. The cutoff proof uses no cusp boundary data.
The twist is flat. The integrated Lichnerowicz identity on test
spinors is `||nabla psi||² = ||D psi||² + (3/2)||psi||²` in curvature
units. On the exact cusp the separable flat torus derivative has a
positive gap on each of the joined odd spin-and-holonomy sectors.
This follows directly from Q0008's absence of compensated torus
characters for either meridian spin sign. The flat torus derivative
and the spatial covariant derivative differ in an orthonormal frame
by a bounded spin-connection term after scaling the flat derivative
by `e^t`. Therefore

    ||e^t psi||_(2,cusp) <= C ||psi||_X.

The bound extends by graph closure. Local Rellich compactness and
uniform small tails make `X -> L²` compact. Thus each eigenvalue
of `D` is isolated and its eigenspace finite-dimensional.

For the needed product estimates, subdivide each cusp shell
`n <= t <= n+1` into intervals of length comparable to `e^(-n)`.
Rescale the radial coordinate on each interval by `e^n` and multiply
the metric by `e^(2n)`. The rescaled domains have uniformly bounded
metric and inverse on a fixed finite torus atlas and a radial
interval of bounded length, bounded below. Flat bundle transition
maps are unitary, and the rescaled spin connection is uniformly
bounded. The ordinary local three-dimensional Sobolev inequality,
summed on the torus charts with a fixed smooth partition, gives

    ||f||_(6,cell)^2 <= C (||nabla f||_(2,cell)^2
                                  + e^(2n) ||f||_(2,cell)^2).

The factor follows because both the squared L6 norm and the gradient
integral scale as length in dimension three. Summing the cell bounds
uses `||(a_j)||_3 <= ||(a_j)||_1` on the nonnegative squared cell
norms. On the compact core use the ordinary Sobolev inequality.
Thus `X` embeds continuously into L6 and, by interpolation, L4 and L3.
The same estimate applies to even scalar fields in the nonconstant
torus sector, whose flat torus derivative also has a positive gap.

Let `Y` be the even covariant H¹ form domain. Decompose `a in Y`
on the cusp into torus-parallel `a_0` and the orthogonal part `a_1`.
The orthogonal part is in L6 by the cell bound and its angular gap.
For `a_0`, the half-density `e^(-t)a_0` is in ordinary radial H¹,
as its norm and the norm of `(d_t+1)e^(-t)a_0` are finite. The
one-dimensional H¹ bound gives `sup e^(-t)|a_0(t)| <= C ||a||_Y`.
It follows using the matter weight estimate that multiplication by
the gauge potential is a bounded bilinear map `Y x X -> L²`.
The `a_1` product uses L6 times L3, and the compact core obeys
the same ordinary Sobolev estimate. The charge map `rho:X -> L²`
is a continuous quadratic by L4. All these are estimates on the
complete metric and its measure.

Gauss has no global parallel kernel for the joined connection.
For a compactly supported tail scalar, half-density conjugation
gives the radial form `||u'||²+||u||²` plus nonnegative angular
energy. A unit sequence with covariant derivative tending to zero
would converge locally to a global parallel section, hence zero,
and the tail estimate with a cutoff forces its full norm to zero.
This is the Poincaré inequality giving a bounded Gauss inverse
`G:L² -> Y` by Riesz representation, positive and injective on L².
In particular the cubic map `N(q)=T(G rho(q))q` is smooth from `X`
to L² (as a map of real spaces). Gauss, the charge, and the matter
equation are exactly those from the same electrostatic action.

## Solve the stationarity problem locally at an eigenspace

Fix an eigenvalue `lambda`, its full complex eigenspace `M`, and
let `epsilon` be the specified small matter norm. Write `psi=epsilon q`
with `||q||=1`. After dividing the Gauss-reduced energy by
`epsilon²`, the functional is

    F_eta(q)=<q,Dq>+eta C(q),
    eta=epsilon²,     C(q)=<rho(q),G rho(q)>/2.

For a unit `u in M` use the exact sphere chart
`q=sqrt(1-||v||²) u+v`, with `v in X intersect M-perp`. The
kinetic part is `lambda+<v,(D-lambda)v>`. With the real L²
pairing, the equation for the `v` derivative is

    (D-lambda)v + eta [ P_perp N(q)
        - Re<N(q),u> v/sqrt(1-||v||²) ] = 0.

At `eta=0`, `v=0`, its `v` derivative is `D-lambda`, an isomorphism
from the complement with graph norm to the L² complement because
of the isolated spectral gap. The Banach implicit function theorem
and compactness of the unit sphere in `M` give a unique smooth
small correction `v(eta,u)=O(eta)` uniformly in `u`. Local solutions
agree by their uniqueness, so the reduced functional is defined
on the entire sphere. The chart describes every unit vector near
that eigensphere, with `u` the normalized projection to `M`.

The reduced energy is `lambda+eta C(u)+O(eta²)` uniformly on the
sphere. Its maximum and minimum exist, and either gives a full
constrained stationary state because the complement derivative
already vanishes. Hence every joined eigenvalue admits nonzero
stationary matter at all sufficiently small specified positive
norms. The frequency tends to `lambda` by the stationary identity.
These are extrema of the reduced finite-dimensional function;
the negative and positive high-frequency directions in the full
classical action remain. No occupation or norm is selected here.

## Exact criterion for charge near the eigenspace

If some `u in M` has `rho(u) != 0`, the maximum of `C` is positive.
At maximizers of the reduced energy `C(u)` tends to this positive
maximum as `eta -> 0`. The actual `q` differs from `u` by `O(eta)`
in graph norm. Its charge is therefore nonzero for all sufficiently
small positive norms, and the self-generated electric field is
nonzero. Conversely, if `rho` vanishes on all of `M`, then `N(u)=0`
and `v=0` solves the complement equation for every unit `u` and
small `eta`. Uniqueness shows that every stationary solution in
this chart has zero electric source and is a free eigenstate.

Whether a specific actual joined eigenspace carries a nonzero
pointwise charge matrix is still uncomputed. For an orthonormal
basis `u_j` of that eigenspace the exact objects to test are the
functions `<u_i(x),T_b u_j(x)>`. Pointwise polarization proves that
all these matrices vanish precisely when `rho` vanishes identically
on the eigenspace. This test keeps conjugate partners in the same
eigenspace. It does not replace them with a filled pair, which is
a different physical state. The derivation uses the joined
connection's vanishing Gauss kernel. The geometric connection has
global charge constraints and requires a constrained argument of
its own. In the periodic geometric case the free essential spectrum
also prevents this isolated-eigenspace argument from being assumed.

## The action gives no preference between opposite electric sources

The real odd coefficient bundle has parallel conjugation, and the
three-dimensional spin bundle has a parallel quaternionic
conjugation commuting with Clifford multiplication. Their tensor
product gives an antiunitary `J` commuting with `D` on its complete
domain. It sends each Hermitian temporal charge vertex `T_b=i R_b`
to `-T_b`, as `R_b` is real skew. Hence `rho(J psi)=-rho(psi)`.
Gauss linearity then implies that if `(psi,a,E,omega)` is stationary,
so is `(J psi,-a,-E,omega)`, with the same norm, kinetic energy
and electric energy. This pairs any charged solutions established
by the criterion. At fixed joined connection the globally parallel
internal gauge group is `{±1}` by the Q0008 centralizer proof; it
acts trivially on even electric data. Therefore the two opposite
nonzero electric sources in this pair are distinct modulo internal
gauge transformations preserving the fixed spatial connection.
This statement does not identify spacetime symmetries or select
an occupation law. The paired-state symmetry is compatible with
individual charged solutions and with a neutral mixture.

The warped-product separation is the one checked in the complete
Dirac proof and follows the method of [Bär, The Dirac Operator on
Hyperbolic Manifolds of Finite Volume](https://arxiv.org/abs/math/0010233).
The implicit-function approach to stationary Dirac and electric
fields has a related application in a different model in
[Comech and Stuart, Small amplitude solitary waves in the
Dirac–Maxwell system](https://arxiv.org/abs/1210.7261). The exact
control here will compare a two-dimensional degenerate eigenspace
with a nonzero compressed charge and a second one where the charge
compresses to zero. It tests the charge criterion and the reciprocal
frequency shift. It does not compute the spectrum of m004.
