"""B2042: waves of a quadratic extension L = K(sqrt d) of K = Q(sqrt-3), as Dirac zero modes on the figure-eight.
For every character chi of (O_L / m)^x that makes chi(u) u_1/|u_1| = 1 on the units u of relative norm 1, the series
    Theta_chi(z, t) = sum over lambda in O_L coprime to m, one per orbit of the relative-norm-1 units, of
                      conj(chi(lambda) lambda_1/|lambda_1|) (1, -i k/|k|) t exp(-|k| t + i Re(conj(k) z)),   k = (pi/3) s N(lambda),
is tested against b^n = [[1, 0], [-n w, 1]] of the figure-eight's group: Theta(b^n P) = frame(b^n, P) Theta(P)?
d = -1 with m = 2 sqrt-3 must pass for B2040's character (the validation).   Run: python3 cm_waves.py d e f s n1,n2,... [m]  (the test element is b^n a^m; m = 0 by default)"""
import glob, sys, numpy as np
sys.dont_write_bytecode = True
import os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, glob.glob(os.path.join(HERE, '..', '..', 'B2035_*', 'verification'))[0])
from dirac import move, frame
W = np.exp(2j*np.pi/3)
def zmul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]-x[1]*y[1])
def lmul(p, q, d):   # (a + b r)(c + e r), r^2 = d, a..e in Z[w] as pairs
    a, b = p; c, e = q; ac, be, ae, bc = zmul(a, c), zmul(b, e), zmul(a, e), zmul(b, c); return ((ac[0]+d*be[0], ac[1]+d*be[1]), (ae[0]+bc[0], ae[1]+bc[1]))
class Field:
    def __init__(s, d, e, f):
        s.d, s.e, s.f, s.M = d, e, f, 2**e
        s.rd = {2: 2**.5, -2: 1j*2**.5, -1: 1j}[d]
        s.eps = {2: ((3, 0), (2, 0)), -2: ((5, 0), (-2, -4)), -1: ((2, 0), (-1, -2))}[d]      # the unit of relative norm 1 of infinite order (3+2sqrt2, 5+2sqrt6, 2+sqrt3)
        s.tors = [((1, 0), (0, 0)), ((-1, 0), (0, 0))] + ([((0, 0), (1, 0)), ((0, 0), (-1, 0))] if d == -1 else [])
        assert abs(s.num(s.eps)[0]*s.num(s.eps)[1]-1) < 1e-9
    def num(s, p):
        a = p[0][0]+p[0][1]*W; b = p[1][0]+p[1][1]*W; return a+s.rd*b, a-s.rd*b
    def res(s, p):        # the residue class of p mod m = 2^e (sqrt-3)^f, as a tuple
        M = s.M; r = (p[0][0] % M, p[0][1] % M, p[1][0] % M, p[1][1] % M)
        if s.f: r += ((p[0][0]+p[0][1]) % 3, (p[1][0]+p[1][1]) % 3)
        return r
    def unit(s, r):
        a2 = ((r[0] % 2, r[1] % 2) != (0, 0)) if s.d in (2, -2) else (((r[0]+r[2]) % 2, (r[1]+r[3]) % 2) != (0, 0))
        if not s.f: return a2
        x, y = r[4], r[5]
        if s.d == -2: return a2 and (x+y) % 3 != 0 and (x-y) % 3 != 0          # split at sqrt-3: sqrt-2 = +-1 mod 3
        return a2 and (x, y) != (0, 0)
    def characters(s):
        M = s.M; import itertools
        reps = [((a0, a1), (b0, b1)) for a0, a1, b0, b1 in itertools.product(range(M), repeat=4)]
        if s.f: reps = [((a0+M*i, a1), (b0+M*j, b1)) for (a0, a1), (b0, b1) in reps for i in range(3) for j in range(3)]   # lifts that reach every class mod 3 too (M coprime to 3)
        U = {}; 
        for p in reps:
            r = s.res(p)
            if r not in U and s.unit(r): U[r] = p
        keys = list(U); idx = {r: i for i, r in enumerate(keys)}; n = len(keys); rng = np.random.default_rng(7); H = np.zeros((n, n), complex)
        for r, p in U.items():
            perm = np.array([idx[s.res(lmul(p, U[q], s.d))] for q in keys]); H[perm, np.arange(n)] += rng.normal()+1j*rng.normal()
        _, V = np.linalg.eig(H); X = (V/V[idx[s.res(((1, 0), (0, 0)))]]).T            # rows: characters, as functions on the classes (or their inverses)
        g = lambda p: idx[s.res(p)]; ok = []
        for x in X:
            if abs(abs(x).max()-1) > 1e-6 or abs(abs(x).min()-1) > 1e-6: continue
            u1 = s.num(s.eps)[0]; t = [abs(x[g(u)]*s.num(u)[0]/abs(s.num(u)[0])-1) < 1e-6 for u in s.tors]
            if all(t) and abs(x[g(s.eps)]*u1/abs(u1)-1) < 1e-6: ok.append(x)
        return keys, idx, np.array(ok), n
