"""WHERE_THE_SIGN_IS_HEARD.md, section 3: all closed ways of a history up to a length, how long, how much they turn, whether they turn space over, and what they leave on the two records;
from these alone how many heavy waves there are with the sign less those without it, and by how much that parts the three strengths.
python3 where_the_sign_is_heard.py [longest way] [histories]      (about 25 s for one history at 5.8)      --control: the ways turn the other way round, and the known ends are missed"""
import sys, time
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from scipy.special import erfc, exp1
import one_alone as O
ETA = O.ETA; IN_WALLS = []; BAD = "--control" in sys.argv
def history(run):
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = O.cell(run, X, sg); D["vol"] = exact_volume(D); return D
def exact_volume(D, n=2000000):
    # the cell cut into cones over its faces, each face into triangles from its middle; the volume of a cone by integration over the triangle
    V = D["V"]; tot = 0.; g, w = np.polynomial.legendre.leggauss(24); g = (g + 1) / 2; w = w / 2
    for L, _ in D["elems"]:
        nrm = np.array([*L[1:, 0], -(L[0, 0] - 1)]); on = np.abs(V @ nrm[:3] + nrm[3]) < 1e-7; q = V[on]; c = q.mean(0); u = q - c; e1 = u[0] / np.linalg.norm(u[0]); nn = nrm[:3] / np.linalg.norm(nrm[:3]); e2 = np.cross(nn, e1); o = np.argsort(np.arctan2(u @ e2, u @ e1)); q = q[o]
        for i in range(len(q)):
            a, b = q[i] - c, q[(i + 1) % len(q)] - c; J = np.linalg.norm(np.cross(a, b)); h = abs(c @ nn); S, T = np.meshgrid(g, g, indexing="ij"); W = np.outer(w, w) * S; P = c + (S * (1 - T))[..., None] * a + (S * T)[..., None] * b; r = np.linalg.norm(P, axis=-1)
            # Klein model: volume under a face element = solid angle times (sinh 2d - 2d)/4, d = artanh r
            d = np.arctanh(r); tot += J * (W * h / r ** 3 * (np.sinh(2 * d) - 2 * d) / 4).sum()
    return tot
def ball(D, reach, t):
    """every motion of the history (space not turned over) that takes the middle no further than reach, with what it leaves on the records"""
    F = np.array([L for L, _ in D["elems"]]); lab = np.array([e for _, e in D["elems"]]); cap = np.cosh(reach); A = [np.eye(4)[None]]; E = [np.zeros((1, 2), int)]; front, fe = A[0], E[0]; seen = np.zeros((0,), dtype="V24")
    key = lambda M: np.ascontiguousarray(np.floor(M[:, 1:, 0] * 64 + .3717).astype(np.int64)).view("V24").ravel()
    seen = key(front)
    while len(front):
        N, NE = [], []
        for f, e in zip(F, lab):
            top = front[:, 0, :] @ f[:, 0]; k = top <= cap; N.append(front[k] @ f); NE.append((fe[k] + e) % t)
        N = np.concatenate(N); NE = np.concatenate(NE); k = key(N); _, i = np.unique(k, return_index=True); N, NE, k = N[i], NE[i], k[i]; new = ~np.isin(k, seen); front, fe = N[new], NE[new]; seen = np.concatenate([seen, k[new]]); A.append(front); E.append(fe)
    A, E = np.concatenate(A), np.concatenate(E); two = cKDTree(A[:, 1:, 0]).query_pairs(1e-2, output_type="ndarray")          # one motion found twice, on the two sides of a rounding: images of the middle are never that near
    keep = np.ones(len(A), bool); keep[two.max(1) if len(two) else []] = False; return A[keep], E[keep]
