"""What becomes of the light halves once the heavy ones have paired (EXPECT_AFTER_THE_NEUTRAL_PAIR.md).
A flat box of side 2 pi with the turn x -> -x. The neutral pair takes hold of the own spin, M . s with M_k a wave of x_k alone; then D^+ D falls into h(e) = - d d + M M + e M' on each line, e = + or -, and the loop is a product of three sums.
The law is stopped at L by the time 1/L^2 of the heat; strength is 1 where the neutral pair begins. The doublet needs half as much again (18/5 against 12/5).
python3 after_the_neutral_pair.py table [L ...]  |  checks  |  plain"""
import itertools, sys, time
import numpy as np
K, NX = 30, 240; x = 2 * np.pi * np.arange(NX) / NX; w = 2 * np.pi / NX; n_ = np.arange(1, K + 1)
B = np.hstack([np.ones((NX, 1)) / np.sqrt(2 * np.pi), np.cos(np.outer(x, n_)) / np.sqrt(np.pi), np.sin(np.outer(x, n_)) / np.sqrt(np.pi)]); k2 = np.concatenate([[0], n_ ** 2, n_ ** 2]).astype(float); par = np.concatenate([np.ones(K + 1), -np.ones(K)]); VO = (2 * np.pi) ** 3 / 2
mat = lambda f: (B * (w * f)[:, None]).T @ B
gl = np.polynomial.legendre.leggauss; zu, wu = gl(14); zu, wu = (zu + 1) / 2, wu / 2; U, WU = .5 * zu ** 3, 2 * 1.5 * zu ** 2 * wu          # both halves of 0..1, close together at the ends

class Line:
    """one direction with its wave M: the levels of h(+) and h(-), by their parity"""
    def __init__(s, b, odd=(1, 3, 5, 7)):
        s.b, s.odd = np.asarray(b, float), odd; s.M = sum(c * np.sin(n * x) for c, n in zip(s.b, odd)) + 0 * x; s.dM = sum(c * n * np.cos(n * x) for c, n in zip(s.b, odd)) + 0 * x; s.lev = {}
        for e in (1, -1):
            h = np.diag(k2) + mat(s.M ** 2 + e * s.dM); l, v, p = np.zeros(len(k2)), np.zeros((len(k2),) * 2), np.zeros(len(k2)); at = 0
            for q in (1, -1):
                i = np.nonzero(par == q)[0]; a, c = np.linalg.eigh(h[np.ix_(i, i)]); l[at:at + len(i)] = a; v[np.ix_(i, range(at, at + len(i)))] = c; p[at:at + len(i)] = q; at += len(i)
            s.lev[e] = (l, v, p)
    def t(s, S):                                                                                      # sums over the levels: plain, and with e and the parity
        r = [np.exp(-np.outer(S, s.lev[e][0])) for e in (1, -1)]; return r[0].sum(1) + r[1].sum(1), r[0] @ s.lev[1][2] - r[1] @ s.lev[-1][2]
    def slope(s, S, n):                                                                               # - d/db_n of these
        out = []
        for e in (1, -1): l, v, p = s.lev[e]; d = np.einsum("im,ij,jm->m", v, mat(2 * s.M * np.sin(n * x) + e * n * np.cos(n * x)), v); E = np.exp(-np.outer(S, l)) * S[:, None]; out.append((E @ d, e * (E @ (d * p))))
        return out[0][0] + out[1][0], out[0][1] + out[1][1]
    def tables(s, S, us, dus, pairs):
        """for shapes us of the doublet on this line: the sums with u u, with u .. u and with u' .. u' (which takes e to - e), plain and with e and the parity"""
        S0, S1 = [np.zeros((len(pairs), len(S))) for _ in "ab"]; R0, R1, D0, D1 = [np.zeros((len(pairs), len(S), len(U))) for _ in "abcd"]; t1, t2 = np.outer(S, U).ravel(), np.outer(S, 1 - U).ravel(); sh = (len(S), len(U))
        for e in (1, -1):
            l, v, p = s.lev[e]; l_, v_, _ = s.lev[-e]; A = [v.T @ mat(u) @ v for u in us]; W = [v_.T @ mat(d) @ v for d in dus]; E0 = np.exp(-np.outer(S, l)); E1, E2, E3 = np.exp(-np.outer(t1, l)), np.exp(-np.outer(t2, l)), np.exp(-np.outer(t1, l_))
            for j, (a, c) in enumerate(pairs):
                d = np.einsum("im,ij,jm->m", v, mat(us[a] * us[c]), v); S0[j] += E0 @ d; S1[j] += e * (E0 @ (d * p)); y = (E1 @ (A[a] * A[c])) * E2; R0[j] += y.sum(1).reshape(sh); R1[j] += e * (y @ p).reshape(sh); y = (E3 @ (W[a] * W[c])) * E2; D0[j] += y.sum(1).reshape(sh); D1[j] += e * (y @ p).reshape(sh)
        return S0, S1, R0, R1, D0, D1

