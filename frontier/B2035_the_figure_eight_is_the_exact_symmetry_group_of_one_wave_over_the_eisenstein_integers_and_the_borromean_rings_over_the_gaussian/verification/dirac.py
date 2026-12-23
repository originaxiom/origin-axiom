"""B2035: the numerical side, independent of the exact one. No data.
1. The theta spinors of waves.py are automorphic: Psi_phi(S P) and Psi_phi(u(b) P) against the finite action, component by component, for all five rings; and for the
   figure-eight's two generators on the wave itself.
2. The Dirac operator on the figure-eight complement with values in a flat bundle, by collocation: Bessel modes in the cusp, automorphy under the group, no theta series.
   smallest(R): the smallest singular values at a given eigenvalue for the bundle R = {"a": matrix, "b": matrix} (the images of u(1) and [[1,0],[-w,1]]).
   Asked here: how many zero modes in each of the two spin structures.
Run: python3 dirac.py  (writes dirac.json)"""
import itertools, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
from waves import RINGS, Waves, ring, figure_eight
s3 = 3**.5; Z8 = np.exp(2j*np.pi/8)


def theta(D, vec, hand=1, R=11.):
    """x, phi(x) for the lattice points with |x| <= R (a wave: vec = 2 phi, exact entries)"""
    t, n = ring(D); th = complex(t/2, abs(D)**.5/2); m = int(2.5*R)+2; P = [(a, b) for a in range(-m, m+1) for b in range(-m, m+1) if 0 < a*a+t*a*b+n*b*b <= R*R]
    f = np.array([sum(c*Z8**k for k, c in enumerate(vec[(a % 4)*4+b % 4])) for a, b in P])/2; x = np.array([a+b*th for a, b in P]); k = np.abs(f) > 1e-12; return x[k], (f[k] if hand == 1 else f[k].conj()), hand


def spinor(D, th, z, t):
    x, f, h = th; e = f*np.exp(-np.pi*np.abs(x)**2*t/(2*abs(D)**.5)+4j*np.pi*np.real(h*x*x*z/(8j*abs(D)**.5))); return t*np.array([np.sum(e*x), h*np.sum(e*x.conj())])


def scalar(D, th, z, t):
    x, f, h = th; return t**.5*np.sum(f*np.exp(-np.pi*np.abs(x)**2*t/(2*abs(D)**.5)+4j*np.pi*np.real(h*x*x*z/(8j*abs(D)**.5))))


def move(M, z, t):
    q = M[1, 0]*z+M[1, 1]; d = abs(q)**2+abs(M[1, 0])**2*t*t; return ((M[0, 0]*z+M[0, 1])*np.conj(q)+M[0, 0]*np.conj(M[1, 0])*t*t)/d, t/d


def frame(M, z, t):                                                    # the SU(2) factor of a spinor: Psi(M P) = frame(M, P) Psi(P)
    q, c = M[1, 0]*z+M[1, 1], M[1, 0]; return np.array([[q, -c*t], [np.conj(c)*t, np.conj(q)]])/np.sqrt(abs(q)**2+abs(c)**2*t*t)


