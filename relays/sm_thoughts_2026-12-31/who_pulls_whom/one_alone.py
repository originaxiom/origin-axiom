"""IT_DOES_NOT_STAND_STILL.md, section 4: on curved histories with room for a sign, from the run alone: the even shape, the cell around one of the two points of the turn, the closed step and the bendings as waves on it, and the tables of masses that one letter with a direction gives, for a law drawn at random. Own code; the numbers in FOUND are only where the search begins, everything is solved again and checked. No data. python3 one_alone.py [RUN ...]"""
import itertools
import sys
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import HalfspaceIntersection
from scipy.special import hyp2f1, sph_harm_y
# the traces of a, b and ab for the even shape, up to signs; and the two signs with which the turn gives them back
FOUND = {
    "LLFLLFLLF": ([1.334469+0.413113j, -1.334469+0.413113j, -0.975736+2.44029j], (1, 1)),
    "LFLFLF": ([0.9783183434785+0.676096724727j, -0.9783183434785+0.676096724727j, -0.7071067811865+1.870828693387j], (-1, -1)),
    "LFLFFFF": ([-1.2297273416821+0.5382456696753j, -0.9861647600459-1.5081308529969j, 0.9009688679024+2.058439321086j], (1, 1)),
    "LLFLLFLF": ([-1.3636815268592-0.314543245508j, 0.9792823799958-1.1043929704469j, -0.7757906902953+2.8633052522622j], (1, 1)),
    "LLFFLFFF": ([1.5610236844983-0.1641973756608j, -0.9603599260842-1.4995565338541j, -0.7767758631935-3.50217793883j], (-1, -1)),
    "LFLFLFFF": ([1.2821678985502+0.5740174484207j, -1.1323285294252+1.1323285294252j, -0.969483094851+1.934187487232j], (1, 1)),
    "FFFFFL": ([-1.2712298784187+0.3406250193166j, 0.6812500386332+2.5424597568374j, -0.8660254037844-1.5j], (-1, -1)),
    "FLFLFLLL": ([1.5897826602239-0.1260724118829j, -0.784466838563-3.1863388259693j, -0.9840188759547-0.905443774154j], (-1, 1)),
    "FFFFLFLL": ([-1.4934339794209-0.2433710734572j, 0.8430454148939-3.0940599182103j, -1.0611821191525+1.7748022290857j], (1, -1)),
    "LLFLFFFF": ([-1.4934339794208+0.2433710734569j, 1.0611821191526+1.7748022290862j, -0.8430454148938-3.094059918211j], (1, -1)),
}
def pages(run, A, B):
    out = [(A, B)]
    for m in run: A, B = (A, B @ A) if m == "L" else (B @ A, A); out.append((A, B))
    return out
def pair(X):
    x, y, z = X; u = (z + np.sqrt(z * z - 4 + 0j)) / 2; return np.array([[x, -1], [1, 0]], complex), np.array([[0, u], [-1 / u, y]], complex)
def turn(run, X, sg):
    """G with rho(psi(w)) G = sign G conj(rho(w)); G conj(G) is +-1 when the history is closed"""
    A, B = pair(X); A1, B1 = pages(run, A, B)[-1]; I = np.eye(2); M = np.vstack([np.kron(A1, I) - sg[0] * np.kron(I, A.conj().T), np.kron(B1, I) - sg[1] * np.kron(I, B.conj().T)]); u, d, v = np.linalg.svd(M); G = v[-1].conj().reshape(2, 2); return G / np.sqrt(np.linalg.det(G) + 0j), A, B, A1, B1
PAULI = [np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]], complex), np.array([[1, 0], [0, -1]], complex)]
def lorentz(g): return np.array([[np.trace(PAULI[i] @ g @ PAULI[j] @ g.conj().T).real / 2 for j in range(4)] for i in range(4)])
CONJ = np.diag([1., 1, -1, 1])
def boost_to(p):
    """a motion that takes (1,0,0,0) to p"""
    x = p[1:]; t = p[0]; B = np.eye(4); B[0, 0] = t; B[0, 1:] = x; B[1:, 0] = x; B[1:, 1:] += np.outer(x, x) / (1 + t); return B
