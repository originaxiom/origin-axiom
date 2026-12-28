"""M157, step 1: what has spin 1/2 in space-time and nothing else is, for the turns of all seven directions, a number of copies of the one spin (8), and what tells the copies apart is not turned.
(a) the turns of space-time, with all that they make together with the others, are all 21: nothing of the seven is left to itself.  (b) every kind of thing that seven directions allow, up to size 1000: which spins it has in space-time.  (c) a true direction of all seven beside the spin (7 x 8 = 48 + 8): what it brings.     python3 copies_only.py"""
import itertools
from fractions import Fraction as Fr
import numpy as np
import each_by_itself as E
def ideal():
    B = []
    def add(m):
        v = m.ravel()
        for b in B: v = v - np.vdot(b, v) * b
        n = np.linalg.norm(v)
        if n > 1e-8: B.append(v / n); return True
        return False
    todo = [E.VEC[p] for p in E.PAIR if max(p) < 4]; [add(m) for m in todo]
    while todo:
        m = todo.pop()
        for p in E.PAIR:
            c = m @ E.VEC[p] - E.VEC[p] @ m
            if add(c): todo.append(c)
    return len(B)
rho = (Fr(5, 2), Fr(3, 2), Fr(1, 2)); dot = lambda x, y: sum(a * b for a, b in zip(x, y)); ROOTS = [r for r in itertools.product((-1, 0, 1), repeat=3) if 0 < sum(map(abs, r)) <= 2]; POS = [r for r in ROOTS if next(x for x in r if x) > 0]
def size(l): n = Fr(1); [n := n * dot([a + b for a, b in zip(l, rho)], r) / dot(rho, r) for r in POS]; return int(n)
def weights(l):
    """Freudenthal"""
    m = {l: 1}; level = [l]; lr = dot([a + b for a, b in zip(l, rho)], [a + b for a, b in zip(l, rho)]); simple = [(1, -1, 0), (0, 1, -1), (0, 0, 1)]
    while level:
        new = {tuple(a - b for a, b in zip(w, s)) for w in level for s in simple}; level = []
        for w in new:
            den = lr - dot([a + b for a, b in zip(w, rho)], [a + b for a, b in zip(w, rho)])
            if den == 0: continue
            t = 0
            for r in POS:
                k = 1
                while True:
                    u = tuple(a + k * b for a, b in zip(w, r))
                    if u not in m: 
                        if k > 12: break
                        k += 1; continue
                    t += m[u] * dot(u, r); k += 1
            v = 2 * t / den
            if v > 0: m[w] = int(v); level.append(w)
    return m
def spins(l):
    """the largest spin that it has in space-time: j+ + j- over its parts, j+- = (h1 +- h2)/2"""
    return max(abs(w[0]) + 0 if abs(w[0]) >= abs(w[1]) else abs(w[1]) for w in weights(l))
if __name__ == "__main__":
    print("(a) from the 6 turns of space-time, by what they make with the others: %d of 21" % ideal()); rows = []
    for a2 in range(0, 12):
        for b2 in range(0, a2 + 1):
            for c2 in range(0, b2 + 1):
                if a2 % 2 != b2 % 2 or b2 % 2 != c2 % 2: continue
                l = (Fr(a2, 2), Fr(b2, 2), Fr(c2, 2)); n = size(l)
                if n <= 1000: rows.append((n, l, spins(l)))
    rows.sort(key=lambda r: r[0]); print("(b) kinds of things up to size 1000: %d; with spin 0 alone in space-time: %s; with spin 1/2 at the most and half-numbered: %s; the next: %s" % (len(rows), [r[0] for r in rows if r[2] == 0], [r[0] for r in rows if r[2] == Fr(1, 2)], [(r[0], "spin %s" % r[2]) for r in rows if r[2] > Fr(1, 2)][:4]))
    j = lambda sgn: [(np.kron(E.SPIN[a, b], np.eye(7)) + np.kron(np.eye(8), E.VEC[a, b]) + sgn * (np.kron(E.pick(E.SPIN, (c, d)), np.eye(7)) + np.kron(np.eye(8), E.pick(E.VEC, (c, d))))) / 2 for a, b, c, d in ((0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))]
    cp, cm = (-sum(m @ m for m in j(s)) for s in (1, -1)); q = {}
    for x, y in zip(*[np.round(np.linalg.eigvalsh(cp + np.pi * cm), 6)] * 2): q[x] = q.get(x, 0) + 1
    jj = {round(a * (a + 1) + np.pi * b * (b + 1), 6): a + b for a in (0, .5, 1, 1.5) for b in (0, .5, 1, 1.5)}; out = {}
    for v, n in q.items(): s = min(jj.items(), key=lambda t: abs(t[0] - v))[1]; out[s] = out.get(s, 0) + n
    print("(c) the spin of seven directions with a true direction of all seven, 56 parts: by spin in space-time %s" % {("%g" % k): v for k, v in sorted(out.items())})
