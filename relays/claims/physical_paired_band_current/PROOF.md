# Whole paired bands can source the spatial gauge equation

Physical · 2026-12-20 · conditional theorem for P-887 · producer only.

## 1. Result

On the complete hyperbolic figure-eight exterior take the **joined**
Q0008 connection on the real odd 128, either extending spin structure
and the massless intrinsic two-spinor Dirac operator D. At a fixed
point sufficiently deep in the cusp, take the component of the spatial
gauge current along the normal to the meridian geodesic plane and the
spectator axis of the sheet lift. Then

- Every entire finite eigenspace of D² with equal weights has exactly
  zero temporal gauge charge everywhere, for every even generator.
- **Infinitely many** such complete eigenspaces have strictly positive
  spatial component there, and infinitely many have strictly negative
  component there. Interchanging a sign convention exchanges these
  two assertions.
- With the same measurement on the **geometric** connection the
  spectator current of the heat kernel is identically zero. This last
  assertion concerns that component, not every gauge direction.

Thus the temporal cancellation does not justify freezing the spatial
gauge field. No pulse, distinguished eigenvector or relative phase
between two paths is selected in this spectral test. The transform
parameter s below is eliminated from the band conclusion. No value of
s is assigned to nature. It costs additional assumptions to populate
a band and to choose the physical action or background.

## 2. Source and complete domain

Write V for the real half-spin summand of compact e8 under its even
subalgebra k=so(16). Use the semispin embedding of Q0008. For b in k
write R_b=ad(b)|V, a real skew operator, and T_b=iR_b. Work on the
two-component complex spin bundle tensored with V complexified. In
an oriented orthonormal frame D=i σ^a ∇_a with the spin and flat
internal connections. The matter kinetic term in the time product
is Re⟨ψ,(i∂t−D−T_a)ψ⟩ for temporal multiplier a and connection
A−a dt. Thus the charge vertex is I⊗T_b and the spatial vertex in
direction n is σ(n)⊗T_b. For a spectral projector the current at p is
the trace of the indicated vertex times its kernel at (p,p). This sums
an orthonormal basis and is unchanged by a basis rotation. Transport
the generator and orthonormal frame along with the connection.

With complete spatial metric the symmetric Dirac operator has a unique
self-adjoint closure from compactly supported smooth data. For example,
a deficiency solution is locally smooth by ellipticity. Pair its
equation with the square of a distance cutoff times the solution and
take imaginary parts. The interior squared norm is bounded by a
constant times the supremum of the cutoff gradient times the total
squared norm. Cutoffs supported in radius 2R, one to radius R and
gradient O(1/R) exclude both deficiency spaces. Lipschitz cutoffs
suffice by smooth local approximation.

Use the upper half-space cusp coordinates with depth z and flat metric
exp(−2z)h₀ on each torus. The joined meridian on V is U⊗j in the
spin blocks 64 and 2. U has fifth-root eigenvalues and j eigenvalues
±i. Neither sign of the meridian spin can give a fixed angular mode.
Torus Fourier expansion gives a strictly positive gap for the flat
torus derivative in reference units. The spin connection adds only
a bounded term in a spatial orthonormal frame. Lichnerowicz with the
flat internal twist gives

    ||∇ψ||² = ||Dψ||² + (3/2)||ψ||²,
    ||exp(z) ψ||_(2,cusp) ≤ C (||Dψ||₂+||ψ||₂).

These are estimates on test sections and extend by closure. Local
Rellich compactness and uniformly small L² tails then give compact
resolvent on the joined bundle. No claim of this argument for the
geometric bundle with an ungapped peripheral sector is required.

In a real internal frame the antiunitary map ℐ=(i σ₂⊗I) followed by
complex conjugation is globally defined and parallel, squares to −I,
negates all Pauli matrices and preserves D and its domain. It negates
T_b but preserves σ(n)⊗T_b. Each D² eigenspace admits an orthonormal
basis of ℐ-pairs. Their temporal expectations are opposite pointwise,
while their spatial expectations agree. This rederives the relevant
part of the earlier [paired temporal test](../physical_paired_temporal_source/PROOF.md).
It says nothing yet about cancellation across *different* pairs.

## 3. The exact spin kernel on the cover

For r the distance on H³, Π spin parallel transport from the second
point to the first, the kernel of exp(−sD²) on the cover in a parallel
internal frame is Π times the internal identity times

    k_s(r) = (4πs)^(−3/2) exp(−r²/(4s)) (r+s tanh(r/2))/sinh r.

