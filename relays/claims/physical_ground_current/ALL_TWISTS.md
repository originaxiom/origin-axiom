# An arbitrary commuting spectator twist cannot silence both components

Companion to the [ground current proof](PROOF.md), 2026-12-20.
Physical producer, P-887. Conditional thread theorem, zero of nineteen.

## 1. Scope

Keep the *same* geometric thirteen of Q0008. Let an arbitrary commuting
spectator Spin(3) representation multiply its transport. On the cusp
the two spectator matrices commute with each other. Conjugate them
into a common circle with generator J on C², J²=−I. We test the whole
angle torus, even pairs that may not extend over the core. This includes
the geometric and the joined backgrounds. By the Q0008 compact group
calculation Spin(3) is the full commuting group of the fixed geometric
image in this embedding. We do not classify changes of the geometric
image, replacements of the ambient theory, or noncommuting deformations.

Use the free spectral ground occupation (I−sign D)/2 plus any admissible
kernel correction as in the main proof. For general twists one may
lack compact resolvent. This does not prevent using that prescription.
In fact the same ground covariance off the kernel follows on the full
CAR algebra by stationarity and the creation and annihilation tests
on spectral windows. Stationarity makes the covariance commute with
the spectral projections of D by invariance under its unitary group.
On a bounded positive window separated from zero, the annihilation
test gives the nonpositivity of the quadratic form of D times the
covariance. Both factors are positive commuting there, so the
covariance is zero. On negative windows the creation test gives
the corresponding conclusion for I minus the covariance. Exhaust the
positive and negative subspaces. Equivalently take the standard free
particle and hole representation using those spectral subspaces.

**Result.** At least one of two spatial current components along
the meridian has a nonzero coefficient of ℓ^(−3) for *every* such
twist and spin sign. The nonintegrable tail and the weak finite-energy
obstruction in §7 of the companion proof apply to each of these
backgrounds. No choice of an extra commuting twist solves this
particular fixed-source equation in the one-field theory.

## 2. The two vertices and the general end law

Take b with R_b=I⊗J. Write θ and φ for the meridian and longitude
spectator angles, absorbing the meridian spin sign in θ by a shift
of π if needed. The longitude spin sign cancels the geometric
central sign exactly as before. Simultaneous reversal of θ,φ is
a change of spectator axis, so take 0≤θ≤π. If both matrices are
central the choice of common axis is immaterial.

A second generator c rotates a single oriented real plane in the
thirteen at unit angular speed. Choose the opposite character pair
with additive labels ±1 for the upper group over F25. These occur
because the nonzero vector labels are 2z² and every nonzero F5 scalar
is a square in F25. In the chosen orientation the plane's exponent
on U(m−2δn) is k=Tr(m−2δn)=2m mod five. It is a joint plane on
the end, not a direction chosen independently for each loop.
The two generators are parallel there. Changing frames moves them
along with the transport. The rotation generator need not commute
with the full knot image. A compactly supported gauge variation in
the cusp is enough.

The relative ground kernel calculation in [§§4–5](PROOF.md) used
only unitarity of the image matrices for the bounds. In particular
the large-time multiplier is bounded in absolute value by exp(−D²).
The fixed-time diagonal bound O(ℓ^(−2)) and the same bound for all
zero-sector choices require no gap or discrete expansion. They
apply also at exceptional angles. Thus only the peripheral terms
in the short-time sign integral contribute to the scaled limit.

Set T=tan(2π/5)>0, t_m=tan(2πm/5)/T and q²=m²+12n². The character
χ(m,n) is the geometric 64 trace from §6 of the main proof. We get

    G = lim π² ℓ³ j_c/(2T)
      = − Σ_(m>0,n in Z) χ(m,n) t_m m cos(mθ+nφ)/q⁴,

    S = −lim π² ℓ³ j_b/4
      =   Σ_(m>0,n in Z) χ(m,n)     m sin(mθ+nφ)/q⁴.

Here S denotes the spectator expression for this supplement only.
To verify the normalization, the spin trace against the meridian
vertex supplies the factor m/q in §6 after including the ground
projector coefficient. The other factor is the internal trace with
the real infinitesimal rotation. On the plane for c the spin lift
has two factors with angles ±6πk/5 and the infinitesimal weights
are ±i/2. Dividing the differentiated character by the original
plane character gives −tan(6πk/5)/2=−tan(2πm/5)/2. No plane character
is zero at a fifth root. Multiply by the spectator trace 2 cos(mθ+nφ).
For b the spectator trace with insertion is −2 sin(mθ+nφ).
Pairing (m,n) with (−m,−n) gives the displayed factors of two.
The m=0 terms have zero meridian component.

