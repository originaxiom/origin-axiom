"""Two sides of one row (EXPECT_TWO_SIDES).  H(v; k) = R v L P L^k; claim: run backwards it is H(v backwards; -(k + 2)).
python3 two_sides.py exact              the matrix identity, whole numbers
python3 two_sides.py sizes V [K]        sizes of H(V; k), k = 3 .. K, and through the endless row to k = -(K + 2) .. -5;  V k size way
python3 two_sides.py judge FILE [--control]   one family against the other, and where the rows end
Sizes: spaces.py (M69), floating point, no enclosure."""
import os, sys
from itertools import product
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
SWAP = str.maketrans("LR", "RL")


def bits(v, k):
    """L^k R v L P in the letters of a history: the last add before a change of letter carries the exchange"""
    s = "L" * k + "R" + v + "L"
    return tuple(int(i == len(s) - 1 or s[i] != s[i + 1]) for i in range(len(s)))


def exact():
    I = np.array([[1, 0], [0, 1]], dtype=object)
    L, R, P = (np.array(m, dtype=object) for m in ([[1, 0], [1, 1]], [[1, 1], [0, 1]], [[0, 1], [1, 0]]))
    inv = lambda m: np.array([[m[1, 1], -m[0, 1]], [-m[1, 0], m[0, 0]]], dtype=object) * (m[0, 0] * m[1, 1] - m[0, 1] * m[1, 0])
    row = lambda k: np.array([[1, 0], [k, 1]], dtype=object)

    def mat(w):
        m = I
        for c in w: m = m @ (L if c == "L" else R)
        return m
    n = bad = badsign = 0
    for m in range(10):
        for v in map("".join, product("LR", repeat=m)):
            for k in range(-12, 13):
                M = R @ mat(v) @ L @ P @ row(k)
                N = R @ mat(v[::-1]) @ L @ P @ row(-(k + 2))
                X = row(k + 1)                             # by hand: M^-1 = L^-(k+1) (R v' L P) L^-1
                n += 1
                bad += not (X @ inv(M) @ inv(X) == N).all()
                badsign += (X @ inv(M) @ inv(X) == -N).all()
    print(f"matrices: {n} pairs (v up to 9 letters, k from -12 to 12), exceptions {bad}, with a sign left over {badsign}")
    # the lengths of the words in letters: the sign-changed partner (letters exchanged) differs by minus one exactly
    n = bad = 0
    E = np.array([[1, 0], [0, -1]], dtype=object)
    for m in range(10):
        for v in map("".join, product("LR", repeat=m)):
            for k in range(-12, 13):
                M = R @ mat(v) @ L @ P @ row(k); N = R @ mat(v.translate(SWAP)) @ L @ P @ row(-(k + 2))
                n += 1; bad += not (L @ E @ M @ E @ inv(L) == -N).all()
    print(f"letters exchanged, not backwards: {n} pairs, minus the partner always: exceptions {bad}")
    return bad == 0


