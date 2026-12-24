# The mirror's index for every closed run

The advisor seat, 2026-12-24, on main's card M150 (P-893). It extends T-MIRRORS-INDEX (B2050) from the figure-eight to every closed run of
the moves with an odd number of swaps. No data.

## The answer

**It holds for all of them: trace m = -S/2.** Of B2050's seven steps two used the figure-eight, and both are replaced here:

| B2050's step | used the figure-eight? | here |
|---|---|---|
| the setting: the spin structure, U(a) = 1, U(l) = -1 | **yes,** read off its matrices | step 1: a lift that T keeps always exists, with T T of trace +2 and l of trace -2 |
| 1. T moves every point | **yes,** by its count of turns | nothing to prove: T is the deck map of a space |
| 2. m m = 1, m D = -D m | in the numbers p and 1 only | step 2 |
| 3. to 5. the cylinder, the boundary problem, the index theorem | no | as they are |
| 6. which eigenvalues | in the meridian's length 1 only | step 3, with length M |
| 7. the sum | no | as it is |

**The step you said to watch, the spin structure, does not break.** One of the four lifts on the fibre is kept by every mapping class, whether it turns the
orientation or not.

## The setting

- F is free on a and b, the group of the once-punctured torus, l = [a, b] = a b A B. A closed run is an automorphism phi, a word in the moves. With an
  odd number of swaps its matrix on F's homology has determinant -1.
- phi carries l to a conjugate of l^-1 (Nielsen). Change phi by an inner automorphism, which does not change the space, so that **phi(l) = l^-1.**
- G' is F with T added, T g T^-1 = phi(g). N is its space, the punctured torus run round by phi. It cannot be oriented. Put mu = T T. G, which is F with mu added,
  has index 2, and its space M is N's orientable double cover. T is the deck map of M over N. N has one cusp, with the group of l and T:
  T l T^-1 = l^-1.
- **The metric.** If the trace of phi's matrix is not 0, N is hyperbolic with finite volume (Thurston). The runs of trace 0 are at the end.
- **A bundle** is a unitary representation R of G with a lift: X unitary, X R(g) X^-1 = R(T g T^-1), X X = R(mu). W is where R(l) = -1; X keeps W. Suppose
  R(mu) has no eigenvalue 1 on W. S is the sum of the signs of X's eigenvalues on W, +-e(alpha/2) with 0 < alpha < 1.

**Theorem.** (m psi)(P) = X (x) sigma_y psi(T^-1 P) acts on the square-integrable zero modes of the Dirac operator of M in the bundle, for the spin structure of step 1,
with m m = 1 and **trace m = -S/2.**

## 1. The cusp's coordinates, and the lift

**Coordinates.** Put the cusp at infinity in upper half-space, points (z, t). There l is a translation, T is z -> u conj z + p, and |u| = 1 because T T is a
translation. Turn the plane so that l translates along the imaginary axis. Then T l T^-1 = l^-1 says u = 1. **So T(z, t) = (conj z + p, t), and mu is the translation by
M = p + conj p,** a real number, not 0. Turn by a half circle if need be, so that M > 0. The meridian and the longitude always stand at right angles.

**The four lifts.** Let K = [[1, p], [0, 1]], so that T is z -> K(conj z). F is free, so its holonomy lifts to SL(2, C), in four ways: change the signs at a and at b.
Each lift v has the same v(l), a commutator. It is parabolic, and its trace is not +2, for then v(a) and v(b) would have a common eigenvector and F a common fixed
point. **So tr v(l) = -2.** T acts on the four: v^T(g) = K conj(v(T^-1 g T)) K^-1.

**Lemma. T keeps one of the four.**
- The lifts are the spin structures of the space of F, which is the punctured torus times a line (Culler). T acts on that space by a map in the
  class of phi. How a map acts on spin structures depends on its class only, not on a metric. So it may be read off on another metric.
- Take a hyperbolic metric that comes from the punctured torus itself. The traces x, y, z of a, b, ab are then real, none in [-2, 2], and
  x^2 + y^2 + z^2 = xyz, which is tr v(l) = -2. So xyz > 0, and exactly one of the four lifts has **x, y, z all positive.** Call its spin structure s.
- s does not depend on the metric chosen, since these metrics form a connected family and the traces never pass 0.
- **s does not depend on the generators.** The moves carry (x, y, z) to (y, x, z), (x, z, xz - y) and (z, y, yz - x), and their inverses and the
  change of a into a^-1 bring in xy - z. All are positive: y (xz - y) = x^2 + z^2, and so for the others. These generate all automorphisms.
