#!/usr/bin/env python3
"""M82: the pieces of the corner by closed ways, as in ROAD.md. python3 corner.py [places] [seed] [reach of the list]"""
import sys, ctypes, os, subprocess, tempfile, time; from kern import *; from ground import *
LET = {"d": {"a": (1.3, .5), "C": (2.1, 1.5), "z": (.8, 1.), "y": (-.1, -.5)}, "e": {"a": (.3, 1.5), "C": (.9, 1.5), "z": (.6, 0.), "y": (-.3, -1.5)}}
LONG = os.environ.get("TIMES") == "long"; TS = np.array([.3, .45, .6, .9, 1.2, 1.6]) if LONG else np.array([.02, .035, .06, .1, .15, .22, .3, .45, .6, .9]); PART = os.environ.get("PART", "both"); SX, SW = np.polynomial.legendre.leggauss(6); SX, SW = (SX + 1) / 2, SW / 2; DR = .004; NR = 1900; RT = np.maximum(np.arange(NR) * DR, 1e-4)
def lib():
    so = os.path.join(tempfile.mkdtemp(), "s.so"); subprocess.run(["gcc", "-O3", "-march=native", "-fopenmp", "-shared", "-fPIC", "-o", so, os.path.join(os.path.dirname(os.path.abspath(__file__)), "sum.c"), "-lm"], check=True); return ctypes.CDLL(so)
grad = lambda u: np.gradient(u, RT, edge_order=2)
def hodge(t): F0, F1 = F(1, RT, t) * np.exp(2 * t); return F1, F0 - F1
def force_table(t):
    k = F(0, RT, t)[0]; A, B = hodge(t); h = 1e-3 * t; (A1, B1), (A2, B2) = hodge(t - h), hodge(t + h); k1 = grad(k); sh = np.sinh(RT); return np.array([k, k1, A, B, -(grad(A) + A * np.tanh(RT / 2) - B / sh), -(A2 - A1) / (2 * h) + k1 / sh, -(B2 - B1) / (2 * h) + grad(k1) - k1 / sh])
def matter_table(t): a, b = F(1, RT, t) * np.exp(-t), F(2, RT, t) * np.exp(3 * t); return np.concatenate([a, b, [grad(u) for u in a], [grad(u) for u in b]])
def waves_ready(L, chi, T, rng, lm=20):
    X = cell(L, 700, rng, 400)[0]; N, Y = harmonics(lm); C = [light(step, L, chi, X, True, T, -1, N, Y)[1][:, :1], light(bend, L, chi, X, True, T, 1, N, Y)[1][:, :2], light(bend, L, chi, X, False, T, 1, N, Y)[1][:, :2]]; Fr = frames(cell(L, 12000, rng, 400)[0])
    for i, fun in ((0, step), (1, bend), (2, bend)): v = field(fun, Fr, N, C[i]); g = np.einsum("nci,ncj->ij", v, v) / len(Fr); C[i] = C[i] @ np.linalg.inv(np.linalg.cholesky(g)).T
    f = field(step, Fr, N, C[0])[:, :, 0]; p = np.einsum("ncj,cab,na,nb->j", field(bend, Fr, N, C[2]), S5, f, f) / len(Fr); return N, C, p
def home(F, L, chi, rounds=4):                              # bring a frame's place into the cell; the sign of the element used
    F = F.copy(); c = np.ones(len(F)); P = L[1:200, :, 0]
    for _ in range(rounds):
        d = F[:, 0, 0][:, None] * P[:, 0] - F[:, 1:, 0] @ P[:, 1:].T; j = d.argmin(1); go = d[np.arange(len(F)), j] < F[:, 0, 0] - 1e-12
        if not go.any(): break
        G = L[1:200][j[go]]; Gi = G4 @ G.transpose(0, 2, 1) @ G4; F[go] = Gi @ F[go]; c[go] *= chi[1:200][j[go]]
    return F, c