def inside(D, G, lam_minus, mid):
    """how much of the axis of each motion lies in the cell. mid: function that takes v to (what kills the turning part) v"""
    e0 = np.array([1., 0, 0, 0]); Gi = ETA @ np.swapaxes(G, 1, 2) @ ETA; out = []
    for M in (G, Gi):
        v = mid(M, np.broadcast_to(e0, (len(M), 4))); v = np.einsum("nij,nj->ni", M, v) - lam_minus[:, None] * v; out.append(v / v[:, :1])
    W = np.array([ETA @ L[:, 0] - e0 for L, _ in D["elems"]]); a, b = out[0] @ W.T, out[1] @ W.T                                   # the axis: z a + b >= 0, z from 0 to infinity
    # a way that runs in a wall of the cell belongs to the cells on both sides, half to each; one that runs in an edge, to as many as meet there
    wall = (np.abs(a) < 1e-6) & (np.abs(b) < 1e-6)
    with np.errstate(divide="ignore", invalid="ignore"): z = -b / a
    lo = np.where((a > 0) & ~wall, z, 0.).max(1); hi = np.where((a < 0) & ~wall, z, np.inf).min(1); ok = (hi > lo) & (lo > 0) & np.isfinite(hi); s = np.zeros(len(G)); s[ok] = .5 * np.log(hi[ok] / lo[ok]); m = wall.sum(1); IN_WALLS.append(np.bincount(m[ok & (s > 1e-6)], minlength=4)); s[m == 1] /= 2; s[m == 2] /= 3; return s
def closed_ways(run, longest):
    D = history(run); R = D["radius"]; t = O.trace(run); reach = 2 * np.arcsinh(np.sqrt(np.sinh(longest / 2) ** 2 * np.cosh(R) ** 2 + np.sinh(R) ** 2)); G, E = ball(D, reach, t); G, E = G[1:], E[1:]
    tr1 = np.einsum("nii->n", G) / 2; tr2 = np.einsum("nij,nji->n", G, G) / 2; s2 = (tr2 + 2) / 2; disc = np.sqrt(np.maximum(2 * s2 - tr1 ** 2, 0)); ch = (tr1 + disc) / 2; cs = np.clip((tr1 - disc) / 2, -1, 1) * 1.; l = np.arccosh(np.maximum(ch, 1)); k = l <= longest; g = G[k]
    def mid(M, v, c=cs[k]): w = np.einsum("nij,nj->ni", M, v); return np.einsum("nij,nj->ni", M, w) - 2 * c[:, None] * w + v
    keep = inside(D, g, np.exp(-l[k]), mid); i = keep > 0; keep_ways = dict(l=l[k][i], cos=cs[k][i], share=keep[i], rec=E[k][i])
    H = D["T"] @ G; ch = np.einsum("nii->n", H) / 2; j = ch > 1 + 1e-9; l2 = np.arccosh(np.maximum(ch, 1)); q = j & (l2 <= longest); h = H[q]
    def mid2(M, v): w = np.einsum("nij,nj->ni", M, v); return np.einsum("nij,nj->ni", M, w) - v
    keep2 = inside(D, h, np.exp(-l2[q]), mid2); i = keep2 > 0; over = dict(l=l2[q][i], share=keep2[i], rec=E[q][i]); return D, len(G), reach, keep_ways, over
def sums(D, a, b, chi, ts):
    """for each time t: what the closed ways bring to the counts, for the sign chi: numbers (n=0), steps (1), bendings (2), and numbers with the turn put in; exp(-t) not yet in it"""
    sa = np.where((a["rec"] @ chi) % 2, -1., 1.); sb = np.where((b["rec"] @ chi) % 2, -1., 1.); th = np.arccos(-a["cos"] if BAD else a["cos"]); w = a["share"] / (2 * (np.cosh(a["l"]) - a["cos"])); wb = b["share"] / (2 * np.sinh(b["l"])); out = []
    for t in ts:
        h = np.exp(-a["l"] ** 2 / (4 * t)) / np.sqrt(4 * np.pi * t); hb = np.exp(-b["l"] ** 2 / (4 * t)) / np.sqrt(4 * np.pi * t); out.append([(sa * w * h).sum(), (sa * w * 2 * np.cos(th) * h).sum(), (sa * w * 2 * np.cos(2 * th) * h).sum(), (sb * wb * hb).sum()])
    return np.array(out).T
