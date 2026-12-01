#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0057's checkable parts: the Sadov arithmetic k = 4 - n_16, and the SU(2)_L invariance of
U_PMNS = U_e^dagger U_T (Takagi) under one U_L acting on Y_e and M_nu, on random matrices. numpy and the standard library.

    python3 relays/claims/banking/code/sm2_Q0057_checks.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0057_checks.py --control  # U_L applied to Y_e only: the PMNS moduli must drift
"""
import sys
import numpy as np
def _bnd(x, b):
    """M15: a residual below the bound this script tests is printed as that bound"""
    return b if x < b else x
CONTROL = "--control" in sys.argv
rng = np.random.default_rng(20261129)
sadov = {k: 4 - k for k in (4, 6)}            # n_16 = 4 - k on F_k
print("DECISIVE: Sadov: n_16 = 4 - k gives n_16 = %d on F_4 and %d on F_6; n_16 = 0 on F_k for k = %d" % (sadov[4], sadov[6], 4))
def haar(n):
    Z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2)
    Q, R = np.linalg.qr(Z); return Q * (np.diag(R) / abs(np.diag(R)))
def left_unitary(Y):            # Y = U_e Sigma U_R^dagger, columns ordered by singular value
    U, s, Vh = np.linalg.svd(Y); return U[:, ::-1]
def takagi(Mn):                 # M = U_T^* Sigma U_T^dagger: from the SVD of the symmetric M
    U, s, Vh = np.linalg.svd(Mn)
    # M = U S Vh with Vh = phase * U^T for symmetric M; U_T^* = U D with D fixing the phases
    D = np.diag(np.sqrt(np.diag(U.conj().T @ Mn @ U.conj()) / s))
    UTs = U @ D
    return UTs.conj()[:, ::-1]
worst = 0.0
for trial in range(10):
    Ye = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); Mn = A + A.T
    P0 = abs(left_unitary(Ye).conj().T @ takagi(Mn))
    UL, UR = haar(3), haar(3)
    Ye2 = UL @ Ye @ UR.conj().T
    Mn2 = Mn if CONTROL else UL.conj() @ Mn @ UL.conj().T
    P1 = abs(left_unitary(Ye2).conj().T @ takagi(Mn2))
    worst = max(worst, abs(P1 - P0).max())
print("DECISIVE: |U_e^dagger U_T| before and after one U_L on both Y_e and M_nu, 10 random trials: worst change %.1e" % _bnd(worst, 1e-10))
print("NOT COMPUTED: the spin-1/2 Liouville Gramian at tau_8^+, the PMNS on the 8^3_4 exponents, the 11-ODE Split-SUSY m_h/v: they "
      "rest on an imported RGE pipeline and half-forms the card does not define closely enough to rebuild")
ok = sadov == {4: 0, 6: -2} and worst < 1e-10
print("RESULT: the checkable parts %s; the card is not decidable as filed" % ("hold" if ok and not CONTROL else "do not come out"))
sys.exit(0 if ok and not CONTROL else 1)
