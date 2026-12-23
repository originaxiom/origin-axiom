# The flow (B2037's quantity) of any zero mode in a flat bundle over the figure-eight, from main's own solver's coefficients.
# Route: the flux of J through the faces of the two ideal tetrahedra (B2037's geometry), over the norm on the Ford domain.
import glob, os, sys, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..', '..') + '/'
for b in ('B2035', 'B2037', 'B2038', 'B2041'): sys.path.insert(0, glob.glob(R + b + '_*/verification')[0])
sys.dont_write_bytecode = True
import dirac as D
import flow as FL
S3 = 3**.5
def solve(Rr, cut, Y=.74, nx=11, ny=36, q=4, nw=1):
    """dirac.smallest with the nw smallest singular vectors returned: (singular values, ks, V, list of coefficient vectors)"""
    Rr = {k: np.asarray(v, complex) for k, v in Rr.items()}; Rr["A"], Rr["B"] = np.linalg.inv(Rr["a"]), np.linalg.inv(Rr["b"]); d = len(Rr["a"])
    Lm = D.value(D.LONG, Rr); sy = int(np.sign(D.LSH.imag))
    _, V = np.linalg.eig(Rr["a"] + .314159*Lm); Vi = np.linalg.inv(V); tm, tl = (np.angle(np.diag(Vi@X@V))/(2*np.pi) for X in (Rr["a"], Lm)); K = cut/Y
    z = (((np.arange(nx)+.37)/nx)[:, None]+1j*((np.arange(ny)+.21)/ny*2*S3)[None]).ravel(); mx, my = int(K/(2*np.pi))+2, int(K*S3/np.pi)+2
    ks = [np.array([k for k in (2*np.pi*(m+tm[j])+1j*np.pi*(n+.5+sy*tl[j])/S3 for m in range(-mx, mx+1) for n in range(-my, my+1)) if 1e-9 < abs(k) < K]) for j in range(d)]
    Ai, Li = Rr["A"], np.linalg.inv(Lm); Ew, zs, ts, Us, Es = {}, [], [], [], []
    for p0 in z:
        zz, tt, Q, E = p0, Y, np.eye(2, dtype=complex), np.eye(d, dtype=complex)
        while True:
            Dd = np.abs(D.MATS[:, 1, 0]*zz+D.MATS[:, 1, 1])**2+np.abs(D.MATS[:, 1, 0])**2*tt*tt; i = int(np.argmin(Dd))
            if Dd[i] > 1-1e-10:
                a, b = round(zz.real), round(zz.imag/(2*S3))
                if a == 0 and b == 0: break
                zz -= a+2j*S3*b; E = np.linalg.matrix_power(Ai, a)@np.linalg.matrix_power(Li, sy*b)@E; Q = Q*(-1)**b; continue
            if i not in Ew: Ew[i] = D.value(D.WORDS[i], Rr)
            Q = D.frame(D.MATS[i], zz, tt)@Q; E = Ew[i]@E; zz, tt = D.move(D.MATS[i], zz, tt)
        zs.append(zz); ts.append(tt); Us.append(Q); Es.append(E)
    zs, ts, Us, Es = map(np.array, (zs, ts, Us, Es))
    def modes(zz, t, k):
        ak = np.abs(k); x = np.multiply.outer(t, ak); e = np.exp(1j*np.real(np.multiply.outer(zz, k.conj()))-(x-ak*Y))*(t**1.5)[:, None]
        return np.stack([e*D.bessel(.5, x), e*D.bessel(.5, x)*(-1j*k/ak)], 1)
    A = np.hstack([np.einsum('nsm,e->nsem', modes(z, np.full(len(z), Y), ks[j]), V[:, j]).reshape(len(z)*2*d, -1) for j in range(d)])
    B = np.hstack([np.einsum('nsm,e->nsem', modes(zs, ts, ks[j]), V[:, j]).reshape(len(z)*2*d, -1) for j in range(d)])
    T = np.einsum('nst,nef,ntfm->nsem', Us, Es, A.reshape(len(z), 2, d, -1), optimize=True).reshape(len(z)*2*d, -1); _, r = np.linalg.qr(A); X = (B-T)@np.linalg.inv(r)
    _, s, vh = np.linalg.svd(X); coefs = [np.linalg.solve(r, vh[-1-i].conj()) for i in range(nw)]
    return s[::-1][:q], ks, V, coefs, Y
