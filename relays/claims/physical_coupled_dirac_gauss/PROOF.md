# One coupled electrostatic Dirac action and its constrained second variation

Step 3, P-887. On the supplied complete hyperbolic geometry of m004,
use either Q0008 flat semispin connection `A` in the same time-product
electrostatic model. The even adjoint bundle has positive electric
norm. The fermion is a classical complex two-component spatial spinor
in the complexification of the real odd compact E8 coefficient bundle.
The metric and spatial connection are frozen. The electric field and
fermion are varied. This approximation keeps the temporal source and
its backreaction on the matter equation.

## One action, its domain, and stationarity

For a Hermitian generator `T_b=i R_b`, where `R_b` is the real skew
action of the even generator `b`, let

    <rho(psi),b> = <psi,(I tensor T_b)psi>.

Pairings without an integral in this equation are pointwise.
Use the positive time kinetic norm and the action

    S = integral (Re <psi,i d_time psi> - H(E,a,psi)) d_time,
    H = <psi,D_A psi> + ||E||²/2 - <d_A a,E> + <a,rho(psi)>.

Here `D_A` is the intrinsic Riemannian Dirac operator with twist `A`.
Take its complete graph closure from smooth compactly supported
spinors. The usual complete-metric cutoff argument gives a unique
self-adjoint closure. A deficiency solution `D_A* u=±i u` is smooth
by elliptic regularity. The imaginary part of the cutoff expectation
implies `||chi_R u|| <= ||[D_A,chi_R]u||`, which tends to zero for
exhausting cutoffs with gradient bounded by `C/R`. At an internal
cut the two traces match as parts of the same spinor bundle, and
their Green terms have opposite normals. This supplies the full
free spinor domain used in the variational calculation. The argument
below needs only its compactly supported smooth variations, away
from any cut. For the interacting expressions restrict to graph-domain
states with `rho in L²` and local smoothness. The test variations
preserve this class.

The potential `a` is in the `H^1_A` closure of compactly supported
smooth scalars, and `E` is an even `L²` one-form. The equations are

    E=d_A a,       d_A* E=rho(psi),
    (D_A+T(a))psi=omega psi

for a stationary ansatz `exp(-i omega time) psi`; the matter equation
is understood weakly on the stated test variations. The charge in
Gauss's law now arises from the variation of the same action that
produces the `T(a)` term in the fermion equation. The fixed connection
and zero scalar, electric and matter fields solve these equations in
both registers at every admitted spin sign.

Write `K=ker d_A` for the space of global parallel even scalars, and
`G` for the bounded positive inverse of `d_A* d_A` on the orthogonal
complement of `K`. The two dimensions of `K` are 3 and 0 by the bulk
holonomy computation of Q0008: the geometric holonomy leaves the
spectator `so(3)`, and the simultaneous sheet rotation and inversion
remove its invariants. The bounded inverse follows from the usual
tail and compactness argument, repeated here to state the needed
hypothesis. Multiplying a scalar by `e^(-t)` on the exact cusp
conjugates its compactly supported tail energy to the sum of squares
of the radial derivative, the field and `e^t` times the transverse
covariant derivative. Thus the tail energy controls the tail L² norm.
A hypothetical unit sequence perpendicular to `K` with derivative
tending to zero converges locally to a parallel section, which is zero
by weak L² orthogonality. A fixed tail cutoff with compactly supported
derivative then forces its entire norm to vanish. This gives the
Poincaré inequality and hence `G` by the weak form construction.

Gauss-compatible states obey `rho(psi) perpendicular K`. The minimal
electric energy is `1/2 <rho,G rho>` and the reduced energy is

    F(psi) = <psi,D_A psi> + 1/2 <rho(psi),G rho(psi)>.

Indeed `E=d_A G rho` and adding a divergence-free electric variation
changes the energy by its positive norm square divided by two. The
parallel part of `a` is the multiplier of the charge constraints.
The positive electric contribution is a fourth-order function of
the matter amplitude. This positivity alone does not determine the
sign of the coupled second variation.

## The zero-frequency source test

Test the stationary matter equation against the matter profile, or
differentiate `F-omega||psi||²` under real amplitude scaling. The
exact identity is

    omega ||psi||² = <psi,D_A psi> + <rho,G rho>.

