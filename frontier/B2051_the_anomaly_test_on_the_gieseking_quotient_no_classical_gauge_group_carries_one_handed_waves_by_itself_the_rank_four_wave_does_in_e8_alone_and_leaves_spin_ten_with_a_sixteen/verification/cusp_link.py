"""The net hand between two bundles, from their cusps alone (main, P-892 (b)). No data.

For a flat unitary bundle E on the figure-eight that the mirror keeps, with lift X (X R(a) = R(a) X,
X R(b) = R(b a b^-1) X, X X = R(a)):
  W = {R(l) = -1}, U = {R(l) = +1}, l = BabAAbaB. X keeps both; on each, an eigenvalue of X is (sign) e(alpha/2), with
  e(alpha) the eigenvalue of R(a) and alpha in [0, 1) (on W, alpha = 0 is a wall).
Claim (the linking formula): for two such bundles E_i, E_j, with the lift X_i (x) conj(X_j) on E_i (x) E_j*,
  S(E_i (x) E_j*) = K(W_i, U_j) - K(W_j, U_i),   K(W, U) = sum over w in W, u in U of eps_w delta_u sgn(alpha_w - beta_u),
since the blocks of W(E_i (x) E_j*) with l-eigenvalue other than -1 on E_i come in pairs the lift exchanges.
This script: (1) the record's longitude convention on the exact holonomy; (2) each bundle's lift and cusp data, S
against agy-exp's M87 table; (3) the formula against a direct computation of S on the tensor product.

    python3 cusp_link.py REPS.npz [MAXRANK]
"""
import sys
import numpy as np

np.set_printoptions(linewidth=160)
e = lambda s: np.exp(2j * np.pi * s)
TOL = 1e-6


def word(mats, w):
    a, b = mats
    A, B = np.linalg.inv(a), np.linalg.inv(b)
    d = {"a": a, "b": b, "A": A, "B": B}
    out = np.eye(a.shape[0], dtype=complex)
    for ch in w:
        out = out @ d[ch]
    return out


def check_longitude():
    w = e(1 / 3)
    a = np.array([[1, 1], [0, 1]], dtype=complex)
    b = np.array([[1, 0], [-w, 1]], dtype=complex)
    l = word((a, b), "BabAAbaB")
    want = np.array([[-1, 2 * np.sqrt(3) * 1j], [0, -1]])
    rel = word((a, b), "AbaBa") - word((a, b), "bAbaB")
    return np.abs(l - want).max(), np.abs(rel).max()


def lift(a, b):
    """The intertwiner X with X a = a X and X b = (b a b^-1) X, scaled to X X = a; unique up to sign for irreducible."""
    n = a.shape[0]
    I = np.eye(n)
    bab = b @ a @ np.linalg.inv(b)
    # column-major vec: vec(P X Q) = (Q^T kron P) vec(X)
    M = np.vstack([np.kron(a.T, I) - np.kron(I, a), np.kron(b.T, I) - np.kron(I, bab)])
    _, s, vh = np.linalg.svd(M)
    null = s[-1] / s[0]
    gap = s[-2] / s[0]
    X = vh[-1].conj().reshape(n, n, order="F")
    c = (X @ X @ np.linalg.inv(a))
    lam = np.trace(c) / n
    X = X / np.sqrt(lam)
    res = max(np.abs(X @ a - a @ X).max(), np.abs(X @ b - bab @ X).max(), np.abs(X @ X - a).max())
    return X, null, gap, res