The quotient is interpreted by continuity at zero. Compare
[Camporesi and Higuchi, (4.25)–(4.26)](https://arxiv.org/pdf/gr-qc/9505009#page=18)
for the parallel propagator and the scalar transform. Here is a
direct check of this dimension and sign, including the curvature
correction.

For radial unit vector R and angular unit E at distance r the Jacobi
field with endpoint E and initial value zero has parallel-frame
coefficient sinh(u)/sinh(r) at distance u. Differentiate the transport
equation in this variation. Commuting the two derivatives inserts the
spin curvature, which on orthonormal R,E in curvature −1 is up to
sign c(R)c(E)/2 by the spin curvature formula, with c=iσ. Integrating
the Jacobi coefficient therefore gives

    ∇_E Π = ± tanh(r/2) c(R)c(E) Π / 2,      ∇_R Π=0.

Use an angular frame with zero tangential connection at the point.
Then ∇_E R=coth(r)E, ∇_E E=−coth(r)R, so the derivative of
c(R)c(E) along E vanishes and its square is −I. The two angular
directions and scalar curvature −6 give the radial D² expression

    −∂r² − 2 coth(r) ∂r + tanh²(r/2)/2 − 3/2.

After multiplication of a radial solution by sinh r the operator
becomes −∂r² + V₀ with V₀=−sech²(r/2)/2. For y=tanh(r/2) the heat
residual of (r+s y) exp(−r²/(4s)) s^(−3/2), after factoring out
the Gaussian and s power, is

    r(y'+V₀)+s(V₀ y−y'') = 0.

The original radial coefficient is smooth at the origin for s>0.
Its Euclidean leading Gaussian and parallel transport give the unit
initial delta. This proves the formula by heat uniqueness.

### Image sum and local spectral trace

At a lift P of a fixed p sum k_s(d(P,gP)) times spin transport from
gP to P composed with the deck spin lift, tensored with the internal
deck action H(g). This is the diagonal heat kernel downstairs in the
convention of equivariant lifted sections. A reversed convention
must reverse the transport consistently. Orbit counts to distance R
are O_p(exp(2R)) by disjoint small balls about the orbit. Gaussian
decay gives absolute local convergence, including all s derivatives
for positive s. Spatial derivatives on compact sets also converge
by the transport formula, the distance Hessian and smoothness at
the diagonal.

For clarity on uniqueness in a noncompact quotient, apply the sum to
smooth compact data. Unfolding gives the cover integral on bounded
equivariant data. Its norm is bounded uniformly over the base by the
cover integral of k_s against hyperbolic volume times the initial
supremum. This integral is bounded for s in any bounded positive
interval down to zero by the displayed Gaussian. Pointwise convergence
to the initial data thus gives L² convergence by finite quotient
volume. The same estimates away from s=0 hold for derivatives. The
solution belongs to the domain of D² there by the derivative bounds
and self-adjoint closure, so it equals the spectral heat solution.

Write the spatial vertex at p as B. In the joined case the resulting
local trace has the expansion

    F(s) = tr B K_s(p,p) = Σ_λ exp(−s λ) c_λ,
    c_λ = tr B P_λ(p,p),      P_λ the whole D² projector at λ.

Here λ is a squared frequency. The series is absolutely convergent
with all derivatives at positive s. Indeed evaluation after positive
heat time is bounded from L² to the finite-dimensional fibre by
local elliptic estimates and boundedness of D^m exp(−sD²) for every
integer m. Parseval applied to the half-time evaluation gives the
sum of squared weighted point values. This proves the claim by the
semigroup law, absorbing powers of λ at slightly shorter times. No
regularized global heat trace is involved.

## 4. The two closest nonidentity images add

Normalize the cusp lift so a meridian translates horizontally by one.
For the [marked words at 4d379d485](../../../reports/physical_bridge_2026_09_05/tick_higgs_alignment_2026_11_18/ONE_RETURN_GEOMETRIC_REGISTER_AND_MIXED_PHASE.md)
one has a=U(1), b₀=L(t) with t²−t+1=0, U,L the upper and lower
unipotents. The word b₀ a⁻¹ b₀⁻¹ a a b₀⁻¹ a⁻¹ b₀ equals
−U(−2δ) with δ=2t−1 and δ²=−3, by multiplication. Hence the two
shortest nonzero torus translates are precisely μ and μ⁻¹. At
height h deep enough the displacement

    r = 2 asinh(1/(2h))

is also shorter than any nonperipheral displacement. The latter
must pay twice the distance to the entry horotorus. This gives a
strict positive gap to the next displacement at fixed p.

### Spin transport

Take n a unit normal to the vertical plane of the meridian return
in the horospherical orthonormal frame. The shortest semicircle in
that plane has endpoints at height h and horizontal separation one.
The connection rotates its tangent frame along the geodesic by an
angle of magnitude 2α with tan α=1/(2h). Indeed the orthonormal
horizontal and upward frame (v∂u,v∂v) in the half-plane of height v
has connection one-form du/v up to orientation. On the circle with
center on v=0 this integrates to the central angle 2α. The transverse
normal is parallel. The deck translation fixes the horospherical frame
and the spin lift contributes the spin sign η. The two spin matrices
are consequently

    S_± = η (cos α I ± i sin α σ(n))

up to simultaneously reversing n. Their spatial traces against σ(n)
are opposite, ±2i η sin α. One cannot substitute identity for spin
transport between the image points.

### Internal transport

Use the compact 13+3 spin splitting. On V complexified the action is
S13⊗C². Along μ the operator is Uₛ⊗j, with Uₛ the order-five geometric
spin matrix. Normalize the spectator generator b by R_b=I⊗j on this
tensor product. This exists since j is a traceless unitary two by two
matrix with square −I, hence itself an element of su(2) in the defining
representation. The generator is defined at p, and need not extend
to a globally parallel gauge scalar. The measurement can be transported
because H(μ)^5=R_b on the joined bundle in this frame.

The vector weights are Tr(2z²) for z modulo sign in F25. Writing
z=a+b'δ with δ²=2 in F5 gives 4(a²+2b'²). There is one zero label
and three of each nonzero label. The form is anisotropic and is a
scalar multiple of the field norm after a change of coordinate
(2b'²=−2(2b')² modulo five). Each nonzero norm has six preimages
before identifying signs. There are three rotation planes of weight
one and three of weight two up to sign. Let ζ be a primitive fifth
root. In the order-five lift the inverse of two is three modulo five,
so the spin character is

    tr Uₛ = ((ζ³+ζ⁻³)(ζ⁶+ζ⁻⁶))³ = (−1)³ = −1.

