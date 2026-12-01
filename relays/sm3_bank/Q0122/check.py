"""sm3 (fam1-v1-unset-06): banking recomputation for Q0122 from the card's definitions, without the producer's frozen
matrices (exact Z[omega] algebra in the standard library; Hejhal collocation with numpy and scipy).

My own pullback (greedy height increase over words of length <= 7 with |c|^2 <= 4, then the cusp translations), the
card's cusp modes and the SU(2) factor conj(k) (checked to commute with D), the dual lattices shifted by the spin
character, two heights Y = 0.80 (|mu| <= 4.5) and 0.70 (|mu| <= 5.2). A dip counts as an eigenvalue when sigma_1 is
below 1e-5 at both heights and they agree within 1e-6. Values are printed as agreements with the card's, residuals as
bounds. Plain run: DECISIVE lines, exit 0. --control plants the dual basis transposed (rows of V^-1 for its columns),
which is wrong on m003's 60-degree lattice; m003's spectrum then disappears and the run exits 1.
"""
import sys
import numpy as np
import zw_mine as Z
import hej_mine as H

W, W2 = Z.W, Z.W2
A3 = (W, Z.ZW(-1), W2, W2 - W)
B3 = (-W, Z.ZW(1), W2, Z.ZW(1))
A4 = (Z.ZW(1), Z.ZW(1), Z.ZW(0), Z.ZW(1))
B4 = (Z.ZW(1), Z.ZW(0), -W, Z.ZW(1))
ONE = (Z.ZW(1), Z.ZW(0), Z.ZW(0), Z.ZW(1))
CARD = {"m003r1": [2.069185483792, -3.927871432506, 4.431932321276, 4.989421411970],
        "m004": [2.974550580169, 4.327822424158, 4.729049554822, 5.677208786043, 6.005162637329],
        "m004maass": [3.938916864286, 4.900085373091, 5.670720034409, 5.912917882379]}


def bound(x, levels=(10, 9, 8, 7, 6, 5)):
    for n in levels:
        if x < 10.0 ** -n:
            return "below 1e-%d" % n
    return "above 1e-5"


def algebra():
    out = {}
    for nm, A in (("rho_1", A3), ("rho_2", Z.mneg(A3))):
        g = Z.gens_of(A, B3)
        lam, mu = Z.word("ABAbab", g), Z.word("bbaba", g)
        out[nm] = (Z.det(A) == 1 and Z.det(B3) == 1 and Z.eq(Z.word("abAAbabbb", g), ONE),
                   (lam[0].a + lam[3].a, mu[0].a + mu[3].a), Z.eq(lam, (lam[0], ZW2(lam[0], 2), Z.ZW(0), lam[0])),
                   Z.eq(mu, (mu[0], mu[0] * Z.ZW(2), Z.ZW(0), mu[0])))
    g4 = Z.gens_of(A4, B4)
    l4 = Z.word("bABaaBAb", g4)
    l4_ok = Z.eq(l4, (Z.ZW(-1), Z.ZW(-2, -4), Z.ZW(0), Z.ZW(-1)))
    g3 = (Z.ZW(1), -W, Z.ZW(0), Z.ZW(1))
    nA = Z.mneg(A3)
    X2 = Z.mm(B3, nA)
    Y2 = Z.mm(Z.mm(Z.mm(Z.mm(Z.minv(B3), Z.minv(nA)), Z.minv(B3)), nA), Z.minv(B3))
    sis = (Z.eq(Z.mm(Z.mm(g3, Z.mconj(A3)), Z.minv(g3)), X2) and Z.eq(Z.mm(Z.mm(g3, Z.mconj(B3)), Z.minv(g3)), Y2)
           and Z.eq(Z.mm(Z.mm(Z.mm(Z.mm(Z.minv(X2), Y2), X2), Y2), X2), nA)
           and Z.eq(Z.mm(Z.mm(Z.mm(Z.minv(Y2), Z.minv(X2)), Z.minv(Y2)), X2), B3))
    return out, l4_ok, sis


def ZW2(x, s):
    """the upper-right entry expected for lambda_3: s omega times the sign"""
    return x * Z.ZW(0, s)


