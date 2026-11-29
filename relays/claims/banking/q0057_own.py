#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0057: an own check of the two parts of the card that need nothing it leaves
undefined, sharing nothing with the producer's code. No measured value is read or compared.
  T U_PMNS = U_e^dagger U_T, with Y_e = U_e S_e V_e^dagger (SVD) and M_nu = U_T^* Sigma U_T^dagger (Takagi, built here from
    the SVD of a complex symmetric matrix), is invariant up to rephasing under Y_e -> U_L Y_e U_R^dagger, M_nu -> U_L^* M_nu
    U_L^dagger, on 10 random inputs and rotations; measured by the moduli |U_PMNS|.
  K the index arithmetic k = 4 - n_16: n_16 = 0 at k = 4, n_16 = -2 at k = 6.
    python3 relays/claims/banking/q0057_own.py                  the decisive run
    python3 relays/claims/banking/q0057_own.py --plant-mixed    the failing control: M_nu rotated by U_L instead of U_L^*,
                                                                which must break the invariance
Exit 0 when both hold; 1 otherwise."""
import sys
import re as _re
_print = print
def _stable(s):
    """decisive lines free of machine noise: a number at or below 1e-9 in scientific notation prints as ~0, and a decimal
    with nine or more places as nine significant digits (M71 point 4)"""
    s = _re.sub(r"(?<![<>=] )-?\d+(?:\.\d+)?e([-+])(\d+)",
                lambda m: "~0" if float(m.group(0)) == 0 or (m.group(1) == "-" and int(m.group(2)) >= 9) else m.group(0), s)
    return _re.sub(r"-?\d+\.\d{9,}", lambda m: "%.9g" % float(m.group(0)), s)
def print(*a, **k):
    if a and isinstance(a[0], str) and a[0].startswith("DECISIVE:"):
        a = (_stable(a[0]),) + a[1:]
    _print(*a, **k)
import numpy as np

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-mixed"]):
    print("usage: no argument, or --plant-mixed"); sys.exit(2)
PLANT = ARGS == ["--plant-mixed"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False

rng = np.random.default_rng(57)
def haar(n):
    q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    return q * (np.diag(r) / np.abs(np.diag(r)))
def takagi(M):
    """M = U^* diag(s) U^dagger for complex symmetric M; via the SVD of M and the phase fix of U"""
    Uu, s, Vh = np.linalg.svd(M)
    # for symmetric M, M = Uu S Vh with Vh = D Uu^T for a diagonal unitary D (non-degenerate s)
    D = Vh @ Uu.conj()
    ph = np.sqrt(np.diag(D).astype(complex))
    W = Uu * ph                                   # M = W S W^T
    return W.conj(), s                            # U with M = U^* S U^dagger: U^* = W
def pmns(Ye, Mnu):
    Ue, _, _ = np.linalg.svd(Ye)
    UT, s = takagi(Mnu)
    return Ue.conj().T @ UT
worst, takagi_err = 0.0, 0.0
for _ in range(10):
    Ye = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); Mnu = A + A.T
    UT, s = takagi(Mnu)
    takagi_err = max(takagi_err, np.abs(UT.conj() @ np.diag(s) @ UT.conj().T - Mnu).max())
    UL, UR = haar(3), haar(3)
    Ye2 = UL @ Ye @ UR.conj().T
    Mnu2 = (UL if PLANT else UL.conj()) @ Mnu @ UL.conj().T
    P1, P2 = pmns(Ye, Mnu), pmns(Ye2, Mnu2)
    worst = max(worst, np.abs(np.abs(P1) - np.abs(P2)).max())
show("T the Takagi construction's residual; |U_PMNS| before and after a common left-handed rotation, worst over 10 trials",
     ("%.1e" % takagi_err, "%.1e" % worst), takagi_err < 1e-12 and worst < 1e-12)
n16 = lambda k: 4 - k
show("K k = 4 - n_16: n_16 at k = 4 and at k = 6", (n16(4), n16(6)), (n16(4), n16(6)) == (0, -2))
sys.exit(0 if ok else 1)
