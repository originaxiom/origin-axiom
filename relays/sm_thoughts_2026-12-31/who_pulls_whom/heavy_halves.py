"""The heavy halves (EXPECT_THE_HEAVY_HALVES.md): the ring run's room cut into small pieces; the light halves of Q, u, e under a neutral weight M that the turn takes to its opposite; and then who pulls whom the most.
The law of a light half is (D - i M) psi = 0 on a function and a step, D (f, w) = (div w, grad f + curl w). Corner values for functions, edge values for steps; every number of the pieces is made from the corners' products, so that the walls fit exactly.
python3 heavy_halves.py [how often halved] [--g=0,1,2] [--with=root|sign] [--at=0.01,8]      --control: M is taken even under the turn"""
import itertools, sys, time
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.spatial import cKDTree
import one_alone as O
from fast import Fast
from who_pulls_whom import letters, family, PAIRS
t0 = time.time(); arg = lambda k, d: next((x[len(k) + 3:] for x in sys.argv if x.startswith("--%s=" % k)), d); HALVE = next((int(x) for x in sys.argv[1:] if x.isdigit()), 1); GS = [float(x) for x in arg("g", "0").split(",")]; WITH = arg("with", "root"); AT = [float(x) for x in arg("at", "0.01,0.5,8,120").split(",")]; BAD = "--control" in sys.argv
ETA, run = O.ETA, "LLFLLFLLF"; X0, sg = O.FOUND[run]; X0, _ = O.polish(run, np.array(X0), sg); cell = O.cell(run, X0, sg); t = O.trace(run); walls = [(np.array(L), np.array(e)) for L, e in cell["elems"]]; unit = lambda x: x / np.sqrt(np.einsum("...i,ij,...j", x, ETA, x))[..., None]
# the pieces
cell["V"] = np.array([v for i, v in enumerate(cell["V"]) if all(np.abs(v - u).max() > 1e-6 for u in cell["V"][:i])])      # a corner found twice is one
V = [np.array([1., 0, 0, 0])] + [unit(np.array([1., *v])) for v in cell["V"]]; tets = []
for L, _ in walls:
    on = [i for i in range(1, len(cell["V"]) + 1) if abs(V[i][0] - V[i] @ ETA @ L[:, 0]) < 1e-5]; m = unit(sum(V[i] for i in on)); e = np.linalg.svd(np.array([V[i] / V[i][0] - m / m[0] for i in on])[:, 1:])[2][:2]; a = [np.arctan2(*(e @ (V[i] / V[i][0] - m / m[0])[1:])) for i in on]; on = [on[k] for k in np.argsort(a)]; V.append(m); k = len(V) - 1
    tets += [(0, k, on[j], on[(j + 1) % len(on)]) for j in range(len(on))]
V = np.array(V); half = {}
def mid(a, b):
    global V
    k = (min(a, b), max(a, b))
    if k not in half: half[k] = len(V) + len(new); new.append(unit(V[k[0]] + V[k[1]]))
    return half[k]
new, T = [], []
for o, *abc in tets:                                                                                         # a small ball of pieces in the middle, and a shell round it
    a, b, c = sorted(abc); A, B, C = (mid(o, x) for x in (a, b, c)); T += [(o, A, B, C), (A, B, C, c), (A, B, b, c), (A, a, b, c)]
V = np.vstack([V, new]); tets = T
for _ in range(HALVE):
    half, new, T = {}, [], []
    for q in tets:
        m = {(i, j): mid(q[i], q[j]) for i, j in itertools.combinations(range(4), 2)}; T += [(q[0], m[0, 1], m[0, 2], m[0, 3]), (q[1], m[0, 1], m[1, 2], m[1, 3]), (q[2], m[0, 2], m[1, 2], m[2, 3]), (q[3], m[0, 3], m[1, 3], m[2, 3])] + [(m[0, 1], m[2, 3], *p) for p in ((m[0, 2], m[0, 3]), (m[0, 3], m[1, 3]), (m[1, 3], m[1, 2]), (m[1, 2], m[0, 2]))]
    V = np.vstack([V, new]); tets = T