def sizes(v, K):
    """start once at a short row by the search of M69; then let the length of the row run evenly: k more adds put a b^k for a, and b^k has a meaning for every real k"""
    sys.path.insert(0, os.path.join(HERE, "..", "M69"))
    from spaces import Run, start, close, word, I2, D
    from words import lift, red, comp, app, inv, l, L, LP
    from scipy.linalg import expm, logm
    from scipy.optimize import least_squares
    f = {1: (1,), 2: (2,)}
    for b in bits(v, 1): f = comp(f, LP if b else L)          # the run with one add in its row, not yet turned to a fixed place
    w = app(f, l); g = ()
    while w[0] == -w[-1]: g += (w[0],); w = w[1:-1]
    while w != inv(l): g += (w[0],); w = w[1:] + (w[0],)
    H = {k: red(inv(g) + f[k] + g) for k in (1, 2)}
    R = Run(bits(v, 1))

    def system(y, x, eps, s):
        M, Mi = R.mats(y); B = M[2]
        N = {1: M[1] @ expm((x - 1) * logm(s * B)), 2: B}; Ni = {j: I2(N[j]) for j in N}
        h = {j: word(H[j], N, Ni) for j in (1, 2)}; X = y[:3] - 1j * y[3:]
        e = np.array([np.trace(h[1]) - eps[0] * X[0], np.trace(h[2]) - eps[1] * X[1], np.trace(h[1] @ h[2]) - eps[0] * eps[1] * X[2]])
        rows = []
        for j in (1, 2):
            C = M[j].conj(); rows.append(np.kron(np.eye(2), C.T) - np.kron(eps[j - 1] * h[j], np.eye(2)))
        u = np.linalg.svd(np.vstack(rows))[2][-1].conj().reshape(2, 2); u = u / np.sqrt(np.linalg.det(u) + 0j)
        T = u @ u.conj(); T = T - np.eye(2) * np.sign(T[0, 0].real)
        return np.concatenate([e.real, e.imag, T.real.ravel(), T.imag.ravel()])

    y = None
    for k0 in (3, 4, 5):
        r = Run(bits(v, k0)); r.n = 1
        for seed in range(3):
            st = start(r, np.random.default_rng(seed)); c, y = close(r, *st, 2 * np.pi)
            if c > 2 * np.pi - 1e-9: break
            y = None
        if y is not None: break
    if y is None: print("#", v or "-", "does not close"); return
    print(v or "-", k0, f"{abs(r.vol(y)):.12f}", "slow", flush=True)
    s = 1 if y[1] > 0 else -1
    eps = min(product((1, -1), repeat=2), key=lambda e: np.abs(system(y, k0, e, s)).max())
    if np.abs(system(y, k0, eps, s)).max() > 1e-6: print("#", v or "-", "start does not fit", np.abs(system(y, k0, eps, s)).max()); return
    path = [(1 / (k0 + 1), y)]; x = float(k0); step = .1
    while x < K - 1e-9:
        nxt = min(x + step, np.floor(x + 1e-9) + 1); t = 1 / (nxt + 1)
        if len(path) > 1: (t1, y1), (t2, y2) = path[-2:]; guess = y2 + (y2 - y1) * (t - t2) / (t2 - t1)
        else: guess = path[-1][1]
        z = least_squares(system, guess, args=(nxt, eps, s), method="lm", max_nfev=60, xtol=1e-15, ftol=1e-15, gtol=1e-15)
        if np.abs(z.fun).max() < 1e-8 and np.abs(z.x - guess).max() < .2:
            path.append((t, z.x)); x = nxt; step = min(step * 1.6, 1)
            if abs(x - round(x)) < 1e-9: q = Run(bits(v, round(x))); print(v or "-", round(x), f"{abs(q.vol(z.x)):.12f}", "carried", flush=True)
        else:
            step /= 2
            if step < 1e-4: print("#", v or "-", x, "lost", np.abs(z.fun).max()); return

    def size(y, k):
        """volume for a row of any whole length: a step undone is the same tetrahedron taken away.  Run done twice, halved."""
        back = {1: (1, -2), 2: (2,)}; m = bits(v, 1); one = ([1] * (k - 1) if k > 0 else [-1] * (1 - k)) + [("F" if b else "L") for b in m]
        M, Mi, e = R.frame(y); p = e[:, 0]; fr = {1: (1,), 2: (2,)}; sg = 1; tot = 0.0
        d = lambda a, b: a[0] * b[1] - a[1] * b[0]

        def tet(fr, sg):
            w = app(fr, l); c = []
            while w[0] == -w[-1]: c.append(w[0]); w = w[1:-1]
            g = tuple(c); goal = l if sg == 1 else inv(l); n = 0
            while w != goal: g += (w[0],); w = w[1:] + (w[0],); n += 1; assert n < 9
            q = word(g, M, Mi) @ p; ai, bi = word(inv(fr[1]), M, Mi), word(inv(fr[2]), M, Mi)
            a, b, c_, d_ = q, ai @ (bi @ q), ai @ q, bi @ q
            return sg * D(d(a, c_) * d(b, d_) / (d(a, d_) * d(b, c_)))
        for c in one + one:
            if c == -1: tot -= tet(fr, sg); fr = comp(fr, back); continue
            fr = comp(fr, LP if c == "F" else L); sg = -sg if c == "F" else sg
            tot += tet(fr, sg)
        return abs(tot / 2)
    print(v or "-", K, f"{size(path[-1][1], K):.12f}", "again,by-size()", flush=True)
    # through the row without end to the other side: 1/(k + 1) from +1/(K + 1) to -1/(K + 1), then rows that are taken away
    P = [(t, y) for t, y in path if t < .13]
    x = -float(K + 2)
    while x <= -5 + 1e-9:
        t = 1 / (x + 1); near_ = sorted(P, key=lambda q: abs(q[0] - t))[:6]
        guess = sum(y * np.prod([(t - q[0]) / (tt - q[0]) for q in near_ if q[0] != tt]) for tt, y in near_)
        z = least_squares(system, guess, args=(x, eps, s), method="lm", max_nfev=200, xtol=1e-15, ftol=1e-15, gtol=1e-15)
        if np.abs(z.fun).max() > 1e-8 or np.abs(z.x - guess).max() > .3: print("#", v or "-", x, "lost on the other side", np.abs(z.fun).max(), np.abs(z.x - guess).max()); return
        P.append((t, z.x))
        if abs(x - round(x)) < 1e-9: print(v or "-", round(x), f"{size(z.x, round(x)):.12f}", "other-side", flush=True)
        x += .5


