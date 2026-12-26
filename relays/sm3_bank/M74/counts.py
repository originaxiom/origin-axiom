"""M74, questions 1 and 2: bendings and steps as classes of the history's group, and what the reversal done once and twice does to them. Own code.
python3 counts.py DIRECTORY [--control]   (the control lets the reversal carry the sign of record a whether it keeps it or not: exit 1)"""
import glob, itertools, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, os.pardir, "M69"))
from words import lift, red, inv, app, comp

CONTROL = "--control" in sys.argv
ETA = np.diag([-1.0, 1, 1, 1])
iv = lambda m: ETA @ m.T @ ETA if len(m) == 4 else m
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""), flush=True)


def null(M, tol=1e-7):
    u, s, vt = np.linalg.svd(M)
    r = int((s > tol * s[0]).sum())
    gap = (s[r - 1] / s[0], (s[r] / s[0]) if r < len(s) else 0.0)
    return vt[r:].T, gap


def expo(h):
    return np.array([[sum(int(np.sign(x)) for x in h[k] if abs(x) == j) for k in (1, 2)] for j in (1, 2)])


LL = {1: (1, 2), 2: (2,)}
P = {1: (2,), 2: (1,)}
N1 = {1: (-1,), 2: (2,)}
R1 = {1: (1, -2), 2: (2,)}
PIECES = [(f, expo(f)) for f in (LL, R1, P, N1)]


def lift_map(J):
    """a map of the two records with the numbers J: by steps that make the numbers smaller"""
    f, M = {1: (1,), 2: (2,)}, np.array(J)
    back = []
    seen = 0
    while not (np.abs(M) == np.abs(M)[0, 0] * np.eye(2) + (1 - np.abs(M)[0, 0]) * np.array([[0, 1], [1, 0]])).all() or np.abs(M).sum() != 2:
        best = min(((np.abs(M @ Q @ E @ Q.T).sum(), i, k) for i, E in enumerate((np.array([[1, 0], [1, 1]]), np.array([[1, 0], [-1, 1]]))) for k, Q in enumerate((np.eye(2, dtype=int), np.array([[0, 1], [1, 0]])))))
        i, k = best[1], best[2]
        E = (np.array([[1, 0], [1, 1]]), np.array([[1, 0], [-1, 1]]))[i]
        Q = (np.eye(2, dtype=int), np.array([[0, 1], [1, 0]]))[k]
        M = M @ Q @ E @ Q.T
        back.append((i, k))
        seen += 1
        assert seen < 200
    g = {k + 1: tuple(int(np.sign(M[j, k])) * (j + 1) for j in (0, 1) if M[j, k]) for k in (0, 1)}
    for i, k in reversed(back):                             # J = M E_n^-1 ... E_1^-1
        e = {1: (1, -2), 2: (2,)} if i == 0 else {1: (1, 2), 2: (2,)}
        if k:
            sw = {1: 2, 2: 1, -1: -2, -2: -1}
            e = {sw[a]: tuple(sw[x] for x in w) for a, w in e.items()}
        g = comp(g, e)
    assert (expo(g) == np.array(J)).all(), (expo(g), J)
    return g


def reversals(H):
    """whole-number matrices J, det +-1, with J H = +- H^-1 J, small ones"""
    Hi = np.rint(np.linalg.inv(H)).astype(int)
    out = []
    for e in (1, -1):
        A = np.kron(np.eye(2, dtype=int), H.T) - e * np.kron(Hi, np.eye(2, dtype=int))
        u, s, vt = np.linalg.svd(A.astype(float))
        r = int((s > 1e-9 * s[0]).sum())
        if r == 4:
            continue
        # whole-number solutions: x and y free, small
        for p, q in itertools.product(range(-60, 61), repeat=2):
            for r_, s_ in ():
                pass
        rng_ = range(-40, 41)
        B = vt[r:].T
        # two of the four entries fix the rest
        for idx in itertools.combinations(range(4), 2):
            S = B[list(idx)]
            if abs(np.linalg.det(S)) > 1e-6:
                break
        Si = np.linalg.inv(S)
        g = np.array(list(itertools.product(rng_, repeat=2)), float)
        V = (B @ Si @ g.T).T
        W = np.rint(V)
        good = (np.abs(V - W).max(1) < 1e-6)
        W = W[good].astype(int)
        d = W[:, 0] * W[:, 3] - W[:, 1] * W[:, 2]
        out += [w.reshape(2, 2) for w in W[np.abs(d) == 1]]
    out.sort(key=lambda m: np.abs(m).sum())
    return out