def automorphy():
    rng, worst = np.random.default_rng(1), {}; S = np.array([[0, -1], [1, 0]], complex)
    for D in RINGS:
        W = Waves(D); e = 0
        for i in range(16):
            if W.parity[i] > 0: continue
            z, t = complex(*rng.uniform(-.3, .3, 2)), rng.uniform(.8, 1.2); z1, t1 = move(S, z, t)                       # Psi_phi(g P) = frame(g, P) Psi_{g^T phi}(P); S and u(b) are symmetric matrices
            e = max(e, np.abs(spinor(D, theta(D, W.lines[i]), z1, t1)-frame(S, z, t)@spinor(D, theta(D, W.S(W.lines[i], -1)), z, t)).max())
            for b in ((1, 0), (0, 1)):
                bc = b[0]+b[1]*complex(ring(D)[0]/2, abs(D)**.5/2); e = max(e, np.abs(spinor(D, theta(D, W.lines[i]), z+bc, t)-spinor(D, theta(D, W.u(b, W.lines[i])), z, t)).max())
        worst[str(D)] = float(e)
    W = Waves(-3); i = next(i for i in range(16) if W.parity[i] < 0 and all(g(W.lines[i]) == W.lines[i] for g in figure_eight(W))); w = np.exp(2j*np.pi/3); e = 0
    for M in (np.array([[1, 1], [0, 1]], complex), np.array([[1, 0], [-w, 1]])):
        for M_ in (M, np.linalg.inv(M)):
            for h in (1, -1):
                for _ in range(4):
                    z, t = complex(*rng.uniform(-.4, .4, 2)), rng.uniform(.7, 1.1); z1, t1 = move(M_, z, t); f = theta(-3, W.lines[i], h); e = max(e, np.abs(spinor(-3, f, z1, t1)-frame(M_, z, t)@spinor(-3, f, z, t)).max())
    worst["the wave under the figure-eight's generators, both hands"] = float(e)
    from spaces import act, borromean                                   # over Z[i]: the transposed action turns g into diag(1,-1) g^-1 diag(1,-1), the same group read in a mirror-free change of place
    W = Waves(-4); H = borromean()["generators"]; i = next(i for i in range(16) if W.parity[i] < 0); v = next(v for v in W.images(W.lines[i], -1) if all(act(W, m, v) == v for m in H)); e = 0
    for m in H:
        M = np.array([[complex(*m[0]), -complex(*m[1])], [-complex(*m[2]), complex(*m[3])]])
        for h in (1, -1):
            z, t = complex(*rng.uniform(-.4, .4, 2)), rng.uniform(.7, 1.1); f = theta(-4, v, h); z1, t1 = move(M, z, t); e = max(e, np.abs(spinor(-4, f, z1, t1)-frame(M, z, t)@spinor(-4, f, z, t)).max())
    worst["the wave over Z[i] under the Borromean rings' generators, both hands"] = float(e); return worst


# ------------------------------------------------------------------ the group as matrices with words, for pulling points to the Ford domain
_m = lambda p, q: (p[0]*q[0]-p[1]*q[1], p[0]*q[1]+p[1]*q[0]-p[1]*q[1])     # here on 1, w with w^2 = -1 - w
_mm = lambda g, h: tuple((_m(g[i], h[j])[0]+_m(g[i+1], h[j+2])[0], _m(g[i], h[j])[1]+_m(g[i+1], h[j+2])[1]) for i in (0, 2) for j in (0, 1))
A_, B_ = ((1, 0), (1, 0), (0, 0), (1, 0)), ((1, 0), (0, 0), (0, -1), (1, 0)); _inv = lambda g: (g[3], (-g[1][0], -g[1][1]), (-g[2][0], -g[2][1]), g[0]); W3 = np.exp(2j*np.pi/3)
num = lambda g: np.array([[g[0][0]+g[0][1]*W3, g[1][0]+g[1][1]*W3], [g[2][0]+g[2][1]*W3, g[3][0]+g[3][1]*W3]])


def group(L=6):
    one = ((1, 0), (0, 0), (0, 0), (1, 0)); S = {one: ""}; Fr = [one]
    for _ in range(L):
        N = []
        for g in Fr:
            for h, c in ((A_, "a"), (_inv(A_), "A"), (B_, "b"), (_inv(B_), "B")):
                k = _mm(g, h)
                if k not in S: S[k] = S[g]+c; N.append(k)
        Fr = N
    return S


GROUP = group(); LONG = "BabAAbaB"                                      # the longitude: its matrix is minus a translation by 2 sqrt3 i (checked below)
_rows = {}
for _g, _w in GROUP.items():
    if _g[2] != (0, 0): _rows.setdefault((_g[2], _g[3]), (_g, _w))
MATS = np.array([num(g) for g, w in _rows.values()]); WORDS = [w for g, w in _rows.values()]


def value(w, R):
    M = np.eye(len(R["a"]), dtype=complex)
    for c in w: M = M@R[c]
    return M


GEO = {"a": num(A_), "b": num(B_), "A": num(_inv(A_)), "B": num(_inv(B_))}; _L = value(LONG, GEO); LSH = -_L[0, 1]
assert abs(_L[0, 0]+1) < 1e-9 and abs(abs(LSH)-2*s3) < 1e-9 and abs(LSH.real) < 1e-9


def bessel(nu, x):                                                      # exp(x) K_nu(x), any complex order
    u = np.arange(0, 9, .06); w = np.full(len(u), .06); w[0] = .03; return (np.exp(-np.multiply.outer(x, np.cosh(u)-1))*np.cosh(nu*u))@w


