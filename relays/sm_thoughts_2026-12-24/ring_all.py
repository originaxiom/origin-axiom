"""The ring on every odd run done three times (SM seat, on P-904, after B2076). Exact: sums over the special points in cyclotomic numbers, and cohomology by linear algebra mod 1000003. No value is compared with a measured one. python3 ring_all.py"""
import collections
import itertools
import numpy as np
import sympy as sp
# A. fields that turn like tensors. A run R done m times and closed without an axis covers R closed with an axis of order m; T there has order 2m and is, at each of the two special points, a turn by pi/m with a mirror across.
# The waves on which R is e(j/m) are those of the field with the phase T -> e(j/m): net number = 2 * 1/(2m) * sum over odd k of e(jk/m) (left - right)(T^k) / det(1 - T^k). The axis is a circle and gives nothing.
def spectrum(m, kind):
    th = np.pi / m; out = []
    for j in range(m):
        s = 0
        for k in range(1, 2 * m, 2):
            f = k * th; c = 2 * np.cos(f)                                                                             # T^k: turn by f across, minus one along; T^k = - (turn by f + pi)
            ch = lambda l: sum(np.exp(1j * q * (f + np.pi)) for q in range(-l, l + 1)).real                             # the piece l at the proper part of T^k
            pair = lambda l: 2 * (ch(l) + ch(l + 1))                                                                    # left less right: x -> -x is one on the left and minus one on the right
            d = 2 * (2 - c); top = {"forms": d, "with a direction": d * (c - 1), "(1, 2)": pair(1), "(2, 3)": pair(2)}[kind]; s += np.exp(2j * np.pi * j * k / m) * top / d
        s /= m; assert abs(s - round(s.real)) < 1e-9; out.append(round(s.real))
    return out
print("A. a run done m times, no axis: how many net waves the run multiplies by e(0/m), e(1/m), ... (a ring of three: m = 3 and one of each)")
for kind in ("forms", "with a direction", "(1, 2)", "(2, 3)"): print("   %-17s" % kind, {m: spectrum(m, kind) for m in (1, 3, 5, 7, 9)})
print("   (done an even number of times an odd run is even and has no hand: the net numbers for m = 2, 4, 6 add up to", [sum(spectrum(m, k)) for m in (2, 4, 6) for k in ("forms", "with a direction", "(2, 3)")], ")")
# B. the same without any index theorem, for the records' own three things as the direction: group <a, b, T | T a T^-1 = R(a), T b T^-1 = R(b), T^6 = 1>, cocycles by linear algebra, H^2 and H^3 by duality
p = 1000003; w = next(pow(g, (p - 1) // 3, p) for g in range(2, 50) if pow(g, (p - 1) // 3, p) != 1); assert pow(w, 3, p) == 1
def qm(x, y): a, b, c, d = x; e, f, g, h = y; return np.array([a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g, a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e])
def turn(run):
    x, y = np.array([0, 1, 0, 0]), np.array([0, 0, 1, 0])
    for c in run: x, y = (x, qm(y, x)) if c == "L" else (y, x)
    return np.array([x[1:], y[1:], np.cross(x[1:], y[1:])]).T
def rank(M):
    M = [[int(v) % p for v in r] for r in M]; r = 0
    for c in range(len(M[0]) if M else 0):
        k = next((i for i in range(r, len(M)) if M[i][c]), None)
        if k is None: continue
        M[r], M[k] = M[k], M[r]; q = pow(M[r][c], -1, p); M[r] = [v * q % p for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]: q = M[i][c]; M[i] = [(u - q * v) % p for u, v in zip(M[i], M[r])]
        r += 1
    return r
def h01(run, A, B, T, n=3):
    """dimensions of H^0 and H^1 of R closed with an axis of order n, with coefficients a -> A, b -> B, T -> T"""
    d = len(A); I = np.eye(d, dtype=np.int64); Z = np.zeros((d, d), dtype=np.int64); mul = lambda g, h: (g[0] @ h[0] % p, (g[1] + g[0] @ h[1]) % p); gen = lambda M, k: (M % p, np.hstack([I if i == k else Z for i in range(3)]))
    a, b, t = gen(A, 0), gen(B, 1), gen(T, 2); x, y = a, b
    for c in run: x, y = (x, mul(y, x)) if c == "L" else (y, x)                                                          # L: a -> a, b -> ba; P: a <-> b; images under R
    rows = []
    for g, h in ((a, x), (b, y)): u, v = mul(t, g), mul(h, t); assert (u[0] == v[0]).all(); rows.append((u[1] - v[1]) % p)
    e = t
    for _ in range(2 * n - 1): e = mul(e, t)
    assert (e[0] == I).all(); rows.append(e[1]); h0 = d - rank(np.vstack([(M - I) % p for M in (A, B, T)])); return h0, 3 * d - rank(np.vstack(rows)) - (d - h0)
def net(run, A, B, T, Tdual):
    """h0 - h1 + h2 - h3, where h2 and h3 are h1 and h0 of the dual times the sign of the orientation (T turns space over)"""
    x, y = h01(run, A, B, T), h01(run, A, B, Tdual); return x[0] - x[1] + y[1] - y[0]
A0, B0, one = np.diag([1, -1, -1]), np.diag([-1, 1, -1]), np.eye(1, dtype=np.int64); tab, seen = collections.defaultdict(collections.Counter), set()
for n in range(1, 9):
    for word in itertools.product(("L", "LP"), repeat=n):
        if sum(c == "LP" for c in word) % 2 == 0 or min(word[i:] + word[:i] for i in range(n)) in seen: continue
        seen.add(min(word[i:] + word[:i] for i in range(n))); run = "".join(word); R = turn(run); o = next(k for k in range(1, 7) if (np.linalg.matrix_power(np.abs(R), k) == np.eye(3)).all())
        if (np.linalg.matrix_power(-R, 6) != np.eye(3)).any(): tab[o]["this direction does not close with an axis of order 3"] += 1; continue
        Vs = tuple(net(run, A0, B0, -R * pow(w, j, p), R * pow(w, -j % 3, p)) for j in range(3)); tr = tuple(net(run, one, one, one * pow(w, j, p), -one * pow(w, -j % 3, p)) for j in range(3)); tab[o][(Vs, tr)] += 1
print("B. %d odd runs to size 8 (up to rotation), by the order in which R passes the records' three things: net waves with R = 1, w, w^2, for the forms with that direction and for the plain forms" % len(seen))
for o in sorted(tab): print("   order", o, {k: v for k, v in tab[o].items()})
# C. as long as the ring is exact nothing is told: two masses that both go round with it commute
q = sp.symbols("q0:6"); S = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]]); C1, C2 = (q[k] * sp.eye(3) + q[k + 1] * S + q[k + 2] * S * S for k in (0, 3)); print("C. two masses that go round with the ring commute:", (C1 * C2 - C2 * C1).expand() == sp.zeros(3))
