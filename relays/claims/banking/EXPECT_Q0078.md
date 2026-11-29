# Expectation, Q0078 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: CLAIM_2026-11-24_p642_laundering_group_finite_model.md (refiles Q0060). Read: the card and the queue record only.

What this seat will compute with its own code (relays/claims/banking/q0078_own.py), from the card's definitions:
- N = 15: g_3, g_5, g_15 and, for each u in (Z/15)^x, U_T, U_S, U_L, U_A, P_15 = U_S^2 as written; the kernel of u on
  (g_3, g_5, g_15, tr U_A, tr U_A^2, tr(P_15 U_A), sqrt(15) tr U_S). Expected {1, 4}, quotient V_4 of exponent 2.
- The single Weyl chords W(1, 0), W(0, 1) as written: the kernel of (tr(W(1,0) U_A), tr(W(0,1) U_A)). Expected {1}.
- The count |{(a, b) mod 15 : (a + 2b)(a + b) - b^2 = 1}|. Expected 40 (4 mod 3 times 10 mod 5).
- Over Z[omega]/(15): A_4, B_4, Sym^2 as written; tr Sym^2(A_4 B_4)^k against tr Sym^2(B_4 A_4)^k for k = 1, 2, 3, and
  the number of non-zero entries of M_chord mod 15. Expected equal traces and 6 of 9.
- The sign vectors (s_u(g_3), s_u(g_5), s_u(g_15), s_theta) over (Z/15)^x x <theta>, with theta negating M_chord and fixing the Gauss
  sums: F_2-rank. Expected 3, group of order 8.
- N = 105: the Galois signs of g_3, g_5, g_7 for the 48 units (checked against the Legendre symbols), the F_2-rank of
  ((u/3), (u/5), (u/7)) and of ((u/3), (u/5)(u/7)). Expected 3 and 2.
Failing control: g_5's character replaced by the trivial one, which must change the kernel.
Expected verdict: ACCEPT, if the definitions build as written. A convention mismatch (e.g. the sign of U_S, which here
is only seen through traces) would be reported and would not by itself return the card.
