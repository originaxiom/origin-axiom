# Expectation, Q0091 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: CLAIM_2026-11-28_ul2_coupled_weave_weil_dirac_systole_identity_sister_index_and_uv_freeze.md (refiles Q0069).
Read: the card, the queue record, and this seat's own verdict and script on Q0069.

This seat will compute, with its own code (relays/claims/banking/q0091_own.py), from the card's definitions as now
written (g_C = -R^-1 L; G_{N,1} = sum z^(-inv2 b^2); rho(g_C) = rho(S^-1)^2 rho(R)^dagger rho(L); mismatched
rho(-L R^-1) = rho(S^-1)^2 rho(L) rho(R)^dagger):
- G in SL(2, Z), exactly, as multisets of integer matrices: W_+ W_- = W_- W_+, W_+ W_- = 3 I + S_6, W_+^* = W_-, and the
  traces of S_6's summands. Expected true, true, true, all 3.
- Weil_N for N = 3, 5, 9, 15: rho(g_C)^3 = I, (d_0, d_1, d_2), (1, 2, 0) at N = 3 expected.
- On O_27 (x) Weil_N: ||[W_+cpl, W_-cpl]||_F, matched below 1e-12 and mismatched above 50 at every N. The excess
  dim H_1 - dim H_2 on the three sisters at N = 3 and 15, expected [6, 6, 0]. The spectra on H_1 and H_2 at N = 3 for
  (3,3,3) and (3,3,15), expected [False, True].
- O_27, O_81 (x) Weil_3: eigenvalues of modulus 6 (expected none), max |ev|^2 at 27 (expected 28), max |ev| at 81
  (expected 5.919044). O_243: J_pull as written, J J^dagger = I, J W_243 = W_81 J, and the largest modulus on ker J_pull at
  both ends of the spectrum, expected 5.67209 < 5.919044 - 0.24.
- G_27 / H for H = {1}, <L>, <LR>, <C>: dim H_1 - dim H_2 against 2 |Fix(C)|, expected [0, 0, 0, 6].
Failing control: the mismatched rho(-L R^-1) in C_joint, which must break [W_+cpl, W_-cpl] = 0.
Expected verdict: ACCEPT if the definitions build as written. The normalising phase of G_{N,1} enters rho(g_C) and so
the charge labels. A mismatch there would be reported, and would return the card only if a stated value fails.