ETA = np.diag([1., -1, -1, -1])
def cell(run, X, sg, reach=4.2, cap=60000):
    """the group around a fixed point of the turn, and the cell of the points nearer to it than to its images; None if it is no cell"""
    G, A, B, _, _ = turn(run, X, sg); T = lorentz(G) @ CONJ; w, v = np.linalg.eig(T); i = [k for k in range(4) if abs(w[k] - 1) < 1e-6 and (v[:, k].conj() @ ETA @ v[:, k]).real > 1e-9]
    if not i or abs(np.trace(T) + 2) > 1e-6: return None
    p = v[:, i[0]].real; p /= np.sqrt(p @ ETA @ p); p *= np.sign(p[0]); P = boost_to(p); Pi = ETA @ P.T @ ETA; gens = []
    signs = []; t = trace(run)
    for (a, b), (ea, eb) in zip(pages(run + run, A, B), record_pages(run + run, t)):
        for g, e in ((a, ea), (b, eb), (a @ b, ea + eb), (a @ np.linalg.inv(b), ea - eb)): L = Pi @ lorentz(g) @ P; gens += [L, ETA @ L.T @ ETA]; signs += [tuple(e % t), tuple(-e % t)]
    key = lambda L: tuple(np.round(L[:, 0], 4) + 0.); todo = [(np.eye(4), (0, 0))]; keys = {key(np.eye(4)): todo[0]}
    while todo:
        L, e = todo.pop()
        for g, eg in zip(gens, signs):
            N = L @ g
            if N[0, 0] > np.cosh(reach): continue
            k = key(N)
            n = ((e[0] + eg[0]) % t, (e[1] + eg[1]) % t)
            if k in keys:
                if keys[k][1] != n: return None                                       # two ways to one element that leave different records: not the whole history
                continue
            if N[0, 0] < 1 + 1e-7: return None                                      # something keeps the point: no free motion, or not discrete
            keys[k] = (N, n); todo.append((N, n))
            if len(keys) > cap: return None
    G = [x for x in keys.values() if x[0][0, 0] > 1 + 1e-7]; near = min(x[0][0, 0] for x in G) if G else 0
    if not G or np.arccosh(near) < .05: return None
    H = np.array([[*(L[1:, 0]), -(L[0, 0] - 1)] for L, _ in G])                        # Klein model: x . n <= cosh d - 1
    try: hs = HalfspaceIntersection(np.vstack([H, [[1, 0, 0, -1], [-1, 0, 0, -1], [0, 1, 0, -1], [0, -1, 0, -1], [0, 0, 1, -1], [0, 0, -1, -1]]]), np.zeros(3))
    except Exception: return None
    V = np.unique(np.round(hs.intersections, 9), axis=0)
    if (np.sum(V ** 2, 1) > 1 - 1e-9).any(): return None
    faces = [i for i in range(len(G)) if np.sum(np.abs(H[i, :3] @ V.T + H[i, 3]) < 1e-7) >= 3]; rad = np.arctanh(np.sqrt(np.max(np.sum(V ** 2, 1))))
    if min(np.abs(np.linalg.eigvals(L)).max() for L, _ in G) < 1 + 1e-4: return None           # an element that only turns: a folded space and no closed history
    F = [G[i][0] for i in faces]
    for g in gens:                                                                      # every generator of every page has to come back to the middle by the motions of the faces
        q = g[:, 0].copy()
        for _ in range(200):
            c = [(ETA @ L.T @ ETA @ q)[0] for L in F]; j = int(np.argmin(c))
            if c[j] >= q[0] - 1e-9: break
            q = ETA @ F[j].T @ ETA @ q
        if q[0] > 1 + 1e-6: return None
    return dict(P=P, T=Pi @ T @ P, elems=[G[i] for i in faces], V=V, radius=rad, group=G, near=np.arccosh(near))
def trace(run):
    a, b = np.array([1, 0]), np.array([0, 1])
    for m in run: a, b = (a, a + b) if m == "L" else (a + b, a)
    return int(a[0] + b[1])
def record_pages(run, t):
    """what the generators of the pages leave on the two records, which count modulo the trace"""
    a, b = np.array([1, 0]), np.array([0, 1]); out = [(a, b)]
    for m in run: a, b = (a, (a + b) % t) if m == "L" else ((a + b) % t, a); out.append((a, b))
    return out
