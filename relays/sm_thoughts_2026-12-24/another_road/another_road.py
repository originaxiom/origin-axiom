"""ANOTHER_ROAD.md: the sums over the closed ways of a history, made again by a theorem (Cheeger, Mueller).
Ways' side: from the list of closed ways alone, D0 - D1/2 and D0(4) - D2/2, the logarithms of the products of what the waves cost.
Group's side: from the corners, edges and faces of the cell, the volume, and the size of the waves that stand still. It knows no closed way and no other wave.
python3 another_road.py [longest way] RUN ...        --control: the turnings the wrong way round, and the ways' side with a sign that is not the group's
--as-before: every way only from the time 0.012 on, as the program of 2026-12-26 had it        --fine: more waves on the group's side"""
import os, sys, time
import numpy as np
from scipy.special import erfc, exp1
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import one_alone as O
import where_the_sign_is_heard as W
ETA = O.ETA; EUL = np.euler_gamma; CONTROL = "--control" in sys.argv; BEGIN = .012 if "--as-before" in sys.argv else 0.


# ---------------------------------------------------------------- the ways' side
def below(l, t0, c):
    """one closed way of length l: the sum over all times up to t0 of l exp(-l l/4t - c t)/root(4 pi t), over t; exact"""
    f = lambda t: .5 * (np.exp(-l * np.sqrt(c)) * erfc(l / (2 * np.sqrt(t)) - np.sqrt(c * t)) + np.exp(np.minimum(l * np.sqrt(c), 700)) * erfc(l / (2 * np.sqrt(t)) + np.sqrt(c * t))); return f(t0) - (f(BEGIN) if BEGIN else 0.)


def ways_side(D, a, chi, t0, L):
    """(D0 - D1/2, D0 at cost 4 + r r less D2/2) for the sign chi"""
    V = D["vol"]; none = not any(chi); s = np.where((a["rec"] @ np.array(chi)) % 2, -1., 1.); th = np.arccos(-a["cos"] if CONTROL else a["cos"]); w = s * a["share"] / a["l"] / (2 * (np.cosh(a["l"]) - a["cos"]))
    late = lambda n, still: 2 * exp1(t0 * np.maximum(W.slow_waves(D, a, np.array(chi), n, still, 2.2)[0], 1e-9) ** 2).sum()
    tt = np.exp(np.linspace(np.log(.05), np.log(t0), 400)); up = np.exp(np.linspace(np.log(t0), np.log(60.), 2000))
    def D0(c):
        r = -V * c ** 1.5 / (6 * np.pi) - (w * below(a["l"], t0, c)).sum() + np.trapezoid(V * (4 * np.pi * up) ** -1.5 * np.exp(-c * up), np.log(up))
        if none: r -= np.trapezoid(.5 * erfc((L - 2 * tt) / (2 * np.sqrt(tt))) * np.exp((1 - c) * tt), np.log(tt)); r += EUL + np.log(t0) if c == 1 else -exp1((c - 1) * t0)       # ways longer than the list; the size, that costs nothing (c = 1) or c - 1
        return r
    def Dn(n, still):
        return -(w * 2 * np.cos(n * th) * below(a["l"], t0, 0.)).sum() - late(n, still) + V / (2 * np.pi ** 1.5) * (2 * n * n / np.sqrt(t0) + t0 ** -1.5 / 3) + still * (EUL + np.log(t0))
    return D0(1.) - Dn(1, -1 if none else 1) / 2, D0(4.) - Dn(2, 2) / 2


# ---------------------------------------------------------------- the group's side
def clean(D):
    """corners that are one point up to rounding made one, and planes that only touch the cell at a corner left out"""
    V = D["V"]; keep = []
    for x in V:
        if all(np.linalg.norm(x - y) > 1e-6 for y in keep): keep.append(x)
    V = np.array(keep); el = [(L, e) for L, e in D["elems"] if np.sum(np.abs(V @ L[1:, 0] - (L[0, 0] - 1)) < 1e-6) >= 3]; return dict(D, V=V, elems=el)