class Wave:
    def __init__(self, ks, V, coef, Y):
        self.ks, self.V, self.Y = ks, V, Y; self.d = len(V); o = 0; self.c = []
        for j in range(self.d): n = len(ks[j]); self.c.append(coef[o:o+n]); o += n
    def at(self, zz, t):
        """Psi/t at points: returns (p, q), each of shape (npts, d): the two spinor components, bundle in the standard (unitary) basis"""
        zz = np.asarray(zz, complex); t = np.asarray(t, float); P = np.zeros((len(t), self.d), complex); Q = np.zeros_like(P)
        for j in range(self.d):
            k = self.ks[j]; ak = np.abs(k); x = np.multiply.outer(t, ak)
            e = np.exp(1j*np.real(np.multiply.outer(zz, k.conj()))-(x-ak*self.Y))*(t**.5)[:, None]*D.bessel(.5, x)
            p = e@self.c[j]; q = (e*(-1j*k/ak))@self.c[j]
            P += np.outer(p, self.V[:, j]); Q += np.outer(q, self.V[:, j])
        return P, Q
def flat_from(w):
    return lambda th, z, t: w.at(z, t)
def flow(w):
    """flux through the fibre / norm, by B2037's faces and Ford-domain norm, with this wave's Psi"""
    def current(th, z, t):
        P, Q = w.at(z, t); c = np.sum(P.conj()*Q, 1); return 2*c.real, 2*c.imag
    FL.current = current
    G, F = FL.faces(); Ms = [FL.num(g) for g in G]; tot, box = 0., {1: 0., 2: 0.}
    for k, tri, apex, jump in F:
        f = 0.
        for i, p in enumerate(tri):
            for M in Ms:
                if FL.ideal(M, p) is None and FL.ideal(M, apex) is not None: break
            q0, q1 = [FL.ideal(M, r) for j, r in enumerate(tri) if j != i]; f += FL.corner(None, q0, q1, FL.ideal(M, apex))
        box[k] += f; tot += jump*f/2
    def norm(nx, ny):
        near = np.array([a+b*np.exp(1j*math.pi/3) for a in range(-6, 8) for b in range(-2, 7)]); xs, ys = (np.arange(nx)+.5)/nx, (np.arange(ny)+.5)/ny*2*S3; acc = 0.
        GL, WL = FL.GL, FL.WL
        for y in ys:
            z = xs+1j*y; t0 = np.sqrt(1-np.min(np.abs(z[:, None]-near[None])**2, 1))
            for zi, ti in zip(z, t0):
                t = ti+(GL+1)*6; P, Q = w.at(np.full(len(t), zi), t); acc += float(np.sum(WL*6*(np.sum(np.abs(P)**2+np.abs(Q)**2, 1))/t))
        return acc*FL.AREA/(nx*ny)
    nm = norm(24, 84)
    return tot, nm, tot/nm, max(abs(v) for v in box.values())
if __name__ == '__main__':
    import time; t0 = time.time()
    s, ks, V, coefs, Y = solve(D.ONE, 16., nw=1)
    print('trivial bundle: smallest singular values', ['%.1e' % v for v in s], '| %d modes, %.0f s' % (sum(len(k) for k in ks), time.time()-t0))
    w = Wave(ks, V, coefs[0], Y); fx, nm, Rr, bx = flow(w)
    print('flux %.8f  norm %.8f  flow %.7f  (B2037: +-1.3873960)  net flux out of a tetrahedron %.1e  [%.0f s]' % (fx, nm, Rr, bx, time.time()-t0))
