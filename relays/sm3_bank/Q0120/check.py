"""sm3 (fam1-v1-unset-06): banking recomputation for Q0120 (P-630 at V = 0), the part decidable from its card: the
Jacobian spectra of the metallic trace maps T_1 to T_8 at their periodic points on the real compact part of I = 0.

T_m(x, y, z) = (y, U_(m-1)(y) z - U_(m-2)(y) x, U_m(y) z - U_(m-1)(y) x) (sympy for the Jacobian); the points
(cos 2 pi a, cos 2 pi b, cos 2 pi (a + b)) with M^p v = +-v mod Z^2, M = [[0, 1], [1, m]], enumerated exactly as w / D
with A w = 0 mod D (A = M^p -+ I, D = |det A|), for p <= 6 while the two groups hold at most 3 000 points together;
each point's minimal period q under T_m, the Jacobian of T_m^q, y = ln|mu| / (q ln lambda_m).
Plain run: DECISIVE lines, exit 0. --control iterates the torus with M = [[0, 1], [1, m + 1]] while T_m stays; the
solutions are then not periodic for T_m, exit 1.
"""
import sys, math
from fractions import Fraction
import numpy as np
import sympy as sp


def U(n, y):
    if n == -1:
        return sp.Integer(0)
    a, b = sp.Integer(0), sp.Integer(1)
    for _ in range(n):
        a, b = b, 2 * y * b - a
    return b


def maps(m):
    x, y, z = sp.symbols("x y z")
    T = sp.Matrix([y, U(m - 1, y) * z - U(m - 2, y) * x, U(m, y) * z - U(m - 1, y) * x])
    J = T.jacobian([x, y, z])
    return sp.lambdify((x, y, z), list(T), "numpy"), sp.lambdify((x, y, z), J.tolist(), "numpy")


def matpow(M, p):
    R = [[1, 0], [0, 1]]
    for _ in range(p):
        R = [[R[0][0] * M[0][0] + R[0][1] * M[1][0], R[0][0] * M[0][1] + R[0][1] * M[1][1]],
             [R[1][0] * M[0][0] + R[1][1] * M[1][0], R[1][0] * M[0][1] + R[1][1] * M[1][1]]]
    return R


def solutions(A):
    """v in [0, 1)^2 with A v in Z^2, exactly"""
    D = abs(A[0][0] * A[1][1] - A[0][1] * A[1][0])
    out = set()
    a, b = A[0]
    g = math.gcd(b, D)
    for w1 in range(D):
        r = (-a * w1) % D
        if r % g:
            continue
        base = (r // g) * pow(b // g, -1, D // g) % (D // g) if D // g > 1 else 0
        for t in range(g):
            w2 = base + t * (D // g)
            if (A[1][0] * w1 + A[1][1] * w2) % D == 0:
                out.add((Fraction(w1, D), Fraction(w2, D)))
    assert len(out) == D
    return out


def main(control):
    ok_all, rows, pmax = True, [], []
    for m in range(1, 9):
        T, J = maps(m)
        lam = (m + math.sqrt(m * m + 4)) / 2
        M = [[0, 1], [1, m + 1 if control else m]]
        p_hi = 0
        for p in range(1, 7):
            Mp = matpow([[0, 1], [1, m]], p)
            n = sum(abs((Mp[0][0] - s) * (Mp[1][1] - s) - Mp[0][1] * Mp[1][0]) for s in (1, -1))
            if n <= 3000:
                p_hi = p
        pmax.append(p_hi)
        pts = {}
        for p in range(1, p_hi + 1):
            Mp = matpow(M, p)
            for s in (1, -1):
                A = [[Mp[0][0] - s, Mp[0][1]], [Mp[1][0], Mp[1][1] - s]]
                for a, b in solutions(A):
                    P = (math.cos(2 * math.pi * a), math.cos(2 * math.pi * b), math.cos(2 * math.pi * (a + b)))
                    k = tuple(round(c, 9) for c in P)
                    pts.setdefault(k, (P, p))
        smooth, cone, periodic, ncone = set(), set(), True, 0
        for P, p in pts.values():
            X, q = np.array(P), None
            for j in range(1, p + 1):
                X = np.array(T(*X), float)
                if np.abs(X - np.array(P)).max() < 1e-7:
                    q = j
                    break
            if q is None:
                periodic = False
                continue
            X, Jq = np.array(P), np.eye(3)
            for _ in range(q):
                Jq = np.array(J(*X), float) @ Jq
                X = np.array(T(*X), float)
            ys = np.log(np.abs(np.linalg.eigvals(Jq))) / (q * math.log(lam))
            ys = {int(round(v)) for v in ys if abs(v - round(v)) < 1e-6} | ({None} if any(abs(v - round(v)) >= 1e-6 for v in ys) else set())
            is_cone = all(abs(abs(c) - 1) < 1e-12 for c in P)
            (cone if is_cone else smooth).update(ys)
            ncone += is_cone
        ok = periodic and smooth == {-1, 0, 1} and cone == {-2, 0, 2} and ncone == 4
        ok_all &= ok
        rows.append((m, p_hi, len(pts), periodic, sorted(smooth, key=str), sorted(cone, key=str), ncone))
    print("DECISIVE: period cutoffs (p <= 6, the two solution groups at most 3 000 points together) for m = 1 to 8: %s"
          % pmax)
    for m, p, n, per, sm, co, nc in rows:
        print("DECISIVE: T_%d, p <= %d: %d distinct points on the compact part of I = 0, all periodic under T_%d: %s; y at "
              "smooth points %s, at the %d cone points %s" % (m, p, n, m, per, sm, nc, co))
    print("DECISIVE: not decidable from the card: the comparison with B1788's per-line exponent sets on B1785's 662 lines "
          "(main's code and census file, and the tropical prediction as Q0109's card defines it), so the 96 lines and the "
          "verdict on P-630's lead; the card is returned")
    return ok_all


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