The inverse has the same character. Thus on the joined bundle

    tr T_b H(μ) = i tr(Uₛ) tr(j²) = 2i,
    tr T_b H(μ⁻¹) = −2i.

On the geometric bundle every image is a geometric spin matrix tensored
with the spectator identity, so tr(T_b H(g))=0 for all g. In that
control b is transported from the declared spectator block. All three
spectator components vanish, independently of an axis choice.

### The sum

The identity term gives zero. With B=σ(n)⊗T_b the two closest
nonidentity images give equal real contributions. Their total
absolute coefficient is 8 sin α. The temporal vertex would instead
give canceling contributions. All other images are exponentially
smaller as s decreases at fixed p. Explicitly, if r₂>r is the next
distance, count shells of width one starting at r₂. The Gaussian
bound makes their sum O_p(s^(−3/2) exp(−r₂²/(4s))) at small s.
Any fixed number of s derivatives costs only additional powers of
1/s and polynomials in the shell radius. Consequently

    |F(s)| / k_s(r) → 8 sin α > 0       as s ↓ 0,
    F^(m)(s) → 0                        for every integer m≥0.

This is a local, exponentially small effect. An expansion using
only powers of s would return zero at every order. In particular,
no coefficient of that power expansion could settle this question.

## 5. Eliminate the smoothing scale

If only finitely many c_λ were nonzero, F would be a finite sum of
exponentials, analytic at zero with every derivative zero. This
contradicts the first limit. More strongly, suppose that all but
finitely many nonzero c_λ have the same sign, taken positive after
a possible overall reversal. Denote the finite negative set by N.
At every integer m≥1 the vanishing of (−1)^m F^(m) at zero and
monotone convergence on the positive part imply

    Σ_(c_λ>0) λ^m c_λ = Σ_(λ in N) λ^m |c_λ|.

A single positive term at λ larger than every member of N and
larger than zero contradicts this equality for large m. Such a
term exists by compact resolvent and infinite support. The argument
also covers an empty N. Both signs must therefore occur infinitely
often. The labels are entire D² eigenspaces. Even opposite Dirac
eigenvalues at the same squared frequency have been included.

The sign refers to a common transported vertex. Reversing its
direction interchanges the two infinite sets. A nonzero component
implies a nonzero norm of the full spatial source. At any selected
p one can also form nontrivial positive mixtures of two such
complete bands canceling this particular component there. This need
not cancel the full current anywhere. No universal occupation or
current sign is inferred.

## 6. What becomes dynamical

The spectral theorem so far uses only the free operator and its local
vertices. Here is one conditional use in a common backreacting theory.
Supply equal positive occupation of one of the nonzero bands in §5,
implemented classically by a finite collection of spinors, one per
orthonormal mode, each scaled by the same nonzero amplitude ε. Use
one Yang–Mills field for the sum of matter actions. This adds an
occupation prescription. It neither quantizes a Weyl field nor
identifies the mode count with a particle multiplicity.