tets = np.array(tets); nv = len(V)
ED = list(itertools.combinations(range(4), 2)); E = np.stack([np.stack([tets[:, i], tets[:, j]], 1) for i, j in ED], 1); Es = np.where(E[..., 0] < E[..., 1], 1, -1); El = np.sort(E, 2).reshape(-1, 2); edges, Ei = np.unique(El, axis=0, return_inverse=True); Ei = Ei.reshape(-1, 6); ne = len(edges); eid = {tuple(x): i for i, x in enumerate(edges)}
class Classes:                                                                                               # what is one and the same on the closed room, with the way from the one to the other as it is written on the records
    def __init__(s, n): s.up, s.lab, s.sg = list(range(n)), [np.zeros(2, int)] * n, [1] * n
    def root(s, i):
        l, g = np.zeros(2, int), 1
        while s.up[i] != i: l, g, i = l + s.lab[i], g * s.sg[i], s.up[i]
        return i, l, g
    def join(s, i, j, e, g=1):                                                                                # value at i = phase(e) g value at j
        a, la, ga = s.root(i); b, lb, gb = s.root(j)
        if a != b: s.up[a], s.lab[a], s.sg[a] = b, e + lb - la, g * ga * gb
        else: assert ((la - e - lb) % t == 0).all() and ga == g * gb
    def table(s):
        r = [s.root(i) for i in range(len(s.up))]; ids = {x: k for k, x in enumerate(sorted({x[0] for x in r}))}; return np.array([ids[x[0]] for x in r]), np.array([x[1] for x in r]) % t, np.array([x[2] for x in r]), len(ids)
cv, ce, tree = Classes(nv), Classes(ne), cKDTree(V)
for L, e in walls:
    on = np.nonzero(np.abs(V[:, 0] - V @ ETA @ L[:, 0]) < 1e-5)[0]; Z = V[on] @ (ETA @ L.T @ ETA).T; far, to = tree.query(Z); assert far.max() < 1e-4, far.max(); go = dict(zip(on, to))
    for i, j in go.items(): cv.join(i, j, e)
    for (i, j), k in eid.items():
        if i in go and j in go: a, b = go[i], go[j]; ce.join(k, eid[min(a, b), max(a, b)], e, 1 if a < b else -1)
Gv, Ge = cv.table(), ce.table()
def lift(G, q): c, lab, s, n = G; return sp.csr_matrix((s * np.exp(2j * np.pi * (lab @ q) / t), (np.arange(len(c)), c)), shape=(len(c), n))
# the numbers of each piece
x, w = np.polynomial.legendre.leggauss(3); x, w = (x + 1) / 2, w / 2; P = []; W = []
for (a, wa), (b, wb), (c, wc) in itertools.product(zip(x, w), repeat=3): l1 = a; l2 = (1 - a) * b; l3 = (1 - a) * (1 - b) * c; P.append((1 - l1 - l2 - l3, l1, l2, l3)); W.append(wa * wb * wc * (1 - a) ** 2 * (1 - b))
P, W = np.array(P), np.array(W); XT = V[tets]; GR = np.einsum("tia,ab,tjb->tij", XT, ETA, XT); or_ = np.sign(np.linalg.det(XT)); dl = np.vstack([-np.ones(3), np.eye(3)]); Y2 = np.einsum("qi,tij,qj->tq", P, GR, P); XY = np.einsum("tij,qj->tqi", GR, P); B = np.array([[-1., 1, 0, 0], [-1, 0, 1, 0], [-1, 0, 0, 1]])
gg = -(np.einsum("ai,tij,bj->tab", B, GR, B)[:, None] - np.einsum("ai,tqi,bj,tqj->tqab", B, XY, B, XY, optimize=True) / Y2[..., None, None]) / Y2[..., None, None]; dV = W * np.sqrt(np.linalg.det(gg)); gi = np.linalg.inv(gg); ch = np.linalg.cholesky(gi)
wh = np.stack([P[:, i, None] * dl[j] - P[:, j, None] * dl[i] for i, j in ED], 1); wo = np.einsum("qea,tqab->tqeb", wh, ch, optimize=True)                     # edge fields in a square frame
Cl = np.zeros((6, 6))
for a, (i, j) in enumerate(ED):
    for b, (k, l) in enumerate(ED): d3 = lambda p, q, r: np.linalg.det(np.array([dl[p], dl[q], dl[r]])); Cl[a, b] = 2 * (d3(j, k, l) - d3(i, k, l)) / 24