def read(path):
    T = {}
    for z in open(path):
        w = z.split()
        if len(w) == 4 and w[0] != "#" and not w[3].startswith("again"): T.setdefault(w[0].replace("-", ""), {})[int(w[1])] = float(w[2])
    return T


def judge(path, control):
    T = read(path); ok = bool(T); off = 3 if control else 2
    print("size of H(v; -(k + 2)), reached from v through the row without end, against the size of H(v backwards; k), made by itself")
    for v in sorted(T, key=lambda s: (len(s), s)):
        b = v[::-1]
        m = {d: max(abs(T[v][-(k + d)] - T[b][k]) for k in T[b] if k > 0 and -(k + d) in T[v]) for d in (off, 1, 3)}
        n = sum(k > 0 and -(k + off) in T[v] for k in T[b]); good = m[off] < 1e-6 and n >= 10; ok &= good
        print(f"  {v:>4} -> {b:<4} {n} rows, largest difference {m[off]:.1e}   count off by one: {m[1]:.1e}, {m[3]:.1e}   {'holds' if good else 'FAILS'}")
    print("the same row, v backwards with letters exchanged (the history the other way in time, both records turned to their opposites): largest difference")
    for v in sorted(T, key=lambda s: (len(s), s)):
        w = v.translate(SWAP)[::-1]
        if w in T and v < w: print(f"  {v} {w}: {max(abs(T[v][k] - T[w][k]) for k in T[v] if k > 0 and k in T[w]):.1e}")
    print("where the rows end (a curve between the two sides, |k| from 8 on):")
    for v in sorted(T, key=lambda s: (len(s), s)):
        k = np.array([j for j in sorted(T[v]) if abs(j + 1) >= 8]); t = 8 / (k + 1.0)
        c = [np.linalg.lstsq(t[:, None] ** np.arange(n + 1), np.array([T[v][j] for j in k]), rcond=None)[0][0] for n in (6, 8)]
        print(f"  {v:>4}  {c[1]:.8f}  (with two powers less {c[0]:.8f})")
    print("all hold" if ok else "something fails")
    return ok


if __name__ == "__main__":
    if sys.argv[1] == "exact": sys.exit(0 if exact() else 1)
    if sys.argv[1] == "sizes": sizes(sys.argv[2].replace("-", ""), int(sys.argv[3]) if len(sys.argv) > 3 else 16)
    if sys.argv[1] == "judge": sys.exit(0 if judge(sys.argv[2], "--control" in sys.argv) else 1)