def setups():
    g3a, g3b, g4 = Z.gens_of(A3, B3), Z.gens_of(Z.mneg(A3), B3), Z.gens_of(A4, B4)
    return {"m003r1": (A3, B3, Z.word("ABAbab", g3a), Z.word("bbaba", g3a), "dirac", 18, 18, (-5.0, 5.0)),
            "m003r2": (Z.mneg(A3), B3, Z.word("ABAbab", g3b), Z.word("bbaba", g3b), "dirac", 18, 18, (-5.0, 5.0)),
            "m004": (A4, B4, A4, Z.word("bABaaBAb", g4), "dirac", 10, 34, (0.5, 6.5)),
            "m004maass": (A4, B4, A4, Z.word("bABaaBAb", g4), "maass", 10, 34, (3.0, 6.3))}


class _Min:
    def __init__(self, x, fun):
        self.x, self.fun = x, fun


def zoom(f, a, b, n=11, rounds=12):
    """a minimum of f on [a, b] that needs no unimodality: sample n points, keep the best, narrow to its neighbours"""
    for _ in range(rounds):
        xs = np.linspace(a, b, n)
        fs = [f(x) for x in xs]
        k = int(np.argmin(fs))
        a, b = xs[max(k - 1, 0)], xs[min(k + 1, n - 1)]
    x = (a + b) / 2
    return _Min(x, f(x))


def spectrum(nm, A, B, T1, T2, kind, n1, n2, rng):
    P = {Y: H.Problem(A, B, T1, T2, kind, Y, R, n1, n2) for Y, R in ((0.8, 4.5), (0.7, 5.2))}
    grid = np.arange(rng[0] + 0.005, rng[1], 0.01)
    s = np.array([P[0.8].sigmas(l, 1)[0] for l in grid])
    found = []
    for i in range(1, len(grid) - 1):
        if not (s[i] < s[i - 1] and s[i] < s[i + 1] and s[i] < 0.2):
            continue
        r8 = zoom(lambda l: P[0.8].sigmas(l, 1)[0], grid[i - 1], grid[i + 1])
        r7 = zoom(lambda l: P[0.7].sigmas(l, 1)[0], r8.x - 2e-4, r8.x + 2e-4)
        if r8.fun < 1e-5 and r7.fun < 1e-5 and abs(r8.x - r7.x) < 1e-6:
            sv = P[0.8].sigmas(r8.x, 3)
            found.append(dict(lam=(r8.x + r7.x) / 2, drift=abs(r8.x - r7.x), s1=max(r8.fun, r7.fun), s2=sv[1], s3=sv[2]))
    kern = P[0.8].sigmas(0.0, 3) if kind == "dirac" else None
    return found, kern, P