A useful control follows immediately. The geometric transport has
zero spectator insertion, but θ=0 or π, for which the geometric
component below is bounded away from zero. The zero component in
the earlier control cannot establish a viable vacuum.

## 3. Bounding the complement of the two leading expressions

The term (m,n)=(1,0) of G equals cos θ since χ(1,0)=−1.
The absolute value of t_m is 0 on m=0 mod five, 1 on ±1, and
√5−2 on ±2, by the elementary fifth-root trigonometric identities.
For example tan(π/5)/tan(2π/5)=1−1/(2 cos²(π/5))=√5−2 with
cos(π/5)=(1+√5)/4. Use the rational upper bound 237/1000 for the
last value.

For S keep *every* term with n=0. That whole axis is

    −B(θ) + (13/25) B(5θ),
    B(t) = Σ_(m≥1) sin(mt)/m³ = t(π−t)(2π−t)/12   on [0,2π],

extended periodically. The last identity follows by taking the
Fourier coefficients of the cubic. Its constant and cosine terms
vanish by reflection and integration by parts gives sine coefficient
1/m³. Absolute convergence gives the endpoint values as well.
The multiplier 13/25 is 65/125 from the character enhancement on
multiples of five, not a fitted weight.

Bound the remainder of G by summing |χ t_m| m/q⁴ over m>0 and
all n except the first harmonic (1,0). Bound the remainder of S by
summing |χ| m/q⁴ over m>0 and n≠0. The common unweighted tail outside
m≤N, |n|≤N is less than 1/N for N≥2. Indeed for m>N the sum over
all n is at most

    1/m³ + π/(2√12 m²) < 1/m³ + 1/(2m²),

by comparison with the decreasing integral. For n>N the sum over
positive m is at most 1/(24n²)+1/(128n³) by the interval argument
of [§6](PROOF.md) with unit spacing. Including both signs of n and
summing the two upper bounds gives

    1/(2N²)+1/(2N) + 1/(12N)+1/(128N²) < 1/N.

The geometric tail thus costs at most 4/N. The exceptional identity
classes vanish for t_m=0. The spectator tail costs at most
4/N + 60/(125 floor(N/5)) by dilation of the exceptional sublattice.
Use this last bound for N≥10.

The [integer check](twists.py) takes N=1024. It rounds each nonnegative
summand up in units of 10^(−12), counting both signs of n when n>0.
Including the two tails its bounds are

    |G−cos θ| ≤ 259576411467/1000000000000 < 0.260,
    |S+B(θ)−(13/25)B(5θ)| ≤ 900772396691/2125000000000 < 0.424.

## 4. The entire continuous parameter space

If |cos θ|≥1/2 the first bound gives |G|>0.240. Otherwise
x=θ/π lies in [1/3,2/3]. On this interval define

    p(x)=x(1−x)(2−x)/12,
    f(x)=p(x)−(13/25)p(5x−2k),

using k=0 up to 2/5 and k=1 thereafter. This gives
π³ f(x)=B(θ)−(13/25) B(5θ). There is no further period break
in this interval. The cubic on each subinterval [a,b] is a convex
combination of its four Bernstein coefficients

    f(a), f(a)+(b−a)f'(a)/3, f(b)−(b−a)f'(b)/3, f(b).

Indeed the Bernstein basis on the unit interval consists of the
four binomial weights of degree three, and these coefficients match
both values and derivatives at the two endpoints. Use [1/3,2/5],
ten consecutive intervals of width 1/50 to 3/5, and [3/5,2/3].
All 48 rational coefficients are positive. Multiplying the minimum
by (223/71)³, using the classical lower bound for π, gives

    B(θ)−(13/25)B(5θ) ≥ 920434061/2013249375 > 0.457.

Thus |S|>0.033 throughout that interval, regardless of φ. Together
the two bounds exclude simultaneous zeros on the full torus.
They do not rely on evaluating a grid of holonomies. The
[receipt](twists.txt) includes both deliberate omissions, each
of which fails its corresponding sufficient test.

## 5. Implication and limits

A change of commuting spectator transport can move or reverse the
current. It cannot erase all its leading components while preserving
this fixed geometric action, the free ground rule and this single
matter representation. The test covers both spin signs and the
whole end character torus. It does not establish that any additional
fields cancel, or that the architecture supplies them. It does
not exclude a changed leading gauge connection, a nonflat or
time-dependent response, or a different geometry. No result on
an isolated thread excludes the rest of the weave.

[Prospective design](ALL_TWISTS_DESIGN.md). Review both the two
trace insertions and the separate bound for large heat time without
assuming compact resolvent after changing the twist. Producer
argument only.