def smallest(R, lam=0., cut=20., Y=.74, nx=12, ny=40, q=4, vector=False):
    R = {k: np.asarray(v, complex) for k, v in R.items()}; R["A"], R["B"] = np.linalg.inv(R["a"]), np.linalg.inv(R["b"]); d = len(R["a"]); Lm = value(LONG, R); sy = int(np.sign(LSH.imag))
    _, V = np.linalg.eig(R["a"]+.314159*Lm); Vi = np.linalg.inv(V); tm, tl = (np.angle(np.diag(Vi@X@V))/(2*np.pi) for X in (R["a"], Lm)); K = cut/Y
    z = (((np.arange(nx)+.37)/nx)[:, None]+1j*((np.arange(ny)+.21)/ny*2*s3)[None]).ravel(); mx, my = int(K/(2*np.pi))+2, int(K*s3/np.pi)+2
    ks = [np.array([k for k in (2*np.pi*(m+tm[j])+1j*np.pi*(n+.5+sy*tl[j])/s3 for m in range(-mx, mx+1) for n in range(-my, my+1)) if 1e-9 < abs(k) < K]) for j in range(d)]
    Ai, Li = R["A"], np.linalg.inv(Lm); Ew, zs, ts, Us, Es = {}, [], [], [], []
    for p0 in z:
        zz, tt, Q, E = p0, Y, np.eye(2, dtype=complex), np.eye(d, dtype=complex)
        while True:
            D = np.abs(MATS[:, 1, 0]*zz+MATS[:, 1, 1])**2+np.abs(MATS[:, 1, 0])**2*tt*tt; i = int(np.argmin(D))
            if D[i] > 1-1e-10:
                a, b = round(zz.real), round(zz.imag/(2*s3))
                if a == 0 and b == 0: break
                zz -= a+2j*s3*b; E = np.linalg.matrix_power(Ai, a)@np.linalg.matrix_power(Li, sy*b)@E; Q = Q*(-1)**b; continue
            if i not in Ew: Ew[i] = value(WORDS[i], R)
            Q = frame(MATS[i], zz, tt)@Q; E = Ew[i]@E; zz, tt = move(MATS[i], zz, tt)
        zs.append(zz); ts.append(tt); Us.append(Q); Es.append(E)
    zs, ts, Us, Es = map(np.array, (zs, ts, Us, Es))

    def modes(zz, t, k):
        ak = np.abs(k); x = np.multiply.outer(t, ak); e = np.exp(1j*np.real(np.multiply.outer(zz, k.conj()))-(x-ak*Y))*(t**1.5)[:, None]; return np.stack([e*bessel(.5-1j*lam, x), e*bessel(.5+1j*lam, x)*(-1j*k/ak)], 1)
    A = np.hstack([np.einsum('nsm,e->nsem', modes(z, np.full(len(z), Y), ks[j]), V[:, j]).reshape(len(z)*2*d, -1) for j in range(d)]); B = np.hstack([np.einsum('nsm,e->nsem', modes(zs, ts, ks[j]), V[:, j]).reshape(len(z)*2*d, -1) for j in range(d)])
    T = np.einsum('nst,nef,ntfm->nsem', Us, Es, A.reshape(len(z), 2, d, -1), optimize=True).reshape(len(z)*2*d, -1); _, r = np.linalg.qr(A); X = (B-T)@np.linalg.inv(r)
    if not vector: return np.linalg.svd(X, compute_uv=False)[::-1][:q]
    _, s, vh = np.linalg.svd(X); return s[::-1][:q], ks, np.linalg.solve(r, vh[-1].conj())


ONE = {"a": np.eye(1), "b": np.eye(1)}; SIGN = {"a": -np.eye(1), "b": -np.eye(1)}


def main():
    a = automorphy(); print("automorphy, worst component:", {k: "%.0e" % v for k, v in a.items()}); out = {"automorphy": a, "kernel": []}
    for nm, R in (("the wave's spin structure", ONE), ("the other", SIGN)):
        for cut, Y, nx, ny in ((20., .74, 12, 40), (24., .70, 16, 56), (24., .78, 16, 56)):
            s = [float(x) for x in smallest(R, 0., cut, Y, nx, ny)]; out["kernel"].append({"spin structure": nm, "cut": cut, "height": Y, "smallest singular values": s}); print("%-26s cut %.0f, height %.2f: %s" % (nm, cut, Y, "  ".join("%.1e" % x for x in s)), flush=True)
    json.dump(out, open(os.path.join(HERE, "dirac.json"), "w"), indent=1)


if __name__ == "__main__": sys.exit(main())
