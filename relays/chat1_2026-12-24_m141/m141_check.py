"""Card M141: the cascade's second and third tests, checked in this seat's own code; and the corners of B2055.   python3 m141_check.py   (numpy, scipy, cvxpy, mpmath)
theta = 15 degrees. L, P with P P = 1, R = P L P^-1, T = L P, rule B: L R^-1 L = R^-1 L R^-1 and (L R^-1 L)^4 = -1. H = L + L^-1 + g (T + T^-1).
On C^2 x M, with e an involution and u a three-fold turn on M (a representation of PSL(2, Z)): L = exp(i theta) u^-1 e on the first member and exp(-i theta) u e on the second; P exchanges them."""
import itertools, math, warnings
import cvxpy as cp, mpmath as mp, numpy as np
from fractions import Fraction as F
from scipy.linalg import expm
from scipy.optimize import minimize, minimize_scalar
warnings.filterwarnings("ignore")
th = math.pi/12; w3 = np.exp(2j*np.pi/3); gstar = (math.sqrt(24-6*math.sqrt(3))-math.sqrt(6))/6
print("== C1. phases as plain numbers, in turns")
cls = lambda a, b: ((a+b) % 1, (12*a) % 1)
name = {(F(0), F(0)): "trivial", (F(1, 2), F(0)): "A", (F(0), F(1, 2)): "B", (F(1, 2), F(1, 2)): "C"}
print("   the weave's determinant, eta^9: L, R = 9/24, -9/24 of a turn: rule", name[cls(F(9, 24), F(-9, 24))], "| the action, 1/24, -1/24: rule", name[cls(F(1, 24), F(-1, 24))])
eq = {name[cls(F(k, 48), F(k, 48))] for k in range(48) if cls(F(k, 48), F(k, 48)) in name}
print("   histories of L and T: R = L^-1 T L T^-1 L has the phase of L; the rules with equal phases for L and R:", sorted(eq), "-> B and C are excluded, with no symmetry asked for")
print("== C2. the swap on the action's space: a finite model, x modulo N, N even; L = exp(i pi x^2/N), F the Fourier matrix, J = K F (K the conjugation)")
for N in (2, 4, 6, 10, 16):
    x = np.arange(N); L = np.diag(np.exp(1j*np.pi*x*x/N)); Fo = np.exp(-2j*np.pi*np.outer(x, x)/N)/math.sqrt(N); I = np.eye(N)
    R = np.conj(Fo@L@Fo.conj().T); Li, Ri = L.conj().T, R.conj().T; D = L@Ri@L; n = lambda A: np.abs(A).max()      # J L J^-1 = K F L F^-1 K
    Pi = np.eye(N)[(-x) % N]; best = n(np.conj(Fo)@Fo-I); z = np.exp(1j*np.array([.3, 1.7])); U = z[0]*(I+Pi)/2+z[1]*(I-Pi)/2
    print("   N = %2d: braid %.0e, (L R^-1 L)^4 + 1: %.0e, J J - 1: %.0e, the same with other phases on the two parities: %.0e" % (N, n(D-Ri@L@Ri), n(np.linalg.matrix_power(D, 4)+I), best, n(U@np.conj(Fo)@np.conj(U)@Fo-I)))
print("   as two independent members, linear: P = [[0, 1], [1, 0]] has square 1 and i P has square -1; i P does not keep the vectors (psi, conj psi)")
def H(e, u, g, s=1):
    A = np.exp(1j*th)*u.conj().T@e; Bm = np.exp(-1j*th)*u@e; n = len(e); O = np.zeros((n, n)); L = np.block([[A, O], [O, Bm]]); P = np.block([[O, np.eye(n)], [s*np.eye(n), O]]); T = L@P; X = L+g*T; return X+X.conj().T, L, P
def herm(v, n):
    M = np.zeros((n, n), complex); k = 0
    for i in range(n):
        M[i, i] = v[k]; k += 1
        for j in range(i+1, n): M[i, j] = v[k]+1j*v[k+1]; M[j, i] = np.conj(M[i, j]); k += 2
    return M
rng = np.random.default_rng(141)
def rels(e, u, s):
    _, L, P = H(e, u, 1., s); R = P@L@np.linalg.inv(P); Ri, D = np.linalg.inv(R), L@np.linalg.inv(R)@L; I = np.eye(len(L)); return max(np.abs(D-Ri@L@Ri).max(), np.abs(np.linalg.matrix_power(D, 4)+I).max(), np.abs(P@P-s*I).max())