def polish(run, X, sg):
    def res(p):
        Y = p[:3] + 1j * p[3:]; G, A, B, A1, B1 = turn(run, Y, sg); t = np.array([np.trace(A1) - sg[0] * Y[0].conj(), np.trace(B1) - sg[1] * Y[1].conj(), np.trace(A1 @ B1) - sg[0] * sg[1] * Y[2].conj()]); S = G @ G.conj(); r = np.concatenate([t, (S - np.sign(np.trace(S).real) * np.eye(2)).ravel()]); return np.concatenate([r.real, r.imag])
    r = least_squares(res, np.concatenate([np.real(X), np.imag(X)]), method="lm", xtol=1e-15, ftol=1e-15, gtol=1e-15); return r.x[:3] + 1j * r.x[3:], np.abs(r.fun).max()
def volume(D, n=400000, seed=3):
    rng = np.random.default_rng(seed); R = D["radius"]; grid = np.linspace(0, R, 4001); cum = np.concatenate([[0], np.cumsum((np.sinh(grid[1:]) ** 2 + np.sinh(grid[:-1]) ** 2) / 2 * np.diff(grid))]); r = np.interp(rng.uniform(0, cum[-1], n), cum, grid); d = rng.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; X = np.column_stack([np.cosh(r), np.sinh(r)[:, None] * d]); ok = np.ones(n, bool)
    for L, _ in D["elems"]: ok &= X @ ETA @ L[:, 0] >= X[:, 0] - 1e-12
    return 4 * np.pi * cum[-1] * ok.mean(), X[ok]
def pairs_well(D):
    """does every face go onto the face of the way back, corner by corner?"""
    Vh = np.column_stack([np.ones(len(D["V"])), D["V"]]); Vh /= np.sqrt(np.einsum("ij,jk,ik->i", Vh, ETA, Vh))[:, None]; bad = 0
    for L, _ in D["elems"]:
        f = Vh[np.abs(Vh @ ETA @ L[:, 0] - Vh[:, 0]) < 1e-6]; g = f @ (ETA @ L.T @ ETA).T; bad = max(bad, max(np.min(np.linalg.norm(Vh - x, axis=1)) for x in g))
    return bad
def after(run, c):
    """signs on the records as (c_a, c_b) modulo two; what the turn makes of them: the sign of the images of a and b"""
    a, b = (1, 0), (0, 1)
    for m in run: a, b = (a, (a[0] ^ b[0], a[1] ^ b[1])) if m == "L" else ((a[0] ^ b[0], a[1] ^ b[1]), a)
    s = lambda w: (c[0] * w[0] + c[1] * w[1]) % 2
    return s(a), s(b)
def basis(X, lam, lmin, lmax, flat):
    """at points of the light cone's inside: waves of eigenvalue lam (0 or 3) around the middle, carried on as things of degree 0 (flat = 0) or 1"""
    N = np.sqrt(np.einsum("ij,jk,ik->i", X, ETA, X)); x = X[:, 1:]; r = np.linalg.norm(x, axis=1); rho = (r / (X[:, 0] + N)); th = np.arccos(np.clip(x[:, 2] / np.maximum(r, 1e-300), -1, 1)); ph = np.arctan2(x[:, 1], x[:, 0]); s = 0 if lam == 0 else -1; out = []
    for l in range(lmin, lmax + 1):
        R = rho ** l * (1 - rho ** 2) ** s * hyp2f1(l + s, s - .5, l + 1.5, rho ** 2) / .62 ** l
        for m in range(l + 1):
            Y = sph_harm_y(l, m, th, ph)
            out.append(R * Y.real)
            if m: out.append(R * Y.imag)
    B = np.array(out).T; return B * N[:, None] if flat else B
def inner_points(D, n, seed=5): return volume(D, n, seed)[1]
def face_points(D, n, seed=6):
    rng = np.random.default_rng(seed); out = []; Vh = np.column_stack([np.ones(len(D["V"])), D["V"]])
    for L, e in D["elems"]:
        q = Vh[np.abs(Vh @ ETA @ L[:, 0] - Vh[:, 0]) < 1e-6]; w = rng.dirichlet(np.ones(len(q)) * .7, size=n); P = w @ q; P /= np.sqrt(np.einsum("ij,jk,ik->i", P, ETA, P))[:, None]; r = np.arccosh(P[:, 0]); d = P[:, 1:] / np.sinh(r)[:, None]; r = r + rng.uniform(-.25, .25, n); out.append(np.column_stack([np.cosh(r), np.sinh(r)[:, None] * d]))      # not only on the face but on both sides of it: values alone are not enough
    return out
