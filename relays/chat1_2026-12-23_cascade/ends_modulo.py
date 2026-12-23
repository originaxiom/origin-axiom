"""Rule A with the ends read modulo n: which sectors carry the largest |H|? numpy.   python3 ends_modulo.py"""
import cmath, math, numpy as np
for nm, a, b in (("A", 90, 90), ("B", 15, -15), ("C", 15, 165)):
    for n in (2, 3, 4, 5, 6, 8, 12):
        mul = lambda g, h: ((g[0]*h[0]+g[1]*h[2]) % n, (g[0]*h[1]+g[1]*h[3]) % n, (g[2]*h[0]+g[3]*h[2]) % n, (g[2]*h[1]+g[3]*h[3]) % n); M = [((1, 1, 0, 1), a), ((1, n-1, 0, 1), -a), ((1, 0, 1, 1), b), ((1, 0, n-1, 1), -b)]
        el = {(1, 0, 0, 1): 0}; q = list(el)
        for g in q:
            for m, _ in M:
                h = mul(g, m)
                if h not in el: el[h] = len(q); q.append(h)
        H = np.zeros((len(q),)*2, complex)
        for g in q:
            for m, p in M: H[el[mul(g, m)], el[g]] += cmath.exp(1j*math.radians(p))
        w, V = np.linalg.eigh(H); top = abs(w).max(); d = [int((abs(w-s*top) < 1e-9).sum()) for s in (1, -1)]; P = V[:, abs(abs(w)-top) < 1e-9]; share = (abs(P[0])**2).sum(); nxt = max((x for x in abs(w) if x < top-1e-9), default=float("nan"))
        print("rule %s, ends modulo %2d: %4d places; largest |H| %.6f, multiplicity %d at + and %d at -; share of the start in it %.4f; next |H| %.4f" % (nm, n, len(q), top, d[0], d[1], share, nxt))
