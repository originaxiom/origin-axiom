"""Card M140: all closed runs of the moves at once. No eigenvalue and no wave is computed.   python3 all_runs.py   (numpy)
rho: the action of the moves at the common point (the quaternion group), as a representation of GL(2, Z). Spinors on the half plane: two components, D the first-order operator."""
import itertools, math, numpy as np
from fractions import Fraction as F
I = np.array([[1j, 0], [0, -1j]]); J = np.array([[0, 1], [-1, 0]], complex); K = I@J; E = np.eye(2, dtype=complex); r2 = math.sqrt(2)
XL, XP = (E+I)/r2, 1j*(I+J)/r2; XR = XP@XL@np.linalg.inv(XP)
key = lambda M: tuple((np.round(M.flatten(), 6)+0.0).tolist())
print("== 1. the doublet at the common point")
print("   traces of L, R and of the swap's quaternion (i + j)/sqrt2:", round(np.trace(XL).real, 6), round(np.trace(XR).real, 6), round(abs(np.trace(XP)), 6))
Ai = np.linalg.inv; assert np.allclose(XR, (E+J)/r2)
S = XL@Ai(XR)@XL; assert np.allclose(XL@Ai(XR)@XL, Ai(XR)@XL@Ai(XR)) and np.allclose(S@S, -E); print("   L R^-1 L = R^-1 L R^-1 (the braid relation) and its square is -1, as for the matrices: True; swap^2 = 1:", np.allclose(XP@XP, E))
def pairs(n, gens):                                                          # is matrix mod n -> rho well defined?
    start = ((1, 0, 0, 1), key(E)); seen = {start[0]: E}; todo = [(1, 0, 0, 1)]
    while todo:
        g = todo.pop()
        for m, X in gens:
            h = ((g[0]*m[0]+g[1]*m[2]) % n, (g[0]*m[1]+g[1]*m[3]) % n, (g[2]*m[0]+g[3]*m[2]) % n, (g[2]*m[1]+g[3]*m[3]) % n); Y = seen[g]@X
            if h not in seen: seen[h] = Y; todo.append(h)
            elif not np.allclose(seen[h], Y): return None
    return seen
GL, GR, GP = ((1, 1, 0, 1), XL), ((1, 0, 1, 1), XR), ((0, 1, 1, 0), XP)
for n in (2, 3, 4, 5, 6, 8):
    s = pairs(n, [GL, GR, GP]); print("   a representation of the matrices modulo %d: %s" % (n, "no" if s is None else "yes, %d matrices, image of order %d; with determinant 1, image of order %d" % (len(s), len({key(v) for v in s.values()}), len({key(v) for g, v in pairs(n, [GL, GR]).items()}))))
ev = sorted((np.angle(np.linalg.eigvals(XL))/(2*math.pi)) % 1); print("   eigenvalues of L: exp(2 pi i m), m =", [str(F(float(e)).limit_denominator(48)) for e in ev], "-> none is 1, so no constant term at the cusp: it is closed")
print("   least weight of a holomorphic form for it, 6 (m1 + m2) - 1 =", 6*sum(F(float(e)).limit_denominator(48) for e in ev)-1, "and the second generator two higher (the theorem for irreducible doublets)")
print("== 2. the elements that turn the orientation and have no length: determinant -1, trace 0. Two classes, the swap and diag(1, -1)")
refl = [m for m in itertools.product(range(-6, 7), repeat=4) if m[0]+m[3] == 0 and m[0]*m[3]-m[1]*m[2] == -1]; tab = pairs(8, [GL, GR, GP]); print("   %d such matrices with entries to 6; largest |trace| of rho on them: %.1e" % (len(refl), max(abs(np.trace(tab[tuple(q % 8 for q in m)])) for m in refl)))
print("== 3. one glide reflection of length l, by separation of variables: D_p = -i sigma_1 d/dr + sigma_2 p / cosh r, and the turn of the orientation is sigma_2 with r -> -r")
def side(p, h, N=560, Rm=18.0):                                              # antiperiodic box: no momentum 0 and none at the edge (the first run had both, and an error of order 1/box)
    r = (np.arange(N)-N/2+.5)*(2*Rm/N); kk = (np.arange(N)-N/2+.5)*math.pi/Rm; W = np.exp(1j*np.outer(r, kk))/math.sqrt(N); mom = (W*kk)@W.conj().T
    s1 = np.array([[0, 1], [1, 0]]); s2 = np.array([[0, -1j], [1j, 0]]); D = np.kron(s1, mom)+np.kron(s2, np.diag(p/np.cosh(r))); D = (D+D.conj().T)/2
    w, V = np.linalg.eigh(D); Pi = np.eye(N)[::-1]; return float(np.real(np.sum(h(w)*np.einsum("ij,ij->j", V.conj(), np.kron(s2, Pi)@V))))