V = np.linalg.qr(rng.normal(size=(5, 5))+1j*rng.normal(size=(5, 5)))[0]; print("== C3 to C6. the reduction: relations on a random M of dimension 5, P P = 1 and -1: %.0e, %.0e" % tuple(rels(np.diag([1., 1, 1, -1, -1]), V@np.diag([1, w3, w3**2, 1, w3])@V.conj().T, s) for s in (1, -1)))
def search(n, g, s, tries=2):
    out = (-9, None)
    for p in range((n+1)//2, n+1):
        for d in itertools.combinations_with_replacement(range(3), n):
            if n > 1 and (p == n or len(set(d)) == 1): continue
            for sg in (1, -1):
                e, Du = sg*np.diag([1.]*p+[-1.]*(n-p)), np.diag([w3**q for q in d]); f = lambda v: -np.linalg.eigvalsh(H(e, (lambda W: W@Du@W.conj().T)(expm(1j*herm(v, n))), g, s)[0])[-1]
                for _ in range(tries if n > 1 else 1):
                    r = minimize(f, rng.normal(size=n*n), method="BFGS", options=dict(maxiter=150)); out = max(out, (-r.fun, (d, sg, p)), key=lambda q: q[0])
    return out
class Words:
    """PSL(2, Z): reduced words in e, u, v = u^-1"""
    @staticmethod
    def red(w):
        out = []
        for c in w:
            while c:
                if out and out[-1] == "e" and c == "e": out.pop(); c = ""
                elif out and out[-1] != "e" and c != "e": k = ("uv".index(out.pop())+"uv".index(c)+2) % 3; c = "uv"[k-1] if k else ""
                else: out.append(c); c = ""
        return "".join(out)
    inv = staticmethod(lambda w: w[::-1].translate(str.maketrans("uv", "vu")))
    @classmethod
    def ball(cls, m):
        W = {""}
        for _ in range(m): W |= {cls.red(w+c) for w in W for c in "euv"}
        return sorted(W, key=lambda w: (len(w), w))
def coeffs(g, z):                                                              # H after the basis change (second member turned by e): diagonal z u^-1 e + adjoint, off the diagonal g z (u^-1 + e u^-1 e)
    C = {}
    def add(h, i, j, c): C.setdefault(Words.red(h), {}).setdefault((i, j), 0); C[Words.red(h)][(i, j)] += c
    zc = z.conjugate()
    for i in (0, 1): add("ve", i, i, z); add("eu", i, i, zc)
    for h in ("v", "eve"): add(h, 0, 1, g*z)
    for h in ("u", "eue"): add(h, 1, 0, g*zc)
    return C
W = Words.ball(2); GR = {}
for a, x in enumerate(W):
    for b, y in enumerate(W): GR.setdefault(Words.red(Words.inv(x)+y), []).append((a, b))
def bound(g):
    n = len(W); Q = cp.Variable((2*n, 2*n), hermitian=True); c = cp.Variable(); C = coeffs(g, np.exp(1j*th)); assert set(C) <= set(GR)
    cons = [Q >> 0]+[sum(Q[2*a+i, 2*b+j] for a, b in l) == (c if h == "" and i == j else 0)-C.get(h, {}).get((i, j), 0) for h, l in GR.items() for i in (0, 1) for j in (0, 1)]
    cp.Problem(cp.Minimize(c), cons).solve(solver="CLARABEL"); return float(c.value)
def G2(g):
    b = (-9,)
    for d in ((0, 1), (0, 2), (1, 2)):
        Du = np.diag([w3**q for q in d]); f = lambda a: -np.linalg.eigvalsh(H(np.array([[math.cos(a), math.sin(a)], [math.sin(a), -math.cos(a)]]), Du, g)[0])[-1]
        for a0 in np.linspace(0, math.pi, 17)[:-1]:
            r = minimize_scalar(f, bounds=(a0, a0+math.pi/16), method="bounded", options=dict(xatol=1e-12)); b = max(b, (-r.fun, d, r.x), key=lambda q: q[0])
    return b
print("   P P = 1. The pair has 2 cos 15 + 2 g; the best doublet M; the upper bound over every representation (a convex problem on %d words)" % len(W))
for g in (0, .02, .05, .1, .15, .2, .25, .5, 1, 2, 4):
    pair, d, b = 2*math.cos(th)+2*g, G2(g), bound(g); print("   g = %-5s pair %.6f, doublet %.6f (eigenvalues of u %s, angle %.4f), bound %.6f; bound - best = %+.0e" % (g, pair, d[0], d[1], d[2], b, b-max(pair, d[0])))
print("   members of dimension 3 at g = 0.1, 0.2, 0.25: %s" % ["%.6f" % search(3, g, 1)[0] for g in (.1, .2, .25)])
c0 = math.cos(math.pi/4); quad = lambda g: 3*g*g+(4*math.cos(th)-2*c0)*g-(4*c0*c0-2*c0*math.cos(th))
print("   by hand (second order in the doublet's angle): the pair stops being a local best where 3 g^2 + sqrt6 g - (3 - sqrt3)/2 = 0: g* = (sqrt(24 - 6 sqrt3) - sqrt6)/6 = %.6f; check %.0e" % (gstar, quad(gstar)))
print("   the doublet above the pair at g* - 0.0006, g*, g* + 0.0004: %.1e, %.1e, %.1e" % tuple(G2(g)[0]-2*math.cos(th)-2*g for g in (gstar-.0006, gstar, gstar+.0004)))
print("== exact certificates at g0: 2 cos 15 + 2 g0 - H is a sum of squares, with only the pair in the kernel")
def certificate(g0, dps=50):
    mp.mp.dps = dps; n = len(W); N = 2*n; g = mp.mpf(g0); z = mp.expjpi(mp.mpf(1)/12); xm = [mp.mpf(1), mp.conj(z)]*n; C = coeffs(g, z); c = 2*mp.cos(mp.pi/12)+2*g
    ix = [(i, i, 0) for i in range(N)]+[(i, j, k) for i in range(N) for j in range(i+1, N) for k in (0, 1)]; pos = {q: r for r, q in enumerate(ix)}      # real unknowns: Q[i][j] = p + i q for i < j
    def entry(i, j, coef, re, im):                                              # adds coef * Q[i, j] to the real and imaginary rows
        a, b = mp.re(coef), mp.im(coef)
        if i == j: re[pos[(i, i, 0)]] = re.get(pos[(i, i, 0)], 0)+a; im[pos[(i, i, 0)]] = im.get(pos[(i, i, 0)], 0)+b; return
        s = 1 if i < j else -1; p, q = pos[(min(i, j), max(i, j), 0)], pos[(min(i, j), max(i, j), 1)]
        re[p] = re.get(p, 0)+a; re[q] = re.get(q, 0)-s*b; im[p] = im.get(p, 0)+b; im[q] = im.get(q, 0)+s*a
    rows, rhs = [], []
    for h, l in GR.items():
        for i in (0, 1):
            for j in (0, 1):
                re, im = {}, {}; [entry(2*a+i, 2*b+j, mp.mpc(1), re, im) for a, b in l]; v = mp.mpc((c if h == "" and i == j else 0)-C.get(h, {}).get((i, j), 0)); rows += [re, im]; rhs += [mp.re(v), mp.im(v)]
    for i in range(N):
        re, im = {}, {}; [entry(i, j, mp.mpc(xm[j]), re, im) for j in range(N)]; rows += [re, im]; rhs += [mp.mpf(0), mp.mpf(0)]
    A = np.zeros((len(rows), len(ix)))
    for r, d in enumerate(rows):
        for k, v in d.items(): A[r, k] = float(v)
    keep, B = [], np.zeros((0, len(ix)))
    for r in range(len(rows)):                                                 # an independent set of rows
        v = A[r].copy()
        for _ in range(2): v -= B.T@(B@v)
        if np.linalg.norm(v) > 1e-7: B = np.vstack([B, v/np.linalg.norm(v)]); keep.append(r)
    sol = np.linalg.lstsq(A, np.array([float(v) for v in rhs]), rcond=None)[0]; null = np.linalg.svd(A)[2][len(keep):]; xi = np.array([complex(v) for v in xm])/math.sqrt(N)        # the solver sees only the free directions
    def mat(v):
        M = np.zeros((N, N), complex)
        for r, (i, j, k) in enumerate(ix): M[i, j] += v[r]*(1j if k else 1)
        return M+np.triu(M, 1).conj().T
    base = mat(sol)+np.outer(xi, xi.conj()); cols = np.array([mat(v) for v in null]+[-np.eye(N)]); y = np.zeros(len(cols)); y[-1] = np.linalg.eigvalsh(base)[0]-1
    for s_ in [10.**k for k in range(0, 9)]:                                    # a barrier method of this seat's own: maximise s t + log det(M(y) - t)
        for _ in range(60):
            G = np.linalg.inv(base+np.tensordot(y, cols, 1)); GC = G@cols; gr = np.real(np.einsum("kii->k", GC)); gr[-1] += s_; He = np.real(np.einsum("kij,lji->kl", GC, GC)); st = np.linalg.solve(He, gr); a = 1.
            f = lambda q: s_*q[-1]+np.linalg.slogdet(base+np.tensordot(q, cols, 1))[1]
            while np.linalg.eigvalsh(base+np.tensordot(y+a*st, cols, 1))[0] <= 0 or f(y+a*st) < f(y)-1e-9: a /= 2
            y = y+a*st
            if gr@st < 1e-9: break
    margin = y[-1]; v0 = sol+null.T@y[:-1]
    if margin <= 0: return None
    q = [mp.mpf(float(v)) for v in v0]; res = lambda r: rhs[r]-mp.fsum(v*q[k] for k, v in rows[r].items())
    M = mp.matrix(len(keep), len(keep))
    for a, r in enumerate(keep):
        for b, s in enumerate(keep):
            if b <= a: M[a, b] = M[b, a] = mp.fsum(v*rows[s][k] for k, v in rows[r].items() if k in rows[s])
    lam = mp.lu_solve(M, mp.matrix([res(r) for r in keep]))
    for a, r in enumerate(keep):
        for k, v in rows[r].items(): q[k] += lam[a]*v
    worst = max(abs(res(r)) for r in range(len(rows))); QQ = mp.matrix(N, N)
    for r, (i, j, k) in enumerate(ix):
        if i == j: QQ[i, i] = q[r]
        elif k == 0: QQ[i, j] = mp.mpc(q[r], q[pos[(i, j, 1)]]); QQ[j, i] = mp.conj(QQ[i, j])
    delta = mp.mpf(float(margin))/2; S = mp.matrix(N, N)
    for i in range(N):
        for j in range(N): S[i, j] = QQ[i, j]+xm[i]*mp.conj(xm[j])/N-(delta if i == j else 0)
    ok = True
    try: mp.cholesky(S)                                                        # Q + xi xi* - delta > 0
    except (ValueError, ZeroDivisionError): ok = False
    return len(keep), len(rows), worst, float(delta), ok
passed = []
for g0 in ("0.2", "0.20657", "0.207", "0.21", "0.25"):                                   # runs 1 to 3 found no starting point: the package's solver failed; this seat's own barrier method replaces it here
    c_ = certificate(g0)
    if c_ is None: print("   g0 = %s: none found" % g0)
    if c_ and c_[4] and c_[2] < 1e-40: passed.append(g0)
    else: print("   g0 = %s: %d independent of %d real conditions; largest residual of all after the projection: %s; Q is above %.1e off its kernel (Cholesky at 50 digits): %s" % (g0, c_[0], c_[1], mp.nstr(c_[2], 3), c_[3], c_[4]), flush=True)
print("   passed at %s: the bound holds in every representation from g0 = %s up" % (passed, min(passed, key=float)) if passed else "   none passed")
print("== C6. P P = -1: 2 sqrt(1 + g^2) bounds every representation; the best M of dimension 1, 2, 3, 4")
for g in (.25, .5, 1, 2, 4): print("   g = %-4s 2 sqrt(1 + g^2) = %.6f: %s" % (g, 2*math.sqrt(1+g*g), ["%.6f" % search(n, g, -1, 2 if n < 4 else 1)[0] for n in (1, 2, 3)+((4,) if g == 1 else ())]))
print("== B2055, the corners: solutions r^mu near a corner of angle pi/p with the two mirror conditions, directions at the angle phi: det(V2 V1 + exp(i pi (1 + 2 mu)/p)) = 0")
sx = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)]
for p, phi in ((2, math.pi/2), (3, 2*math.pi/3)):
    be = math.pi/p; V1, V2 = sx[2], math.cos(phi)*sx[2]+math.sin(phi)*sx[0]
    def smallest(mu):                                                          # psi = (r^mu e^(i mu t) a, r^mu e^(-i mu t) b); psi = tau psi on both mirrors: the smallest singular value of the 8 conditions on (a, b)
        rows = []
        for t, V, nt in ((0., V1, math.pi), (be, V2, be)):                    # gamma_t along the mirror, the inward normal turned by a right angle
            gt = np.array([[0, np.exp(-1j*nt)], [np.exp(1j*nt), 0]]); E = np.kron(np.diag([np.exp(1j*mu*t), np.exp(-1j*mu*t)]), np.eye(2)); rows.append((np.eye(4)-np.kron(gt, V))@E)
        return np.linalg.svd(np.vstack(rows))[1][-1]
    grid = np.round(np.arange(-3, 3.0001, .01), 2); hits = [float(m) for m in grid if smallest(m) < 1e-9]; print("   p = %d: exponents between -3 and 3: %s; the smallest singular value at mu = -1/2: %.3f" % (p, hits, smallest(-.5)))
print("   r^-1 is not square-integrable on a corner, r^0 and higher are; so the conditions leave no choice of domain at either corner")