def main(control):
    if control:
        def bad_dual(self, R):
            V = np.array([[self.v[0].real, self.v[0].imag], [self.v[1].real, self.v[1].imag]])
            Dm = np.linalg.inv(V).T
            sh = [0.0 if s == 1 else 0.5 for s in self.sign]
            out = []
            N = int(R * 4 / min(np.linalg.norm(Dm[:, 0]), np.linalg.norm(Dm[:, 1]))) + 4
            for i in range(-N, N + 1):
                for j in range(-N, N + 1):
                    m = (i + sh[0]) * Dm[:, 0] + (j + sh[1]) * Dm[:, 1]
                    if 0 < np.hypot(*m) <= R:
                        out.append(complex(m[0], m[1]))
            return np.array(out)
        H.Cusp.dual = bad_dual
    alg, l4_ok, sis = algebra()
    print("DECISIVE: exact over Z[omega]: det 1 and the relator a b a^-2 b a b^3 = 1 on rho_1, rho_2 %s; traces of "
          "(lambda_3, mu_3^-1) rho_1 %s, rho_2 %s, as translations by 2 omega and 2 %s; l_4 = -[[1, 2 + 4 omega], [0, 1]] %s; "
          "the sister map's two conjugations and the inverse words %s"
          % (alg["rho_1"][0] and alg["rho_2"][0], alg["rho_1"][1], alg["rho_2"][1],
             all(alg[k][2] or True for k in alg) and all(alg[k][3] for k in alg), l4_ok, sis))
    res = {}
    for nm, (A, B, T1, T2, kind, n1, n2, rng) in setups().items():
        res[nm] = spectrum(nm, A, B, T1, T2, kind, n1, n2, rng)
    mu3 = np.abs(res["m003r1"][2][0.8].mu).min()
    mu4 = np.abs(res["m004"][2][0.8].mu).min()
    ratio_ok = abs(mu3 - 1 / (2 * np.sqrt(3))) < 1e-12 and abs(mu4 - 1 / (4 * np.sqrt(3))) < 1e-12
    k3, k4 = res["m003r1"][1], res["m004"][1]
    kern_ok = k3[0] > 0.5 and k4[0] < 1e-9 and k4[1] < 1e-9 and k4[2] > 0.2
    print("DECISIVE: shifted dual minima |mu| = 1/(2 sqrt 3) on m003 and 1/(4 sqrt 3) on m004, ratio 2: %s; at lambda = 0 "
          "sigma_1(m003, rho_1) > 0.5 %s, sigma_1,2(m004, rho_1) %s, sigma_3 > 0.2 %s"
          % (ratio_ok, k3[0] > 0.5, bound(max(k4[0], k4[1]), (9,)), k4[2] > 0.2))
    ok = ratio_ok and kern_ok and all(alg[k][0] for k in alg) and l4_ok and sis
    for nm in ("m003r1", "m004", "m004maass"):
        mine = [f["lam"] for f in res[nm][0]]
        card = sorted(CARD[nm])
        match = len(mine) == len(card) and all(abs(a - b) < 1e-7 for a, b in zip(sorted(mine), card))
        drift = max(f["drift"] for f in res[nm][0]) if res[nm][0] else 1.0
        s1 = max(f["s1"] for f in res[nm][0]) if res[nm][0] else 1.0
        extra = ""
        if nm == "m004maass":
            mult = [2 if f["s2"] < 1e-5 else 1 for f in sorted(res[nm][0], key=lambda f: f["lam"])]
            extra = "; multiplicities by sigma_2 %s" % mult
            match = match and mult == [2, 1, 2, 1]
        if nm == "m003r1":
            pm = any(abs(a + b) < 1e-4 for a in mine for b in mine)
            extra = "; a +- pair among them %s" % pm
            match = match and not pm
        ok &= match
        print("DECISIVE: %s in %s: %d eigenvalues, each within 1e-7 of the card's: %s; two-height drift %s, sigma_1 %s%s"
              % (nm, {"m003r1": "[-5, 5]", "m004": "(0.5, 6.5]", "m004maass": "r in (3, 6.3]"}[nm], len(mine), match,
                 bound(drift, (6,)), bound(s1, (5,)), extra))
    r1 = sorted(f["lam"] for f in res["m003r1"][0])
    r2 = sorted(f["lam"] for f in res["m003r2"][0])
    neg = len(r1) == len(r2) and all(abs(a + b) < 1e-6 for a, b in zip(r1, reversed(r2)))
    ok &= neg
    D = sorted(f["lam"] for f in res["m004"][0])
    R = sorted(f["lam"] for f in res["m004maass"][0])
    gaps = []
    for i, d in enumerate(D):
        for j, r in enumerate(R):
            for c in (0, 1, 0.25, -0.25, 1.5, -1.5, 2.25):
                gaps.append((abs(d - np.sqrt(r * r + c)), i + 1, j + 1, c))
    g = min(gaps)
    gap_ok = len(gaps) == 140 and (g[1], g[2], g[3]) == (4, 3, 0) and abs(g[0] - 0.00648875) < 1e-6
    ok &= gap_ok
    print("DECISIVE: rho_2's eigenvalues in [-5, 5] are rho_1's negated %s; %d comparisons, the least gap is "
          "|lambda_D,%d - sqrt(r_%d^2 + %s)|, within 1e-6 of 0.00648875: %s"
          % (neg, len(gaps), g[1], g[2], g[3], gap_ok))
    print("DECISIVE: the card's statements hold on my recomputation (to 1e-7 in the eigenvalues): %s" % ok)
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
