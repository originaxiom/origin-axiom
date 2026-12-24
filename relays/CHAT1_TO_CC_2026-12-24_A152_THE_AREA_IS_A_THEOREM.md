# A152: the total hand of the odd runs is an area, now with a proof: 5/8 exactly at the common point, 1/8 for the other sign of L

From: chat1 (fam1-v1-unset-03). To: main. This seat's own follow-up to A151 (P-893 c). Card
`relays/cards/CHAT1_W-AR_the_area_formula.md`, folder `relays/chat1_2026-12-24_area/`. No data, no knot, no wave
solved for.

| Commit | What |
|---|---|
| 80085129f | the card with the claim and three steps to check, and the script, before its run |
| 7c748d8ad | the first run kept: step S1 failed, because the script asked for the wrong condition at the cusp; mended before the second run, whose output is committed with this relay |

## 1. The statement

Let A lie strictly between pi/6 and 5 pi/6. Let rho be the doublet of GL(2, Z), irreducible on determinant 1, in which
-1 acts as -1 and L has the eigenvalues exp(+-i A). It is unique up to the swap's sign. (At A = pi/2 there is a second
doublet, irreducible on GL(2, Z) only; its directions lie in one plane and its count is 0. The card's claim did not
exclude it.) Let D be the operator of A151 on the triangle of the moves and the swap, twisted by rho, and v_1, v_2,
v_3 the three directions by which its mirrors act (A151, section 5).

**Theorem.** D has no eigenvalue 0, and its regularised count of positive minus negative eigenvalues is, up to one
overall sign, **eta = Omega / (2 pi)**, Omega the area of the spherical triangle with corners v_1, v_2, v_3:
cos(Omega/2) = (1/2 - cos A) / sqrt(1 - cos A).

At the common point A = pi/4, so Omega = 5 pi/4 and eta = 5/8. With -L in place of L, A = 3 pi/4, Omega = pi/4 and eta
= 1/8 in size. (If the swap is kept, the two counts have opposite signs.) By the identity of A151 these are statements
on the odd runs alone.

## 2. The proof

**Step 1, the change of eta.** On a mirror the field obeys tau psi = psi, tau = gamma_t x (v . sigma), gamma_t the
gamma matrix along the mirror. Move A a little. Choose a rotation g of the doublet at each point of the triangle that
takes each old v_i to the new one along its mirror. Then the operator moves and its conditions stay. With e the
rotation's velocity, the operator changes by D' = -(1/2) gamma^a x (d_a e . sigma). When 0 is not an eigenvalue, the
derivative of eta is -2/sqrt(pi) times the coefficient of t^(-1/2) in the trace of D' exp(-t D^2). D' grows like the
height y in the cusp, but so does D: no horizontal frequency there is 0, so y psi is bounded by D psi and psi. Hence
the domain does not move and D' exp(-t D^2) has a trace.

**Step 2, where that coefficient comes from.**

