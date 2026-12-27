"""ONCE_ROUND.md: a closed odd history with a sign, from its group alone: the closing ring, the two bendings of each kind measured by what they do to the ring, the closed step likewise, and the number C that joins the three, as a product of classes.
python3 once_round.py RUN [RUN ...]   or   python3 once_round.py chance MOVES HOW_MANY"""
import sys, warnings; warnings.filterwarnings("ignore")
import itertools
import numpy as np, mpmath as mp, snappy
from names import twice, act, kept, curved
mp.mp.dps = 60; ETA = mp.diag([-1, 1, 1, 1]); one = mp.mpf(1)
def big(s): f = lambda q: mp.mpf(str(q).replace(" ", "").replace("E", "e")); return mp.mpc(f(s.real()), f(s.imag()))
S0 = [mp.eye(2), mp.matrix([[0, 1], [1, 0]]), mp.matrix([[0, -1j], [1j, 0]]), mp.matrix([[1, 0], [0, -1]])]
def lor(M):
    H = M.H; out = mp.zeros(4)
    for j in range(4):
        X = M * S0[j] * H
        for i in range(4): Y = S0[i] * X; out[i, j] = mp.re(Y[0, 0] + Y[1, 1]) / 2
    return out
def inv(L): return ETA * L.T * ETA
def shapes_of(run): M = snappy.Manifold("b++" + twice(run)); M.dehn_fill((0, 1)); st = M.solution_type(); H = M.high_precision(); return [big(s) for s in H.tetrahedra_shapes("rect")], st, float(M.volume())
def group(run):
    """matrices of the two records, from the angles and lengths of the blocks (SnapPy) at the first layer"""
    N = 2 * len(run); z, st, vol = shapes_of(run); z = z[1:] + z[:1]; r = run * 2; W, X, Y = [], [], []; o = 0
    for i in range(N): q = (z[i], 1 / (1 - z[i]), 1 - 1 / z[i]); W.append(q[1]); X.append(q[0] if o else q[2]); Y.append(q[2] if o else q[0]); o ^= r[i] == "F"
    m2 = one; m3 = -m2 / W[0]; m1 = -m2 / W[-1]; a, b = (1, 0), (0, 1); ratio = one; i = 0; me = (1, 0)
    while True:
        c = (a[0] + b[0], a[1] + b[1])
        if b == me: ratio *= W[i % N]; break
        ratio *= (X if a == me else Y)[i % N] ** 2; a, b = (a, c) if r[i % N] == "L" else (c, a); i += 1
    mu = -m3 / (m1 * ratio); z0, z1, z2 = mp.mpf(0), m1, m1 + m2
    def half(z, k): return mp.matrix([[z, k - z * z], [1, -z]]) / mp.sqrt(-k)
    ha, hc, hb = half(z0, -m3 / mu * m1), half(z1, -m1 * m2), half(z2, -m2 * m3); return ha, hb, hc, mu, st, vol
class El:
    """an element of the group with what a way round is on it: matrices linear in the way's values on the two records"""
    def __init__(self, L, x, s, z, zs): self.L, self.x, self.s, self.z, self.zs = L, x, s, z, zs
    def __mul__(self, o): return El(self.L * o.L, self.x * o.x, self.s + self.x * o.s, self.z + self.L * o.z, self.zs + self.x * (self.L * o.zs))
    def inverse(self): Li = inv(self.L); return El(Li, self.x, -self.x * self.s, -(Li * self.z), -self.x * (Li * self.zs))
def null(M, dim):
    u, s, v = mp.svd_r(M); s = [s[i] for i in range(len(s))]; k = M.cols - dim; return v[k:, :].T, (s[k] / s[0] if k < len(s) else mp.mpf(0), s[k - 1] / s[0])