d0 = np.zeros((6, 4)); d0[range(6), [e[1] for e in ED]] = 1; d0[range(6), [e[0] for e in ED]] = -1
iv, jv = np.repeat(tets, 4, 1).ravel(), np.tile(tets, (1, 4)).ravel(); ie, je = np.repeat(Ei, 6, 1).ravel(), np.tile(Ei, (1, 6)).ravel(); se = (Es[:, :, None] * Es[:, None, :]).ravel()
def Mv(weight): return sp.csr_matrix((np.einsum("tq,qi,qj->tij", weight, P, P, optimize=True).ravel(), (iv, jv)), shape=(nv, nv))
def Me(weight): return sp.csr_matrix((np.einsum("tq,tqea,tqfa->tef", weight, wo, wo, optimize=True).ravel() * se, (ie, je)), shape=(ne, ne))
D0 = sp.csr_matrix((np.concatenate([-np.ones(ne), np.ones(ne)]), (np.tile(np.arange(ne), 2), np.concatenate([edges[:, 0], edges[:, 1]]))), shape=(ne, nv)); C = sp.csr_matrix(((or_[:, None, None] * Cl).ravel() * se, (ie, je)), shape=(ne, ne)); M0, M1 = Mv(dV), Me(dV); S0 = D0.T @ M1 @ D0; vol = dV.sum()
print("pieces %d, corners %d, edges %d on the closed room; volume %.4f (%.0f s)" % (len(tets), Gv[3], Ge[3], vol, time.time() - t0), flush=True)
# M: the lowest real wave that the turn takes to its opposite
nought = np.zeros(2, int); P0 = lift(Gv, nought).real; turn = Gv[0][tree.query(V @ np.diag([1., -1, -1, -1]))[1]] if False else None
_, img = tree.query(V * np.array([1., -1, -1, -1])); Tg = np.zeros(Gv[3], int); Tg[Gv[0]] = Gv[0][img]
ew, ev = sla.eigsh((P0.T @ S0 @ P0).tocsc(), 14, (P0.T @ M0 @ P0).tocsc(), sigma=-.1); par = [float(np.dot(v[Tg], v) / np.dot(v, v)) for v in ev.T]; odd = [k for k in range(14) if par[k] < -.9]; even = [k for k in range(1, 14) if par[k] > .9]; SHAPE = arg("shape", "most"); cand = even if BAD else odd; alike = sum(abs(ew[k] - ew[cand[0]]) < .02 * ew[cand[0]] for k in cand); Mn = np.zeros(nv); two_ = P0 @ ev[:, cand[:2]]; ring_ = P0 @ ev[:, cand[2]]
print("M: the lowest waves that are %s under the turn: %d alike; the turn's parities of the first waves: %s (%.0f s)" % ("even" if BAD else "odd", alike, " ".join("%+.0f" % p for p in par), time.time() - t0), flush=True)
def weigh():
    global dM, dMo, M0mm, M1mm, X_, Y_, Mq
    Mq = Mn[tets] @ P.T; dM = np.einsum("ti,ia->ta", Mn[tets], dl); dMo = np.einsum("ta,tqab->tqb", dM, ch); W2 = [(2 * np.cross(dl[i], dl[j])) for i, j in ED]                      # the slope of M in the square frame; the turning parts of the edge fields
    wl = np.array(W2); Curl = np.einsum("tq,ea,tqab,fb->tef", dV * np.linalg.det(gi), wl, gg, wl, optimize=True)                      # <a x b, c x d> of two slopes is det(g^-1) (a x b) g (c x d)
    Cu = sp.csr_matrix((Curl.ravel() * se, (ie, je)), shape=(ne, ne)); lump = np.asarray(M0.sum(1)).ravel(); M0mm, M1mm = Mv(dV * Mq ** 2), Me(dV * Mq ** 2)
    Xl = np.einsum("tq,tqea,tqa,qi->tei", dV, wo, dMo, P, optimize=True) * Es[:, :, None]; X_ = sp.csr_matrix((Xl.ravel(), (np.repeat(Ei, 4, 1).ravel(), np.tile(tets, (1, 6)).ravel())), shape=(ne, nv))
    trip = np.einsum("q,qea,qfb,tc,abc->tef", W, wh, wh, dM, np.array([[[0, 0, 0], [0, 0, 1], [0, -1, 0]], [[0, 0, -1], [0, 0, 0], [1, 0, 0]], [[0, 1, 0], [-1, 0, 0], [0, 0, 0]]], float), optimize=True) * or_[:, None, None]      # the third edge field's place is taken by the slope of M: w ^ dM ^ w' = - w ^ w' ^ dM
    Y_ = sp.csr_matrix(((-trip).ravel() * se, (ie, je)), shape=(ne, ne)); 
    return Cu, lump