def places(D, nc=36, nf=72, nr=12):
    """points of the cell and their weights: directions evenly, and along each the way to the wall by Gauss"""
    g, wg = np.polynomial.legendre.leggauss(nc); f = (np.arange(nf) + .5) * 2 * np.pi / nf; ct, ph = np.meshgrid(g, f, indexing="ij"); st = np.sqrt(1 - ct ** 2); u = np.stack([st * np.cos(ph), st * np.sin(ph), ct], -1).reshape(-1, 3); wu = np.repeat(wg, nf) * 2 * np.pi / nf
    H = np.array([L[1:, 0] / (L[0, 0] - 1) for L, _ in D["elems"]]); R = np.arctanh(1 / (u @ H.T).max(1)); x, wx = np.polynomial.legendre.leggauss(nr); r = R[:, None] * (x + 1) / 2; w = wu[:, None] * R[:, None] * wx / 2 * np.sinh(r) ** 2
    return np.concatenate([np.cosh(r)[..., None], np.sinh(r)[..., None] * u[:, None]], -1).reshape(-1, 4), w.ravel()


class Cells:
    """corners, edges and faces of the cell, and which motion takes which to which"""
    def __init__(s, D):
        Vh = np.column_stack([np.ones(len(D["V"])), D["V"]]); Vh /= np.sqrt(np.einsum("ij,jk,ik->i", Vh, ETA, Vh))[:, None]; s.V = Vh; s.L = [L for L, _ in D["elems"]]; s.e = [np.array(e) for _, e in D["elems"]]; s.inv = [ETA @ L.T @ ETA for L in s.L]; nf = len(s.L)
        s.on = [np.flatnonzero(np.abs(Vh @ ETA @ L[:, 0] - Vh[:, 0]) < 1e-6) for L in s.L]; s.pair = [int(np.argmin([np.abs(s.inv[i] - M).max() for M in s.L])) for i in range(nf)]; assert all(np.abs(s.inv[i] - s.L[s.pair[i]]).max() < 1e-6 for i in range(nf)); s.cyc = []
        for i in range(nf):
            q = D["V"][s.on[i]]; n = s.L[i][1:, 0] / np.linalg.norm(s.L[i][1:, 0]); c = q.mean(0); u = q[0] - c; u /= np.linalg.norm(u); v = np.cross(n, u); s.cyc.append(s.on[i][np.argsort(np.arctan2((q - c) @ v, (q - c) @ u))])
        s.to = [{} for _ in range(nf)]
        for i in range(nf):
            for k in s.on[i]: d = np.linalg.norm(Vh - s.inv[i] @ Vh[k], axis=1); j = int(np.argmin(d)); assert d[j] < 1e-5; s.to[i][int(k)] = j
        s.corner = {}; s.corners = []                                                                              # corner v = motion . first of its kind; the motion as a list of faces crossed
        for r in range(len(Vh)):
            if r in s.corner: continue
            s.corner[r] = (len(s.corners), []); s.corners.append(r); todo = [r]
            while todo:
                v = todo.pop()
                for i in range(nf):
                    if v in s.to[i] and s.to[i][v] not in s.corner: s.corner[s.to[i][v]] = (s.corner[v][0], [s.pair[i]] + s.corner[v][1]); todo.append(s.to[i][v])
        s.edge = {}; s.edges = []; s.rounds = []
        for i in range(nf):
            for a, b in zip(s.cyc[i], np.roll(s.cyc[i], -1)):
                a, b = int(a), int(b)
                if (a, b) in s.edge: continue
                k = len(s.edges); s.edges.append((a, b)); cur, g, f, rnd = (a, b), [], i, []
                while True:                                                                                         # round the edge: through face f, on to the other face at the edge that is met there
                    s.edge[cur] = (k, 1, g); s.edge[cur[::-1]] = (k, -1, g); rnd.append(f); cur = (s.to[f][cur[0]], s.to[f][cur[1]]); g = [s.pair[f]] + g; back = s.pair[f]
                    f = [j for j in range(nf) if j != back and cur[0] in s.to[j] and cur[1] in s.to[j]]; assert len(f) == 1; f = f[0]
                    if cur == (a, b): break
                    assert cur not in s.edge and cur[::-1] not in s.edge
                s.rounds.append(rnd)
        s.faces = [i for i in range(nf) if i < s.pair[i]]


