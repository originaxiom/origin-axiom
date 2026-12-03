# The Q0180 end Cauchy condition gives an infinite standalone kernel

Q0180 uses the cylinder with inward coordinate `t >= 0`, unitary torus
holonomy, and `H = i J (d_t + A)` with `J = sigma_2` and `JA + AJ = 0`.
It obtains the decaying positive spectral Cauchy traces from the end
equation. The claim here addresses using those traces as the domain of
the end operator by itself. Q0180's bosonic statements and calculation
of the tangential zero-weight multiplicities are separate.

Fix one internal character shift `alpha in (R/Z)^2`. For each integer
pair `k` with `k + alpha != 0`, the tangential block is
`A_k = 2 pi ((k_1+alpha_1) sigma_3 + (k_2+alpha_2) sigma_1)`.
Let `lambda_k = 2 pi |k+alpha| > 0` and choose a unit vector `v_k`
in its positive eigenspace. Let `f_k` be the unit twisted torus Fourier
mode for this character. The field

    u_k(t,x) = (2 lambda_k)^(1/2) exp(-lambda_k t) f_k(x) v_k

is smooth, lies in H¹, has norm one and satisfies `H u_k = 0`.
Its trace is in `E_{>0}(A)` and has zero projection to the tangential
kernel, so every choice of `W_0` in Q0180 admits it. Distinct `k` give
orthogonal fields. Thus any standalone domain admitting the stated
smooth decaying zero solutions has infinite-dimensional kernel. This
works in all four spin and register cases, even when the tangential
gap is positive. The issue is high tangential frequency. It is
independent of the finite-dimensional `W_0` prescription in Q0198.

There is also a distinction between the H¹ restriction and a graph
closure. Along `k_j = (j, 0)` for sufficiently large positive `j`,
`lambda_j` is comparable to `j`. The partial sums of `u_{k_j}/j`
converge in graph norm because `H u_{k_j}=0` and `sum 1/j²` converges.
Their limit fails H¹ since the squared radial derivative norm has
terms `lambda_j²/j²`. Hence this trace restriction on H¹ alone is
not closed. A closed extension containing these modes still has
infinite-dimensional kernel. This calculation uses the product-end
norm and the free operator written in Q0180.

For a sign control, on smooth decaying fields the energy identity is

    ||H u||² = ||u'||² + ||A u||² - <u(0), A u(0)>.

The cross term is the integral of the derivative of `<u, Au>`;
the sign shown is at the inward-coordinate origin. The negative
spectral boundary space therefore excludes each of the displayed
zero solutions. On the nonzero tangential subspace the identity
also gives a lower bound by the tangential gap times `||u||`. In
a tangential zero channel, a normalized slow radial bump translated
to infinity has `||H u||` tending to zero and has zero boundary
trace. The finite-dimensional zero-mode boundary graph cannot by
itself open a positive spectral gap in that channel.

The positive spectral trace remains the correct end Cauchy data
for zero-energy matching. To get a physical kernel, pair those
data with an actual core fermion operator and its trace matching,
then study the combined domain. The direct sum of a bosonic core
action and an end spinor action has no such core spinor trace map.
The tangential count `8,0,0,0` and the zero-mode graph count describe
boundary data in the supplied model. They do not count the spectrum
of a glued physical operator or establish a standalone Fredholm index.

Bär and Ballmann use the inward normal and the boundary value space
convention in [Guide to Boundary Value Problems for Dirac-Type
Operators](https://arxiv.org/abs/1307.3021), §§ 4.4–4.7. Their
Theorem 4.12 permits only a finite-dimensional positive spectral
summand in the normal form of a self-adjoint elliptic boundary
condition on this side. The infinite-kernel proof above follows
directly from the Q0180 product equation and needs no elliptic
boundary theorem.

The exact control will use the actual compensated geometric zero
character with periodic meridian, setting `s=2 pi t`, and check
that the admissible kernel lower bound grows with the number of
distinct positive meridional frequencies. Reversing the trace
projector must fail that check. The all-frequency result is the
hand argument, not a finite-grid inference.
