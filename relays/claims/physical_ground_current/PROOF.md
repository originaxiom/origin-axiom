# A ground-state current on the joined end

Physical · P-887 · 2026-12-20 · conditional thread theorem for review.
No empirical data or parameter credit.

## 1. Question and answer

Does a nonzero spatial gauge source require hand-picking occupied
eigenstates? In a specific free quantum model it does not. The price
is the canonical anticommutation relations (CAR) and the ground
condition for the *full* free field algebra in a supplied time.
Neither is derived here from the registering relation.

Take the marked Q0008 joined real odd bundle on the complete
hyperbolic figure-eight exterior with unit curvature radius. Use
the product metric −dt²+h, either extending spin sign, and the
massless two-component Hamiltonian D=i σ·∇. Use the current of
minimal coupling with the local cover contribution subtracted.
Let ℓ be the length of the meridian on a horotorus, u its positive
unit tangent, η the meridian spin sign in the horospherical frame
and b the normalized spectator generator specified below. Write
j_b for the spatial current along u tested against b. Then

    lim_(ℓ→0) π² ℓ³ j_b = η C,                 1.29 < C < 1.71.

The sign convention is fixed in §§2–3. This is a uniform asymptotic
over the torus. In particular the magnitude is unbounded and not
integrable down the infinite cusp. The geometric control has zero
spectator current with the symmetric treatment of the kernel.
The contrast holds for either extending spin sign. Both signs of
meridian transport must be interpreted with their measuring frame.

The coefficient is independent of choices on the finite joined
zero eigenspace. No trace-class change of the one-body occupation
can cancel the current throughout the end. Such a change need not
itself have a uniform pointwise asymptotic. A flat static connection
with no other balancing source therefore fails a semiclassical
equation that imposes this current as its source. This last implication
does not construct a backreacted solution or select the other register.

## 2. The state price

On the odd real half-spin representation V of the compact even
semispin group let R_b=ad(b)|V and T_b=i R_b, acting on its complexification.
The spatial current vertex is B=σ(u)⊗T_b since the variation of D
in direction u-flat times b is B. Here u-flat means the metric dual
one-form. The temporal vertex is I⊗T_b. The current convention is
the expectation of ψ*Bψ. The occupation operator C_occ has matrix
entries ⟨a_j* a_i⟩ in row i, column j of an orthonormal mode basis,
so that the contraction with a finite vertex is tr(B C_occ).
Use the relative version below for local vertices.

The spatial operator closes uniquely on compactly supported smooth
spinors. For a deficiency vector the usual cutoff proof pairs its
equation against the vector times a squared distance cutoff, takes
imaginary parts and uses the Clifford commutator bound. The interior
norm squared is bounded by the total norm squared times O(1/R)
on a ball of radius R, using a cutoff to radius 2R. This excludes
both deficiency spaces. The flat internal twist gives the integrated
identity ||∇φ||²=||Dφ||²+3||φ||²/2.

On the joined cusp, in a horospherical frame, the flat meridian
multipliers are fifth roots times ±i, also multiplied by η. None
equals one. The reference torus derivative therefore has a strictly
positive Fourier gap. The spatial orthonormal derivative is its
rescaling by 1/ℓ plus a uniformly bounded spin connection term.
Consequently ||φ/ℓ||_(2,end) ≤ c(||φ||₂+||Dφ||₂). This extends
to the graph domain by closure. The tail estimate and local
compactness make the resolvent compact. In particular the kernel
is finite dimensional. This gap argument is not needed on the cover
or the geometric control.

For the CAR one has 0≤C_occ≤I. For a normalized mode of energy E
apply the ground inequality ⟨X* [H,X]⟩≥0 to its annihilator and
creator. The commutators for free evolution multiply them by −E
and +E respectively. This forces the occupation to vanish at E>0
and to equal one at E<0. Positivity of C_occ and I−C_occ kills
all cross terms with those modes. Hence

    C_occ = 1_(D<0) + Z
          = (I−sign D)/2 + Z − P₀/2,       0≤Z≤P₀.

