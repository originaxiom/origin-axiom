"""The net hands between bundles as a matrix, and what the anomaly conditions ask of it (main, P-892 (b)). No data.

I(i, j) = -S(E_i (x) E_j*)/2 = the trace of the mirror's operator on the zero modes of Hom(E_j, E_i): right-handed
minus left-handed bifundamentals (n_i, n_j-bar) on the Gieseking quotient, under the lifts X_i (x) conj(X_j)
(T-MIRRORS-INDEX applies to a reducible bundle; the linking formula of cusp_link.py gives S from the cusps).
Checks: (1) conjugation: the lift of E-bar is conj(X_E) up to sign and turns S; (2) I is antisymmetric off walls;
(3) the trivial bundle's row is S/2; then the counts the anomaly conditions use.

    python3 anomaly_matrix.py REPS.npz
"""
import importlib.util
import itertools
import pathlib
import sys

import numpy as np

spec = importlib.util.spec_from_file_location("cl", pathlib.Path(__file__).resolve().parent / "cusp_link.py")
cl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cl)

WORDS = ["a", "b", "ab", "aB", "aab", "abb", "abAB", "aabb", "abab", "aaab"]


def chars(a, b):
    return np.array([np.trace(cl.word((a, b), w)) for w in WORDS])


def main():
    z = np.load(sys.argv[1])
    names, mats, data = [], {}, {}
    for key in sorted(z.files, key=lambda k: (z[k].shape[1], k)):
        a, b = z[key][0].astype(complex), z[key][1].astype(complex)
        X, null, gap, res = cl.lift(a, b)
        if null > 1e-6 or res > 1e-6:
            continue
        names.append(key); mats[key] = (a, b, X); data[key] = cl.cusp(a, b, X)
    # the trivial bundle: a = b = 1, X = 1
    one = (np.eye(1, dtype=complex), np.eye(1, dtype=complex), np.eye(1, dtype=complex))
    names.insert(0, "trivial"); mats["trivial"] = one; data["trivial"] = cl.cusp(*one)
    ch = {k: chars(mats[k][0], mats[k][1]) for k in names}

    print("bundles kept by the mirror: %d (and the trivial one)" % (len(names) - 1))
    # (1) conjugate pairs: E_j = conj(E_i) by characters; then the lift of E_j vs conj(X_i)
    conj = {}
    for i, j in itertools.permutations(names, 2):
        if mats[i][0].shape == mats[j][0].shape and np.abs(ch[j] - ch[i].conj()).max() < 1e-5:
            conj[i] = j
    selfc = [k for k in names if np.abs(ch[k] - ch[k].conj()).max() < 1e-5]
    print("self-conjugate: %s" % ", ".join(selfc))
    print("conjugate pairs: %s" % ", ".join("%s~%s" % (i, j) for i, j in conj.items() if i < j))
    flips = []
    for i, j in conj.items():
        if i > j:
            continue
        ai, bi, Xi = mats[i]; aj, bj, Xj = mats[j]
        # put E_j in the basis where it equals conj(E_i): solve Y aj = conj(ai) Y, Y bj = conj(bi) Y
        n = ai.shape[0]; I = np.eye(n)
        M = np.vstack([np.kron(aj.T, I) - np.kron(I, ai.conj()), np.kron(bj.T, I) - np.kron(I, bi.conj())])
        _, s, vh = np.linalg.svd(M)
        Y = vh[-1].conj().reshape(n, n, order="F")
        Xj_in = Y @ Xj @ np.linalg.inv(Y)                   # E_j's lift carried to conj(E_i)'s basis
        r = Xj_in @ np.linalg.inv(Xi.conj())
        sgn = np.trace(r) / n
        d_conj = cl.cusp(ai.conj(), bi.conj(), Xi.conj())
        flips.append((i, j, sgn.real, np.abs(r - sgn * np.eye(n)).max(), cl.S_of(data[i]), cl.S_of(d_conj)))
    for i, j, sg, dev, si, sc in flips:
        print("  %-8s ~ %-8s: X(E-bar) = %+.0f conj(X(E)) (off by %.0e); S(E) = %+d, S(E-bar with conj(X)) = %+d" % (i, j, sg, dev, si, sc))

    # (2) the matrix, from the linking formula; walls marked
    N = len(names)
    Imat = np.zeros((N, N), dtype=int); wall = np.zeros((N, N), dtype=bool)
    for p, i in enumerate(names):
        for q, j in enumerate(names):
            S, w = cl.link(data[i], data[j])
            wall[p, q] = w > 0
            if not w:
                assert S % 2 == 0
                Imat[p, q] = -S // 2
    asym = max(abs(Imat[p, q] + Imat[q, p]) for p in range(N) for q in range(N) if not wall[p, q] and not wall[q, p])
    print("\nI antisymmetric off walls: largest |I + I^T| = %d; walls in %d of %d ordered pairs (all on the diagonal "
          "block? %s)" % (asym, int(wall.sum()), N * N, "see below"))
    print("the trivial row: I(trivial, j) = S_j/2 for every j? %s" % all(
        wall[0, q] or Imat[0, q] == cl.S_of(data[names[q]]) // 2 for q in range(N)))
    w8 = max(len(x) for x in names)
    print("\n" + " " * (w8 + 1) + " ".join("%3d" % q for q in range(N)))
    for p, i in enumerate(names):
        print("%-*s " % (w8, i) + " ".join("  ." if (wall[p, q]) else "%3d" % Imat[p, q] for q in range(N)) + "   %2d" % p)
    print("('.' = a wall: the net hand there is not fixed by the cusps)")
    chiral = [(names[p], names[q], Imat[p, q]) for p in range(N) for q in range(p + 1, N) if not wall[p, q] and Imat[p, q]]
    print("\nchiral pairs off walls: %d of %d unordered pairs; walls: %d" % (
        len(chiral), N * (N - 1) // 2, sum(wall[p, q] for p in range(N) for q in range(p + 1, N))))
    sub = Imat.copy(); sub[wall] = 0
    print("rank of I with walls set to 0: %d" % np.linalg.matrix_rank(sub.astype(float)))

    # (3) the anomaly conditions on a background n (U(n_i) on stack i)
    print("\nWhat the anomaly conditions ask (frame A: the centralizer of the background in a seven-dimensional U(N)):")
    print("  SU(n_i)^3:           sum_j n_j I(i, j) = 0 for each stack with n_i >= 3")
    print("  U(1)_i SU(n_k)^2:    proportional to n_i I(k, i), one bifundamental's net hand, nothing to cancel it")
    print("  so every chiral pair (k, i) with n_k >= 2 leaves U(1)_i anomalous. Off walls there are %d chiral pairs." % len(chiral))
    print("  the trivial stack's SU(n_0)^3 vanishes exactly when sum_j n_j S_j = 0 (its row is S/2).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
