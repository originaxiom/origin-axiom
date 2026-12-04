# The Q0008 holonomy forbids an entirely neutral Dirac eigenspace

Step 3, P-887. Use the supplied complete analytic hyperbolic m004
metric, either Q0008 flat connection, and the intrinsic odd-bundle
Dirac operator. Write the compact Lie algebra as `g=k+p`, its even
and odd real eigenspaces for the semispin involution. Use the positive
invariant inner product, the complexified odd matter bundle, and the
minimal temporal vertices `T_h=i ad(h)|_p`, for `h in k`.

For every nonzero eigenspinor there is a vector in its same-energy
conjugate two-plane with nonzero pointwise charge somewhere. This
claim is about a source matrix of the specified Dirac operator. Its
proof does not require an eigenvalue or eigenfunction computed
numerically, or an assumption that a generic spinor is charged.

## Zero compression implies four commuting real coefficients

Work in a flat internal frame, with a local orthonormal spin frame.
Write `psi=(a+i b,c+i d)` with `a,b,c,d in p`. The spin antiunitary
`i sigma_2 K` and the parallel real structure of `p` give
`J psi=(c-i d,-a+i b)`. This antiunitary squares to `-1`; it commutes
with the intrinsic Dirac operator because it is parallel and
commutes with the real Clifford multiplications. It preserves the
complete graph domain. Thus `psi` and `J psi` are independent
eigenspinors of the same real eigenvalue.

If every combination in their complex span has zero pointwise
charge, Hermitian polarization makes both the diagonal and
off-diagonal vertex matrix elements zero. Invariant pairing and
real skewness of `ad(h)` give, by expanding the two spin components,

    [a,b]+[c,d] = 0,
    [a,c]-[b,d] = 0,
    [a,d]+[b,c] = 0.

The first relation comes from the expectation on `psi`. The other
two come from the real and imaginary parts of the cross term with
`J psi`. Each bracket is in `k`, and the pairing tests all of `k`.
The Jacobi identity and the invariant inner product give

    <[a,b],[c,d]> + <[b,c],[a,d]> + <[c,a],[b,d]> = 0.

Substituting the three relations makes this the negative of a sum
of three squared norms. All six pairwise brackets vanish. This
uses zero charge on the entire complex two-plane; testing the two
diagonal charges alone would omit the last two relations.

## The eigen-equation fixes the coefficient subspace locally

Pass to the simply connected hyperbolic cover and use a global
parallel internal frame. Choose analytic spin frames. Write the four
real coefficient vectors as `v_i`. Choose a constant real linear
combination `z=sum c_i v_i` attaining maximal rank of `ad(z)` over
all such combinations and all points of the cover. Such a choice
exists because ranks are integers in a finite set. Work near a
point where this rank is attained, so the rank is constant in a
small connected open ball. At each point on that ball the kernel
`C=ker ad(z)` is exactly the joint centralizer of all four `v_i`.
Indeed the commuting skew-adjoint operators `ad(v_i)` are
simultaneously diagonalizable after complexification. A generic
linear combination avoids the finitely many hyperplanes where a
nonzero joint weight evaluates to zero. Its kernel is their common
kernel. Maximal rank makes the chosen combination's kernel equal
to that kernel. Each `v_i` thus belongs to the center of `C`.

At a point of that ball split `g` into the real joint weight spaces
of the commuting `ad(v_i)`, pairing conjugate complex weights.
For a nonzero weight `alpha`, each `ad(w)` for `w` in their real
span is `alpha(w)` times the same real complex structure on that
weight space. The involution preserves each real paired weight
space because `w in p` and it sends `ad(w)` to `-ad(w)`. At any
nonzero weight, `alpha(z) != 0` by the choice of `z`.

Differentiate `[z,v_i]=0` in a frame direction `j`. Projection to
that weight space yields

    projection(d_j v_i) = alpha(v_i)/alpha(z) projection(d_j z).