def solve(D, chi, lam, lmax, per_face=26, seed=6):
    """waves f with f(g y) = sign(g) f(y) + a number (lam 0) or a linear thing (lam 3); returns the coefficients of the solutions and how well they close"""
    lmin = 1 if lam == 0 else 2; F = face_points(D, per_face, seed); rows = []; nf = len(D["elems"]); k = 1 if lam == 0 else 4; nb = (lmax + 1) ** 2 - lmin ** 2
    for i, ((L, e), P) in enumerate(zip(D["elems"], F)):
        sg = -1 if (chi[0] * e[0] + chi[1] * e[1]) % 2 else 1; Q = P @ (ETA @ L.T @ ETA).T; A = basis(P, lam, lmin, lmax, lam > 0) - sg * basis(Q, lam, lmin, lmax, lam > 0); Z = np.zeros((len(P), k * nf)); Z[:, k * i:k * i + k] = 1 if lam == 0 else P; rows.append(np.hstack([A, Z]))
    M = np.vstack(rows); proj = M[:, nb:]; q, _ = np.linalg.qr(proj); Mb = M[:, :nb] - q @ (q.T @ M[:, :nb])                # the numbers and linear things are taken out by projection
    I = basis(inner_points(D, 3000, 8)[:1200], lam, lmin, lmax, lam > 0); Q, R = np.linalg.qr(np.vstack([Mb / np.sqrt(len(Mb)), I / np.sqrt(len(I))])); u, d, v = np.linalg.svd(Q[:len(Mb)], full_matrices=False); C = np.linalg.solve(R, v.T); return C[:, ::-1], d[::-1], lmin
def field(D, C, X, lam, lmin, lmax, h=2e-3):
    """steps (first changes) or bendings (second changes) at the points X, by differences in the light cone"""
    f = lambda Y: basis(Y, lam, lmin, lmax, lam > 0) @ C; E = np.eye(4) * h
    if lam == 0: return np.stack([(f(X + E[m]) - f(X - E[m])) / (2 * h) for m in range(4)], 1)
    f0 = f(X); plus = [f(X + E[m]) for m in range(4)]; minus = [f(X - E[m]) for m in range(4)]; H = np.zeros((len(X), 4, 4) + f0.shape[1:])
    for m in range(4):
        H[:, m, m] = (plus[m] + minus[m] - 2 * f0) / h ** 2
        for n in range(m): H[:, m, n] = H[:, n, m] = (f(X + E[m] + E[n]) + f(X - E[m] - E[n]) - plus[m] - minus[m] - plus[n] - minus[n] + 2 * f0) / (2 * h ** 2)
    return H

s2 = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; eps2 = np.array([[0, 1], [-1, 0]], complex); lev = np.array([[[(i - j) * (j - k) * (k - i) / 2 for k in range(3)] for j in range(3)] for i in range(3)])
def frames(X):
    """three directions at every point, as columns"""
    return np.array([boost_to(x)[:, 1:] for x in X])
def unit(F):
    """fields of unit mean square, square to one another; F: points x (values) x how many"""
    n = F.shape[-1]; A = F.reshape(len(F), -1, n); w, v = np.linalg.eigh(np.einsum("pin,pim->nm", A.conj(), A) / len(F)); return np.einsum("...n,nm->...m", F, v / np.sqrt(w))
FORMS = lambda v: [np.einsum("ab,ijk,k->aibj", eps2, lev, v), np.einsum("kab,ij,k->aibj", np.array([eps2 @ x for x in s2]), np.eye(3), v), np.einsum("jab,i->aibj", np.array([eps2 @ x for x in s2]), v), np.einsum("iab,j->aibj", np.array([eps2 @ x for x in s2]), v)]
def table(Q, U, phi, c, anti):
    """matter with an own spin (a) and a direction (i) beside: the mean over the cell of Q U phi by the four ways that hear no turn; anti: a ten with a ten, where matter's anticommuting leaves only what changes its sign"""
    BASE = np.array([FORMS(e) for e in np.eye(3)]); K = np.einsum("f,kfaibj->kaibj", c, BASE); K = (K - K.transpose(0, 3, 4, 1, 2)) / 2 if anti else K; return np.einsum("ptaiq,ts,kaibj,pk,psbju->qu", Q, eps2, K, phi, U) / len(Q)