- So every mapping class keeps s, those that turn the orientation too: a real trace is its own conjugate. (s is the torus's odd spin structure.) QED

Let v be the lift of s for the metric of N. Then **K conj(v(g)) K^-1 = v(T g T^-1)** on F. Put v(mu) = K conj K = [[1, M], [0, 1]]. Applying the rule twice shows that
v(mu) v(g) v(mu)^-1 = v(mu g mu^-1), so v is a homomorphism of G, and the rule holds at mu as well, since K conj(K conj K) K^-1 = K conj K. **So U(mu) = 1 and U(l) = -1,** U
being the spinor's rotation of v.

## 2. m

For v(g) with bottom row (c, d), U(g, P) = [[q, -s], [conj s, conj q]] / n with q = cz + d and s = ct. The bottom row of K conj(v(g)) K^-1 is (conj c, conj d - p conj c), and at TP it
gives conj q and conj s. So U(T g T^-1, TP) = conj U(g, P), and conj V = sigma_y V sigma_y in SU(2) gives

    U(T g T^-1, TP) sigma_y = sigma_y U(g, P).

So m carries sections to sections. m m = X X R(mu)^-1 U(mu)^-1 = 1. T turns y round and keeps x, up to a shift, and t. So m D = -D m, as in B2050.

## 3. The rest

**Steps 3, 4 and 5 of B2050 hold word for word** for a complete N with one cusp: the metric is changed by a T-invariant factor f, equal to t on the end; zero modes
correspond; the index of D+ from the sections with m = +1 to those with m = -1 is trace m; and it is eta(A on m = +1)/2, by APS I, Theorem 3.10, with
no local term in dimension 3. They use that A has no eigenvalue 0. By U(l) = -1 a frequency k has k_y = 0 exactly on W, and there k_x = 2 pi (j + alpha)/M, j whole. So
k = 0 would need alpha = 0, which is excluded.

**Step 6.** For k_y not 0 the terms of k and of conj k are exchanged by m and give 0. On W, T^-1 shifts x by -M/2, which multiplies exp(i k_x x) by e(-(j + alpha)/2). An eigenvector of X with sign E
and eigenvalue E e(alpha/2) gives m = E (-1)^j sigma_y, and A = -k_x sigma_y. So on m = +1 A is -E (-1)^j k_x, as for the figure-eight.

**Step 7.** eta(s) is -(2 pi/M)^-s times the sum of E z_alpha(s), and z_alpha(0) = 1. The factor is 1 at s = 0. So eta = -S and **trace m = -S/2.** QED

## What follows, for every such run

- At least |S|/2 zero modes, and their number has the parity of S/2.
- **They stay when the meridian is turned,** up to the next wall. The turn is R_x(g) = e(x n(g)) R(g), n the homomorphism with n = 0 on F and n(mu) = 1; T keeps
  n, and e(x/2) X is a lift.
- The flows of the zero modes come in pairs f, -f, and at least |S|/2 of them are 0.
- **The signs need the run's group only,** no metric: S is read from R(l), R(mu) and X.

## The runs of trace 0, and other metrics

If the trace is 0, phi phi is inner on F up to the turn of l, and there is no hyperbolic metric: the swap P alone is one. **That is the only place where
the statement as asked breaks: it has no zero modes to speak of.** The theorem does not need hyperbolic, though. Take on N any complete metric that is, on the end,
the half-cylinder over a flat Klein bottle, or t^-2 times it. The lemma is about classes, and steps 2 and 3 use only the end. So trace m = -S/2 there too. **The
trace is the same for every such metric;** the number of zero modes need not be.

## Checked (`closed_runs_check.py`, `run.txt`)

Fifteen runs with one, three or five swaps, of trace 1, 2, 3, 4 and 6. For each the hyperbolic representation is found by Newton's method on x, y, z, and told by Shimizu's
inequality on every word of length up to 7.
- **T keeps a lift with x, y and z of positive real part on all fifteen.** It keeps 1, 2 or 4 of the four as phi has order 3, 2 or 1 modulo 2, as an affine map with a
  fixed point must.
- tr v(l) = -2, tr K conj K = +2 and the meridian at right angles to the longitude, on all fifteen. For LP, the figure-eight's, the ratio is 1/(2 sqrt3).

**A check without a new solver:** the run LP LP LP is a three-fold cover of LP's. A bundle on it with lift X' gives one on LP's by induction, with
the same zero modes and the same trace of m. There T T T = X', so an eigenvalue e(r), 0 < r < 1/2, of X' gives e(r/3), e(r/3 + 1/3) and e(r/3 + 2/3) for T, with
signs +, + and -. They add up to the one sign +. So S is the same on both sides, as it must be.

## Not claimed

- **No zero mode was computed on any space but the figure-eight's.** The proof covers the others; the solver has not been there.
- Nothing on which runs have bundles with S not 0, or how many. B2052 is for the figure-eight.
- Runs with an even number of swaps. Their spaces have an orientation, and this m has no place there unless they have a mirror of their own.
- From memory: that lifts are spin structures (Culler, 1986). **APS I, Theorem 3.10, is now checked on the paper** (2026-12-24): u is the inward coordinate, the sign is the one
  used, and no orientation is asked for. The details are at the end of `THE_MIRRORS_INDEX_V2.md`, in M141's folder.

**Where to attack it:** the lemma, at the step from one metric to another; and that T's action on lifts is the action on spin structures when T turns the
orientation. The fifteen runs test both.

0 of 19.