def at_a_place(D, ts):
    v = D["vol"]; g = 1 / np.sqrt(4 * np.pi * ts); r = np.linspace(0, 12, 6001); pts = np.array([np.trapezoid(r * np.tanh(r) * np.exp(-r * r / t), r) * 4 * np.pi * (4 * np.pi * t) ** -1.5 * 2 for t in ts])
    return np.array([v / (4 * np.pi * ts) ** 1.5, v / np.pi * (1 + 1 / (2 * ts)) * g, v / np.pi * (4 + 1 / (2 * ts)) * g, pts])
def window(D, a, chi, n, t, nu0):
    s = np.where((a["rec"] @ chi) % 2, -1., 1.); th = np.arccos(-a["cos"] if BAD else a["cos"]); w = s * a["share"] / (2 * (np.cosh(a["l"]) - a["cos"])) * 2 * np.cos(n * th) * np.exp(-a["l"] ** 2 / (4 * t)) / np.sqrt(4 * np.pi * t); k = w != 0
    place = D["vol"] / np.pi * (n * n + 1 / (2 * t) + nu0 ** 2) / np.sqrt(4 * np.pi * t)               # the whole line of the scale, weighed with n^2 + nu^2 around nu0
    return place + np.array([(w * np.cos(a["l"] * x)).sum() for x in nu0])
X, WX = np.polynomial.legendre.leggauss(80)
def slow_waves(D, a, chi, n, still, t, top=2.7):
    """whole waves only, each with its opposite, as many as it takes; beyond the last the smooth count"""
    nu0 = np.linspace(0, top, 55); y = window(D, a, chi, n, t, nu0) - still * np.exp(-t * nu0 ** 2); rho = D["vol"] / (2 * np.pi ** 2)
    def model(p): c = p[:-1]; q = p[-1] + (X + 1) * 2.5; return (np.exp(-t * (nu0[:, None] - c) ** 2) + np.exp(-t * (nu0[:, None] + c) ** 2)).sum(1) + np.exp(-t * (nu0[:, None] - q) ** 2) @ (WX * 2.5 * rho * (n * n + q * q))
    best = None
    for K in range(1, 11):
        for a0, b0 in ((.4, 2.6), (.8, 2.6), (1.2, 2.8), (.5, 2.0)):
            r = least_squares(lambda p: model(p) - y, [*np.linspace(a0, b0, K), 3.], bounds=([0.] * K + [2.3], [3.5] * K + [4.2])); m = np.sqrt(np.mean(r.fun ** 2))
            if best is None or m < best[1] * .8: best = (np.sort(r.x[:-1]), m, r.x[-1])
        if best[1] < .003: break
    return best
def numbers(run, L, t0s=(1.6, 2.0, 2.4), t=2.2):
    D, m, reach, a, b = closed_ways(run, L); ts = np.exp(np.linspace(np.log(.0004), np.log(max(t0s)), 640)); P = at_a_place(D, ts); tail = .5 * erfc((L - 2 * ts) / (2 * np.sqrt(ts))) * np.exp(ts); z = np.array((0, 0)); N0 = P + sums(D, a, b, z, ts); N0[0] += tail; N0[3] += tail; res = []; w0 = [slow_waves(D, a, z, n, s, t) for n, s in ((1, -1), (2, 2))]
    for chi in ((0, 1), (1, 0), (1, 1)):
        if O.after(run, chi) != chi: continue
        c = np.array(chi); A, C1, C2, B = P + sums(D, a, b, c, ts) - N0; w1 = [slow_waves(D, a, c, n, s, t) for n, s in ((1, 1), (2, 2))]; e = np.exp(-ts); out = []
        for t0 in t0s:
            k = ts <= t0 * 1.0001; I = lambda f: np.trapezoid(f[k], np.log(ts[k])); E = lambda w, mm: 2 * exp1(t0 * (w[0] ** 2 + mm)).sum(); late = lambda i, mm: E(w1[i], mm) - E(w0[i], mm); g0 = -np.euler_gamma - np.log(t0); fV = .5 * (A + B) * e; JVE = I(fV + .5 * C1) + .5 * late(0, 0); g = g0 - I(fV) + JVE / 22; h = g0 + I(.5 * (A - B) * e + .5 * C1) + .5 * late(0, 0)
            JM = I(A * (e + e ** 4) + C1 * (.5 + e ** 3) + .5 * C2) + .5 * late(0, 0) + late(0, 3) + .5 * late(1, 0) + exp1(3 * t0); out.append((g, h, JM, (22 * (h - g) + 268 * JM) / 109))
        s = (a["rec"] @ c) % 2 == 1; l = a["l"][s]; j = np.abs(l - l.min()) < 1e-5; res.append((chi, D["vol"], np.array(out), l.min(), a["cos"][s][j][0], w0 + w1))
    return res