h = lambda k: k*np.exp(-0.5*k*k); q = np.linspace(-14, 14, 56001); dq = q[1]-q[0]
for p in (0.3, 1.0, 2.0): a = side(p, h); b = float(np.sum(h(q)/np.cosh(math.pi*(p-q)))*dq); print("   p = %.1f: trace of (turn) h(D_p) = %.8f; integral of h(k) / cosh(pi (p - k)) = %.8f" % (p, a, b))
print("   so a run of length l, repeating one of length l_0, gives trace rho . l_0 / cosh(l/2) . (1/2 pi) integral of h(k) exp(i k l) dk, constant 1 (Fourier transform of 1/cosh(pi k) is 1/cosh(l/2))")
print("== 4. the odd runs: cyclic words a_1 ... a_n, n odd, for the product of the L^a P")
LMAX = 13.0; TM = int(2*math.sinh(LMAX/2))+1
def runs(TM):
    out = []                                                                 # every product with trace <= TM: depth first; trace grows with every letter
    stack = [((), (1, 0, 0, 1))]
    while stack:
        w, (a, b, c, d) = stack.pop(); n = len(w)
        if n % 2 == 1 and a+d <= TM and w == min(w[i:]+w[:i] for i in range(n)): out.append((w, a+d))
        top = w[0] if False else None
        m = w[0] if w else 1                                                 # the least rotation starts with the smallest letter
        k = m
        while True:
            na, nb, nc, nd = a*k+b, a, c*k+d, c
            if na+nd > TM and na > TM: break
            stack.append((w+(k,), (na, nb, nc, nd))); k += 1
    return out
Lw = {}
def rho(w):
    X = E
    for a in w:
        if a not in Lw: Lw[a] = np.linalg.matrix_power(XL, a % 8)@XP
        X = X@Lw[a]
    return X
