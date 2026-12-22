# Expectation, Q0202 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0202.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05, commit 9bd831d7b),
new: equal occupation of a same-energy conjugate Dirac pair cancels the minimal temporal source pointwise in every channel
of the real gauge algebra; conjugation-invariant finite-rank densities do the same; the paired spatial current can be
nonzero. D8: premises P-887 and Q0008 (imports Q0183, B933, P-540); none is this seat's work.

This seat's own script (relays/claims/banking/q0202_own.py, numpy and the standard library) will compute, by its own route:
1. The spin conjugation J_s = i sigma_2 K: J_s^2 = -I, J_s commutes with c_j = i sigma_j (as antilinear maps), and
   J_s^-1 sigma_j J_s = -sigma_j.
2. The odd coefficient space as Q0008 states it: the semispin 128 of Spin(16) (built from 16 real-structure gamma
   matrices, restricted to one chirality), with a real orthonormal frame, K_E entrywise conjugation, R_a the 120 real
   skew generators of so(16) on it, T_a = i R_a Hermitian; check K_E commutes with R_a and K_E T_a K_E = -T_a. A
   generic real skew R in a small dimension is run as well, since the card's reach is a class.
3. For random psi in C^2 x C^128: <J psi, (I x T_a) J psi> = -<psi, (I x T_a) psi> and
   <J psi, (sigma_j x T_a) J psi> = +<psi, (sigma_j x T_a) psi> for every a and j, to 1e-12, so equal occupation
   gives j^0 = 0 pointwise and j^k doubled.
4. Random positive density matrices commuting with J (rho = sum_i n_i (P_i + J P_i J^-1)): tr(rho (I x T_a)) = 0
   for all a; and the card's local witness (spin sign +, charge q paired with spin sign -, charge -q) giving total
   temporal charge 0 and spatial third component 2q.
Expected verdict: ACCEPT if 1 to 4 hold as stated; RETURN if a sign or the pairing differs from the card's statement,
or an object the result needs is not defined on the card or in Q0008; REFUSE if a J-invariant density with nonzero
temporal source is found.
Failing control (--control): drop the internal conjugation K_E from J (spin conjugation alone); the temporal
cancellation then fails and the script exits 1 with no traceback.