def whole(w):
    """how far a length, added up over the cell, is from a whole number of itself or of a part of itself"""
    o = np.argsort(w["l"]); l, s = w["l"][o], w["share"][o]; cut = np.concatenate([[0], np.flatnonzero(np.diff(l) > 1e-6) + 1, [len(l)]]); r = np.array([s[i:j].sum() / l[i] for i, j in zip(cut, cut[1:])]); k = np.arange(1, 40); return len(r), np.abs(r[:, None] * k - np.round(r[:, None] * k)).min(1).max()
if __name__ == "__main__":
    arg = [x for x in sys.argv[1:] if not x.startswith("--")]; L = float(arg[0]) if arg else 4.8; good = True
    for run in arg[1:] or ["FFFFFL"]:
        t1 = time.time(); D, m, reach, a, b = closed_ways(run, L); n1, o1 = whole(a); n2, o2 = whole(b); T = np.array([2.]); P = at_a_place(D, T); tail = .5 * erfc((L - 4) / (2 * np.sqrt(2.))) * np.exp(2.); N = P + sums(D, a, b, np.array((0, 0)), T); N[0] += tail; N[3] += tail; e = np.exp(-2.)
        print("%s: volume %.4f, %d motions, %d and %d lengths that do not and do turn space over; every one a whole number of times, to %.0e and %.0e" % (run, D["vol"], m, n1, n2, o1, o2)); print("   at the time 2, without a sign: numbers %.3f (1) numbers, turned %.3f (1) steps %.3f (-1) bendings %.3f (2 and what is slow)" % (N[0, 0] * e, N[3, 0] * e, N[1, 0], N[2, 0])); good &= abs(N[0, 0] * e - 1) < .02 and max(o1, o2) < .03; N0 = N
        for chi, v, o, l, c, w in numbers(run, L):
            N = P + sums(D, a, b, np.array(chi), T); print("   the sign %d%d: numbers %.3f (0) turned %.3f (0) steps %.3f (1) bendings %.3f (2 and what is slow); slowest waves, no sign: %s / %s, sign: %s / %s" % (*chi, N[0, 0] * e, N[3, 0] * e, N[1, 0], N[2, 0], *(" ".join("%.2f" % q for q in x[0][:3]) for x in w)))
            print("      the shortest way with the sign %.3f, cos of its turning %+.2f | the force g %.3f, the letter h %.3f, matter m %.3f, the shift N %.2f | with the end at 1.6 or 2.4 they move by at most %s" % (l, c, *o[1], " ".join("%.3f" % x for x in np.ptp(o, 0)))); slow = lambda x: 2 * np.exp(-2 * x[0] ** 2).sum(); off = max(abs(N0[1, 0] + 1 - slow(w[0])), abs(N0[2, 0] - 2 - slow(w[1])), abs(N[1, 0] - 1 - slow(w[2])), abs(N[2, 0] - 2 - slow(w[3])), abs(N[0, 0] * e)); good &= off < .12; print("      all counts less what stands and the slow waves: nothing above %.3f" % off)
        print("      %.0f s" % (time.time() - t1), flush=True)
    sys.exit(0 if good else 1)