def fast(kind, F, N, C, block=250):                        # the fields of ground.py, written out
    out = []
    for i in range(0, len(F), block):
        G = F[i:i + block]; M = N * [-1., 1, 1, 1]; u = -G[:, :, 0] @ M.T; e = [-G[:, :, a] @ M.T for a in (1, 2, 3)]; z = 1 / u
        if kind == "step": A = -2 * z ** 3; out.append(np.stack([(A * q) @ C for q in e], 1)); continue
        A = (6 * z ** 4 if kind == "dstep" else 12 * z ** 5); h = np.sqrt(.5); k = np.sqrt(1 / 6.); x, y, w = e; Ax, Ay = A * x, A * y; out.append(np.stack([h * ((Ax * x - Ay * y) @ C), 2 * h * ((Ax * y) @ C), 2 * h * ((Ax * w) @ C), 2 * h * ((Ay * w) @ C), k * ((Ax * x + Ay * y - 2 * A * w * w) @ C)], 1))
    return np.concatenate(out)
def run(n, seed, L, chi, big, bchi, N, C, S, reach=7.5):
    rng = np.random.default_rng(seed); X = cell(L, n, rng, 400)[0]; q = np.linalg.qr(rng.normal(size=(n, 3, 3)))[0]; q *= np.sign(np.linalg.det(q))[:, None, None]; Rr = np.zeros((n, 4, 4)); Rr[:, 0, 0] = 1; Rr[:, 1:, 1:] = q; Fx = frames(X) @ Rr; nt = len(TS)
    si = rng.integers(len(SX), size=n); ti = rng.integers(nt, size=n); t1 = (1 - SX[si])[:, None] * TS; v = rng.normal(size=(n, 3)) * np.sqrt(2 * t1[np.arange(n), ti])[:, None] * 1.15; r1 = np.sqrt((v ** 2).sum(1)); tt = t1 * 1.15 ** 2; dens = ((4 * np.pi * tt) ** -1.5 * np.exp(-r1[:, None] ** 2 / 4 / tt)).mean(1); wg = (np.sinh(r1) / r1) ** 2 / dens
    bz = np.zeros((n, 4, 4)); bz[:, 0, 0] = bz[:, 3, 3] = np.cosh(r1); bz[:, 0, 3] = bz[:, 3, 0] = np.sinh(r1); bz[:, 1, 1] = bz[:, 2, 2] = 1; Fw, cw = home(Fx @ bz, L, chi); pick = (np.arange(nt)[None] * len(SX) + si[:, None]).astype(np.int32)
    out = np.empty((n, nt, 2, 34)); p = lambda a: a.ctypes.data_as(ctypes.c_void_p); D = ctypes.c_double; cont = lambda a: np.ascontiguousarray(a, float); a1, a2, a3, a4, a5, a6 = map(cont, (Fx, Fw, r1, big, bchi, cw)); FT = cont(FORCE); S.sums(n, p(a1), p(a2), p(a3), len(big), p(a4), p(a5), p(a6), nt, p(pick), NR, D(DR), p(FT), D(reach), p(out))
    f = fast("step", Fw, N, C[0])[:, :, 0] * cw[:, None]; G = np.einsum("np,pab->nab", fast("dstep", Fw, N, C[0])[:, :, 0], S5) * cw[:, None, None]; b = np.einsum("npj,pab->njab", fast("bend", Fx, N, C[1]), S5); Bs = np.einsum("njab,bai->nji", b, WSS).conj() / BETA
    x = np.minimum(r1 / DR, NR - 2 + 1e-9); i0 = x.astype(int); fr = np.where(r1 / DR > NR - 2, 0, x - i0); wg = np.where(r1 / DR > NR - 2, 0, wg); res = np.zeros((n, nt, 2, 10, 2), complex)
    for t in range(nt):
        M = MATTER[pick[:, t]]; M = M[np.arange(n), :, i0] * (1 - fr)[:, None] + M[np.arange(n), :, i0 + 1] * fr[:, None]; K, PK = straight(M[:, 0:2].T, M[:, 2:5].T, r1, M[:, 5:7].T, M[:, 7:10].T); t2 = SX[si] * TS[t]; t1_ = TS[t] - t2; T = TS[t]; BP = np.einsum("nji,nik->njk", Bs, PK); BsK = np.einsum("nji,aik,nkl->njal", Bs, SIG, K); BsP = np.einsum("nji,aik,nkl->njal", Bs, SIG, PK); Kv = np.zeros((n, 3)); V1 = VEC[pick[:, t]]; V1 = V1[np.arange(n), :, i0] * (1 - fr)[:, None] + V1[np.arange(n), :, i0 + 1] * fr[:, None]; Kv[:, 0] = Kv[:, 1] = V1[:, 1]; Kv[:, 2] = V1[:, 0]; fW = np.einsum("nb,bai->nai", f, WSS); f0 = f @ WS; Pf = np.einsum("nab,bai->ni", G, WSS); sPf = np.einsum("aij,nj->nai", SIG, Pf)
        for so in (0, 1):
            Z = out[:, t, so]; k0, dx, dw, K1, cu = Z[:, 0], Z[:, 1:4], Z[:, 4:7], Z[:, 7:16].reshape(-1, 3, 3), Z[:, 16:25].reshape(-1, 3, 3); R = res[:, t, so]
            R[:, 0] = -4 * t2[:, None] * np.einsum("nji,nai,na->nj", BP, fW, dw); R[:, 1] = (2 * t2 / T)[:, None] * np.einsum("njai,nci,nac->nj", BsK, fW, K1); R[:, 2] = -t2[:, None] * (np.einsum("njai,ni,na->nj", BsP, f0, -dx) + 1j * np.einsum("njai,nei,nae->nj", BsP, fW, cu))
            R[:, 7] = 4 / 3 * np.einsum("nji,ni->nj", BP, Pf) * k0[:, None]; R[:, 3] = 4 / 3 * np.einsum("nji,nik,nak,na->nj", Bs, K, sPf, dw); R[:, 4] = -1 / 3 * np.einsum("njai,nci,nac->nj", BsP, sPf, K1); R[:, 5] = -2 * ((np.exp(3 * t1_) - 1) / 3)[:, None] * np.einsum("njai,bi,ncb,nac->nj", BsP, WS, G, K1); R[:, 6] = -2j * t2[:, None] * np.einsum("nji,bei,nec,nb,ncb->nj", Bs, WSS, cu, Kv, G); cc = Z[:, 25:].reshape(-1, 3, 3)
            R[:, 8] = -((np.exp(3 * t1_) - 1) / 3)[:, None] * np.einsum("njai,bi,bec,ne,nac->nj", BsP, WS, eps, f, cu); R[:, 9] = -1j * t2[:, None] * np.einsum("nji,bei,nec,nb,bdc,nd->nj", Bs, WSS, cc, Kv, eps, f)
        res[:, t] *= wg[:, None, None, None]
    return res * (len(SX) * SW[si])[:, None, None, None, None] * VOL