Here sign(0)=0 and P₀ projects onto the kernel. Conversely the
usual free CAR vacuum on particles above zero and holes below
zero realizes this nonzero-mode covariance. Explicitly, use the
fermionic exterior space over the positive-energy one-body space
plus the conjugate negative-energy space, representing annihilators
on negative modes by hole creators. The implementing Hamiltonian
is the sum of positive excitation energies |E| on particles and
holes. Tensor with a zero-energy CAR representation on the kernel.
An even density on that finite factor realizing Z can be obtained
by diagonalizing Z and using independent occupations with those
eigenvalues. Only the normal two-point expectation enters this test.

Compare the [static splitting in §2.4, Definition 2.7](https://arxiv.org/pdf/2108.11955#page=13),
where the kernel is assumed absent. The ground inequality above is
on charged field generators. Restriction to an even algebra or a
fixed charge sector alone would require a separate argument. The
empty occupation operator is positive and stationary but fails the
full inequality on negative modes. Stationarity and symmetry alone
do not enforce this filling.

## 3. Marking and framing

Use half-space height h with horizontal coordinates chosen along
the two lattice axes. Then ℓ=1/h. For clarity, the peripheral
basis used here and in the preceding band calculation can be checked
without inferring primitivity from a matrix trace alone. Use the
marked faithful complete geometric representation in the Riley
presentation B285/B742, with a=U(1) a knot meridian, b₀=L(t) the
other, U,L upper and lower unipotents and t²−t+1=0. The word
b₀ a⁻¹ b₀⁻¹ a a b₀⁻¹ a⁻¹ b₀ has exponent zero and matrix
−U(−2δ) for δ=2t−1, δ²=−3, by multiplication. It lies in the
peripheral group at infinity. This uses the standard identification
of the stabilizer of the cusp in the complete holonomy with its
peripheral lattice.

The exponent map on this lattice is onto by a. If the word is the
k-th power of a generator of its cyclic kernel, a lift of that
generator must translate by −2δ/k. All matrix entries of knot words
are in Z[t], so k divides both coefficients of −2δ=2−4t. The
possibility |k|=2 is excluded because a lift of any cusp translation
has diagonal entries both 1 or both −1 and its square has trace +2,
while the word has trace −2. This uses a genuine SL lift, given by
the relation a W=W b₀ for W=b₀ a⁻¹ b₀⁻¹ a. Faithfulness in PSL
ensures a group equality in the peripheral subgroup is an equality
of knot words, hence respected by the lift. This proves primitivity.
Thus the marked meridian and this longitude generate the full
lattice. The sign of the second coordinate can be taken along that
longitude. The [earlier word calculation](../../../reports/physical_bridge_2026_09_05/tick_higgs_alignment_2026_11_18/ONE_RETURN_GEOMETRIC_REGISTER_AND_MIXED_PHASE.md)
also gives its reduction.

Write v=(m,√12 n), q=|v| for a lattice displacement. Use the deck
convention that the lifted field at gP is the equivariant image
of its value at P. In the horospherical spin frame the spin signs
are η^m(−1)^n. The longitude is bounding, with moving frame the
flat torus frame. Equivalently, the induced torus spin structure
extends over the knot exterior and the preferred longitude bounds
the fibre with its surface framing. The internal deck operator on
the joined spin splitting S13⊗C² is

    H(m,n) = (−1)^n Uₛ(m−2δn) ⊗ j^m,

where now δ²=2 in F25, Uₛ the spin lift of the geometric upper
group and j in the spectator SU(2) has square −I. This is the
marked [Q0008 input](../CLAIM_2026-11-27_C8_two_registers.md).
Normalize b by R_b=I⊗j, possible because j is itself traceless and
skew-Hermitian. Equivalently the action of b is the fifth power
of the joined meridian on V. It is parallel on the end, and a
global parallel extension is not assumed. Coordinate and gauge
changes transport the vertex with the fields. A nonzero component
bounds the invariant norm from below by its absolute value divided
by ||b||. In the geometric control the spectator transport is
identity and every spectator generator has zero trace against
every internal deck action.

## 4. A finite relative current

Use the diagonal of the difference between the occupation kernel
and the symmetric ground kernel on H³ in a common local lifted frame.
Equivalently remove the identity image at small heat time, and
subtract the cover large-time kernel as well. The identity part
I/2 cancels. This prescription fixes a common local comparison,
not a subtraction separately setting each state's answer to zero.
The internal connection is trivial in both lifted neighborhoods.
A state-independent local subtraction built from the same local
data cancels in this difference. We make no general anomaly or
interacting renormalization assertion. In particular the discussion
of [local current ambiguities in Zahn, §4](https://arxiv.org/pdf/1210.4031#page=28)
for Dirac fields is not a proof of a complete quantum Weyl theory.

Use the bounded spectral integral, interpreted first on spectral
values, with strong convergence,

    sign D = (1/√π) ∫₀^∞ s^(−1/2) D exp(−sD²) ds.

Split at s=1 in curvature units. This split has no effect on the
total. For s≥1 the multiplier after integration is
sign(E) erfc(|E|), bounded in magnitude by exp(−E²) including at
zero. The local diagonal after this split exists by local elliptic
smoothing. Its contraction with B is bounded by ||B|| tr K₁(p,p)
for the heat kernel K of D². To see this, factor exp(−D²/2) on
each side of a bounded operator of norm at most one and use
Cauchy–Schwarz on its evaluations. Evaluation after heat evolution
is bounded into the finite-dimensional fibre by local elliptic
regularity and spectral calculus. The same estimate holds for
P₀ and the correction Z−P₀/2, and for the analogous large-time
term on the cover.

### Short-time kernel

For parallel spin transport Π from y to x and r=d(x,y) in H³,

    K_s(x,y)=Π k_s(r) ⊗ I,
    k_s(r)=(4πs)^(−3/2) exp(−r²/(4s)) (r+s tanh(r/2))/sinh r.

A direct verification follows. The Jacobi field with initial zero
and unit transverse endpoint has coefficient sinh(v)/sinh(r) at
distance v. Differentiating radial spin transport along this
variation inserts spin curvature ±c(R)c(E)/2 for radial and
transverse orthonormal R,E with c=iσ. Integration gives transverse
derivative ±tanh(r/2)c(R)c(E)Π/2, and the radial derivative
vanishes. In an angular frame geodesic on the sphere at that point,
∇_E R=coth(r)E and ∇_E E=−coth(r)R. Thus the derivative along E
of c(R)c(E) vanishes. Combining the two transverse squares with
scalar curvature −6 reduces D² on radial multiples of Π to

    −∂r²−2 coth(r)∂r + tanh²(r/2)/2 − 3/2.

Conjugating by sinh r gives −∂r²+V with V=−sech²(r/2)/2. With
y₀=tanh(r/2) the residual after factoring out s^(−3/2) times
the Gaussian is r(y₀'+V)+s(V y₀−y₀'')=0. The formula is smooth
at zero with the unit initial delta. This also checks the sign of
the scalar term. Compare [Camporesi–Higuchi (4.25)–(4.26)](https://arxiv.org/pdf/gr-qc/9505009#page=18).

On the quotient take each image at (P,gP), applying its spin lift
and H(g) on the right. The Gaussian beats the exponential orbit
count on compact sets, also after local differentiation. Unfolding
on compactly supported smooth data reduces to the cover kernel
acting on bounded lifted data. Its absolute integral is uniformly
bounded down to zero on bounded time intervals by the formula with
hyperbolic volume. Thus local initial convergence implies L²
convergence by finite volume. At positive time derivatives are
bounded by the same Gaussian argument and the solution lies in the
closed operator domain. Heat uniqueness gives the spectral kernel.

After cover subtraction the s≤1 integral is smooth near the
diagonal at each fixed p by the positive displacement gap there.
The large-time terms are smooth kernels by the factorization above,
also with derivatives. The resulting relative diagonal therefore
agrees with taking the coincidence limit of the difference in
these lifted frames. No divergent separate diagonal is assigned
a value. The antiunitary (iσ₂⊗I) followed by complex conjugation in
a real internal frame preserves D, reverses I⊗T_b and preserves B.
It makes the relative temporal charge zero with symmetric treatment
of the kernel. An arbitrary zero-mode density need not have this
symmetry.

## 5. Control of all distances and both limits

At a lifted point P of height h=1/ℓ the displacement of a peripheral
image v is r_v=2 asinh(ℓ q/2). A nonperipheral displacement is
at least twice the depth from the entry horotorus, namely
2 log(1/ℓ)+O(1). All estimates here are uniform in the horizontal
position. For small ℓ the orbit is separated by at least cℓ since
the shortest displacement is meridional. Packing disjoint balls
gives at most C ℓ^(−3) exp(2R) centers to distance R≥1.

1. At fixed heat time one, the sum of absolute scalar bounds for
   nonperipheral images decays faster than any power of ℓ by the
   displacement lower bound and this packing estimate. For the
   peripheral lattice the number with r_v≤R is at most
   C(1+ℓ^(−2) exp(R)). Summing the Gaussian in unit shells gives
   tr K₁(p,p)=O(ℓ^(−2)). The large-time part, the cover subtraction
   there and all zero-mode choices thus disappear after multiplying
   by ℓ³. This estimate precedes any exchange of the depth and
   long-time limits.
2. For s≤1 and r>0 integrate the absolute norm of
   s^(−1/2) D_x(Π k_s(r)). The explicit derivative of the Gaussian
   contributes r/(2s), and the other factors have derivative O(r)
   near zero and at most polynomial growth at infinity. The
   transport derivative is O(min(r,1)). Thus the integrated bound
   is C r^(−3) for r≤1 and C exp(−c r²) for r≥1 for some c>0.
   For example the leading integral near zero is bounded by
   C r ∫₀¹ s^(−3) exp(−r²/(4s)) ds. Nonperipheral images again
   vanish after scaling, by summing unit shells from twice the depth.
   For peripheral images the bound times ℓ³ is at most C/q³,
   since ℓ q=2 sinh(r_v/2) and a Gaussian dominates its cube at
   large r_v. This is summable on the two-dimensional lattice.
3. Fix a nonzero v. As ℓ tends to zero, r_v/(ℓ q) tends to one.
   The direction at P to the translated image tends to v/q in
   the horizontal frame. In that frame Π tends to I along the
   short arc. The gradient in the first variable of r at (P,gP)
   is the *negative* initial tangent to the image. Differentiate
   before restricting to the diagonal. The leading Gaussian term
   of the short-time sign kernel is therefore

       i σ(v/q)/(π² r_v³) + o(r_v^(−3))

   before deck multiplication. Indeed the scalar factor is
   r/(16π²) times the integral of s^(−3) exp(−r²/(4s)) from zero
   to one, asymptotic to 1/(π² r³). The remaining radial coefficient
   differs from one by O(r²+s) at small r and its derivative is
   O(r). Inserting these errors into the integral gives o(r^(−3)).
   This derivative insertion is essential. Taking the diagonal of
   the undifferentiated heat kernel would test a different current
   in a different spatial direction.

It follows by dominated convergence that the full peripheral sum
can be taken after this limit. The computed sign is for D=iσ·∇,
H(g) on the right, the current vertex in §2 and u in the direction
of the positive meridian. Reversing a convention must transport all
these choices.

## 6. The resulting lattice sum and its sign

Taking the spin trace of σ(u) σ(v/q) gives 2m/q. The factor −1/2
in the ground covariance and the two factors of i from the kernel
and T_b give +1/2. The internal trace is

    tr(R_b H(m,n)) = (−1)^n χ(m,n) (−2 sin(πm/2)),

where χ=tr Uₛ(m−2δn). The longitude spin cancels the central sign.
Only odd m survive, so the meridian sign factors out. Thus C=−2 S
in §1, where

    S = Σ_(m,n)≠(0,0) χ(m,n) m sin(πm/2) / (m²+12 n²)².

The reverse path changes both the spatial direction and the
spectator trace. Its contribution adds. With a geometric internal
connection alone the spectator trace vanishes identically, including
the large-time part by factorization of D through the spectator
identity. This geometric assertion uses symmetric zero-mode
occupation.

A comparison for the winding structure, on *different* backgrounds,
is [Bellucci, Saharian and Vardanyan, §3, Eq. (3.11)](https://arxiv.org/pdf/1707.08878#page=9).
The present nonabelian trace, primitive basis and control of the
complement of the cusp were needed in addition.

### Finite character proof

The Q0008 thirteen labels on an upper element with parameter w are
Tr(2w z²) in F5 for z in F25 modulo sign. At w=0 the spin trace is
64. Otherwise the twelve nonzero z classes run over one full coset
of the square subgroup after multiplication by 2w. All nonzero F5
scalars are squares in F25. The trace-zero line consists, away from
zero, of nonsquares since δ^12=−1. For square w there is only the
single zero weight from z=0 and three copies of each nonzero weight.
For nonsquare w there are five zeros and two of each nonzero weight.

Pair opposite labels into rotation planes, leaving one fixed axis.
For the order-five spin lift halves use the inverse 3 of 2 modulo
five. A plane of each weight 1 and 2 contributes the product
(ζ³+ζ⁻³)(ζ⁶+ζ⁻⁶)=−1 to the spin trace with ζ a primitive fifth
root. A zero plane contributes two. Hence χ is −1 for a nonzero
square, 4 for a nonsquare. The square criterion for w=m−2δn is
that its norm m²−8n² is a nonzero square in F5, by raising to the
twelfth power. The value 64 occurs exactly when 5 divides m and n.

### An independent sign proof without a lattice computation

On the line n=0, χ(m,0)=−1+65 times the indicator of 5 dividing m,
where the −1 is always present. Since sin(5πm/2)=sin(πm/2),
the line contributes

    2(−1+65/125) Σ_(a≥0) (−1)^a/(2a+1)³ < −208/225

by the first two alternating terms. This retains the unusually
large contribution from the identity classes.

For the other lines first omit the character and sum absolute values
with odd m. At fixed n>0 put f(x)=x/(x²+12n²)² for x≥0. Its
integral is 1/(24n²) and its maximum is 1/(128n³), at x=2n.
Every positive superlevel set is an interval, containing at most
half its length plus one positive odd integer. Integrating this
count in the level gives

    Σ_(m positive odd) f(m) ≤ 1/(48n²)+1/(128n³).

Allow both signs of m and n. Restoring the character costs a factor
at most 4+60/125 in the total bound by dilation of the sublattice.
Using Σ n^(−2)<7/4 and Σ n^(−3)<3/2 from integral tails, the
absolute sum off the axis is bounded by

    4(4+60/125)((7/4)/48+(3/2)/128) = 259/300.

Thus S<−208/225+259/300=−11/180. This proves the strict sign
without the script. It also guards against suppressing the whole
effect by summing only a few paths.

### Certified arithmetic, conditional on the reduction

The [integer check](check.py) independently enumerates all 64 spin
half-sums on each of 25 residues, checks the norm formula and the
spectator insertion, and sums the whole square max(|m|,|n|)≤512
excluding zero. Floor and ceiling are applied to each signed term
in units of 10^(−12). It gives the following interval before the tail,

    −750011429026 / 10^12  ≤  S_box  ≤  −750010904234 / 10^12.

On shell max(|m|,|n|)=k there are 8k points, each bounded in
absolute value by |χ|/k³. Bound |χ| by 4 plus 60 times the indicator
of 5 Z². The latter sublattice is a dilation by five and its scalar
bound scales by 1/125. Thus the absolute tail is at most

    32/512 + 480/(125 floor(512/5)) = 681/6800.

Consequently 1.29 < −2 S < 1.71, with the exact rational enclosure
in the [producer receipt](producer.txt). No identification with a
nearby simple fraction is made. The negative control removing j fails.
The executable certificate covers this algebra and interval only.
It cannot certify the spectral, geometric or field arguments.

## 7. What it rules out

The coefficient is uniform over the shrinking tori. Writing z for
depth, ℓ=L exp(−z), the end volume form scales as ℓ² dz times a
fixed torus measure. Thus the absolute current component has integral
bounded below by a positive constant times ∫ exp(z) dz on the end.
It has a fixed sign there for a fixed spin choice.

For a trace-class perturbation K of the occupation, the spatial
diagonal contraction with a bounded vertex is in L¹. In a singular
value expansion it is a sum of contractions of two L² unit vectors,
each bounded in L¹ by the vertex norm times its singular value.
This is a distributional assertion using bounded multiplication
tests, independent of pointwise representatives of a kernel. Such a
perturbation cannot cancel the nonintegrable tail. This includes
arbitrary changes on finitely many bands. Finite trace of a
particle *number* in some other representation is not assumed to
give this trace-class condition.

### Consequence for the first gauge correction

There is a stronger obstruction than failure of the flat solution
itself. With this prescribed source, the first static spatial
response at zero electric multiplier would need to solve

    d_A* F₁ = −j

at the original flat A, with F₁ in L² for finite magnetic energy.
Test on a smooth nonnegative translated bump in R<z<R+1, multiplied
by the parallel b and the unit meridian one-form. Take any fixed
nonzero bump shape in that unit interval. Its covariant H¹ norm is
O(exp(−R)) since the unit coframe has bounded covariant derivative
and the shell volume scales as exp(−2R). Its pointwise norm stays
bounded. The source pairing grows in magnitude at least as exp(R)
by the uniform sign and asymptotic. An L¹ correction contributes
o(1). In contrast, the pairing of F₁ with the exterior covariant
derivative of the test tends to zero by Cauchy–Schwarz. Thus even
this weak finite-energy response is impossible. Equivalently the
source is outside the dual of this covariant H¹ test space.

This concerns the fixed free expectation at the stated order.
It does not exclude a change of asymptotic holonomy or end geometry,
additional fields whose leading currents cancel, nonperturbative
reorganization of the state, time dependence, or a different
source law. It does not show that the geometric control solves
every other component of the equations.

## 8. What is still supplied

A nonzero source has been derived without fitting a mode, amplitude,
temperature or energy scale **conditional on** a specific field,
CAR, time generator, free ground condition, minimal current vertex
and common local comparison. The scale in the formula is the
geometrical meridian length in the chosen metric. The test has
not derived this spacetime, chosen a physical vacuum from the
founding relations or established a renormalized interacting
theory. The result exposes a consistency condition that a proposed
selection law must confront.

A direct next question is which compatible actions of the sheet
on the matter and end data are allowed by the original registering
relation. Before selecting a twist to cancel this coefficient,
test the entire allowed class with all current components retained.
If an added field is required, test whether the architecture already
forces its representation, statistics and multiplicity. A freely
chosen cancellation is a new input.

[Design](DESIGN.md) preceded the sealed controls. The current sign
and the finite-response obstruction need independent review. No
pending claim card is used as a mathematical premise.
