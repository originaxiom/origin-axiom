"""As ends_modulo.py, with rule A written in signs: L +1, R -1 (or the other way round). numpy.   python3 ends_modulo_signs.py"""
import cmath, math, numpy as np
for nm, a, b in (("A as signs (0, 180)", 0, 180), ("A as signs (180, 0)", 180, 0)):
    for n in (2, 3, 4, 5, 6, 7, 8, 9, 10, 12):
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
print("by hand, modulo 2: L and R are two of the three exchanges in the six permutations; H = 2 (L - R) is 0 on both characters and has H^2 = 12 on the doublet, so after one move only the doublet is left")
import itertools; G = list(itertools.permutations(range(3))); c = lambda p, q: tuple(p[q[i]] for i in range(3)); l, r = (1, 0, 2), (0, 2, 1); A = np.zeros((6, 6))
for i, g in enumerate(G): A[G.index(c(g, l)), i] += 2; A[G.index(c(g, r)), i] -= 2
print("   eigenvalues on the six places:", np.round(np.linalg.eigvalsh(A), 6)+0., "; A^3 = 12 A:", np.allclose(A@A@A, 12*A)); v = np.eye(6)[0]
for k in range(1, 5): v = A@v; print("   amplitudes on the six places after %d move(s):" % k, v.astype(int).tolist())