def times(L, n=56, top=60.): z, c = gl(n); lo, hi = np.log(1 / L ** 2), np.log(top); z = (z + 1) / 2 * (hi - lo) + lo; return np.exp(z), c / 2 * (hi - lo) * np.exp(z)
def needs(lines, L, cover=False):
    """what strength^-1 each wave of M asks: the slope of the loop over the slope of the square, for every n; lines: one for all three directions, or three"""
    S, W = times(L); all3 = len(lines) == 1; ls = lines * 3 if all3 else lines; T = [l.t(S) for l in ls]; out = []
    for n, c in zip(ls[0].odd, ls[0].b):
        g = 0
        for i in (range(1) if all3 else [0]):
            a, p = ls[i].slope(S, n); o = [T[j] for j in range(3) if j != i]; g = g + (3 if all3 else 1) * .5 * (a * o[0][0] * o[1][0] - (0 if cover else p * o[0][1] * o[1][1]))
        vol = 2 * VO if cover else VO; out.append((W * S ** -3. * g).sum() / 8 * (2 if cover else 1) / ((3 if all3 else 1) * vol * c) if c else np.nan)
    return np.array(out)
def settle(b1, L, one=False, **kw):
    """the other waves of M for a given first one, so that all ask for the same strength"""
    b = np.array([b1, .05 * b1, .01 * b1, .002 * b1]); free = lambda b: [Line(b)] if not one else [Line(b), Line([0.]), Line([0.])]
    for _ in range(40):
        t = needs(free(b), L, **kw); new = b.copy(); new[1:] = b[1:] * (t[1:] / t[0]); step = np.clip(new - b, -.3 * b1, .3 * b1); b = b + 1.0 * step
        if np.abs(step).max() < 1e-7 * b1: break
    return b, needs(free(b), L, **kw)[0]
def start(L, one=False, **kw): return needs([Line([1e-3, 0, 0, 0])] if not one else [Line([1e-3, 0, 0, 0]), Line([0.]), Line([0.])], L, **kw)[0]
def doublet(lines, L, shapes, cover=False, sym=True):
    """the strongest pull on a doublet of any shape out of products of u's: eigenvalue and shape. shapes: triples of numbers, n >= 0 for cos(n x), n < 0 for sin"""
    S, W = times(L); ns = sorted({n for f in shapes for n in f}); idx = {n: i for i, n in enumerate(ns)}; us = [np.cos(n * x) if n >= 0 else np.sin(-n * x) for n in ns]; dus = [-n * np.sin(n * x) if n >= 0 else -n * np.cos(-n * x) for n in ns]
    pairs = [(a, c) for a in range(len(ns)) for c in range(a, len(ns))]; pid = {p: i for i, p in enumerate(pairs)}; pid.update({(c, a): i for (a, c), i in list(pid.items())}); tb = [l.tables(S, us, dus, pairs) for l in lines]; tb = tb * 3 if len(tb) == 1 else tb; gram = np.array([[(w * u * v).sum() for v in us] for u in us])
    orb = [sorted(set(itertools.permutations(f))) if sym else [f] for f in shapes]; Q = np.zeros((len(orb),) * 2); N = np.zeros_like(Q); last = S[-1]
    def q(f, g):
        j = [pid[idx[a], idx[c]] for a, c in zip(f, g)]; S0 = tb[0][0][j[0]] * tb[1][0][j[1]] * tb[2][0][j[2]]; S1 = tb[0][1][j[0]] * tb[1][1][j[1]] * tb[2][1][j[2]]; two = 0
        for m in range(3): o = [i for i in range(3) if i != m]; two = two + tb[m][4][j[m]] * tb[o[0]][2][j[o[0]]] * tb[o[1]][2][j[o[1]]] - (0 if cover else tb[m][5][j[m]] * tb[o[0]][3][j[o[0]]] * tb[o[1]][3][j[o[1]]])
        F = S * .5 * (S0 - (0 if cover else S1)) - S ** 2 / 2 * .5 * (two @ WU); return ((W * S ** -3. * F).sum() + F[-1] / last ** 2) / 8 * (2 if cover else 1)
    for a in range(len(orb)):
        for c in range(a, len(orb)):
            f0 = orb[a][0]; Q[a, c] = Q[c, a] = len(orb[a]) * sum(q(f0, g) for g in orb[c]); N[a, c] = N[c, a] = len(orb[a]) * sum(np.prod([gram[idx[i], idx[j]] for i, j in zip(f0, g)]) for g in orb[c]) * (1 if cover else .5)
    c = np.linalg.cholesky(N); ci = np.linalg.inv(c); l, v = np.linalg.eigh(ci @ Q @ ci.T); return l[-1], ci.T @ v[:, -1], Q, N