def terms(F, idx, kmax, s):
    """lambda in one fundamental domain of <eps>, |N(lambda)| (pi/3) s <= kmax; returns class index, k, phase conj(lambda_1)/|lambda_1|, divided by the torsion (vectorised)"""
    e1 = abs(F.num(F.eps)[0]); R = 3*kmax/(np.pi*s); r2, r1 = R**.5, (R*e1*e1)**.5; M = F.M
    rb = (r1+r2)/(2*abs(F.rd))+1; B = int(rb/0.86)+2; A = int(r2/0.86)+3
    LUT = -np.ones(M**4*9, np.int64)
    for r, i in idx.items():
        code = (((r[0]*M+r[1])*M+r[2])*M+r[3])*9+((3*r[4]+r[5]) if F.f else 0); LUT[code] = i
    gx, gy = np.meshgrid(np.arange(-A, A+1), np.arange(-A, A+1)); gx, gy = gx.ravel(), gy.ravel(); g = gx+gy*W
    out_c, out_k, out_p = [], [], []
    for b0 in range(-B, B+1):
        for b1 in range(-B, B+1):
            bc = b0+b1*W
            if abs(bc) > rb: continue
            c0 = F.rd*bc; sx = int(round((c0 - (c0.imag/W.imag)*W).real)); sy = int(round(c0.imag/W.imag))     # nearest lattice point to sqrt(d) b
            ax, ay = gx+sx, gy+sy; ac = ax+ay*W; m = np.abs(ac-c0) <= r2+1e-9; ax, ay, ac = ax[m], ay[m], ac[m]
            l1, l2 = ac+F.rd*bc, ac-F.rd*bc; nz = np.abs(l2) > 1e-12; ax, ay, l1, l2 = ax[nz], ay[nz], l1[nz], l2[nz]
            q = np.abs(l1/l2); kk = np.abs(l1*l2); m = (kk <= R) & (q >= 1-1e-9) & (q < e1*e1*(1-1e-9)); ax, ay, l1, l2 = ax[m], ay[m], l1[m], l2[m]
            if not len(ax): continue
            code = ((((ax % M)*M+(ay % M))*M+(b0 % M))*M+(b1 % M))*9
            if F.f: code = code+3*((ax+ay) % 3)+((b0+b1) % 3)
            ci = LUT[code]; m = ci >= 0
            out_c.append(ci[m]); out_k.append((np.pi/3)*s*(l1*l2)[m]); out_p.append((np.conj(l1)/np.abs(l1))[m])
    return np.concatenate(out_c), np.concatenate(out_k), np.concatenate(out_p)/len(F.tors)
def field_values(X, cls, ks, ph, pts):
    """Theta_chi at points, every chi at once: returns (n_chi, n_points, 2)"""
    K, inv = np.unique(np.round(ks, 9), return_inverse=True); nk = len(K); A = np.zeros((X.shape[1], nk), complex); np.add.at(A, (cls, inv), ph)
    C = np.conj(X)@A                                   # (chi, k): sum over classes of conj(chi(class)) * sum of conj(lambda_1/|lambda_1|)
    out = np.zeros((len(X), len(pts), 2), complex)
    for i, (z, t) in enumerate(pts):
        e = t*np.exp(-np.abs(K)*t+1j*(np.conj(K)*z).real); out[:, i, 0] = C@e; out[:, i, 1] = C@(e*(-1j)*K/np.abs(K))
    return out
def residuals(d, e, f, s, N, mm=0, npts=10, seed=3):
    """the relative residual of Theta_chi(g P) - frame(g, P) Theta_chi(P), g = b^N a^mm, for every chi that meets the unit conditions"""
    F = Field(d, e, f); keys, idx, X, n = F.characters(); rng = np.random.default_rng(seed)
    c = -N*W; M = np.array([[1, 0], [c, 1]], complex)@np.array([[1, mm], [0, 1]], complex); pts, img = [], []
    for _ in range(npts):
        t = rng.uniform(.72, .95)/abs(c); z = -M[1, 1]/c+(1/abs(c)**2-t*t)**.5*rng.uniform(.6, 1.)*np.exp(2j*np.pi*rng.uniform()); pts.append((z, t)); img.append(move(M, z, t))
    kmax = 21/min(p[1] for p in pts); cls, ks, ph = terms(F, idx, kmax, s)
    A0, A1 = field_values(X, cls, ks, ph, pts), field_values(X, cls, ks, ph, img); res = []
    for j in range(len(X)):
        Fr = np.array([frame(M, z, t)@A0[j, i] for i, (z, t) in enumerate(pts)]); res.append(np.abs(A1[j]-Fr).max()/max(np.abs(A0[j]).max(), 1e-300))
    return n, np.array(res), len(ks)
if __name__ == "__main__":
    d, e, f, s = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); ns = [int(x) for x in sys.argv[5].split(",")]; mm = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    for N in ns:
        n, res, nt = residuals(d, e, f, s, N, mm)
        if N == ns[0]: print("d %d, m = 2^%d (sqrt-3)^%d, scale %g: %d unit classes, %d characters meet the unit conditions" % (d, e, f, s, n, len(res)), flush=True)
        o = np.sort(res); print("  b^%d a^%d: %d terms; residuals, smallest first: %s | passing (< 1e-6): %d of %d; failing by more than 0.1: %d" % (N, mm, nt, " ".join("%.1e" % v for v in o[:8]), (res < 1e-6).sum(), len(res), (res > .1).sum()), flush=True)