The parallel part of `a` makes no contribution by the Gauss
constraint. A nonzero source at `omega=0` therefore requires a
strictly negative free Dirac expectation. If the candidate state is
in the nonnegative free spectral subspace, the same equation forces
zero source and places the state in the free kernel. This is the
continuum version of the scaling test in Q0184. It concerns
zero frequency and the stated positive electric energy. It leaves
nonzero-frequency stationary states and the indefinite branch open.

## The negative directions remain exactly Gauss-compatible

Fix any smooth stationary profile `psi` of finite graph norm and L²
charge. The construction also applies to stationary profiles with
a prescribed total matter norm `N=||psi||²>0`. Choose `dim K+2`
disjoint small interior balls. In each ball choose a unit real
parallel internal vector and a local coordinate phase `phi` with
nonzero derivative. The magnitudes of `d phi` on the supports are
bounded away from zero. The Hermitian matrix `i c(d phi)` has the
eigenvalues `+|d phi|` and `-|d phi|`. Choose a smooth unit section
of either eigenline on a smaller ball. The normalized product of
that section with a compact bump, the real internal vector, and
`exp(i k phi)` is a smooth test field `v_j(k)`. For one common choice
of sign its Dirac expectation equals `± k b_j + d_j`, where `b_j>0`
and `d_j` are independent of `k`. This is the exact product rule for
`D_A`, not an approximate spectrum. A spinor in the real internal
line has zero charge pointwise because every `R_b` is real skew.

The real linear combination `v=sum_j c_j(k) v_j(k)` has charge zero
pointwise by disjoint support. Choose the coefficients to annihilate
the `dim K` linear functionals
`<h(psi,v),b>` for a basis `b` of `K` and the linear functional
`Re <psi,v>`, where `h(psi,v)=d rho(psi)[v]`. There are more packets
than equations, so a nonzero real combination exists. Give it unit
L² norm. The exact identity

    rho(psi+s v)=rho(psi)+s h(psi,v),

shows that the whole curve obeys the charge constraints. For fixed
norm divide `psi+s v` by `sqrt(1+s²/N)`. Homogeneity of rho preserves
the constraints along this normalized curve. Both signs of packets
are available under the same argument.

At fixed `psi`, the `h` term is bounded in L² uniformly for these
unit variations. They all have support in a fixed compact set and
pointwise `|h| <= C|psi||v|`. The operator norm of `G` therefore
bounds their electric second variation ` <h,Gh>` independently of
frequency. Along the unconstrained-norm curves the full second
variation is `2 <v,D_A v> + <h,Gh>`. For the fixed-norm case add
`-2(<psi,D_A psi>+<rho,G rho>)/N`, a fixed finite number. The
parallel potential contributes no term on either feasible curve.
The Dirac term can be sent to either sign of infinity by the two
sets of packets. The linear source constraints and the positive
electric correction do not eliminate either sign. Thus no such
stationary point is a local energy minimum on these classical
charged-matter variations. At the zero state the variation already
has identically zero charge along each packet and the Hessian is
twice the free Dirac form.

Energy indefiniteness permits stationary saddles. At the zero
state the first-order time equation is the free self-adjoint Dirac
evolution and preserves the spinor norm. This is distinct from
nonlinear dynamical stability and from positivity of a quantized
fermion Hamiltonian on a chosen particle state. An occupation rule
or restricted spectral space requires its own derivation and may
change the result. The magnetic connection equation and gravitational
backreaction also remain outside this electrostatic model.

The general indefinite Dirac variational problem and the possibility
of stationary Maxwell–Dirac saddles in a different setting are
discussed by [Esteban, Lewin and Séré, Variational methods in
relativistic quantum mechanics](https://arxiv.org/abs/0706.3309).
The point specific to this calculation is the construction of
exactly feasible paths in both Q0008 bundles, including their
unequal numbers of global charge constraints. Q0184 already gave
the finite positive Gauss quartic in a separate seam model. The
proof here completes its continuum coupled variation on the
supplied fields, rather than assigning a source by hand.

The planned exact check uses a two-cell real charge space, a bounded
positive inverse on the neutral charges, and a norm-preserving
path with opposite local charge variations. It checks the actual
quadratic curvature for two signed Dirac frequencies and two
frequency sizes. Planting a positive-only spatial operator must
fail the negative-curvature check. The compact-packet argument
gives the continuum result.
