#!/usr/bin/env python3
"""M82, step 2: the space of point 1, from the letters alone. mpmath. python3 space.py"""
from mpmath import mp, mpc, mpf, matrix, sqrt, acosh, inverse
mp.dps = 40
A, B = "a", "b"
for c in "LFLFLFFF": A, B = (A, B + A) if c == "L" else (B + A, A)
print("psi(a): %d a, %d b; psi(b): %d a, %d b" % (A.count("a"), A.count("b"), B.count("a"), B.count("b")), A, B)
def rep(x, y, z):                                           # traces of a, b, ab
    a = matrix([[x, -1], [1, 0]]); t = (z + sqrt(z * z - 4)) / 2; return a, matrix([[0, t], [-1 / t, y]])
def word(w, a, b): P = mp.eye(2); g = {"a": a, "b": b}; [P := P * g[c] for c in w]; return P
tr = lambda m: m[0, 0] + m[1, 1]
if __name__ == "__main__":
    x, y, z = mpc("1.2821679", "0.5740174"), mpc("-1.1323285", "1.1323285"), mpc("-0.9694831", "1.9341875")
    a, b = rep(x, y, z); t = [tr(word(w, a, b)) for w in (A, B, A + B)]; print("traces of psi(a), psi(b), psi(a) psi(b) at the given ones:", [mp.nstr(q, 8) for q in t])
    # Like traces leave a curve of spaces (one for each closing of the hole); T T = 1 picks the point. T: h -> t conj(h) t^-1, t from t conj(a) = s1 psi(a) t, t conj(b) = s2 psi(b) t.
    def turn(a, b):
        best = None
        for s1 in (1, -1):
            for s2 in (1, -1):
                M = matrix(8, 4); k = 0
                for g, w, sg in ((a, A, s1), (b, B, s2)):
                    P = word(w, a, b); c = g.apply(mp.conj)
                    for i in range(2):
                        for j in range(2):
                            for q in range(2): M[k, 2 * i + q] += c[q, j]; M[k, 2 * q + j] -= sg * P[i, q]
                            k += 1
                U, S, V = mp.svd_c(M); r = S[3] / S[2]
                if best is None or r < best[0]: best = (r, matrix([[mp.conj(V[3, 0]), mp.conj(V[3, 1])], [mp.conj(V[3, 2]), mp.conj(V[3, 3])]]), s1, s2)
        t = best[1]; return best[0], t / sqrt(mp.det(t)), best[2:]
    def H(v):
        r = [mpc(v[2 * i], v[2 * i + 1]) for i in range(3)]; a, b = rep(*r); f = [tr(word(w, a, b)) - mp.conj(u) for w, u in zip((A, B, A + B), r)]; _, t, _ = turn(a, b); q = t * t.apply(mp.conj); f += [q[0, 1], q[1, 0], q[0, 0] - q[1, 1]]; return matrix([p for c in f for p in (mp.re(c), mp.im(c))])
    v = matrix([p for q in (x, y, z) for p in (q.real, q.imag)])
    for it in range(8):
        f = H(v); J = mp.zeros(12, 6); h = mpf(10) ** -14
        for j in range(6): w = v.copy(); w[j] += h; g = (H(w) - f) / h; J[:, j] = g
        d = mp.lu_solve(J.T * J, -(J.T * f)); v += d
        if mp.norm(d) < mpf(10) ** -24: break
    r = [mpc(v[2 * i], v[2 * i + 1]) for i in range(3)]; a, b = rep(*r); e, t, sg = turn(a, b); print("steps", it, "; what is left:", mp.nstr(mp.norm(H(v)), 3), "; T T:", mp.nstr((t * t.apply(mp.conj))[0, 0], 12), "signs", sg); print("traces of a, b, ab:", [mp.nstr(q, 20) for q in r])
    AA, BB = "".join({"a": A, "b": B}[c] for c in A), "".join({"a": A, "b": B}[c] for c in B); print("psi psi (a) is a:", mp.nstr(min(mp.norm(word(AA, a, b) - s * a) for s in (1, -1)), 3), "; psi psi (b) is b:", mp.nstr(min(mp.norm(word(BB, a, b) - s * b) for s in (1, -1)), 3)); c = tr(a * b * inverse(a) * inverse(b)); print("round the closed hole: trace", mp.nstr(c, 12), "; lengths of a, b, ab:", [mp.nstr(2 * abs(mp.re(acosh(q / 2))), 8) for q in r])
