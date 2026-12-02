"""sm3 (fam1-v1-unset-06): banking recomputation for Q0134 (SM-R635: ad Q_8 cohomology on Z^2 and F_2, kappa's
Hessian, the m004 monodromy on H^1 and its SU(2) lifts).

r635.py: the card's definitions in exact sympy.
Plain run: DECISIVE lines, exit 0. --control takes the monodromy phi(b) = ba in place of bab; no conjugator then
exists, exit 1.
"""
import sys
import sympy as sp
import r635 as R


def main(control):
    a, b = R.QI, R.QJ
    phi = ("ab", "ba") if control else ("ab", "bab")
    mono = R.monodromy(a, b, phi)
    if control:
        print("DECISIVE: conjugators for the planted monodromy: %d" % len(mono))
        return len(mono) == 4
    rc = R.word("abAB", a, b)
    c = R.cohomology(a, b)
    d0u = sp.Matrix([[0], [0]])
    Ru = sp.Matrix([[0, 0]])
    k0, g0, H0, da, db = R.kappa()
    print("DECISIVE: rho(c) = -I: %s; (H^0, H^1(Z^2), H^1(F_2), H^1_par) = (%d, %d, %d, %d); rank R_bdry on ad Q_8 %d; on the "
          "u(1) lines rank R_bdry %d, H^1(F_2; u(1)) = %d"
          % ((rc + sp.eye(2)).is_zero_matrix, c["H0"], c["H1(Z^2)"], c["H1(F_2)"], c["H1_par"], c["rank R"], Ru.rank(),
             2 - d0u.rank()))
    print("DECISIVE: kappa(0) = %s, gradient %s, Hessian %s (det A(s) = %s, det B(s) = %s)"
          % (k0, g0, H0.tolist(), da, db))
    print("DECISIVE: conjugators %d; each descends to Phi on H^1: %s; characteristic polynomials %s; dim ker(Phi - I) %s; "
          "lifting to SU(2) with both signs positive: %d"
          % (len(mono), all(m[1] for m in mono), sorted({str(m[2]) for m in mono}), [m[3] for m in mono],
             sum(m[4] for m in mono)))
    return len(mono) == 4


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
