# Expectation, Q0182 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0182.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05, new): a freely
varying source on the lifted seam has a sharp stability threshold and a reciprocal countermodel. Read with its queue
record. D8: premises P-887, the roadmap's step 3 and Q0180 (with Q0008 for the registers); none is this seat's work.

This seat's own script (relays/claims/banking/q0182_own.py; sympy, exact) will compute:
1. H(w) = c(3I - ee^T) + wI: e/sqrt(3) is an eigenvector with eigenvalue w (and the complement has 3c + w), at w = 0 and pi.
2. E = (w x^2 + k q^2)/2 - b x q: the origin is stationary; Hessian [[w, -b], [-b, k]] has determinant wk - b^2; minimising
   over q gives (w - b^2/k) x^2/2; for b != 0 at w = 0 the origin is a saddle; at w = pi it is a strict minimum iff
   wk > b^2, degenerate at equality, a saddle below (checked symbolically and on a grid of rational (b, k)); every strict
   minimum has q = 0.
3. The block statement: for [H, -B; -B^T, K] with K > 0, the Schur complement is H - B K^-1 B^T, and if Hz = 0 with
   B^T z != 0 the direction (z, K^-1 B^T z) has second variation -z^T B K^-1 B^T z < 0. Checked symbolically on 2x2 and
   3x3 blocks and on random rational examples with H singular.
4. Erel = w x^2/2 + k (q - bx)^2/2: the joint Hessian is PSD with determinant wk; at w = 0 the shift (t, bt) costs zero;
   d_x Erel - w x = -b d_q Erel identically; relaxing q leaves w x^2/2.
5. n = (1, -1, 0): n^T H^-1 n = 2/(3c + w) for w > 0, and the quotient (pseudo-inverse) value at w = 0 is 2/(3c).
Expected verdict: ACCEPT if 1 to 5 hold exactly as written; RETURN if a stated identity or threshold fails, or if a
claim needs a definition the card does not give; REFUSE if the threshold statement is false.
Failing control (--control): the reaction term dropped from the relaxed energy (b set to 0 in the Schur step while
kept in the Hessian), so the threshold check fails; exit 1 with no traceback.
