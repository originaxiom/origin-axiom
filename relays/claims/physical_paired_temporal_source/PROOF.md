# Equal occupation of the conjugate Dirac pair gives zero electric density

Step 3, P-887. Keep the compact real odd coefficient representation
of the semispin subgroup in Q0008 and its two flat connections. In a
time-product control, use the spatial Dirac kinetic operator with a
minimally coupled temporal connection and keep the two-component
spinor complex. This is a statement about that current and specified
states. It leaves the derivation of the state and the kinetic action
from the registering architecture open.

## The conjugation and the variation

Let `E_R` be the real 128-dimensional odd summand of the compact E8
Lie algebra. Both selected holonomy images act on its complexification
by real orthogonal matrices in an orthonormal real frame. Conjugation
`K_E` is parallel for these flat connections. For a real-valued gauge
generator `a` preserved by the chosen reduction, write its infinitesimal
action as the anti-Hermitian matrix `R_a` and put `T_a=i R_a`.
`K_E` commutes with `R_a`, so `K_E T_a K_E^(-1)=-T_a`.
This argument applies to the local even gauge algebra on the odd
field bundle, including the charged sheet-root directions as real
linear combinations of a root and its conjugate.

On the dimension-three Riemannian spin representation take Clifford
multiplication `c_j=i sigma_j` in one oriented orthonormal frame.
The antiunitary `J_s=i sigma_2 K` squares to `-I`, sends each `sigma_j`
to its negative, and commutes with all `c_j`. It also commutes with
the Spin(3) action, so it is parallel. On the tensor product the
simultaneous map `J=J_s tensor K_E` is well defined, antiunitary and
squares to `-I`. It commutes with the free spatial operator `D_A`
for either Q0008 connection, including all its real spin signs.
It preserves the compactly supported smooth test domain and extends
by graph norm to the closed domain. This is the commuting, same-energy
conjugation, as in the corrected calculation in B933. It does not
assert a symmetry between opposite eigenvalues or a physical time
reversal law for the complete theory.

In the supplied time-product control use the matter term

    Re integral <psi,(i d_time - D_A - sum_a A_0^a T_a) psi>.

Varying `A_0^a` gives minus the temporal current `j^0_a(psi)=
<psi,(I tensor T_a)psi>`. Variation of the spatial connection from
`D_A=sum c_j (d_j+R(A_j))+` the spin connection gives the spatial
vertex `sigma_j tensor T_a` in the same convention. Conjugation by
`J` negates the temporal vertex and preserves the spatial vertex.
For a Hermitian vertex the expectation is real, and antiunitarity
therefore yields pointwise

    j^0_a(J psi) = -j^0_a(psi),
    j^j_a(J psi) =  j^j_a(psi).

Conjugation pairs the same energy at zero temporal gauge potential.
Nonzero temporal potential enters with the opposite sign under this
conjugation. The algebraic current identities themselves apply to
all spinor amplitudes, including the traces where defined.

## What this forces about source states

Equal occupation of `psi` and `J psi` cancels their temporal charge
at each point for every real gauge generator. Finite positive density
matrices invariant under `J` obey the same cancellation: each nonzero
occupation eigenspace is `J`-invariant and has an orthonormal basis
of conjugate pairs because `J²=-I`. Equivalently one can apply the
pointwise rule to the density matrix and its conjugate. Hence the
paired-state temporal source has zero projection onto every lifted
electric channel, including any seam pairing of that source. This
is stronger than cancellation of one integrated charge. It does
not follow that a stationary state of the interacting theory uses
equal occupations, or that all gauge currents vanish.

For a local positive control, take a real gauge generator whose
Hermitian action has a nonzero eigenvalue `q` on a unit vector `v`;
then `K_E v` has eigenvalue `-q`. Such a generator exists in the
even algebra acting on the odd bundle. Choose a unit spinor `s`
with `sigma_3 s = s`. The amplitude `s tensor v` has temporal and
third-spatial currents `(q,q)`. Its mate has `(-q,q)`. The equal
occupation sum has `(0,2q)`. The unpaired state and unequal
occupations give electric density; this example assumes no
stationary occupation. The conclusion applies to the specified
minimal source law. Independently chosen boundary reservoirs,
nonminimal vertices, or states breaking the conjugation require
their own variational calculation.

The sealed exact check will use the two charge eigenlines `+q,-q`
and the two `sigma_3` eigenlines to check the sign and invariance for
an amplitude with four nonzero coordinates, an equal-occupation
local example and an unequal-occupation control. Erasing the internal
charge swap must fail the temporal-sign test. No measured inputs
or chosen charge value enter the proof. The check uses unit symbolic
charge normalization to test the sign.