def group_side(D, C, chi, four, lmax=13):
    """the theorem's number for things of one direction (four = False) or four, with the sign chi"""
    d = 4 if four else 1; none = not any(chi); nf = len(C.L); sg = [-1. if (np.array(chi) @ e) % 2 else 1. for e in C.e]; rho = [sg[i] * (C.inv[i].T if four else np.eye(1)) for i in range(nf)]
    def word(g):
        M = np.eye(d)
        for i in g: M = M @ rho[i]
        return M
    nc, ne, nq = len(C.corners), len(C.edges), len(C.faces); d0, d1, d2 = np.zeros((ne * d, nc * d)), np.zeros((nq * d, ne * d)), np.zeros((d, nq * d))
    for k, (a, b) in enumerate(C.edges):
        for v, x in ((b, 1), (a, -1)): j, g = C.corner[v]; d0[k * d:k * d + d, j * d:j * d + d] += x * word(g)
    for q, i in enumerate(C.faces):
        for a, b in zip(C.cyc[i], np.roll(C.cyc[i], -1)): k, x, g = C.edge[(int(a), int(b))]; d1[q * d:q * d + d, k * d:k * d + d] += x * word(g)
        d2[:, q * d:q * d + d] = np.eye(d) - rho[C.pair[i]]
    zero = max(np.abs(d1 @ d0).max(), np.abs(d2 @ d1).max()); sv = [np.linalg.svd(M) for M in (d0, d1, d2)]; rk = [int(np.sum(x[1] > 1e-7)) for x in sv]; logT = sum((-1) ** k * np.log(sv[k][1][:rk[k]]).sum() for k in range(3))
    h = [nc * d - rk[0], ne * d - rk[0] - rk[1], nq * d - rk[1] - rk[2], d - rk[2]]; info = dict(zero=zero, still=h, comb=logT)
    if none and not four: assert h == [1, 0, 0, 1]; return logT + np.log(D["vol"]) - .5 * np.log(nc), info
    n = h[1]; assert h == [0, n, n, 0] and n == (2 if four else 1), h
    lam = 3 if four else 0; lmin = 2 if four else 1; sol, dd, _ = O.solve(D, chi, lam, lmax); sol = sol[:, :n]; info["closes"] = dd[n - 1] / dd[n]
    A = np.zeros((nf, d, n))
    for i, P in enumerate(O.face_points(D, 400, 11)):
        y = O.basis(P, lam, lmin, lmax, four) @ sol - sg[i] * O.basis(P @ C.inv[i].T, lam, lmin, lmax, four) @ sol; A[i] = np.linalg.lstsq(P if four else np.ones((len(P), 1)), y, rcond=None)[0]
    # what the waves leave on the motions of the faces has to be the same however one goes round an edge, and the way back is the way there undone: the nearest that is
    R = []
    for rnd in C.rounds:
        r = np.zeros((d, nf * d)); M = np.eye(d)
        for f in rnd: r[:, f * d:f * d + d] += M; M = M @ rho[f]
        assert np.abs(M - np.eye(d)).max() < 1e-5; R.append(r)
    for i in range(nf): r = np.zeros((d, nf * d)); r[:, C.pair[i] * d:C.pair[i] * d + d] += np.eye(d); r[:, i * d:i * d + d] += rho[C.pair[i]]; R.append(r)
    u, x, v = np.linalg.svd(np.vstack(R)); N = v[np.sum(x > 1e-7):]; assert len(N) == n + (0 if none and not four else d), len(N); raw = A.reshape(nf * d, n); fit = N.T @ (N @ raw); info["off"] = np.linalg.norm(raw - fit) / np.linalg.norm(raw); A = fit.reshape(nf, d, n)
    def left(g):
        """what the wave has gained at (motion g) . (first corner)"""
        y = np.zeros((d, n))
        for i in reversed(g): y = rho[i] @ y + A[i]
        return y
    w = np.concatenate([left(C.corner[b][1]) - left(C.corner[a][1]) for a, b in C.edges]); info["shut"] = np.abs(d1 @ w).max() / np.abs(w).max(); y = w - sv[0][0][:, :rk[0]] @ (sv[0][0][:, :rk[0]].T @ w); R1 = .5 * np.log(np.linalg.det(y.T @ y))
    K = np.vstack([d2, d1.T]); u, x, v = np.linalg.svd(K); H2 = v[np.sum(x > 1e-7):]; assert len(H2) == n; form = ETA if four else np.eye(1); P = np.array([[sum(A[i][:, k] @ form @ H2[m][q * d:q * d + d] for q, i in enumerate(C.faces)) for m in range(n)] for k in range(n)])
    X, wt = places(D); info["volume"] = wt.sum() / D["vol"] - 1; F = O.frames(X); T = O.field(D, sol, X, lam, lmin, lmax); T = np.einsum("pmnj,pma,pnb->pabj", T, F, F).reshape(len(X), 9, n) if four else np.einsum("pmj,pma->paj", T, F); G = np.einsum("p,paj,pak->jk", wt, T, T)
    if not four:                                                                                                   # by hand: 4 over the square of the step, written with whole numbers on the ways without the sign
        c = A[:, 0, 0]; pl = [c[i] for i in range(nf) if sg[i] > 0] + [c[i] - c[j] for i in range(nf) for j in range(i) if sg[i] < 0 and sg[j] < 0]; pl = np.abs([z for z in pl if abs(z) > 1e-6 * np.abs(c).max()]); unit = pl.min()
        for _ in range(60):
            r = pl % unit; r = np.minimum(r, unit - r); big = r[r > .02 * unit]
            if not len(big): break
            unit = big.min()
        info["byhand"] = np.log(4) - np.log(G[0, 0] / unit ** 2); info["whole"] = np.abs(pl / unit - np.round(pl / unit)).max()
    return logT + R1 + np.log(abs(np.linalg.det(P))) - np.log(np.linalg.det(G)), info