def solve(run, chi):
    ha, hb, hc, mu, st, vol = group(run); A, B = lor(hb * hc), lor(ha * hc); e = lambda i, n, m: mp.matrix(n, m); Z = mp.zeros(4, 8); Zb = mp.zeros(4, 8)
    for i in range(4): Z[i, i] = 1; Zb[i, 4 + i] = 1
    xa, xb = (-1) ** chi[0], (-1) ** chi[1]; a = El(A, xa, mp.matrix([[1, 0]]), Z, Z); b = El(B, xb, mp.matrix([[0, 1]]), Zb, Zb); I = El(mp.eye(4), 1, mp.zeros(1, 2), mp.zeros(4, 8), mp.zeros(4, 8)); com = lambda a, b: a * b * a.inverse() * b.inverse(); p = com(a, b); tets = []; e_ = 1; ai, bi = a, b
    for m in run * 2:
        ab = ai * bi; aba = ab * ai; pi = p if e_ > 0 else p.inverse(); tets.append((e_, I, ai, ab, aba)); tets.append((-e_, I, pi, ab, aba)); ba = bi * ai; ai, bi = (ai, ba) if m == "L" else (ba, ai); e_ = -e_ if m == "F" else e_
    # the run done twice is a push along the ring by k rounds
    P = {0: I}; q = I
    for k in range(1, 4 * len(run)): P[k] = P[k - 1] * p; P[-k] = P[1 - k] * p.inverse()
    size = lambda M: max(abs(x) for x in M); k = min(P, key=lambda k: size(ai.L - (P[-k] * a * P[k]).L) + size(bi.L - (P[-k] * b * P[k]).L)); ca, cb = P[-k] * a * P[k], P[-k] * b * P[k]; off = float(size(ai.L - ca.L) + size(bi.L - cb.L))
    stack = lambda *R: mp.matrix([list(R_[i, :]) for R_ in R for i in range(R_.rows)]); K, g1 = null(stack(ai.z - ca.z, bi.z - cb.z), 6); Ks, g2 = null(stack(ai.zs - ca.zs, bi.zs - cb.zs), 6); sgap = float(size(stack(ai.s - ca.s, bi.s - cb.s)))
    # across the ring: what p leaves alone, two directions square to one another and of length one
    E, g3 = null(p.L - mp.eye(4), 2); dot = lambda u, v: (u.T * ETA * v)[0]; e1 = E[:, 0]; e1 = e1 / mp.sqrt(dot(e1, e1)); e2 = E[:, 1]; e2 = e2 - dot(e1, e2) * e1; e2 = e2 / mp.sqrt(dot(e2, e2)); ell = 2 * abs(mp.log(abs(mu)))
    ways, worst = [], 0
    for zz, KK in ((p.z, K), (p.zs, Ks)):
        M = zz * KK; row = []
        for f in (e1, e2): x = mp.lu_solve(M * M.T, f); y = KK * (M.T * x); worst = max(worst, float(size(zz * y - f))); row.append(y)
        ways.append(row)
    s = mp.matrix([[1 / p.s[0, 0], 0]]).T if p.s[0, 0] != 0 else mp.matrix([[0, 1 / p.s[0, 1]]]).T
    base = [(1, I, a, a * b), (-1, I, b, b * a), (-1, I, p, a * b)]
    for sg, *x in base:
        y = [u * P[k] for u in x]
        for j in range(3): tets.append((sg * (-1) ** j, *y[:j + 1], *x[j:]))
    C = mp.zeros(2)
    for sg, *x in tets:
        ds = [((x[i].s - x[0].s) * s)[0] for i in (1, 2, 3)]; dz = [[(x[i].z - x[0].z) * w for i in (1, 2, 3)] for w in ways[0]]; dy = [[(x[i].zs - x[0].zs) * w for i in (1, 2, 3)] for w in ways[1]]
        for u in range(2):
            for t in range(2): C[u, t] += sg * sum(sn * ds[i] * dot(dz[u][j], dy[t][l]) for sn, i, j, l in ((1, 0, 1, 2), (1, 1, 2, 0), (1, 2, 0, 1), (-1, 0, 2, 1), (-1, 2, 1, 0), (-1, 1, 0, 2))) / 6
    return dict(run=run, chi=chi, ell=float(ell), turn=float(mp.arg(mu)), k=k, closes=off, gaps=[float(x) for x in g1 + g2 + g3], sgap=sgap, worst=worst, C=np.array([[float(C[i, j]) for j in range(2)] for i in range(2)]), vol=vol, st=st)
def show(d):
    c = d["C"] * d["ell"] ** 2 / np.pi; q = (c[0, 1] - c[1, 0]) / 2; tr = (c[0, 0] + c[1, 1]) / 2; sy = np.hypot((c[0, 0] - c[1, 1]) / 2, (c[0, 1] + c[1, 0]) / 2); n = len(d["run"]); return "%3d moves %-14s sign %d%d | ring %.4f (x moves %.2f), turns by %.0e, pushed by %d rounds, closes to %.0e | C h h/pi: quarter turn %+.5f, the same for both %+.5f, unlike %.5f" % (n, d["run"] if n < 15 else d["run"][:11] + "...", *d["chi"], d["ell"], d["ell"] * n, abs(np.sin(d["turn"])), d["k"], d["closes"], q, tr, sy)
if __name__ == "__main__":
    if sys.argv[1] == "chance":
        n, many = int(sys.argv[2]), int(sys.argv[3]); rng = np.random.default_rng(n); done = 0
        while done < many:
            r = "".join(rng.choice(["L", "F"], size=n))
            if r.count("F") % 2 == 0 or not kept(r): continue
            r = r[r.index("F"):] + r[:r.index("F")]
            if not curved(r): continue
            try: d = solve(r, kept(r)[0])
            except Exception as x: print(r, "failed:", repr(x)[:80], flush=True); done += 1; continue
            print(show(d), flush=True); done += 1
    else:
        for r in sys.argv[1:]:
            for c in kept(r): d = solve(r, c); print(show(d)); print("      gaps", ["%.0e" % g for g in d["gaps"]], "step %.0e, solved to %.0e, volume %.3f" % (d["sgap"], d["worst"], d["vol"]), flush=True)
