"""B2039: the agy lane's G2-2, tested with separate code. On m015, a cusped hyperbolic space with no orientation-reversing symmetry, are there Dirac eigenvalues without a partner of the opposite
sign? Control: the figure-eight m004, whose mirror pairs them. The collocation is this file's own; only the holonomy matrices come from SnapPy. The eigenvalues tested are the lane's
printed ones; a scan of the axis is not made. No data. Run: python3 one_sided.py  (writes one_sided.json)"""
import glob, itertools, json, os, sys, warnings
import numpy as np
from functools import reduce
from multiprocessing import Pool
warnings.filterwarnings("ignore"); HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(glob.glob(os.path.join(HERE, "..", "..", "B2035_*"))[0], "verification"))
from dirac import bessel, frame, move                                    # noqa: E402
CLAIMED = {"m004": (2.97455058019,), "m015": (1.56475230630, 3.05757348004, -3.67180291222, -3.21759181075)}


def lifts(name):
    import snappy
    M = snappy.Manifold(name); G = M.fundamental_group(); gs = G.generators(); raw = {}
    for g in gs: m = G.SL2C(g); X = np.array([[complex(m[i, j]) for j in range(2)] for i in range(2)]); raw[g] = X/np.sqrt(np.linalg.det(X))
    ev = lambda w, D: reduce(lambda x, y: x@y, [D[c] if c in D else np.linalg.inv(D[c.lower()]) for c in w], np.eye(2, dtype=complex)); mer, lon = G.peripheral_curves()[0]; out = []
    for s in itertools.product((1, -1), repeat=len(gs)):
        D = {g: x*raw[g] for g, x in zip(gs, s)}
        if not all(np.allclose(ev(r, D), np.eye(2), atol=1e-7) for r in G.relators()): continue
        A, B = ev(mer, D), ev(lon, D); v = np.linalg.svd(A-np.trace(A)/2*np.eye(2))[2][-1].conj(); C = np.array([v, [-v[1].conj(), v[0].conj()]]).T; A = np.linalg.inv(C)@A@C; r = 1/np.sqrt(A[0, 1]/A[0, 0]); C = C@np.diag([1/r, r]); Ci = np.linalg.inv(C)
        A, B = Ci@ev(mer, D)@C, Ci@B@C; out.append((dict(zip(gs, s)), {g: Ci@m@C for g, m in D.items()}, B[0, 1]/B[0, 0], round(A[0, 0].real), round(B[0, 0].real), float(M.volume())))
    return out


def elements(D, L=6):
    full = {**D, **{g.upper(): np.linalg.inv(m) for g, m in D.items()}}; tag = lambda m: tuple(np.round(m.ravel().view(float), 5)+0.); one = np.eye(2, dtype=complex); seen, Fr, rows = {tag(one)}, [one], {}
    for _ in range(L):
        N = []
        for m in Fr:
            for x in full.values():
                y = m@x
                if tag(y) not in seen and np.abs(y).max() < 60: seen.add(tag(y)); N.append(y)
        Fr = N
        for m in Fr:
            if abs(m[1, 0]) > 1e-7: rows.setdefault(tag(np.array([m[1, 0]**2, m[1, 0]*m[1, 1]])), m)
    return np.array(list(rows.values()))


class Space:
    def __init__(s, D, tB, sA, sB, cut=18., nx=22, ny=46):
        E = elements(D); z = np.array([(i+.37)/nx+(j+.21)/ny*tB for i in range(nx) for j in range(ny)])

        def pull(p, t):
            S = np.eye(2, dtype=complex)
            while True:
                q = round(p.imag/tB.imag); p -= q*tB; r = round(p.real); p -= r; S = S*sB**q*sA**r; d = np.abs(E[:, 1, 0]*p+E[:, 1, 1])**2+np.abs(E[:, 1, 0])**2*t*t; i = int(np.argmin(d))
                if d[i] > 1-1e-10: return p, t, S
                S = frame(E[i], p, t)@S; p, t = move(E[i], p, t)
        s.Y = .9*min(pull(x, .02)[1] for x in z[::7]); K = cut/s.Y; a, b = (0 if sA > 0 else .5), (0 if sB > 0 else .5); s.k = []
        for m in range(-int(K/6)-2, int(K/6)+3):
            for n in range(-int(K*abs(tB)/6)-3, int(K*abs(tB)/6)+4):
                kx = 2*np.pi*(m+a); k = kx+1j*(2*np.pi*(n+b)-kx*tB.real)/tB.imag
                if 1e-9 < abs(k) < K: s.k.append(k)
        s.k = np.array(s.k); P = [pull(x, s.Y) for x in z]; s.z, s.zs, s.ts, s.U = z, np.array([p[0] for p in P]), np.array([p[1] for p in P]), np.array([p[2] for p in P])

    def least(s, lam):
        k, ak = s.k, np.abs(s.k)

        def modes(z, t): x = np.multiply.outer(t, ak); e = np.exp(1j*np.real(np.multiply.outer(z, k.conj()))-(x-ak*s.Y))*(t**1.5)[:, None]; return np.stack([e*bessel(.5-1j*lam, x), e*bessel(.5+1j*lam, x)*(-1j*k/ak)], 1)
        A, B = modes(s.z, np.full(len(s.z), s.Y)), modes(s.zs, s.ts); X = (B-np.einsum('nij,njk->nik', s.U, A)).reshape(-1, len(k)); return float(np.linalg.svd(X@np.linalg.inv(np.linalg.qr(A.reshape(-1, len(k)))[1]), compute_uv=False)[-1])


def job(x): name, i = x; s, D, tB, sA, sB, vol = lifts(name)[i]; S = Space(D, tB, sA, sB); return {"space": name, "volume": vol, "spin lift (signs of the generators)": s, "signs on the cusp": [sA, sB], "least singular value at": {"%+.8f" % l: S.least(l) for c in CLAIMED[name] for l in (c, -c)}}


if __name__ == "__main__":
    with Pool(4) as p: R = p.map(job, [(n, i) for n in CLAIMED for i in range(2)], chunksize=1)
    for r in R: print(r["space"], r["spin lift (signs of the generators)"], "|", "  ".join("%s: %.1e" % x for x in r["least singular value at"].items()))
    json.dump(R, open(os.path.join(HERE, "one_sided.json"), "w"), indent=1)
