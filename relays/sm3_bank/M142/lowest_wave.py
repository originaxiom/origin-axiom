"""M142 (sm3): the lowest wave without direction on the closed curved room L L P with the axis six, in a flat bundle.
Basis: heat spots K_t(., x_j) summed over the group; their overlaps are K_2t and their energies -dK/ds at s = 2t, both known in full,
so what comes out is an upper bound (Rayleigh, Ritz) but for the sum cut at a far distance.
usage: lowest_wave.py [spots] [s] [--control]   the control forgets the bundle's turn; then all bundles look alike"""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
for p in ("M69", "M133"): sys.path.append(os.path.join(H, os.pardir, p))
from rooms import run_of, bits_of, real4
from spaces import Run, start, close
from mpmath import matrix
CONTROL = "--control" in sys.argv; ar = [z for z in sys.argv[1:] if z[0] != "-"]
N = int(ar[0]) if ar else 90; S = float(ar[1]) if len(ar) > 1 else .1
G4 = np.diag([1., -1, -1, -1])
def geometry(axis=6):
    rows = (2,); f = run_of(rows); R = Run(bits_of(rows))
    for sd in range(1, 9):
        s = start(R, np.random.default_rng(sd))
        if s is None: continue
        cur, w = close(R, s[0], s[1], 2 * np.pi / axis)
        if cur > 2 * np.pi / axis - 1e-9: break
    M, _ = R.mats(w); U, _ = R.U(w, s[1]); V = abs(R.vol(w)); mk = lambda m, t=False: np.array(real4(matrix(m.tolist()), t).tolist(), float)
    return f, mk(M[1]), mk(M[2]), mk(U, True), V
def group(gens, x0, rmax):
    """all motions that carry x0 less far than rmax; found by steps, with a margin; returns them with a word (parent, generator)"""
    A = [np.eye(4)]; par = [(-1, -1)]; seen = {tuple(np.zeros(16, int))}; seen = {tuple(np.round(np.eye(4).ravel() * 1e3).astype(int))}; i = 0
    while i < len(A):
        for k, g in enumerate(gens):
            m = A[i] @ g; m = m @ (1.5 * np.eye(4) - .5 * G4 @ m.T @ G4 @ m)
            if np.arccosh(max(1., x0 @ G4 @ m @ x0)) > rmax: continue
            key = tuple(np.round(m.ravel() * 1e3).astype(int))
            if key in seen: continue
            # guard against rounding at the edge of a box
            seen.add(key); A.append(m); par.append((i, k))
        i += 1
    A = np.array(A); o = np.unique(np.round(A.reshape(len(A), -1), 2), axis=0); return A, par, len(o)
def sharpen(b, T):
    """Newton on the sixteen entries of each; asked: both keep the form, T a T^-1 = b a a with a = T b T^-1, T twelve times nothing"""
    J = lambda m: G4 @ m.T @ G4; I = np.eye(4)
    def F(v):
        b, T = v[:16].reshape(4, 4), v[16:].reshape(4, 4); a = T @ b @ J(T); P = T @ T @ T; P = P @ P
        return np.concatenate([(J(b) @ b - I).ravel(), (J(T) @ T - I).ravel(), (T @ a @ J(T) - b @ a @ a).ravel() / 50, (P - J(P)).ravel()])
    v = np.concatenate([b.ravel(), T.ravel()])
    for _ in range(8):
        y = F(v); M = np.array([(F(v + h) - F(v - h)) / 2e-6 for h in 1e-6 * np.eye(32)]).T; v = v - np.linalg.lstsq(M, y, rcond=1e-7)[0]
    return v[:16].reshape(4, 4), v[16:].reshape(4, 4), np.abs(F(v)).max()
def orbit(nr, x0, rmax):
    """all motions that carry x0 no further than rmax, going from piece to neighbouring piece (one can always step nearer to x0, so no margin is needed)"""
    A = [np.eye(4)[None]]; P = [np.array([[-1, -1]])]; seen = {tuple(np.round(x0[1:] * 1e2).astype(int))}; F = A[0]; base = 0; tot = 1
    while len(F):
        NA, NP = [], []
        for c0 in range(0, len(F), 4000):
            m = F[c0:c0 + 4000, None] @ nr[None]; y = m @ x0; ok = y @ G4 @ x0 < np.cosh(rmax); fi, gi = np.where(ok); y = np.round(y[ok][:, 1:] * 1e2).astype(int); new = []
            for k, q in enumerate(map(tuple, y.tolist())):
                if q not in seen: seen.add(q); new.append(k)
            G = m[fi[new], gi[new]]; NA.append(G @ (1.5 * np.eye(4) - .5 * (G4 @ np.swapaxes(G, 1, 2) @ G4) @ G)); NP.append(np.stack([base + c0 + fi[new], gi[new]], 1))
        F = np.concatenate(NA); A.append(F); P.append(np.concatenate(NP)); base = tot; tot += len(F)
    return np.concatenate(A), np.concatenate(P), [len(z) for z in A]
