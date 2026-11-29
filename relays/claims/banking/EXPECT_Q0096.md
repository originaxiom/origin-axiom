# Expectation, Q0096 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: CLAIM_2026-11-26_exhaustive_pure_listening_pro3_tower_chirality_and_boundary.md at 25fa5c41a (refiles Q0066,
Q0083). Read: the card, the queue record, and this seat's own verdict and script on Q0083.

This seat will compute, with its own code (relays/claims/banking/q0096_own.py, built on its q0083_own.py):
- S the step ranks [2, 2, 3, 7, 7, 7, 12] and |G_9| = 24 * 3^40, exactly, by the relator recursion, as in Q0083.
- K for m = 4..9: c_1 = [C, b_4^(3^(m-4))], c_2 = [C, y_3^(3^(m-4))] with b_4 = L^12, y_3 = L^4 R^4, [C, x] = C^-1 x^-1 C x, both in
  K_m, with F_3-independent translations at (3,3,3)'s fibre, so L_m = H_m + <c_1, c_2>. At m = 4 their orbit through
  (3,3,3) is the 9-point fibre. Expected true at every m.
- Q at m = 9, the K_9 elements whose translations, read at x_0 = 3(c_0 + 3u), x_1 = 3(c_1 + 3v) (u, v in {0, 1, 2}),
  are affine in (u, v) on every corner: the dimension of that subspace. Expected 10, so 2 non-affine, if this seat's
  reading of the jet coordinates (the fibre of the orbit point with those x_0, x_1) is the card's.
- C, W, X as in Q0083: the triality sectors mod 729, the five cusp seeds, the mod-243 freeze, and X_omega with
  z = Omega^-1 int_{i inf}^w eta^4, where the quartic values should be unchanged (the offset is a period). Expected
  [8.08974769971, 50.2550169851, 55.1418523174], 6.81626354298, 112.837332582.
- I 2I: the nine leaves X_kappa of trace triples (sizes against [1, 6, 6, 6, 16, 40, 40, 72, 74]), W_6's C-sectors on
  each, and the leaves with full halving (expected 0). chi_12 on S_-2^2 (expected [4920, 4920, 4560]).
- J J_k as written on O_{3^k}, k = 4, 5, 6: [P_J, V^2] on O^-. The C-twist's role is not clear from the card, so this
  seat will report what commutes.
Failing control: the carried relators dropped, as in Q0083.
Expected verdict: ACCEPT if all reproduce; RETURN if a stated value fails.