BETA = np.sqrt(np.einsum("pab,bai,pcd,dci->", S5, WSS.conj(), S5, WSS).real / 5); VOL = 10.392 / 2   # that of N folded by T
_f = "/tmp/claude-0/s/976328245882/scratchpad/tables3%s.npz" % ("_long" if LONG else "")
if not os.path.exists(_f): np.savez(_f, F=np.array([force_table(s * T) for T in TS for s in SX]), M=np.array([matter_table((1 - s) * T) for T in TS for s in SX]), V=np.array([F(1, RT, (1 - s) * T) * np.exp(2 * (1 - s) * T) for T in TS for s in SX]), P=np.array([force_table(T) for T in TS]))
_t = np.load(_f); FORCE, MATTER, VEC, POINT = _t["F"], _t["M"], _t["V"], _t["P"]
def ready(rad, S_="/tmp/claude-0/s/976328245882/scratchpad/"):  # the ground, kept on disk
    f1, f2 = S_ + "ground20.npz", S_ + "list_%.1f.npz" % rad
    if not os.path.exists(f1): rng = np.random.default_rng(77); L, chi, T = build(4.2, (0, 0, 0), 1.2); N, C, p = waves_ready(L, chi, T, rng); np.savez(f1, L=L, chi=chi, T=T, N=N, C0=C[0], C1=C[1], C2=C[2], p=p)
    if not os.path.exists(f2): big, bchi, _ = build(rad, (0, 0, 0), .4); np.savez(f2, big=big, bchi=bchi)
    a, b = np.load(f1), np.load(f2); g, c = b["big"], b["bchi"]; one = np.eye(4)[None]; h = g @ a["T"]; g, c = {"both": (np.concatenate([g, h]), np.concatenate([c, c])), "plain": (g, c), "turned": (np.concatenate([one, h]), np.concatenate([[1.], c]))}[PART]; return a["L"], a["chi"], a["T"], a["N"], [a["C0"], a["C1"], a["C2"]], a["p"], g, c      # the ways g, and the turned ways g T