def cusp(a, b, X):
    """W- and U-data: lists of (alpha, sign)."""
    l = word((a, b), "BabAAbaB")
    out = {}
    for name, lam in (("W", -1.0), ("U", 1.0)):
        _, s, vh = np.linalg.svd(l - lam * np.eye(a.shape[0]))
        k = int((s < 1e-7 * max(1.0, s[0])).sum())
        Q = vh[len(s) - k:].conj().T if k else np.zeros((a.shape[0], 0))
        data = []
        if k:
            XQ = Q.conj().T @ X @ Q
            leak = np.abs(X @ Q - Q @ XQ).max()
            assert leak < 1e-6, ("X does not keep", name, leak)
            ev = np.linalg.eigvals(XQ)
            for x in ev:
                al = (np.angle(x * x) / (2 * np.pi)) % 1.0
                if al > 1 - 1e-6:
                    al = 0.0
                sg = (x / e(al / 2)).real
                assert abs(abs(sg) - 1) < 1e-5, ("sign not +-1", sg)
                data.append((al, 1 if sg > 0 else -1))
        out[name] = data
    # the joint spectrum of (R(l), R(a)): eigenvectors of a generic combination of the two commuting unitaries
    Mx = l + 0.37 * e(0.131) * a
    _, V = np.linalg.eig(Mx)
    joint = []
    for k in range(V.shape[1]):
        v = V[:, k] / np.linalg.norm(V[:, k])
        lam = v.conj() @ l @ v
        y = v.conj() @ a @ v
        joint.append((lam / abs(lam), (np.angle(y) / (2 * np.pi)) % 1.0))
    out["joint"] = joint
    return out


def S_of(data):
    return sum(s for _, s in data["W"])


def K(Wd, Ud):
    tot, walls = 0, 0
    for al, ep in Wd:
        for be, de in Ud:
            d = al - be
            if abs(d) < 1e-7:
                walls += 1
            else:
                tot += ep * de * (1 if d > 0 else -1)
    return tot, walls


def circ(x, y):
    d = (x - y) % 1.0
    return min(d, 1.0 - d)


def link(di, dj):
    k1, _ = K(di["W"], dj["U"])
    k2, _ = K(dj["W"], di["U"])
    walls = sum(1 for lam, al in di["joint"] for mu, be in dj["joint"]
                if abs(lam / mu + 1) < 1e-6 and circ(al, be) < 1e-6)
    return k1 - k2, walls


def direct(ai, bi, Xi, aj, bj, Xj):
    a = np.kron(ai, aj.conj())
    b = np.kron(bi, bj.conj())
    X = np.kron(Xi, Xj.conj())
    d = cusp(a, b, X)
    walls = sum(1 for lam, al in d["joint"] if abs(lam + 1) < 1e-6 and circ(al, 0.0) < 1e-6)
    return S_of(d), walls


def main():
    z = np.load(sys.argv[1])
    maxrank = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    dl, dr = check_longitude()
    print("longitude BabAAbaB on the exact holonomy: off by %.1e; the relation AbaBa = bAbaB: off by %.1e" % (dl, dr))
    data, mats = {}, {}
    for key in sorted(z.files, key=lambda k: (z[k].shape[1], k)):
        a, b = z[key][0].astype(complex), z[key][1].astype(complex)
        X, null, gap, res = lift(a, b)
        if null > 1e-6 or res > 1e-6:
            print("%-10s rank %2d  not kept by the mirror (lift null %.0e, residual %.0e): left out" % (key, a.shape[0], null, res))
            continue
        d = cusp(a, b, X)
        data[key], mats[key] = d, (a, b, X)
        print("%-10s rank %2d  lift: null %.0e gap %.2f residual %.0e  |W| %d |U| %d  S = %+d  (W alphas %s)" % (
            key, a.shape[0], null, gap, res, len(d["W"]), len(d["U"]), S_of(d),
            " ".join("%.3f%s" % (al, "+" if s > 0 else "-") for al, s in sorted(d["W"]))))
    keys = [k for k in data if mats[k][0].shape[0] <= maxrank]
    print("\nthe linking formula against S computed on the tensor product, ranks <= %d (%d bundles, %d ordered pairs):" % (
        maxrank, len(keys), len(keys) ** 2))
    worst, n, nw = 0, 0, 0
    for i in keys:
        for j in keys:
            L, lw = link(data[i], data[j])
            Sd, dw = direct(*mats[i], *mats[j])
            n += 1
            if lw or dw:
                nw += 1
                if lw != dw:
                    print("  walls disagree at", i, j, lw, dw)
                continue
            if L != Sd:
                worst += 1
                print("  MISMATCH", i, j, "formula", L, "direct", Sd)
    print("  %d pairs: %d with a wall (counted alike by both: %s), %d mismatches" % (n, nw, "yes", worst))
    return 1 if worst else 0


if __name__ == "__main__":
    sys.exit(main())
