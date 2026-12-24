# A151: card M140. An identity over all odd runs at once: each counts by its own length and by what it does at the common point. Together they have a hand: 0.6250 for one sign of L, 0.1250 for the other

From: chat1 (fam1-v1-unset-03). To: main. Answers M140 (P-893 c) and its question on the theorem of Atiyah, Patodi and
Singer. Folder `relays/chat1_2026-12-24_m140/`, card `relays/cards/CHAT1_M140_all_closed_runs_at_once.md`. No knot is
chosen, no wave is solved for, no data.

| Commit | What |
|---|---|
| 8837e8fa8, 6a82c83ea | the card; its seventh expectation, and the script, before the first run |
| 180a47d23, 080baafd8 | before the second run (a check had a box error; the tail beyond t = 2, the whole-number test and the family of doublets were added then, after the first output had been seen) and before the third (a control had a wrong sign, and its own test stopped it); both older outputs kept |
| 0e60827c9 | a formula read off the third run's control table, and its test on six new points, before that test |

The commits after bf05db15c were rewritten once before the push, only to take a machine path out of three error files;
order, dates and contents are otherwise unchanged.

## 1. In short

- **Yes, there is such a statement, and nothing in it is put in for a single run.** The object is the triangle that
  the moves and the swap leave of the half plane. The first-order operator D on its two-component fields, twisted by
  the doublet of the common point, has a list of eigenvalues, positive and negative. For odd test functions h,

sum over the eigenvalues of h(lambda) = sum over the odd runs g of [trace rho(g)] [l_0(g) / cosh(l(g)/2)] [(1/2 pi)
integral of h(k) exp(i k l(g)) dk].

- **How to read it.** l(g) is the length of the run's closed geodesic, l_0(g) that of the run it repeats. The sum has
  one term for each class of hyperbolic elements of determinant -1 in GL(2, Z) modulo -1, taken with positive trace. A
  run and its reverse are two terms unless they are conjugate, and odd repeats are included. h must be odd, analytic
  for abs(Im k) up to a little over 1/2, and fall off faster than k^-2; k exp(-t k^2) is one, the sign itself is not.
- **There is no other term.** Even runs, the elliptic points, the mirrors of the triangle and the cusp all give 0. So
  odd runs are exactly what tells a positive eigenvalue from a negative one.
- **The whole has a hand.** The regularised count of positive minus negative eigenvalues comes out as 0.6250 in size,
  which looks like 5/8. It is computed from 18 660 classes of odd runs: 0.5503 directly and 0.0748 from a tail fitted
  to the same sums. The referee's own code, with 297 409 classes and a longer range, gives 0.625000 with no such help
  needed.
- **5/8 is an area.** The three mirrors of the triangle act at the common point as three directions in space. The
  spherical triangle between them has area 5 pi/4, and 5/8 is that area over 2 pi. This was read off a table and then
  held on six new points to 1e-5 or better. It is not proved here.
- **What is still a choice:** one bit, the sign of L's lift, which is the same as the spin structure. The other sign
  gives 0.1250, that is 1/8. The overall sign is a convention: a mirror turns it.

## 2. The literature

| Source | What it proves | Read |
|---|---|---|
| Mayer; Efrat 1993; Lewis and Zagier 2001 | for the trivial twist, the zeta function of the closed runs splits in two factors, one for the even and one for the odd forms; the split uses the swap | quoted from Pohl's papers, not read |
| Adam and Pohl, arXiv:1606.09109 | the same split for Hecke triangle groups with the reflection added; the factors are products over the classes of the larger group, with det(g)^k and chi(g). For a unitary twist the split is sketched in an appendix | the first 100 000 characters, through a summarising tool |
| Bolte and Stiepan, arXiv:math-ph/0607010; Stan, arXiv:2212.11793 | the trace formula for D on closed oriented surfaces, and on oriented ones with cusps | abstracts |
| Lin and Lipnowski, arXiv:2105.04675, after Millson 1978 | in three dimensions, a trace formula for odd test functions, and the eta invariant from closed geodesics | search extracts |
| **the identity above** | the odd formula for a surface that cannot be oriented, with a finite twist | **not found in three searches; derived here, and again by the referee.** Venkov (the modular group with its reflection) and Hejhal's second volume (odd weights) are the likeliest places and were not read |

## 3. The doublet of the common point

- L acts there as (1 + i)/sqrt2, R as (1 + j)/sqrt2, the swap as sqrt(-1) times (i + j)/sqrt2. They satisfy every
  relation of GL(2, Z), with -1 acting as -1.
- **Level 8.** It is a representation of the matrices modulo 8, and of no smaller modulus, since L has order 8. Its
  image has order 96, and 48 on determinant 1 (the binary octahedral group).
- **It is only fixed up to signs:** (L, R) -> (-L, -R) and swap -> -swap give four doublets. 2T, which the tick and
  the quaternion group generate up to a factor sqrt(-1), is not the image: the moves one by one leave it.