FAR = [0.]
def leg_phi(n, seed, L, chi, big, bchi, N, C, S, reach=7.5, tmax=2.5):
    """the last piece: i beta V mean of chi_T(x) u(x), - lap u = b'.(D f); u by places drawn from the heat kernel at eight times"""
    rng = np.random.default_rng(seed + 10 ** 6); Fx = frames(cell(L, n, rng, 400)[0]); nt = len(TS); tab = POINT; out = np.empty((n, nt, 2, 34)); p = lambda a: a.ctypes.data_as(ctypes.c_void_p); D = ctypes.c_double; pick = np.tile(np.arange(nt, dtype=np.int32), (n, 1)); a = [np.ascontiguousarray(q, float) for q in (Fx, Fx, np.zeros(n), big[1:], bchi[1:], np.ones(n))]
    S.sums(n, p(a[0]), p(a[1]), p(a[2]), len(big) - 1, p(a[3]), p(a[4]), p(a[5]), nt, p(pick), NR, D(DR), p(np.ascontiguousarray(tab)), D(reach), p(out)); cu = out[:, :, :, 16] + out[:, :, :, 20] + out[:, :, :, 24]; x, w = np.polynomial.legendre.leggauss(8); u = np.zeros((n, 2)); r = np.linspace(0, 14, 6000)
    Y, last = Fx.copy(), 0.
    for t, wt in zip((x + 1) / 2 * tmax, w / 2 * tmax):         # one walk, in steps from time to time, brought home after each
        c = np.cumsum(r * np.sinh(r) * np.exp(-r * r / 4 / (t - last))); q = np.interp(rng.uniform(size=n) * c[-1], c, r); v = rng.normal(size=(n, 3)); v *= (q / np.linalg.norm(v, axis=1))[:, None]; Y = Y @ frames(np.concatenate([np.cosh(q)[:, None], (np.sinh(q) / np.maximum(q, 1e-9))[:, None] * v], 1)); Y, _ = home(Y, L, chi, 25); Y = Y @ (3 * np.eye(4) - G4 @ Y.transpose(0, 2, 1) @ G4 @ Y) / 2; last = t; FAR[0] = max(FAR[0], np.arccosh(Y[:, 0, 0].max())); u += wt * np.einsum("np,npj->nj", fast("dstep", Y, N, C[0])[:, :, 0], fast("bend", Y, N, C[1]))
    return 1j * BETA * VOL * cu[:, :, :, None] * u[:, None, None, :]
def total(R, who): c = LET[who]; w = np.array([c["a"], c["a"], c["a"], c["C"], c["C"], c["z"], c["y"]]); return np.einsum("ntspj,ps->ntj", R[:, :, :, :7], w)
if __name__ == "__main__":
    n = int(sys.argv[1]); seed = int(sys.argv[2]); rad = float(sys.argv[3]); L, chi, T, N, C, p, big, bchi = ready(rad); S = lib(); P = BETA * np.sqrt(p @ p); t0 = time.time(); acc = []; m = 1000
    for i in range(n // m):
        R = run(m, seed * 1000 + i, L, chi, big, bchi, N, C, S); Q = leg_phi(m, seed * 1000 + i, L, chi, big, bchi, N, C, S); acc.append(np.concatenate([R, Q[:, :, :, None]], 3).mean(0) / P)
        np.save("/tmp/claude-0/s/976328245882/scratchpad/new_%s%s_%d_%.1f.npy" % (PART, "_long" if LONG else "", seed, rad), np.array(acc))
    acc = np.array(acc); print("places %d, list %.1f (%d) [%.0fs]; greatest real part %.0e; farthest place of the walks %.2f" % (len(acc) * m, rad, len(big), time.time() - t0, abs(acc.mean(0).real).max(), FAR[0]))