def study(run, lmax=13, n=16000):
    X, sg = FOUND[run]; X, off = polish(run, np.array(X), sg); D = cell(run, X, sg)
    if D is None: print(run, "this is not the whole history"); return
    print("%s: trace %d, volume %.3f, %d faces, corners meet to %.0e, the turn has its point at the middle" % (run, trace(run), volume(D, 200000)[0], len(D["elems"]), pairs_well(D)))
    P = inner_points(D, n, 9); E = frames(P); rng = np.random.default_rng(3); c = rng.normal(size=4) + 1j * rng.normal(size=4)
    C0, d0, _ = solve(D, (0, 0), 0, lmax); F0, e0, _ = solve(D, (0, 0), 3, lmax); fmt = lambda x: " ".join("%.0e" % y for y in x)
    print("   without a sign   closed steps: how badly the best close %s, so none | bendings: %s, so two" % (fmt(d0[:2]), fmt(e0[:3]))); assert d0[0] > 5e-3 and e0[1] < 2e-3 < 5e-3 < e0[2]
    bend = unit(np.einsum("pmnj,pma,pnb->pabj", field(D, F0[:, :2], P, 3, 2, lmax), E, E)); sig = np.array([x @ eps2 for x in s2]); one = np.ones((len(P), 1))
    size = np.einsum("ita,pq->ptaiq", sig, one); flat = lambda T: np.einsum("pmiq,mta->ptaiq", T, sig)                       # matter's values: history's spin t, own spin a, direction i
    U = unit(np.concatenate([size, flat(bend)], -1))
    for chi in ((0, 1), (1, 0), (1, 1)):
        if after(run, chi) != chi: continue
        Cs, ds, _ = solve(D, chi, 0, lmax); Fs, es, _ = solve(D, chi, 3, lmax); assert ds[0] < 2e-3 < 5e-3 < ds[1] and es[1] < 2e-3 < 5e-3 < es[2]
        step = unit(np.einsum("pmj,pma->paj", field(D, Cs[:, :1], P, 0, 1, lmax), E)); b = unit(np.einsum("pmnj,pma,pnb->pabj", field(D, Fs[:, :2], P, 3, 2, lmax), E, E)); phi = step[..., 0]
        Q = unit(np.concatenate([np.einsum("pmq,mts,isu,ua->ptaiq", step, np.array(s2), np.array(s2), eps2), flat(b)], -1)); Mu = table(Q, U, phi, c, True); Md = table(Q, U, phi, c, False); Me = table(U, Q, phi, c, False); sv = lambda M: np.linalg.svd(M, compute_uv=False); k = c[2] - c[3]; h = np.abs(np.einsum("pa,pabj,pb->pj", phi, bend, phi).mean(0))
        cop = np.array([[0, 1, -2], [-1, 0, .5], [2, -.5, 0]]) * np.mean(np.sum(phi * phi, 1))
        print("   with the sign %s   closed steps: %s, so one | bendings: %s, so two" % (chi, fmt(ds[:2]), fmt(es[:3])))
        print("      u-kinds: %s   d-kinds: %s   e-kinds: %s   | three plain copies instead, u-kinds: %s" % tuple(" ".join("%.3f" % (x / m) for x in y) for y, m in ((sv(Mu), max(sv(Md)[0], 1e-9)), (sv(Md), sv(Md)[0]), (sv(Me), sv(Md)[0]), (sv(cop), sv(cop)[0]))))
        print("      the closed step taken twice with the bendings: %.3f (from sampling alone %.3f)" % (np.hypot(*h), np.hypot(*(np.einsum("pa,pabj,pb->pj", phi, bend, phi).std(0) / np.sqrt(len(P))))))
if __name__ == "__main__":
    for r in (sys.argv[1:] or ["LFLFFFF", "LFLFLF"]): study(r)