files = sorted(glob.glob(os.path.join(sys.argv[1], "gen_*.npz")), key=lambda f: (len(f), f))
more, rev_rows, twice_bad, trace_bad = [], [], [], []
print("run; bendings of the one hand and of the other, without a sign and with each kept sign; closed steps with it")
for f in files:
    nm = os.path.basename(f)[4:-4]
    d = np.load(f)
    G = {1: d["A"], 2: d["B"], "t": d["T"]}
    h = lift(tuple(int(c == "F") for c in nm))
    H = expo(h)
    signs = [q for q in ((0, 1), (1, 0), (1, 1)) if tuple(np.array(q) @ H % 2) == q]

    def rep(q, tau, dim):
        """matrices of a, b, t: space-time or one number, with the signs"""
        e = lambda k: (-1.0) ** q[k - 1]
        if dim == 4:
            return {1: e(1) * G[1], 2: e(2) * G[2], "t": tau * G["t"]}
        return {1: np.array([[e(1)]]), 2: np.array([[e(2)]]), "t": np.array([[float(tau)]])}

    def fox(w, R, n):
        """z(w) as a matrix on (z(a), z(b), z(t)), and the matrix of w"""
        Z, m = np.zeros((n, 3 * n)), np.eye(n)
        for x in w:
            k = 2 if x == "t" else abs(x) - 1
            g = R["t"] if x == "t" else R[abs(x)]
            if x == "t" or x > 0:
                Z[:, k * n:(k + 1) * n] += m
                m = m @ g
            else:
                m = m @ np.linalg.inv(g)
                Z[:, k * n:(k + 1) * n] -= m
        return Z, m

    def classes(q, tau, dim):
        R = rep(q, tau, dim)
        rel = [fox(("t", "t"), R, dim)[0]]
        for k in (1, 2):
            Z1, m1 = fox(("t", k), R, dim)
            Z2, m2 = fox(tuple(h[k]) + ("t",), R, dim)
            assert np.abs(m1 - m2).max() < 1e-5 * np.abs(m2).max()
            rel.append((Z1 - Z2) / max(1, np.abs(Z2).max()))
        K, gap = null(np.vstack(rel))
        cob = np.vstack([np.eye(dim) - R[k] for k in (1, 2, "t")])
        r = np.linalg.matrix_rank(cob, 1e-7)
        # take the changes of zero out
        Qc = np.linalg.svd(cob)[0][:, :r]
        X = K - Qc @ (Qc.T @ K)
        u, s, _ = np.linalg.svd(X)
        n = int((s > 1e-6).sum())
        return u[:, :n], Qc, gap, R
    line = []
    for q in [(0, 0)] + signs:
        n = [classes(q, tau, 4) for tau in (1, -1)]
        c = tuple(x[0].shape[1] for x in n)
        st = [classes(q, tau, 1)[0].shape[1] for tau in (1, -1)] if q != (0, 0) else None
        line.append("%s %d + %d%s" % ({(0, 0): "none", (0, 1): "b", (1, 0): "a", (1, 1): "ab"}[q], c[0], c[1], "" if st is None else ", steps %d + %d" % tuple(st)))
        trace_bad += [(nm, q)] if c[0] - c[1] != 2 else []
        if c != (2, 0) or (st and sum(st) != 1):
            more.append((nm, q, c, st))
    print("%-10s %s" % (nm, "; ".join(line)))
    # ---- its own reverse?
    for J in reversals(H):
        try:
            j = lift_map(J)
        except AssertionError:
            continue
        # M with M A = r(j(a)) M
        W = {k: fox(j[k], {1: G[1], 2: G[2], "t": G["t"]}, 4)[1] for k in (1, 2)}
        S, gap = null(np.vstack([np.kron(np.eye(4), G[k].T) - np.kron(W[k], np.eye(4)) for k in (1, 2)]) / max(1, max(np.abs(W[k]).max() for k in (1, 2))), 1e-6)
        if S.shape[1] != 1:
            continue
        M = S[:, 0].reshape(4, 4)
        M = M / np.sqrt(abs(M[:, 0] @ ETA @ M[:, 0])) * np.sign(M[0, 0])
        if np.abs(M @ ETA @ M.T - ETA).max() > 1e-4 * np.abs(M).max() ** 2:
            continue
        a = j
        if np.linalg.det(M) > 0:                            # take the one that turns space over
            M, a = G["t"] @ M, comp(h, j)
        res = []
        for q in [(0, 0)] + signs:
            kept = tuple(np.array(q) @ (np.abs(expo(a)) % 2) % 2) == q
            if CONTROL and q[0]:
                kept = True
            if not kept:
                res.append("%s changed over" % {(0, 1): "b", (1, 0): "a", (1, 1): "ab"}[q])
                continue
            acts = []
            for dim, tau in ((4, 1), (1, -1)):
                if dim == 1 and q == (0, 0):
                    continue
                Bas, Qc, gap, R = classes(q, tau, dim)
                R0 = {k: R[k] for k in (1, 2)}
                Mi = np.linalg.inv(M) if dim == 4 else np.eye(1)
                img = np.zeros((2 * dim, Bas.shape[1]))
                for k in (1, 2):
                    Z, _ = fox(a[k], R, dim)
                    img[(k - 1) * dim:k * dim] = Mi @ Z @ Bas
                # back into the classes, by their values on a and b alone
                cob = np.vstack([np.eye(dim) - R[k] for k in (1, 2)])
                X = np.linalg.lstsq(np.hstack([Bas[:2 * dim], cob]), img, rcond=1e-9)
                F = X[0][:Bas.shape[1]]
                miss = np.abs(np.hstack([Bas[:2 * dim], cob]) @ X[0] - img).max() / max(1e-12, np.abs(img).max())
                acts.append((F, miss))
                if miss > 1e-4 or np.abs(F @ F - np.eye(len(F))).max() > 1e-3:
                    twice_bad.append((nm, q, dim, np.round(F, 3).tolist(), miss))
            ev = np.sort(np.linalg.eigvals(acts[0][0]).real)[::-1]
            if abs(ev.sum()) > 1e-3:
                trace_bad.append((nm, q, ev))
            res.append("%s bendings %s%s" % ({(0, 0): "none", (0, 1): "b", (1, 0): "a", (1, 1): "ab"}[q], " ".join("%+.4f" % x for x in ev), "" if q == (0, 0) else ", step %+.3f" % acts[1][0][0, 0]))
        print("            its own reverse, by %s; once: %s" % (J.tolist(), "; ".join(res)))
        rev_rows.append(nm)
        break
say("everywhere two more of the one hand than of the other, and the reversal's trace on the bendings is nought", not trace_bad, str(trace_bad[:3]) if trace_bad else "")
say("the reversal done twice is 1 on every bending and every step with a kept sign", not twice_bad, str(twice_bad[:2]) if twice_bad else "%d histories that are their own reverse" % len(rev_rows))
print("more than two bendings, or not one step:", more if more else "on none of the %d" % len(files))
print("ALL:", ok)
sys.exit(0 if ok else 1)
