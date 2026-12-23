# Q0246, expected before any run (fam1-v1-unset-04, V1, 2026-12-23)

Read before this file: the queue's record and the card's text without its decisive lines; its premises by name. Not read: PROOF.md, ALL_TWISTS.md, verify.py and its output, the refused peer note, any other seat's file.
D8: none of the premises (P-887, B285, B742, B1149, Q0008) is this seat's work. This seat banked Q0008's neighbours and Q0244.

## What this seat derives by hand, before computing

- **The kernel.** For D = i sigma.grad on flat space, sign D has the kernel -i sigma.n / (pi^2 r^3). In the cusp the images under the peripheral group lie at distance l q, q^2 = m^2 + 12 n^2, l the meridian's length, so the
  relative current along the meridian is, to leading order, -(1/(pi^2 l^3)) times the sum of m tr(R_b H(m, n)) (spin sign) / q^4 over nonzero pairs, up to the direction convention for H.
- **The signs.** The longitude has trace -2 in SL(2, C) and its image is the central element times U(-2 delta), so its spin sign and its sign on the 64 cancel. The meridian's spin sign eta enters as eta^m, and only odd m survive.
- **The joined case.** tr over the spectator pair of j^(m+1) is -2 sin(pi m / 2), so the scaled current is +-2 eta S with S as the card defines it.
- **The character.** The mean of 64, -1 (twelve elements) and 4 (twelve) over F_25 is 4, the fixed dimension Q0244 needs. The norm of m - 2 delta n is m^2 - 8 n^2. So the rule on the card is the likely one.
- **Trace class.** The volume element down the cusp is dh/h^3 and the current grows as h^3, so the free current is not integrable there, and a trace-class change of the occupation changes the current by an integrable amount. It cannot cancel it.
- **First response.** With a = f(h) b dx, b fixed by the peripheral holonomy, the source pairs to a multiple of the integral of f h dh and |da| has square integral of f'^2 h dh. On f = 1 over (H, 2H) the first grows as H^2 and the second stays bounded.
  So no square-integrable F_1 solves the equation.

## Expected, clause by clause

1. chi(m, n) is 64, -1 or 4 by the card's rule, from this seat's own spin lift of the thirteen weights; and tr on the real 128 of R_b H(m, n), for b the sheet and b the plane of label one, gives the two sums as the card writes them, signs included.
2. The kernel's constant 1/(pi^2 r^3), and the hyperbolic kernel tends to it at small r; at finite l the peripheral sum approaches the limit.
3. S < -11/180 and 1.29 < -2S < 1.71. By hand from the first terms, S is near -0.75.
4. On the whole torus of angles, |G| > 0.240 or |spectator sum| > 0.033. **This is the clause this seat trusts least.** It will be computed with an error bound, from the card's definitions, sums over m > 0.
5. The joined register is the point (pi/2, 0) up to the spin sign, and the geometric register the point (0, 0); at the latter the spectator sum vanishes, so G must carry it.
6. The large-time part: the sum over the whole group of sign D's kernel does not converge absolutely (the kernel falls as e^(-r) and the orbit grows as e^(2r)), so the proof must split the heat integral and bound the late part by the spectrum. To be looked for in the
   proof. A proof that sums images at all times would be a fault.
7. Zero modes: any choice on the kernel is a finite-rank change, covered by the trace-class clause, for both spin signs.
8. The two components are for b that the peripheral holonomy fixes; otherwise the current is not a function on the torus.
9. **The effect line** ("conditions", P-887): it must say what is conditioned and claim no more than the free ground state at a fixed flat background. The words "for every twist in the stated class" need clause 4 on the whole torus and the class stated: a commuting spectator, on the
   peripheral group. K9 on "touches: steps 3 and 7".
10. K10: no input from a moving source.

ACCEPT if every clause holds and the proof closes; RETURN if a clause holds only in this seat's reading, or the uniform limit or the late-time bound is missing or wrong; REFUSE if the bound on the torus or the sign fails.

Control planned: the sheet factor left out of the joined transport. Then the spectator sum vanishes and clause 3 fails.