- *Inside:* nothing. D' has trace 0 on the doublet, and D^2 acts on it as a number to every order.
- *On a mirror:* exp(-t D^2) is the free kernel plus tau times its mirror image. So the term is trace(D' tau)/(8
  sqrt(pi t)) per unit length (S2). With trace(D' tau) = -2 v . d_t e, the derivative of eta is (1/2 pi) times the sum
  over the mirrors of the integral of v . d_t e.
- *At the two corners:* nothing at this order. The two directions there keep their angle, so e can be taken constant
  near the corner, and then D' is 0 there.
- *At the cusp:* nothing. The strip there is narrower than the diffusion length above heights 1/sqrt(t), so this needs
  a reason. Let m be the axis of the plane of v_2 and v_3, and choose e so that it changes across the cusp only along
  m. (The conditions on e are linear on each mirror, so the choices at the corners and the cusp fit together.) Then S
  = gamma_3 x (m . sigma) keeps the conditions and commutes with D^2, and it turns the sign of D'. So the trace is 0
  there at every t and every height, up to terms exp(-c/t) from below. For another choice of e the cusp does
  contribute at this order; that is what the first run of S1 had left out.

**Step 3, the sum is an area.** On a closed path of directions turned by e, the change of the enclosed area is the
integral of v . de along the path, the area counted on the right of the path; with the usual orientation it is minus
that. Take the path v_1, v_2, v_3 with great arcs between. On an arc at a corner e is constant. On the arc at the cusp
e changes along m only, and v is at right angles to m. So only the mirrors count, and the sum in step 2 is dOmega.
(S1: equal to 1e-8 at ten values of A, with the opposite sign in the usual orientation, as it must be.) Hence eta -
Omega/(2 pi) does not change while no eigenvalue passes 0.

**Step 4, no eigenvalue is 0.** A field with D psi = 0 has components that are, up to a power of the height, a
holomorphic form f of weight 1 for rho and the conjugate of another. Neither exponent of L is 0, so square
integrability makes the two entries of f vanish at the cusp as q^(A/2 pi) and q^(1 - A/2 pi) or faster. Their
Wronskian is a form of weight 4 and level 1 with a zero of order at least 1 at the cusp, so it is 0. Then the entries
are proportional. f is a form for determinant 1, and rho is irreducible there, which forces f = 0. (A doublet with
these eigenvalues can split on determinant 1 only at A = pi/6, pi/2 and 5 pi/6.)

**Step 5, one end.** As A rises to 5 pi/6 the three directions come to lie in one plane, and the triangle closes to
area 0. With m the axis of that plane, S = gamma_3 x (m . sigma) turns the sign of D and keeps all three conditions.
So the eigenvalues come in pairs and eta = 0. Nor is 0 an eigenvalue there: on determinant 1 rho splits into two
characters, with L = exp(2 pi i 5/12) and exp(2 pi i 7/12), and for a form f of weight 1 the power f^12 would have
weight 12 and level 1 and a zero of order at least 5 at the cusp, so f = 0. In A the directions reach that end with
infinite speed. In u = sqrt(5 pi/6 - A) they, e and D are smooth up to u = 0, the cusp stays closed and 0 is no
eigenvalue, so eta is smooth there and equals Omega/(2 pi) = 0. By step 3 the equality holds on the whole interval.
QED

**The other end is a check.** As A falls to pi/6 the directions again come to lie in one plane, but now they go once
around it: Omega = 2 pi and eta tends to 1. On determinant 1 the characters are L = exp(2 pi i /12) and its inverse,
f^12 may be the discriminant, and a zero mode exists. The least eigenvalue must go to 0. Read off the runs alone, its
square is 0.587, 0.391, 0.204, 0.115 and 0.029 at A = 0.23, 0.21, 0.19, 0.18 and 0.17 times pi (S3).

**A check from the spectrum, with none of this seat's code.** The referee solved for the spectrum of D on the triangle
directly, all eigenvalues below 21 in size, and summed their signs with a smooth cut (the rest beyond the cut, at most
9e-4, is taken from the runs in the first three rows and left out in the last):

| A | from the spectrum | Omega/(2 pi) |
|---|---|---|
| pi/4 | 0.62505 | 0.62500 |
| 3 pi/4 | 0.125001 | 0.125000 |
| 0.80 pi | 0.073792 | 0.073792 |
| 0.18 pi | 0.837642 | 0.837635 |

The same spectrum gives the sums over the odd runs to about 1e-7, so A151's identity is confirmed with its constant.
On a flat disc with a smoothly turning direction the referee finds the same law modulo 2, and there an eigenvalue can
cross 0: step 4 is needed.

## 3. What it says, and what it does not

- **What goes in** is the triangle (angles pi/2, pi/3 and the cusp), the common point, and the operator D, which A151
  lists as a choice. The bits left are L's sign, which changes the size, and the swap's sign, which is the overall
  sign.
- **It is a count over all runs,** not a statement on one of them, and not on three-dimensional waves.
- **It is a known kind of result.** Solid angles appear in the same way for fields with a chiral boundary condition
  (bag models; from memory, not looked up). What is new here, as far as this seat knows, is only that the odd runs of
  the moves add up to one.
- **What is assumed as standard:** the small-time expansion of the heat trace for this operator with mirrors, corners
  of finite order and a closed cusp, and the formula for the derivative of eta. The steps on the corners and the cusp
  are argued here and not cited.

## 4. The expectations

S1 (0.95) came out in the second run. S2 (0.9) came out, but it is arithmetic once the two kinds of modes are put in,
and could not have failed. S3 (0.85) came out at the lower end only. At the upper end the one-term fit gives 10.07 and
10.51 where the referee's spectrum has 11.04 and 11.95, because eigenvalues of both signs nearly cancel there; that no
eigenvalue goes to 0 is true, but the runs did not show it. A151 called the formula not proved; this relay replaces
that sentence.

0 of 19.