The internal frame is parallel, so ordinary differentiation here
is the internal covariant derivative. Choose any real linear
functional on the odd part of this weight space. Apply it to the
Dirac eigen-equation. The zeroth-order spin-connection terms and
the right side have coefficient vectors in `C` and disappear. The
remaining derivative term is `Cl(beta) s_alpha = 0`, where
`beta_j` is the functional applied to `projection(d_j z)` and
`s_alpha` is the two-component spinor built from the four real
ratios `alpha(v_i)/alpha(z)`, in the same order as `psi`.
At least one ratio is nonzero. For a real nonzero covector
`beta`, `Cl(beta)^2=-|beta|² I` makes it invertible. It follows
that every such `beta` vanishes. All derivatives `d_j z` lie in
`C`.

Now let `A=ad(z)` and let `P` be the orthogonal projector to its
kernel. It is smooth on the constant-rank ball. Since `[z,d_j z]=0`,
`d_j A` commutes with `A` and maps `ker A` into itself. Differentiate
`A P=0` and multiply on the left by `P`; one obtains `(d_j A)P=0`
because `P A=0` and `d_j A` preserves the kernel. Thus `A(d_j P)=0`.
The derivative of an orthogonal projector has only off-diagonal
blocks for its range and kernel. Its image here lies in the
range of `P`, so both off-diagonal blocks vanish by self-adjointness.
Therefore `P` is constant on the ball. The four coefficient vectors
take values in the center of the same fixed compact Lie subalgebra
`C`. This center is abelian, so its dimension is at most the rank
8 of compact E8.

## Holonomy contradicts that fixed subspace

In analytic spin charts on the hyperbolic cover, a Dirac
eigenspinor is analytic by analytic elliptic regularity for its
squared equation. The internal trivialization is parallel and the
operator acts as the same untwisted spin operator in every internal
coordinate on the cover. Projection to the orthogonal complement
of the fixed center thus vanishes on the ball and then everywhere
by the analytic identity theorem. Spin frame changes only take
real linear combinations of the four coefficient vectors and
preserve their real span. One can equivalently work in the global
analytic upper-half-space spin frame throughout.

The real span `W` of the four coefficient vectors over all points
of the cover consequently has dimension at most 8. It is nonzero
and invariant under the internal monodromy, by deck equivariance:
the invertible lift of a deck transformation on the two spinor
components merely mixes their four real coordinates. The Q0008
geometric image contains `G=SL(2,F_25)`, and the joint image also
contains this pure factor. Its central `-I` acts by minus the
identity on the odd coefficient bundle, hence on `W`.

Every nonzero complex representation of `G` with this central
action has dimension at least 12. In fact the upper unipotent
subgroup `U(F_25)` has a nontrivial character on it. If all those
characters were trivial, the conjugate lower unipotents would
act trivially as well, and these elementary matrices generate
`G`, contradicting the central action. The split torus sends the
nonzero additive character label through its orbit under the
nonzero squares of `F_25`, of order 12. These labels are distinct:
the nonzero labels are field elements under the nondegenerate
trace pairing, and multiplication acts freely on them. All their
weight spaces occur. Applying the bound to `W` complexified
contradicts `dim W <= 8`.

This proves the charge matrix of every nonzero conjugate eigenspinor
pair is nonzero. For the joined register the supplied fixed-norm
stationary-band argument then gives an electrically charged branch
for each isolated eigenvalue, at sufficiently small specified norms.
The charge theorem stands independently of that existence argument.
For the geometric register one must still test global Gauss
neutrality. A pointwise charged vector need not obey it. Nothing
here chooses a norm, vacuum, particle spectrum or matter occupation.

Analyticity uses the linear elliptic theorem of [Morrey and
Nirenberg](https://doi.org/10.1002/cpa.3160100204). The hand proof
above supplies the local fixed-subspace and holonomy steps. The
planned exact checks will derive the temporal compression signs
in a real compact three-dimensional Lie algebra, check the
differentiated-projector identities, and enumerate the nonzero
square orbit over `F_25`. The sign control reverses the off-diagonal
relative sign. These checks do not replace the global argument.