Take E=0 and the flat joined A initially. The total charge vanishes
by §2, so the Gauss constraint holds exactly. In temporal gauge, with
F_A the spatial curvature, the kinetic gauge term
(||E||²−||F_A||²)/2 and the matter terms of §2 give

    ∂t A=E,                     ∂t ψ_i=σ·∇^A ψ_i,
    ∂t E=−d_A* F_A−Σ_i j_i,     ∂t F_A=d_A E.

Indeed δD=σ^a T_(δA_a), and integration by parts in the two gauge
terms gives the two derivatives in the electric equation. Covariant
divergence of this equation propagates Gauss. The divergence of each
current is its charge derivative with these signs, the double
codifferential of curvature vanishes by bracket antisymmetry and
the variation of the codifferential contracts each E component with
itself in a bracket. Consequently at p

    ⟨∂t E(n),b⟩ at time zero = −ε² c_λ ≠ 0.

The nonzero time derivative of the electric field implies positive
electric energy on some open
region at small positive times. It is independent of the orthonormal
basis choice. A free stationary density is not a stationary solution
of the common varied gauge action if its spatial current is nonzero.

### Short-time existence for the finite collection

To check the noncompact end, take a D eigenmode φ in the band. The
angular estimate of §2 implies exp(kz)φ lies in L² on the cusp for
every integer k≥0. Induct from k=0 by applying the estimate to φ
times a fixed entry cutoff and a weight increasing as exp(kz) then
smoothly saturating at large depth, bounded above by exp(kz) with
logarithmic derivative at most k. The commutator with D is Clifford
multiplication by the differential of the weight. Thus the right
side is uniformly bounded by the inductive norm and a fixed collar
term. Fatou gives the next weight. The bounded truncations preserve
the graph domain. A D² band is spanned by finitely many D eigenmodes.

On a fixed-radius lifted ball far in the cusp the number of copies
of a fundamental region seen at any given depth is O(exp(2z)) by
torus translation counting. The weighted L² estimates therefore give
uniform local L² control on the cover with decay faster than any
fixed exponential in z. Interior elliptic estimates in hyperbolic
balls, where the internal connection is trivialized, give the same
control for every fixed derivative on smaller balls.

In variables (A−A₀,E,F_A,ψ_i), the principal blocks on the cover are
the zero block, the skew-adjoint d and −d* pair and the Pauli systems.
All additional couplings are algebraic of degree at most two. The
normal energy flux is bounded in absolute value by the energy density.
The ordinary local symmetric hyperbolic theorem on balls with one
extra radius of margin gives a common positive existence time because
the initial local Sobolev norms of order four are uniformly bounded.
Concretely, differentiated energies on shrinking balls obey a norm
bound C(N+N²) by Sobolev multiplication, with constants uniform on
the cover for radii bounded away from zero. Local uniqueness and
unit propagation speed glue the smaller balls and preserve deck
equivariance. The initial equality of the curvature variable with
F_A is preserved by its evolution equation. This short-time argument
requires no external boundary at infinity. It supplies no claim of
late-time stability.

## 7. What was earned

The earlier paired test established which vertex is odd under
conjugation. That fact alone allowed the possibility that every
whole band was silent. Here a spin rotation and an internal rotation
both reverse under path reversal, so the two contributions to the
spatial trace add. The full heat kernel and the sign argument show
that silence fails for infinitely many entire bands. The proof
retains the two spin signs and uses the whole spectrum to establish
existence. It does not identify a lowest active band or compute
a numerical eigenvalue.

A distinguished coherent pulse is unnecessary for this *alternative*
source. Its price is a rule placing matter into the modes. The
classical collection differs from a single coherent spinor and from
a fermionic quantum vacuum. A spectral projector is even under
the central gauge sign, so it can be defined without choosing an
odd vector equivariantly. The zero density is equally invariant.
In fact any equivariant odd vector built solely from data fixed by
the central minus sign must equal its own negative and vanish. This
last test does not forbid an orbit, correlation or density. It
explains why requiring a field vector from the even data alone
would test too narrow a question.

The standing distinction between laws and occurrence remains. A
nonzero state, a measure or occupation rule, the real representation,
local action, time product, geometry and choice of flat transport
remain supplied. No physical scale, observer experience or measured
number is earned. Zero of nineteen.

[Design](DESIGN.md), [exact checks](check.py), [output](producer.txt).
The integer controls check the word, trace, an explicit nontrivial
angle and radial polynomial identities. The angle is a test fixture.
They do not sample spectral bands or certify the analytic proof.
Review must include the cusp domain, parallel transport, inverse
pair, positive-time expansion and sign inference. The spectral result
does not depend on the pulse theorem or on any pending card.