rng = np.random.default_rng(1)
Cu, lump = weigh()
def light(q, g):
    """the light half with phase q under the weight g M: at the places in the pieces, a function and a step in a square frame; how far it is from still, and the next one"""
    a, b = lift(Gv, q), lift(Ge, q); H = lambda A, l, r: l.conj().T @ A @ r; Gd = H(M1 @ D0, b, a); lm = np.asarray(np.abs(a).power(2).T @ lump).ravel()
    n0 = Gv[3]; L00 = H(S0 + g * g * M0mm, a, a); L01 = 1j * g * H(X_.T, a, b); L11 = H(Cu + g * g * M1mm - 1j * g * Y_, b, b); m0, m1 = H(M0, a, a), H(M1, b, b); Ms = sp.block_diag([m0, m1]).tocsr(); K = sp.bmat([[L00, L01], [L01.conj().T, L11]]).tocsr()
    F = Fast(sp.bmat([[L00 + .05 * m0, L01, None], [L01.conj().T, L11 + .05 * m1, Gd], [None, Gd.conj().T, -sp.diags(lm)]])); act = lambda Z: K @ Z + np.concatenate([0 * Z[:n0], Gd @ ((Gd.conj().T @ Z[n0:]) / lm[:, None])]); pad = np.zeros((n0, 3))
    Z = rng.normal(size=(K.shape[0], 3)) + 1j * rng.normal(size=(K.shape[0], 3)); mu = np.ones(3)
    for it in range(30):
        Z = F.solve(np.vstack([Ms @ Z, pad]))[:K.shape[0]]; A_, B_ = Z.conj().T @ act(Z), Z.conj().T @ (Ms @ Z); Lc = np.linalg.inv(np.linalg.cholesky((B_ + B_.conj().T) / 2)); old = mu; mu, c_ = np.linalg.eigh(Lc @ ((A_ + A_.conj().T) / 2) @ Lc.conj().T); Z = Z @ (Lc.conj().T @ c_)
        if it > 2 and abs(mu[0] - old[0]) < 1e-9 and abs(mu[1] - old[1]) < 1e-4 * mu[1]: break
    F.free()
    z = Z[:, 0]; f, w_ = a @ z[:Gv[3]], b @ z[Gv[3]:]; ft = f[img]; par_ = (f.conj() @ ft / (f.conj() @ f)).real if np.abs(f).max() > 1e-6 else 1.
    return np.concatenate([(f[tets] @ P.T)[..., None], np.einsum("te,tqea->tqa", w_[Ei] * Es, wo, optimize=True)], -1), (mu[0], mu[1], par_)
