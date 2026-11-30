"""sm3 (fam1-v1-unset-06): banking recomputation for Q0043 (SM-R610), the parts computable from the card's definitions.

rho(S) = zeta_8 P, rho(T) = zeta_8 L^-1; chi_eta^a(S) = e^(-pi i a/4), chi_eta^a(T) = e^(2 pi i a/24);
chi_k(rho) = d + d k/12 - alpha(e^(pi i k/2) rho(S)) - alpha((e^(pi i k/3) rho(S) rho(T))^-1) - alpha(rho(T)),
alpha the sum of the eigenvalues' turns in [0, 1). The turns are read from 40-digit eigenvalues and snapped to the
grid of 1/96, with the distance to the grid checked. W46's puncture pieces are not built (not stated on the card).
Plain run: DECISIVE lines, exit 0. --control plants rho(S) = zeta_8 I (no swap); C8's count then fails, and the run
exits 1.
"""
import sys
from fractions import Fraction as F
import mpmath as mp

mp.mp.dps = 40
Z8 = mp.exp(2j * mp.pi / 8)
P = mp.matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
Linv = mp.matrix([[1, 0, 0], [0, 0, 1], [0, -1, 0]])


def turns(M):
    ev = mp.eig(M)[0]
    out = []
    for e in ev:
        th = mp.arg(e) / (2 * mp.pi)
        th = th - mp.floor(th)
        fr = F(int(mp.nint(th * 96)), 96)
        assert abs(th - mp.mpf(fr.numerator) / fr.denominator) < mp.mpf(10) ** -25, th
        assert abs(abs(e) - 1) < mp.mpf(10) ** -25
        out.append(fr % 1)
    return out


def alpha(M):
    return sum(turns(M), F(0))


def rep(a, control):
    """(rho (x) chi_eta^a)(S), (T)"""
    RS = Z8 * (mp.eye(3) if control else P) * mp.exp(-1j * mp.pi * a / 4)
    RT = Z8 * Linv * mp.exp(2j * mp.pi * a / 24)
    return RS, RT


def chi(k, a, control=False):
    RS, RT = rep(a, control)
    d = 3
    kk = mp.mpf(k.numerator) / k.denominator
    A1 = alpha(mp.exp(1j * mp.pi * kk / 2) * RS)
    A2 = alpha(mp.inverse(mp.exp(1j * mp.pi * kk / 3) * RS * RT))
    A3 = alpha(RT)
    return d + d * k / 12 - A1 - A2 - A3


def main(control):
    RS, RT = rep(0, control)
    # det rho = chi_eta^c0
    dS, dT = mp.det(RS), mp.det(RT)
    c0 = [c for c in range(24) if abs(dT - mp.exp(2j * mp.pi * c / 24)) < 1e-25 and abs(dS - mp.exp(-1j * mp.pi * c / 4)) < 1e-25]
    allowed = [r for r in range(0, 24, 4) if mp.norm((rep(r, control)[0]) ** 2 - mp.exp(-1j * mp.pi * mp.mpf(3) / 2) * mp.eye(3)) < 1e-25]
    c8 = [chi(F(3, 2) + 12 * n, 0, control) for n in range(5)]
    w134 = [-chi(F(3, 2) + F(24 * n, 2), 0 + 24 * n, control) for n in range(5)]
    c = lambda r, m: 9 + 3 * (r + m)
    whole = [(r, 24 * n) for r in allowed for n in range(-4, 5) if c(r, 24 * n) % 24 == 0]
    adm = [(r, m) for r in allowed for m in range(-24, 25) if c(r, m) % 24 == 0]
    idx0 = {(r, m): -chi(F(3, 2) + F(m, 2), r + m, control) for r, m in adm}
    three0 = sorted(abs(m) for (r, m), v in idx0.items() if abs(v) == 3)
    # K2: weights of the 27 and the 16 from E6's 27 (Bourbaki), SU(3) on node 3, SU(2) on node 6
    edges = [(1, 3), (3, 4), (4, 5), (5, 6), (2, 4)]
    A = [[2 if i == j else 0 for j in range(6)] for i in range(6)]
    for i, j in edges:
        A[i - 1][j - 1] = A[j - 1][i - 1] = -1
    top = (1, 0, 0, 0, 0, 0)
    seen, todo = {top}, [top]
    while todo:
        w = todo.pop()
        for i in range(6):
            if w[i] > 0:
                n = tuple(w[k] - A[i][k] for k in range(6))
                if n not in seen:
                    seen.add(n)
                    todo.append(n)
    W27 = sorted(seen)
    # psi charge 1 for the 16: psi = 3 x coweight of node 1 = number of alpha_1 subtracted, read off as charge 4 - 3 j
    import sympy as sp
    Ainv = sp.Matrix(A).inv()
    psi = [3 * Ainv[0, k] for k in range(6)]
    W16 = [w for w in W27 if sum(w[k] * psi[k] for k in range(6)) == 1]
    def wvec(Ws):
        return (F(1, 2) * sum(w[2] ** 2 for w in Ws), F(1, 2) * sum(w[5] ** 2 for w in Ws), len(Ws))
    w27, w16 = wvec(W27), wvec(W16)
    data = sorted({c(r, m) % 24 for r in allowed for m in range(-48, 49)})
    vanish27 = [cc for cc in data if all((wg * cc) % 24 == 0 for wg in w27)]
    vanish16 = [cc for cc in data if all((wg * cc) % 24 == 0 for wg in w16)]
    print("DECISIVE: det rho = chi_eta^%s; allowed twists at weight 3/2: %s" % (c0, allowed))
    print("DECISIVE: C8's count chi_(3/2+12n)(rho), n = 0..4: %s" % [str(x) for x in c8])
    print("DECISIVE: W134's index with no condition at m = 24n, r = 0: %s; minus it equals C8's count: %s"
          % ([str(x) for x in w134], [-x for x in w134] == c8))
    print("DECISIVE: whole units m = 24n admissible for an allowed r: %s" % whole)
    print("DECISIVE: admissible (r, m) with |m| <= 24: %s" % adm)
    print("DECISIVE: index with no puncture condition at those: %s" % sorted((k, str(v)) for k, v in idx0.items()))
    print("DECISIVE: least admissible |m| with three chiral 27s and no condition: %s" % (three0[0] if three0 else None))
    print("DECISIVE: K2 weights w(27) = %s, w(16) = %s" % ([str(x) for x in w27], [str(x) for x in w16]))
    print("DECISIVE: on the data c = 9 + 3(r + m) mod 24 = %s, the 27's anomaly vanishes at %s, the 16's at %s"
          % (data, vanish27, vanish16))
    refuted = (whole != [] or [str(x) for x in c8] != [str(3 * n) for n in range(5)]
               or [-x for x in w134] != c8
               or (three0 and three0[0] < 17) or vanish27 != [0])
    print("DECISIVE: a computable part refutes the card: %s; the 17/24 floor with W46's pieces: not computed" % refuted)
    return not refuted


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