if __name__ == "__main__":
    arg = [x for x in sys.argv[1:] if not x.startswith("--")]; L = float(arg[0]) if arg else 5.0; FINE = 17 if "--fine" in sys.argv else 13
    for run in arg[1:] or ["FFFFFL"]:
        t1 = time.time(); D, m, reach, a, b = W.closed_ways(run, L); D = clean(D); C = Cells(D); tr = O.trace(run); kept = [c for c in ((0, 1), (1, 0), (1, 1)) if O.after(run, c) == c]
        print("%s: volume %.5f, trace %d; cell with %d faces, %d kinds of edges, %d of corners; %d closed ways up to %.1f, shortest %.3f" % (run, D["vol"], tr, len(C.L), len(C.edges), len(C.corners), len(a["l"]), L, a["l"].min()))
        for chi in [(0, 0)] + kept:
            other = [c for c in ((0, 1), (1, 0), (1, 1)) if c != chi][0]; use = other if CONTROL and any(chi) else chi; ways = np.array([ways_side(D, a, use, t0, L) for t0 in (1.2, 1.6, 2.0)])
            g1, i1 = group_side(D, C, chi, False, FINE); g4, i4 = group_side(D, C, chi, True, FINE); hand = np.log(D["vol"]) - 2 * np.log(tr) if not any(chi) else i1["byhand"]
            print("   %-9s steps: ways %+.4f (by the end %.4f)  group %+.4f  by hand %+.4f   apart %+.4f | bendings: ways %+.4f (%.4f)  group %+.4f   apart %+.4f" % ("no sign" if not any(chi) else "sign %d%d" % chi, ways[2, 0], np.ptp(ways[:, 0]), g1, hand, ways[2, 0] - g1, ways[2, 1], np.ptp(ways[:, 1]), g4, ways[2, 1] - g4))
            print("             the cell shuts to %.0e, %.0e; what stands still %s %s; waves close to %s; what they leave is off by %s; whole to %s; the volume by the same points off by %.0e" % (i1["zero"], i4["zero"], i1["still"], i4["still"], " ".join("%.0e" % x["closes"] for x in (i1, i4) if "closes" in x), " ".join("%.0e" % x["off"] for x in (i1, i4) if "off" in x), "%.0e" % i1["whole"] if "whole" in i1 else "-", i4["volume"]))
        print("   %.0f s" % (time.time() - t1), flush=True)