R = runs(TM); data = []; from collections import Counter; hist = Counter()
for w, t in R:
    n = len(w); per = next(d for d in range(1, n+1) if n % d == 0 and w == w[:d]*(n//d)); l = 2*math.asinh(t/2); c = np.trace(rho(w)); assert abs(c.real) < 1e-9
    data.append((l, l*per/n, c.imag)); hist[round(c.imag, 4)+0.0] += 1
    if t <= 3: print("   word %-14s |trace| %d  length %.6f  trace of rho = %+.4f i" % (w, t, l, c.imag))
data = np.array(sorted(data)); print("   odd classes to length %.1f: %d; the values of (trace rho)/i:" % (LMAX, len(data)), dict(sorted(hist.items())))
print("== 5. the sum over the runs, S(t) = sum over the eigenvalues of lambda exp(-t lambda^2), up to one overall sign, and its integral")
def Sfun(t, d): l, l0, c = d.T; return float(np.sum(c*l0/np.cosh(l/2)*l*np.exp(-l*l/(4*t)))/(4*math.sqrt(math.pi)*t**1.5))
def eta(d, tmax): u = np.linspace(-9, math.log(tmax), 4000); ts = np.exp(u); v = np.array([Sfun(t, d)*math.sqrt(t) for t in ts]); return float(np.sum((v[1:]+v[:-1])/2*np.diff(u)))/math.sqrt(math.pi)
for t in (0.05, 0.1, 0.2, 0.4, 0.8, 1.2, 1.6, 2.0): print("   t = %.2f: S = %+.8f   (runs to length 12 only: %+.8f)" % (t, Sfun(t, data), Sfun(t, data[data[:, 0] < 12])))
for tm in (0.8, 1.2, 1.6, 2.0): print("   the integral to t = %.1f: %+.7f   (to length 12 only: %+.7f)" % (tm, eta(data, tm), eta(data[data[:, 0] < 12], tm)))
print("== 6. the whole integral, and a control along a family of doublets")
from math import erfc
def whole(d, t0=2.0):
    a, b = abs(Sfun(t0-.4, d)), abs(Sfun(t0, d)); lam2 = math.log(a/b)/.4; return eta(d, t0), lam2, b/(math.sqrt(lam2)*math.exp(-lam2*t0))
e2, lam2, mult = whole(data); print("   for large t the sum behaves as one term lambda exp(-t lambda^2): lambda^2 = %.5f, with the factor %.4f in front; a multiplicity must be a whole number, which tests the constant in section 3" % (lam2, mult))
print("   the integral to t = 2 and the tail of that term: %.5f + %.5f = %.5f" % (e2, math.copysign(erfc(math.sqrt(2*lam2)), e2), e2+math.copysign(erfc(math.sqrt(2*lam2)), e2)))
print("   the family: L = cos A + n1 sin A, R^-1 = cos A + n2 sin A, the axes n1, n2 at the angle that the braid relation asks for; the swap turns n1 into -n2. The common point is A = pi/4; the other sign of L is A = 3 pi/4")
def fam(A):
    ct = 1/(2*math.sin(A)**2)-1; n1 = I; n2 = ct*I-math.sqrt(1-ct*ct)*J; X = math.cos(A)*E+math.sin(A)*n1; Y = math.cos(A)*E+math.sin(A)*n2; assert np.allclose(X@Y@X, Y@X@Y) and np.allclose(X@Y@X@X@Y@X, -E)
    u = (n1-n2)/math.sqrt(2-2*ct); assert np.allclose(u@X@Ai(u), Ai(Y)); return X, 1j*u
base = [(w, t) for w, t in R if t <= int(2*math.sinh(6.0))]
def total(A):
    X, P = fam(A); pw = {}; out = []
    for w, t in base:
        M = E
        for a in w:
            if a not in pw: pw[a] = np.linalg.matrix_power(X, a)@P
            M = M@pw[a]
        n = len(w); per = next(d for d in range(1, n+1) if n % d == 0 and w == w[:d]*(n//d)); l = 2*math.asinh(t/2); out.append((l, l*per/n, np.trace(M).imag))
    d = np.array(out); return d
assert np.allclose(sorted(total(math.pi/4)[:, 2]), sorted(data[data[:, 0] <= 2*math.asinh(int(2*math.sinh(6.0))/2)+1e-9][:, 2]))
for fr in (F(1, 5), F(1, 4), F(3, 10), F(1, 3), F(2, 5), F(1, 2), F(3, 5), F(2, 3), F(3, 4), F(4, 5)):
    d = total(math.pi*float(fr)); vals = [eta(d, tm) for tm in (1.0, 2.0, 3.0)]; e, l2, mu = whole(d); tail = math.copysign(erfc(math.sqrt(2*l2)), Sfun(2.0, d)) if l2 > 0 else float("nan")
    print("   A = %-5s pi: S(1) = %+.5f, S(2) = %+.5f, S(3) = %+.5f; integral to 2: %+.5f; last term: lambda^2 = %.4f, factor %.3f; with its tail %+.5f" % (fr, Sfun(1.0, d), Sfun(2.0, d), Sfun(3.0, d), e, l2, mu, e+tail))