def fixed(T):
    w, v = np.linalg.eig(T); j = np.argmin(abs(w - 1) + 9 * (np.abs(v.imag).max(0) > 1e-9)); x = v[:, j].real
    best = None
    # T has two vectors left alone or one; the one inside the light cone is the special point
    for j in np.where(abs(w - 1) < 1e-7)[0]:
        x = v[:, j].real; q = x @ G4 @ x
        if q > 0: best = x / np.sqrt(q) * np.sign(x[0])
    return best
def ball(r, x0, rad, m):
    """points spread evenly in a ball round x0"""
    u = r.random(m); g = np.linspace(0, rad, 4001); F = np.sinh(2 * g) - 2 * g; d = np.interp(u * F[-1], F, g)
    v = r.normal(size=(m, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; p = np.concatenate([np.cosh(d)[:, None], np.sinh(d)[:, None] * v], 1)
    t = x0[1:]; g0 = x0[0]; L = np.eye(4); L[0, 0] = g0; L[0, 1:] = L[1:, 0] = t; L[1:, 1:] += np.outer(t, t) / (1 + g0)
    return p @ L.T
def bundle(phi, x, s):
    """V on the two last phases, two mirrors a, b at -phi, phi round the mirror T; times a one with T = e(x/12) and both records s"""
    R = lambda p: np.array([[np.cos(2 * p), np.sin(2 * p)], [np.sin(2 * p), -np.cos(2 * p)]], complex)
    return R(-phi) * s, R(phi) * s, np.diag([1, -1]) * np.exp(2j * np.pi * x / 12)
if __name__ == "__main__":
    f, a, b, T, V = geometry(); Ti = np.linalg.inv(T); J = lambda m: G4 @ m.T @ G4
    b, T, miss = sharpen(b, T); Ti = J(T); a = T @ b @ Ti; print('sharpened to', miss)
    #                                                      # the frame of my pages: a = T b T^-1, T a T^-1 = b a a
    print("closed curved room L L P, axis six, volume", round(V, 6), "| the run holds:", max(np.abs(T @ b @ Ti - a).max(), np.abs(T @ a @ Ti - b @ a @ a).max()) < 1e-9)
    gens = [a, J(a), b, J(b), T, J(T)]; p0 = fixed(T); r = np.random.default_rng(4)
    x0 = ball(r, p0, .15, 1)[0]
    # shorter steps: take the motions met first that move x0 least, then go again with those
    A, par, _ = group(gens, x0, 4.6); A0, par0 = A, par; D = np.array([np.arccosh(max(1., x0 @ G4 @ m @ x0)) for m in A])
    P = ball(r, x0, 2.6, 400000); In = np.where((D > 1e-9) & (D < 3.2))[0]; gx = A[In] @ x0; d0 = P @ G4 @ x0; keep = np.zeros(len(P), bool); face = np.zeros(len(In), bool)
    for z in range(0, len(P), 20000):
        out = d0[z:z + 20000, None] > (P[z:z + 20000] @ G4) @ gx.T + 1e-12; c = out.sum(1); keep[z:z + 20000] = c == 0; face |= out[c <= 2].any(0)
    Q = P[keep]
    rad = np.arccosh(Q @ G4 @ x0).max(); vb = np.pi * (np.sinh(5.2) - 5.2)
    print("volume by counting points", round(vb * keep.mean(), 4), "| widest reach of the piece", round(rad, 3))
    pts = [Q[0]]                                                          # spots far from each other, round corners too
    C = Q[:4000]; ni = In[face]; nr = np.concatenate([np.eye(4)[None], A[D < 3.2]]); best = np.full(len(C), np.inf)
    CG = C @ G4
    for _ in range(N):
        best = np.minimum(best, np.arccosh(np.maximum(1, CG @ (nr @ pts[-1]).T)).min(1)); pts.append(C[best.argmax()])
    X = np.array(pts[1:]); print("spots", len(X), "| widest gap", round(best.max(), 3))
    cut = np.sqrt(4 * S * 17); need = cut + 2 * rad; print("s", S, "| cut", round(cut, 2), "| motions up to", round(need, 2), flush=True)
    nr = A0[ni]; print('faces', len(nr)); A, par, lev = orbit(nr, x0, need); D = np.array([np.arccosh(max(1., x0 @ G4 @ m @ x0)) for m in A])
    print("motions", len(A), "| expected by volume", round(np.pi * (np.sinh(2 * need) - 2 * need) / V), flush=True)
    I, Jx, Gm, dd = [], [], [], []; XG = X @ G4
    for g in np.where(D < need)[0]:
        ch = XG @ (A[g] @ X.T); i, j = np.where(ch < np.cosh(cut))
        if len(i): I.append(i); Jx.append(j); Gm.append(np.full(len(i), g)); dd.append(np.arccosh(np.maximum(1, ch[i, j])))
    I, Jx, Gm, dd = map(np.concatenate, (I, Jx, Gm, dd)); print("pairs kept", len(I), flush=True)
    K = (4 * np.pi * S) ** -1.5 * np.where(dd > 1e-9, dd / np.sinh(np.maximum(dd, 1e-9)), 1) * np.exp(-S - dd ** 2 / 4 / S); E = K * (1.5 / S + 1 - dd ** 2 / 4 / S ** 2)
    def waves(ra, rb, rt, show=3):
        k = len(ra); g = [ra, ra.conj().T, rb, rb.conj().T, rt, rt.conj().T]; Q = np.empty((len(A0), k, k), complex); Q[0] = np.eye(k)
        for m in range(1, len(A0)): Q[m] = Q[par0[m][0]] @ g[par0[m][1]]
        Q = Q[ni]; R = np.empty((len(A), k, k), complex); R[0] = np.eye(k); p = 1
        for c in lev[1:]: R[p:p + c] = R[par[p:p + c, 0]] @ Q[par[p:p + c, 1]]; p += c
        if CONTROL: R[:] = np.eye(k)
        n = len(X); O = np.zeros((n * k, n * k), complex); L = O.copy()
        for u in range(k):
            for v in range(k):
                q = R[Gm, u, v]; idx = (I * k + u) * (n * k) + Jx * k + v
                for M, W in ((O, K), (L, E)): M += (np.bincount(idx, (W * q).real, (n * k) ** 2) + 1j * np.bincount(idx, (W * q).imag, (n * k) ** 2)).reshape(n * k, n * k)
        O = (O + O.conj().T) / 2; L = (L + L.conj().T) / 2; w, U = np.linalg.eigh(O); ok = w > w[-1] * 1e-6; B = U[:, ok] / np.sqrt(w[ok])
        return np.linalg.eigvalsh(B.conj().T @ L @ B)[:show]
    one = np.ones((1, 1), complex); z = np.exp(2j * np.pi / 12)
    print("check, the plain bundle: lowest waves", np.round(waves(one, one, one), 4), "| the first must be nought")
    print("ones: T = 1, records -1:", np.round(waves(-one, -one, one), 4), "| T = -1, records 1:", np.round(waves(one, one, -one), 4), "| T = e(1/6):", np.round(waves(one, one, one * z ** 2), 4))
    rows = []; print("phi (of 90) | tens b | (1, a b) and (5bar, a b), records + on a | records - on a")
    for deg in (0, 10, 22.5, 30, 45, 55, 60, 63, 65, 67.5, 75, 80, 90):
        t = np.radians(deg); w = [waves(*bundle(t, x, s)) for x, s in ((0, 1), (2, 1), (2, -1))]; rows.append([v[0] for v in w]); print(f"  {deg:5} |", " | ".join(str(np.round(v, 3)) for v in w), flush=True)
    rows = np.array(rows); below = (rows[:, 0] < rows[:, 1:].min(1) - 1e-3)
    print("DECISIVE: the ten lies below the silent ones and their twin at", int(below.sum()), "of", len(rows), "angles; lowest silent", round(rows[:, 1:].min(), 3), "| highest ten", round(rows[:, 0].max(), 3))
    sys.exit(0 if below.any() and not below.all() and abs(waves(one, one, one)[0]) < .02 and rows[:, 1:].min() > .1 else 1)