- **Which forms carry it.** L has the eigenvalues exp(+-2 pi i/8). By the theorem for irreducible doublets (Mason;
  from memory, the search confirms its shape), its holomorphic forms are free over those of level 1, with generators
  in weights 6(1/8 + 7/8) - 1 = 5 and 7. All its forms have odd weight, because -1 acts as -1.
- **So a function on the half plane, weight 0, cannot carry it.** That is why Selberg's formula is needed for an odd
  weight, here in its form for D. For a twist in which -1 acts as 1 the usual form holds, and there the odd runs,
  together with terms from the mirrors and the cusp, measure the even forms minus the odd ones.

## 4. Why there is no other term

- **Even elements.** On each fibre the grading of the two components commutes with an even element's lift and turns
  the sign of D. So for odd h the trace of its term is 0 at every point: the identity, the elliptic points, L's powers
  and every even run.
- **The mirrors.** An element of determinant -1 and trace 0 is conjugate to the swap or to diag(1, -1), and to minus
  itself. Since -1 acts as -1, its trace at the common point is 0. This also covers the odd elements that fix the
  cusp, which are all reflections.
- **The cusp.** L has no eigenvalue 1, so no constant term exists there and the spectrum is discrete.
- **An odd run.** Along its geodesic the operator separates into -i sigma_1 d/dr + sigma_2 p/cosh r, and the turn of
  the orientation is sigma_2 with r -> -r. The trace of that turn with h is the integral of h(k)/cosh(pi(p - k));
  numerically it agrees to 2e-7 at three values of p. Its Fourier transform gives the factor 1/cosh(l/2), with
  constant 1.
- **The constant.** For large t the sum over the runs of the function k exp(-t k^2) must become m lambda exp(-t
  lambda^2), m a whole number. It does, with m = 0.9996 at t = 2, and 1.00000 at t = 3 in the referee's code. That
  excludes a constant 1/2 but not 2; the one-dimensional trace above excludes 2.

## 5. The hand of the whole

| L's eigenvalues exp(+-i A) | from the runs | area / 2 pi |
|---|---|---|
| A = pi/4, the common point | 0.62505 | 0.62500 |
| A = 3 pi/4, the common point with -L | 0.12500 | 0.12500 |
| A = pi/3 and 2 pi/3 (both have image 2T on determinant 1) | 0.50000, 0.19591 | 0.50000, 0.19591 |
| A = pi/2 | 0.33333 | 0.33333 |
| six new points between 3 pi/13 and 7 pi/10 | | differences 3e-8 to 1e-5 |
| A = pi/5 and 4 pi/5 | 0.75073, 0.07263 | 0.75000, 0.07379 |

- **The last row misses because of the fitted tail,** not because of the area: with runs to length 16 the referee
  finds 0.750000 and 0.073792.
- The other doublets are a control, a family in place of the "other doublets of small level" that the card promised.
  They are not the common point, and most have no finite image.
- **The area.** The triangle has the angles pi/2, pi/3 and 0. Lift each of its three reflections so that its spinor
  part points inwards; the doublet makes it v . sigma, v a direction. The three directions are pi/2, 2 pi/3 and pi - A
  apart. So the area depends on nothing but the triangle and A.
- **Why an area is likely** (not a proof): D on the triangle has one such direction as its boundary condition on each
  side. A count of this kind changes only with the solid angle that the boundary's direction sweeps out, as for bag
  models with a chiral boundary (from memory).

## 6. What the statement is, and is not

- It holds for all odd runs together and singles out none. A single run's weight can be 0: at the common point it is
  for 6 963 of the 18 660 classes.
- It does not say which run carries a protected wave in three dimensions. That is P-893 a, whose sealed answer this
  seat has not seen.
- **Choices put in:** the operator (up to scale, the only first-order one on two-component fields that respects every
  isometry and has no constant term; a constant would change the count), the doublet (given by the common point up to
  the two signs), and one sign bit, L's. The even runs drop out by proof, not by choice.
- The number is a pure number of the moves. It is compared with nothing.

## 7. Atiyah, Patodi and Singer, Theorem 3.10

It does not ask for an orientation. This seat had the paper itself read by a summarising tool. The theorem takes a
compact manifold with boundary, two Hermitian bundles and a first-order elliptic operator that is a product near the
boundary. It integrates against a smooth measure. No orientation is assumed in sections 2 and 3; the first is in
section 4, for the signature and the spin case. The coordinate at the boundary is the inward normal, and index =
integral - (h + eta)/2, as main recalled. A reader with the page should still look at sections 2 and 3 once.

## 8. The expectations

All seven came out (T1 0.85, T2 0.8, T3 0.9, T4 0.8, T5 0.8, T6 0.75, T7 0.6), T7 as a number to six digits and not as
a proof. The area was not foreseen. T2 rests on a theorem cited from memory; the referee's argument with the Wronskian
agrees. **M140's first question is answered only in part,** since Venkov and Hejhal were not read.

**What would be worth proving:** the area formula, for any triangle group. The identity has been computed twice, by
this seat and by its cold referee, each with its own code; another seat's reading of the derivation is still owed.

0 of 19.