def shapes(A): return [f for p in (0, 1) for f in itertools.combinations_with_replacement(range(p, A + 1, 2), 3)]
if __name__ == "__main__":
    t0 = time.time(); what = sys.argv[1]; Ls = [float(a) for a in sys.argv[2:] if not a.startswith("-")]
    if what == "checks":
        L = 3.; S, W = times(L)
        for b in (0., .7, 3., 9.): a, p = Line([b]).t(np.array([40.])); print("light halves left at M = %.1f: %.6f" % (b, .5 * (a[0] ** 3 - p[0] ** 3)))
        tM = start(L); print("no M: the neutral pair asks %.8f; a doublet of the shape cos x, on the whole box: %.8f (the same by turning one into the other)" % (tM, doublet([Line([0.])], L, [(1, 0, 0)], cover=True, sym=False)[0]))
        b, t = settle(1.5, L, one=True, cover=True); ls = [Line(b), Line([0.]), Line([0.])]; l, c, Q, N = doublet(ls, L, [(-1, 0, 0), (-3, 0, 0), (-5, 0, 0), (-7, 0, 0)], cover=True, sym=False); print("M along one line, waves", np.round(b, 5), "asks %.8f; a doublet of the shape of M: %.8f; the strongest odd one: %.8f, its shape %s" % (t, b @ Q @ b / (b @ N @ b), l, np.round(c / c[0] * b[0], 5)))
    if what == "table":
        A = next((int(a[4:]) for a in sys.argv if a.startswith("--A=")), 5)
        for L in Ls:
            tM = start(L); k0 = doublet([Line([0.])], L, [(0, 0, 0)])[0]; rows = []
            def at(b1): b, t = settle(b1, L); l, c, Q, N = doublet([Line(b)], L, shapes(A)); return b, t, l, c, Q, N
            lo, hi = None, None; b1 = .3
            while b1 < 4 * L:
                b, t, l, c, Q, N = at(b1); rows.append((b1, tM / t, l / t / 1.5)); 
                if l / t >= 1.5: hi = b1; break
                lo = b1; b1 *= 1.35
            if hi is None: print("L = %.1f: not up to M = %.1f: %s" % (L, b1, rows)); continue
            if lo is None: print("L = %.1f: the doublet comes first (without M at %.3f)" % (L, 1.5 * tM / k0)); continue
            for _ in range(12):
                m = (lo + hi) / 2; r = at(m); lo, hi = (lo, m) if r[2] / r[1] >= 1.5 else (m, hi)
            b, t, l, c, Q, N = at(hi); ln = Line(b); ev = np.sort(np.concatenate([ln.lev[1][0], ln.lev[-1][0]])); flat = Q[0, 0] / N[0, 0] / t
            print("L = %.1f | without the neutral pair at %.3f | after it at %.3f | M's waves %s, greatest |M| %.2f L | first heavy wave %.2f L | an even D alone would have %.2f of 1.5 | %s (%.0f s)" % (L, 1.5 * tM / k0, tM / t, np.round(b, 3), np.sqrt(3) * np.abs(ln.M).max() / L, np.sqrt(ev[2]) / L, flat, " ".join("%.2f:%.2f:%.2f" % r for r in rows), time.time() - t0), flush=True)
