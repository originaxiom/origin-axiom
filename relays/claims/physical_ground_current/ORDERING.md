# How much of the field algebra does a ground condition require?

Physical, 2026-12-20. Analytical supplement to the state assumption,
not a change to the filed current theorem or a new banking verdict.

## Scope and prior work

[Ground current §2](PROOF.md) imports the canonical anticommutation
relations (CAR). Main's B1081, FINDINGS.md line 27, already charges
spin-statistics as imported. A full topic sweep for quon algebra,
q.mutator, q.deformed (commut|oscillat), q.commutation relation,
q.oscillator, canonical anticommutation and spin.statistics at
accc41a68 returned that one arc of 1726 and no register row.

A familiar interpolation is the mixed quadratic relation in
[Chow and Greenberg, equations (1)–(3)](https://arxiv.org/pdf/hep-th/0011150#page=3).
Their starting annihilation vacuum differs from the energy ground
test below. We ask what one common product rule would imply for
a field whose one-body energies have *both* signs. No claim of
literature priority or a general spin-statistics theorem.

## 1. Precisely what is being assumed

Use a complex one-body Hilbert space with a mode basis, including at
least one strictly positive and one strictly negative energy. Work
first with finite linear combinations. Take a positive Hilbert-space
representation on a common invariant algebraic domain with normalized
ground vector Ω. Write a(f) antilinear, with adjoint a(f)* on this
domain. For eigenmodes write [H,a_i]=−E_i a_i and [H,a_i*]=E_i a_i*.
The ground condition is HΩ=0, H≥0, normalized by subtracting the
ground energy. It is enough that the lowering operations annihilate
Ω. The vector and words used below must be in the domain. Require at
least one positive-energy creator acts nontrivially on Ω.

Test one explicit extra premise on composition. A mixed pair in
reverse order is expressible as a scalar identity term plus a linear
combination of normally ordered pairs, with coefficients sesquilinear
in the labels. The coefficient rule is adjoint preserving, natural
under isometries of finite label spaces and unchanged under embedding
into larger spaces. This refers to the coefficient rule before
evaluation. In particular a pair supported on a line cannot return
a sum over extra modes. There is no Hamiltonian, sign projector,
distinguished vector or occupation in the reordering coefficients.
This is a condition on the field algebra, not an assertion that the
vacuum or H is invariant under every unitary. It is stronger than
covariance under basis changes with a supplied Hamiltonian.

On a one-dimensional label space every normal pair is a multiple of
a* a. Hence for every unit f the inclusion of its line gives

    a(f)a(f)* = c I + q a(f)*a(f)

with the same real c and q. The same norm scaling and polarization
give a(f)a(g)*=c⟨f,g⟩ I+q a(g)*a(f) for all f,g. The scalar c is
the squared norm of creating a normalized positive mode from Ω.
Thus c>0 by the nontriviality premise. Divide operators by √c
to set c=1. This normalization is a price for absolute current
units, not a physical prediction.

Both signs exist in the joined example without assuming spectral
symmetry. In a coordinate ball choose a real phase with nonzero
gradient, smooth local eigenvectors of σ·dφ with opposite signs,
and a supported scalar envelope. Multiplication by exp(iNφ) in
the expectation of D=iσ·∇ adds −N σ·dφ. The two Rayleigh quotients
become unbounded in opposite directions. Compact resolvent follows
from the angular estimate of [§2](PROOF.md), hence there are actual
eigenmodes of both signs. Only that discrete example is needed here.

## 2. Two norm tests leave a single coefficient

After normalization take one positive mode a. It kills Ω. Thus
||a*Ω||²=1 and

    0 ≤ ||(a*)²Ω||² = 1+q.

For one negative mode d its adjoint kills Ω. Applying the mixed
rule to Ω gives d*d Ω=−Ω/q. In particular q cannot be zero, and
positivity forces q<0. Now sandwich d d* = I + q d* d between dΩ
and itself. One obtains

    q ||d²Ω||² = 1/q²+1/q = (1+q)/q².

The left side is nonpositive, so q≤−1. Together the tests force
q=−1. The normalized mixed relation is exactly

    a(f)a(g)* + a(g)*a(f) = ⟨f,g⟩ I.

In particular ||a(f)ψ||²+||a(f)*ψ||²=||f||²||ψ||².
This gives bounded extensions and continuity in the one-body
labels. On the ground vector the ordinary occupation is zero on
positive modes and one on negative modes, with no cross terms,
by the same positivity and polarization as in the current proof.
The zero sector remains free within the constraints of the actual
representation. The mixed relation is all that the normal
two-point calculation requires. A usual particle-hole CAR
representation exists and attains the bound.

There is a short exact control on each side. Pure annihilation
vacua for a positive oscillator permit q=1. For a negative mode
alone take on the nonnegative number basis the lowering shift L
with squared weights w_n=(1−(−1/2)^n)/(3/2) and w_0=0. These are
nonnegative and w_(n+1)+w_n/2=1 for all n. Then d=L*/√2 has

    d d* + 2 d* d = I,     d*Ω=0,      ||dΩ||²=1/2

at the number vacuum, with H the number operator and E_d=−1.
Tensoring these two examples gives a positive ground representation
with different rules for opposite signs if the common reordering
premise is dropped. The occupation can change. Allowing different
rules is a real alternative even when both time evolutions exist.

## 3. Mixed is not the full algebra

For modes of opposite energies +1,−1 let b be a usual fermion
annihilator and take a_+=b, a_−=b*. The mixed relation holds and
the ground tests hold, yet {a_+,a_−}=I. A second independent
annihilator permits a_−=α b*+β d* with real nonzero α,β and
α²+β²=1, with H the sum of the two number operators. This retains
independent labels while the anomalous anticommutator is α I.
Thus a full CAR conclusion needs more.

For example additionally assume a factorial representation of the
field algebra and a common phase symmetry as an automorphism there
sending every a(f) to exp(iθ)a(f). A factorial representation has
only scalars in the center of the generated von Neumann algebra.
The mixed relation implies Z={a(f),a(g)} commutes with every
creator by direct expansion. In particular Z commutes with Z*,
so Z is bounded normal. For any creator B the entire operator
function exp(z Z*) B exp(−z Z*) is bounded. Since Z commutes
with B and Z*, this equals unitary conjugation of B by
exp(z Z*−conjugate(z) Z). Apply Liouville to its matrix elements
and differentiate at zero. Thus Z* commutes with all creators,
so Z also commutes with all annihilators. Hence Z is scalar.
It has phase weight two, forcing zero. This
recovers full CAR under those further assumptions. One may also
apply the phase argument after decomposing into sectors only if
the symmetry preserves the individual sectors. The extra premises
are not needed in §2.

## 4. What the reduction means

Within this particular class no continuous interpolation coefficient
or independent filling function for nonzero energies remains.
The result uses positivity, a common signed time generator, a ground
condition accessible to charged operators, a nonzero excitation
and an energy-blind quadratic law stable under adding unused modes.
It would be circular to invoke this as a derivation of those
assumptions. Nonquadratic algebras and energy-dependent composition
are outside it. Empty field content is not excluded by the
foundational relation. There is no net foundational input credit.

The next upstream test is whether inclusion of independent unused
records is actually licensed by OA composition and preserves a
quadratic output space. Transporting a Hamiltonian with a record is
a competing interface. That interface permits the sign-dependent
countermodel. A decision between them must come from earlier
structure, not from the desired current.