low = lambda d: np.bincount(tets.ravel(), weights=np.einsum("tq,qi->ti", dV * d.real, P).ravel(), minlength=nv) + 1j * np.bincount(tets.ravel(), weights=np.einsum("tq,qi->ti", dV * d.imag, P).ravel(), minlength=nv)
signs = [np.array(x) * (t // 2) for x in ((1, 0), (0, 1), (1, 1))]
root = next(np.array(q) * (t // 3) for q in itertools.product(range(3), repeat=2) if q != (0, 0) and all((np.array(e) @ (np.array(q) * (t // 3))) % t in (0, t // 3, 2 * t // 3) for _, e in walls) and (lambda A, v: ((v @ A - v) % 3 == 0).all())(np.array([[O.record_pages(run, 3)[-1][0][0], O.record_pages(run, 3)[-1][0][1]], [O.record_pages(run, 3)[-1][1][0], O.record_pages(run, 3)[-1][1][1]]]).T, np.array(q)))
n, step, cls = (3, root, [2 if i < 3 and j < 3 else 1 if i < 3 or j < 3 else 0 for i, j in PAIRS] + [2] * 3 + [0] * 3) if WITH == "root" else (2, signs[0], [1 if (i < 3) != (j < 3) else 0 for i, j in PAIRS] + [0] * 3 + [1] * 2 + [0]); cls = np.array(cls)
gens = [(family(T_), k) for T_, k in letters((3, 2))]; base = -2 * sum(np.kron(R, R) for R, k in gens if k).real; swap = np.arange(256).reshape(16, 16).T.ravel(); SY = (np.eye(256) + np.eye(256)[swap]) / 2
def up(c, w_): E_ = np.zeros((5, 5), complex); E_[c, w_] = 1; return family(E_).real
UP = [up(c, w_) for c in range(3) for w_ in (3, 4)]; num = [np.diag(family(np.diag(d_).astype(complex)).real) for d_ in ([1., 1, 1, 0, 0], [0., 0, 0, 1, 1])]; num = [np.kron(x_, np.ones(16)) + np.kron(np.ones(16), x_) for x_ in num]; C2 = sum((np.kron(R, np.eye(16)) + np.kron(np.eye(16), R)) @ (np.kron(R, np.eye(16)) + np.kron(np.eye(16), R)) for R, k in gens if k).real
def contest(J, H):
    best = []
    for i in range(len(J) // n):
        for j in range(i, len(J) // n):
            wgt = np.array([[J[n * i + cls[p], n * j + cls[q]] for q in range(16)] for p in range(16)]).ravel(); X_ = (base * wgt[None]).astype(complex)
            for U in UP:
                for a in range(n):
                    for b in range(n): P1, P2 = U * (cls[None] == a), U * (cls[None] == b); X_ -= H[n * i + a, n * j + b] * np.kron(P1, P2.T) + np.conj(H[n * i + a, n * j + b]) * np.kron(P1.T, P2)
            if i == j: X_ = SY @ X_ @ SY
            e, v = np.linalg.eigh((X_ + X_.conj().T) / 2)
            for k in range(1, 30): z = np.abs(v[:, -k]) ** 2; best.append((e[-k], round(float(z @ num[0]), 2), round(float(z @ num[1]), 2), round(float((v[:, -k].conj() @ C2 @ v[:, -k]).real), 2), (which[i] + 1, which[j] + 1)))
    best.sort(key=lambda b: -b[0]); d = [b for b in best if b[1:3] == (3, 1) and b[3] < 1.1]; r = [b for b in best if not (b[1:3] == (3, 1) and b[3] < 1.1)]; return d[0], r[0]
which = [int(x) - 1 for x in arg("fam", "1,2,3").split(",")]; FAM = [signs[k] for k in which]
if SHAPE == "ring": Mn = ring_
else: f0, _ = light(signs[0], 0.); r0 = (np.abs(f0) ** 2).sum(-1); fq = [two_[:, k][tets] @ P.T for k in (0, 1)]; Qf = np.array([[(dV * r0 * a * b).sum() for a in fq] for b in fq]); Nf = np.array([[(dV * a * b).sum() for a in fq] for b in fq]); wq, vq = np.linalg.eig(np.linalg.solve(Nf, Qf)); Mn = two_ @ vq[:, np.argmax(wq.real) if SHAPE == "most" else np.argmin(wq.real)].real
Mn = Mn / np.abs(Mn).max(); weigh(); print("shape of M: %s" % {"ring": "the lowest one that the ring keeps", "most": "of the two, where the first family is most", "least": "of the two, where the first family is least"}[SHAPE])
NF = len(FAM); good = True      # one family is enough where a ring makes all three alike
for g in GS:
    psi, res, nxt, pr = [], -9., 99., 1.
    seen = {}
    for s in FAM:
        for c in range(n):
            ph_ = tuple((s + c * step) % t)
            if ph_ not in seen: seen[ph_] = light(np.array(ph_), g)
            f, r = seen[ph_]; psi.append(f); res, nxt, pr = max(res, r[0]), min(nxt, r[1]), min(pr, r[2])
    rho = [(np.abs(f) ** 2).sum(-1) for f in psi]; h = [(psi[n * i + (a + 1) % n].conj() * psi[n * i + a]).sum(-1) for i in range(NF) for a in range(n)]; I = lambda d: (dV * d).sum(); roundness = max(I(np.abs(h[n * i + 1])) for i in range(NF)); unlike = max(I(np.abs(rho[n * i + 1] - rho[n * i + 2])) / 2 for i in range(NF)) if n == 3 else 0.
    print("g = %-4g light to %.1e (the next one %.2f), parity %+.2f; Q and the u that lay alike differ now in %.3f of their cloud; the exchange between them is %.3f of what it can be (%.0f s)" % (g, res, nxt, pr, unlike, roundness, time.time() - t0), flush=True); Lr = [low(x_) for x_ in rho]; Lh = [low(x_) for x_ in h]; a0, a1 = lift(Gv, nought), lift(Gv, step if n == 2 else step)
    for q2 in AT:
        s0 = sla.splu((a0.conj().T @ (S0 + q2 * M0) @ a0).tocsc()); s1 = sla.splu((a1.conj().T @ (S0 + q2 * M0) @ a1).tocsc()); U0 = [a0 @ s0.solve(a0.conj().T @ b) for b in Lr]; U1 = [a1 @ s1.solve(a1.conj().T @ b.conj()) for b in Lh]
        J = np.array([[(b @ u).real for u in U0] for b in Lr]); H = np.array([[b @ u for u in U1] for b in Lh]); d, r = contest(J, H); good &= d[0] > r[0]; print("     %-6g the doublet over the best of any other kind %.4f   (doublet of families %s; the other carries %g of the three and %g of the two, families %s)" % (q2, d[0] / r[0], d[4], r[1], r[2], r[4]), flush=True)
    J = np.array([[I(a * b) for a in rho] for b in rho]); H = np.array([[I(a * b.conj()) for b in h] for a in h]); d, r = contest(J, H); good &= d[0] > r[0]; print("     nearest the doublet over the best of any other kind %.4f   (doublet of families %s; the other carries %g of the three and %g of the two, families %s)  (%.0f s)" % (d[0] / r[0], d[4], r[1], r[2], r[4], time.time() - t0), flush=True)
print("with a %s the doublet is ahead at every distance and strength tried:" % ("cube root" if n == 3 else "sign"), "yes" if good else "NO"); sys.exit(0 if good else 1)
