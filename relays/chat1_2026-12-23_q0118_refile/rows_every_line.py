#!/usr/bin/env python3
"""The refile of Q0118 (P-589 (c)): rows 324, 315, 313 and 316 of the law map at the exact horoball norms, on every line.
Standard library and numpy only. Nothing of main's code is imported; no data are read.   python3 rows_every_line.py [--control]
Second version, after the cold reading of the first (commit a3f4cd248, outputs in first_run/): the definitions and the numbers are unchanged; the identities
behind order 5, row 315 and order 12 are tested with everything else wrong on purpose, the lines with 3 | N are compared with the others, and the control
now breaks each kind of test.

DEFINITIONS (all of them). tau in the upper half plane; th2, th3, th4 the theta constants at tau; the torus C/(Z + tau Z), puncture at 0.
 Theta sums   T_{a,b}(z) = sum over n in Z + a of exp(2 pi i tau n^2 + 2 pi i n (z + b)).
 Lines        (a, b) of exact order N, one of each pair (a, b), (-a, -b) mod 1. Row 315 is read on points (a, b), both signs. Sectors (q, q'): up (1, -4), down (1, 2), lepton (-3, 6).
 Twists       x = (q a, 2 q b), y = (q' a, 2 q' b).  v(x; z) = (T_{x1,x2}(z), -i T_{x1+1/2,x2}(z)).
 Units        C_1 = 1, C_i = diag(i, -i), C_j = e = [[0, 1], [-1, 0]], C_k = C_i C_j.
 Channels     P_s(z) = v(x; z)^T e C_s v(y; z) / theta_1(z | tau);  R_s = v(x; 0)^T e C_s v(y; 0) / (pi th2 th3 th4).
 Geometry     Q = wp/4 + c; y1 = z^(1/2) (1 + ...), y2 = y1 log z + ... the Frobenius solutions of y'' + Q y = 0; W = y2 / y1.
              A, B: the monodromy along 1 and tau on (y1, y2), in SL(2). c is fixed by tr A, tr B, tr AB real.
              beta = the real part of the image of W = infinity under A (and under B). The metric is |dW| / (beta - Re W).
              m = the least |trace| of a simple closed geodesic. L_2 = pi - beta, L_max = pi/m - beta.
              Horoball(L) = { z : log(1/|z|) - Re(W - log z) > L }.
 Exact norm   N_s(L) = integral of |P_s / R_s|^2 over the Dirichlet cell of 0 less Horoball(L) , dA = dx dy  (0 when |R_s| < 1e-12).
 Small norm   2 pi L' + c_s, c_s = lim [ integral over the cell less |z| < eps of |P_s / R_s|^2 - 2 pi log(1/eps) ], L' = L at 1/4 + i Im tau.
 Coupling     u_s = sqrt(N_s) R_s;  M the 2 x 2 matrix with sum_mn (e C_s)_mn M_mn = u_s for the four s;  D = (C_j, C_i, C_k);
              Y_ab = sum_mn (D_a^T e S D_b)_mn M_mn;  singular values m1 <= m2 <= m3.
 Higgs        S = h_i C_i + h_j C_j + h_k C_k with h = (-th2^2 (th3^4 + th4^4), th4^2 (th2^4 + th3^4), i th3^2 (th2^4 - th4^4)); S~ = e S* e^T, S* the entrywise conjugate.
              Row 315 takes S = C_p instead, p the tie: (-3a, 3b) mod 1 = (1/2, 0): j;  (0, 1/2): i;  (1/2, 1/2): k.
 Ratios       R2 = (m2/m3)_lepton / (m2/m3)_down, R1 = (m1/m3)_down / (m1/m3)_lepton, both sectors in one reading (S or S~). A (line, reading) with any of the four below 1e-12
              is masked (none is).
IDENTITIES, for any c, any horoball and any S = h.C (proofs on the claim card):
 order 5      (-3, 6) = (2, 1) mod 5, so Y_lepton is the transpose of Y_down up to a phase: R1 = R2 = 1.
 row 315      with S = C_p, Y is an antisymmetric matrix times a diagonal of signs: singular values (0, k, k), for any norms N_s.
 order 4, 12  leptons: N_s are equal in two pairs, M has rank 1, Y has rank at most 2: m1 = 0.
"""
import cmath, json, math, os, sys
from fractions import Fraction as Fr
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"): os.environ.setdefault(_v, "1")
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); PI = math.pi; TWO = 2j*PI
NTH, NR = 40, 36                                                      # Gauss-Legendre nodes: angle per side of the cell, radius

# ---------------------------------------------------------------- the torus
def constants(t):
    q = cmath.exp(1j*PI*t); n = range(1, 14)
    th2 = 2*sum(cmath.exp(1j*PI*t*(k+.5)**2) for k in range(13)); th3 = 1+2*sum(q**(k*k) for k in n); th4 = 1+2*sum((-1)**k*q**(k*k) for k in n)
    Q = q*q; sig = lambda p, k: sum(d**p for d in range(1, k+1) if k % d == 0)
    E4 = 1+240*sum(sig(3, k)*Q**k for k in range(1, 30)); E6 = 1-504*sum(sig(5, k)*Q**k for k in range(1, 30))
    return th2, th3, th4, 4*PI**4/3*E4, 8*PI**6/27*E6                  # g2, g3 for the periods 1, tau
def laurent(g2, g3, n):                                                # wp = z^-2 + sum_{k>=1} p_k z^(2k)
    p = [0, g2/20, g3/28]
    for k in range(3, n+1): p.append(3/((2*k+3)*(k-2))*sum(p[m]*p[k-1-m] for m in range(1, k-1)))
    return p
def frobenius(p, c, M=140):
    Q = [0]*(M+1); Q[0] = c
    for k in range(1, len(p)):
        if 2*k <= M: Q[2*k] = p[k]/4
    al, be = [1]+[0]*M, [0]*(M+1)
    for m in range(2, M+1, 2):
        al[m] = -sum(Q[j]*al[m-2-j] for j in range(0, m-1, 2))/m**2; be[m] = -(2*m*al[m]+sum(Q[j]*be[m-2-j] for j in range(0, m-1, 2)))/m**2
    return np.array(al, complex), np.array(be, complex)
def frame(al, be, z, lg):                                              # [[y1, y2], [y1', y2']] with a chosen value lg of log z
    k = np.arange(len(al)); zp = z**k; h = cmath.exp(lg/2); A, B = al@zp, be@zp; dA, dB = (k*al)@zp/z, (k*be)@zp/z
    y1, y2 = h*A, h*(A*lg+B); d1 = h*(A/(2*z)+dA); return np.array([[y1, y2], [d1, h*((A*lg+B)/(2*z)+dA*lg+A/z+dB)]])
def carry(F, z, zend, p, g2, c, K=70):                                 # Taylor steps along the segment; wp by wp'' = 6 wp^2 - g2/2
    P = z**-2+sum(p[k]*z**(2*k) for k in range(1, len(p))); dP = -2*z**-3+sum(2*k*p[k]*z**(2*k-1) for k in range(1, len(p)))
    while abs(zend-z) > 1e-15:
        h = zend-z; r = 0.35*min(abs(z), abs(2*zend-z)); h = h if abs(h) <= r else h/abs(h)*r
        w = [P, dP]
        for n in range(K): w.append((6*sum(w[i]*w[n-i] for i in range(n+1))-(g2/2 if n == 0 else 0))/((n+2)*(n+1)))
        q = [x/4 for x in w]; q[0] += c; out = []
        for col in (0, 1):
            y = [F[0, col], F[1, col]]
            for n in range(K): y.append(-sum(q[i]*y[n-i] for i in range(n+1))/((n+2)*(n+1)))
            out.append([sum(y[n]*h**n for n in range(K+2)), sum(n*y[n]*h**(n-1) for n in range(1, K+2))])
        F = np.array(out).T; P, dP = sum(w[n]*h**n for n in range(K+2)), sum(n*w[n]*h**(n-1) for n in range(1, K+2)); z += h
    return F
def monodromy(t, c, cst, p):
    al, be = frobenius(p, c)
    # along 1: from -1/2 (log = log 1/2 + i pi, above the puncture) to 1/2
    A = np.linalg.solve(frame(al, be, -.5+0j, math.log(.5)+1j*PI), frame(al, be, .5+0j, math.log(.5)+0j))
    e = t/abs(t); z = .5*e; F = carry(frame(al, be, z, cmath.log(z)), z, t/2, p, cst[3], c)
    # y(-z) with log(-z) = log z - i pi:  y1(-z) = e^(-i pi/2) y1(z), y2(-z) = e^(-i pi/2) (y2(z) - i pi y1(z)); derivatives change sign
    s = cmath.exp(-.5j*PI); G = np.array([[s*F[0, 0], s*(F[0, 1]-1j*PI*F[0, 0])], [-s*F[1, 0], -s*(F[1, 1]-1j*PI*F[1, 0])]]); return np.linalg.solve(G, F), A, al, be
def solve_c(t, c):
    cst = constants(t); p = laurent(cst[3], cst[4], 75)
    def f(c): B, A, *_ = monodromy(t, c, cst, p); return np.array([np.trace(A).imag, np.trace(B).imag, np.trace(A@B).imag])
    for _ in range(30):
        v = f(c); h = 1e-6; J = np.column_stack([(f(c+h)-f(c-h))/(2*h), (f(c+1j*h)-f(c-1j*h))/(2*h)]); d = np.linalg.lstsq(J, -v, rcond=None)[0]; c += complex(*d)
        if abs(complex(*d)) < 1e-12: break
    return c, f(c)
def geometry(t, dc=0.):
    c = 0j; cur = 1j; n = max(1, int(math.ceil(abs(t-1j)/.05)))         # continued from tau = i, where c = 0 by the fourfold symmetry
    for k in range(1, n+1): cur = 1j+(t-1j)*k/n; c, r = solve_c(cur, c)
    c += dc; cst = constants(t); p = laurent(cst[3], cst[4], 75); B, A, al, be = monodromy(t, c, cst, p); AB = A@B
    tr = [np.trace(X) for X in (A, B, AB)]; b = [(X[1, 1]/X[1, 0]).real for X in (A, B)]+[(-X[0, 0]/X[1, 0]).real for X in (A, B)]
    x = sorted(abs(v.real) for v in tr)
    while x[0]*x[1]-x[2] < x[2]-1e-12: x = sorted([x[0], x[1], x[0]*x[1]-x[2]])  # to the least triple of traces
    beta = float(np.mean(b)); return {"tau": t, "c": c, "imag": max(abs(v.imag) for v in tr), "traces": [v.real for v in tr], "beta": beta, "spread": max(b)-min(b), "m": x[0], "markov": x[0]**2+x[1]**2+x[2]**2-x[0]*x[1]*x[2],
        "L_2": PI-beta, "L_max": PI/x[0]-beta, "al": al, "be": be, "cst": cst}

# ---------------------------------------------------------------- the cell and its nodes
def cell(t):
    V = [v for v in (1, t, t-1, t+1)]; V += [-v for v in V]; rm = lambda th: min(abs(v)**2/2/((cmath.exp(1j*th)*complex(v).conjugate()).real) for v in V if (cmath.exp(1j*th)*complex(v).conjugate()).real > 1e-14); ang = []
    for i, a in enumerate(V):
        for b in V[i+1:]:
            a, b = complex(a), complex(b); d = a.real*b.imag-a.imag*b.real
            if abs(d) > 1e-12:
                z = complex((abs(a)**2*b.imag-abs(b)**2*a.imag)/2/d, (a.real*abs(b)**2-b.real*abs(a)**2)/2/d); th = cmath.phase(z)
                if abs(abs(z)-rm(th)) < 1e-9: ang.append(th % (2*PI))
    ang = sorted(ang); br = [x for i, x in enumerate(ang) if i == 0 or x-ang[i-1] > 1e-9]; return br+[br[0]+2*PI], rm
def nodes(G, L):
    """z and weights (times |z|^2, for dA = r^2 d theta d log r) over the cell less Horoball(L); L = None: the pieces of c_s"""
    br, rm = cell(G["tau"]); xg, wg = np.polynomial.legendre.leggauss(NTH); xr, wr = np.polynomial.legendre.leggauss(NR); Z, W, marg = [], [], 9.
    al, be = G["al"], G["be"]; k = np.arange(len(al)); zin, win = [], []; rho = .3
    for a, b in zip(br[:-1], br[1:]):
        for th, w in zip(.5*(b-a)*xg+.5*(b+a), .5*(b-a)*wg):
            hi = math.log(rm(th)); e = cmath.exp(1j*th)
            if L is None:
                lo = math.log(rho); r = .5*rho*(xr+1); zin.append(r*e); win.append(w*.5*rho*wr/r)
            else:
                g = lambda s: (-s-((be@np.exp(k*s)*1 if False else np.dot(be, (math.exp(s)*e)**k))/np.dot(al, (math.exp(s)*e)**k)).real-L); x, y = math.log(1e-9), hi
                assert g(y) < 0, "the horocycle leaves the cell"
                for _ in range(60):
                    mid = .5*(x+y)
                    if g(mid) > 0: x = mid
                    else: y = mid
                lo = .5*(x+y); marg = min(marg, math.exp(hi)-math.exp(lo))
            s = .5*(hi-lo)*xr+.5*(hi+lo); Z.append(np.exp(s)*e); W.append(w*.5*(hi-lo)*wr*np.exp(2*s))
    out = [np.concatenate(Z), np.concatenate(W)]
    return out+[np.concatenate(zin), np.concatenate(win), rho] if L is None else out+[marg]
class Grid:
    def __init__(s, z, t):
        s.z, s.t = z, t; s.K = np.arange(-5, 6); s.E = np.exp(TWO*np.outer(z, s.K)); n = np.arange(12)
        s.th1 = 2*np.sum((-1.)**n*np.exp(1j*PI*t*(n+.5)**2)*np.sin((2*n+1)*PI*z[:, None]), 1); s.memo = {}
    def T(s, a, b):                                                    # a, b exact fractions; the sum depends on a modulo 1
        a0 = a-round(a); key = (a0, b % 2)
        if key not in s.memo: n = s.K+float(a0); s.memo[key] = np.exp(TWO*float(a0)*s.z)*(s.E@np.exp(TWO*s.t*n*n+TWO*n*float(b)))
        return s.memo[key]
    def v(s, x): return np.array([s.T(x[0], x[1]), -1j*s.T(x[0]+Fr(1, 2), x[1])])
CI = np.array([[1j, 0], [0, -1j]]); e2 = np.array([[0, 1], [-1, 0]], complex); C = {"1": np.eye(2, dtype=complex), "i": CI, "j": e2, "k": CI@e2}; UN = "1ijk"; EC = np.array([e2@C[s] for s in UN]); DUAL = np.linalg.inv(EC.reshape(4, 4)); D3 = [C["j"], C["i"], C["k"]]
SEC = {"up": (1, -4), "down": (1, 2), "lep": (-3, 6)}
def higgs(cst): a, b, d = cst[:3]; return -a**2*(b**4+d**4)*C["i"]+d**2*(a**4+b**4)*C["j"]+1j*b**2*(a**4-d**4)*C["k"]
tilde = lambda S: e2@np.conj(S)@e2.T
def spectrum(S, u):
    M = (DUAL@u).reshape(2, 2); s = np.linalg.svd(np.array([[np.sum((x.T@e2@S@y)*M) for y in D3] for x in D3]), compute_uv=False); return float(s[1]/s[0]), float(s[2]/s[0])
class Point:
    def __init__(s, t, small=False, dc=0., wrong=None):
        s.G = geometry(t, dc)
        if wrong: cst = s.G["cst"]; s.G["al"], s.G["be"] = frobenius(laurent(cst[3], cst[4], 75), wrong[0]); s.G["L_max"] = s.G["L_2"] = wrong[1]   # the identities' test: c and the horoball wrong on purpose
        s.t = t; s.O = Grid(np.array([0j]), t); a, b, d = s.G["cst"][:3]; s.d1 = PI*a*b*d; s.g = {}; s.margin = {}
        for h in ("L_max", "L_2"): z, w, s.margin[h] = nodes(s.G, s.G[h]); s.g[h] = (Grid(z, t), w)
        if small: z, w, zi, wi, s.rho = nodes(s.G, None); s.out = (Grid(z, t), w); s.inn = (Grid(zi, t), wi, np.abs(zi)**2); G2 = geometry(complex(.25, t.imag)); s.Lp = {h: G2[h] for h in ("L_max", "L_2")}
    def channels(s, sec, a, b):
        q, r = SEC[sec]; x, y = (q*a, 2*q*b), (r*a, 2*r*b); R = np.einsum("m,smn,n->s", s.O.v(x)[:, 0], EC, s.O.v(y)[:, 0])/s.d1
        K = lambda g: np.abs(np.einsum("mz,smn,nz->sz", g.v(x), EC, g.v(y), optimize=True)/g.th1)**2
        return R, K
    def norms(s, sec, a, b, kind="exact"):
        R, K = s.channels(sec, a, b); ok = np.abs(R) > 1e-12; r2 = np.where(ok, np.abs(R)**2, 1); N = {}
        if kind == "exact":
            for h in s.g: N[h] = np.where(ok, (K(s.g[h][0])@s.g[h][1])/r2, 0)
        else:
            cs = (K(s.out[0])@s.out[1])/r2+((K(s.inn[0])*s.inn[2]/r2[:, None]-1)@s.inn[1])+2*PI*math.log(s.rho)
            for h in s.Lp: N[h] = np.where(ok, np.maximum(2*PI*s.Lp[h]+cs, 0), 0)
        return R, N
    def ratios(s, sec, a, b, reads, kind="exact"):
        R, N = s.norms(sec, a, b, kind); return {(h, n): spectrum(S, np.sqrt(N[h])*R) for h in N for n, S in reads.items()}
def lines_of(N):
    out = []
    for j in range(N):
        for k in range(N):
            if math.gcd(math.gcd(j, k), N) == 1 and (j, k) <= ((-j) % N, (-k) % N): out.append((Fr(j, N), Fr(k, N)))
    return out
TIE = {(Fr(1, 2), Fr(0)): "j", (Fr(0), Fr(1, 2)): "i", (Fr(1, 2), Fr(1, 2)): "k"}
ORDERS = [5, 10]+list(range(13, 31)); POINTS = [(complex(.35, 2.75), 0), (complex(-.45, 3.05), 1)]   # the second is B1729's 0.55 + 3.05i moved by T: (a, b) -> (a, b + a)

def main():
    ctl = "--control" in sys.argv; res = {}; D = []
    def dec(t, ok): D.append(ok); print("DECISIVE: %s: %s" % (t, bool(ok)), flush=True)
    show = lambda P: "tau = %s: c = %.6f%+.6fi, traces %s, largest imaginary part %.0e, beta %.6f (spread %.0e), m = %.6f, L_max = %.6f, L_2 = %.6f, margins %.4f and %.4f" % (P.t, P.G["c"].real, P.G["c"].imag, ["%.5f" % x for x in P.G["traces"]], P.G["imag"], P.G["beta"], P.G["spread"], P.G["m"], P.G["L_max"], P.G["L_2"], P.margin["L_max"], P.margin["L_2"])
    good = lambda P: P.G["imag"] < 1e-9 and P.G["spread"] < 1e-9 and min(abs(x) for x in P.G["traces"]) > 2 and abs(P.G["markov"]) < 1e-8 and P.margin["L_max"] > -1e-9
    tied = [(Fr(j, 6), Fr(k, 6)) for j in range(6) for k in range(6) if ((-3*Fr(j, 6)) % 1, (3*Fr(k, 6)) % 1) in TIE]; rng = np.random.default_rng(118)
    if ctl:                                                             # four inputs made wrong on purpose; each must break its test
        G = geometry(3.1j, 1e-3); print("control 1: c moved by 1e-3 at 3.1i: largest imaginary part of the traces %.1e" % G["imag"]); dec("the traces are real at 3.1i", G["imag"] < 1e-9)
        P = Point(3.1j); w = 1.
        for a, b in tied: S = C[{"i": "j", "j": "k", "k": "i"}[TIE[(-3*a) % 1, (3*b) % 1]]]; w = min([w]+[abs(v[0]-1) for v in P.ratios("down", a, b, {"S": S}).values()])
        print("control 2: the wrong unit in row 315: least |m2/m3 - 1| %.1e" % w); dec("row 315 with the wrong unit: m2 = m3 within 1e-10", w < 1e-10)
        S = higgs(P.G["cst"]); v = [spectrum(S, np.sqrt(rng.uniform(1, 3, 4))*P.channels("lep", a, b)[0])[1] for a, b in lines_of(12)]
        print("control 3: order 12 with four unequal norms: largest m1/m3 %.1e" % max(v)); dec("order 12 with four unequal norms: m1/m3 below 1e-12", max(v) < 1e-12)
        P = Point(POINTS[0][0]); S = higgs(P.G["cst"]); v = [math.log(3*P.ratios("lep", a, b, {"S": S})[h, "S"][0]/P.ratios("down", a, b, {"S": S})[h, "S"][0]) for a, b in lines_of(15) for h in ("L_max", "L_2")]
        print("control 4: a factor 3 planted in R2 on order 15: median log R2 %.3f" % np.median(v)); dec("the median of log R2 with the planted factor is more than 0.5 from log 3", abs(np.median(v)-math.log(3)) > .5); sys.exit(0 if any(D) else 1)
    print("== row 324: every line of exact order 5, 10, 13 to 30, up to sign"); by = {N: [] for N in ORDERS}; bys = {N: [] for N in ORDERS}; masked = 0; cnt = {N: len(lines_of(N)) for N in ORDERS}
    print("lines by order:", cnt, "total", sum(cnt.values()))
    for t, mv in POINTS:
        P = Point(t, small=True); print(show(P)); dec("the geometry closes at %s" % t, good(P)); S = higgs(P.G["cst"]); rd = {"S": S, "St": tilde(S)}
        for N in ORDERS:
            for a, b in lines_of(N):
                b = b+a if mv else b
                for kind, store in (("exact", by), ("small", bys)):
                    d, l = P.ratios("down", a, b, rd, kind), P.ratios("lep", a, b, rd, kind)
                    for k in d:
                        if min(d[k]+l[k]) < 1e-12: masked += kind == "exact"; continue
                        store[N].append((math.log(l[k][0]/d[k][0]), math.log(d[k][1]/l[k][1])))
            for g in [x[0] for x in P.g.values()]+[P.O, P.out[0], P.inn[0]]: g.memo.clear()
    L3 = math.log(3); q = lambda v: [round(float(x), 4) for x in np.quantile(v, (.05, .25, .5, .75, .95))]; print("order | points | log R2 at the exact norms, quantiles 5, 25, 50, 75, 95 % | median small-cut | log R1 exact, median | small-cut")
    for N in ORDERS:
        E, Sm = np.array(by[N]), np.array(bys[N]); res[N] = {"n": len(E), "R2": q(E[:, 0]), "R2_small": q(Sm[:, 0]), "R1": q(E[:, 1]), "R1_small": q(Sm[:, 1])}; print("%2d%s | %5d | %s | %.4f | %.4f | %.4f" % (N, " 3|N" if N % 3 == 0 else "    ", len(E), res[N]["R2"], res[N]["R2_small"][2], res[N]["R1"][2], res[N]["R1_small"][2]))
    pool = lambda st, c, i: np.concatenate([np.array(st[N])[:, i] for N in ORDERS if N != 5 and (N % 3 == 0) == c]); w5 = float(np.max(np.abs(np.expm1(np.array(by[5]))))); x3, o3 = pool(by, True, 0), pool(by, False, 0)
    near = float(np.mean(np.abs(x3-L3) < .1)); print("order 5: largest |R - 1| %.1e; masked %d" % (w5, masked)); print("all lines with 3 | N: %d points, log R2 quantiles %s, share within 0.1 of log 3: %.4f; small-cut median %.4f; log R1 median %.4f" % (len(x3), q(x3), near, np.median(pool(bys, True, 0)), np.median(pool(by, True, 1)))); print("all lines with 3 not dividing N, order 5 aside: %d points, log R2 quantiles %s; small-cut median %.4f" % (len(o3), q(o3), np.median(pool(bys, False, 0))))
    grid = np.sort(np.concatenate([x3, o3])); gap = float(np.max(np.abs(np.searchsorted(np.sort(x3), grid, "right")/len(x3)-np.searchsorted(np.sort(o3), grid, "right")/len(o3)))); no = float(np.mean(np.abs(o3-L3) < .1))
    print("the two sets compared: within 0.1 of log 3: %.4f with 3 | N, %.4f without; above log 3: %.4f and %.4f; largest gap of the two cumulative distributions %.4f" % (near, no, np.mean(x3 > L3), np.mean(o3 > L3), gap))
    dec("row 324, order 5: R1 = R2 = 1 within 1e-8", w5 < 1e-8); dec("row 324: the distributions of log R2 with and without 3 | N differ by %.2f at most, less than 0.1" % gap, gap < .1); dec("row 324: over all lines with 3 | N the median of log R2 is %.3f, more than 0.5 from log 3 = %.3f" % (np.median(x3), L3), abs(np.median(x3)-L3) > .5)
    print("== row 315: the 27 tied points (a, b) of period 6 (15 lines up to sign), Higgs the tied unit"); print("points (a, b):", " ".join("(%s,%s)%s" % (a, b, TIE[(-3*a) % 1, (3*b) % 1]) for a, b in tied)); w = [0., 0.]
    for t in (1.6j, complex(.5, 2.4)):
        P = Point(t); print(show(P)); dec("the geometry closes at %s" % t, good(P))
        for a, b in tied:
            S = C[TIE[(-3*a) % 1, (3*b) % 1]]
            for sec in SEC:
                for m2, m1 in P.ratios(sec, a, b, {"S": S}).values(): w = [max(w[0], abs(m2-1)), max(w[1], m1)]
    print("largest |m2/m3 - 1| %.1e, largest m1/m3 %.1e" % tuple(w)); dec("row 315 on all %d points, every sector: m2 = m3 within 1e-10" % len(tied), len(tied) == 27 and w[0] < 1e-10)
    print("== rows 313 and 316: leptons on every line of order 12 at 3.1i and of order 9 at 3.5i")
    for N, t in ((12, 3.1j), (9, 3.5j)):
        P = Point(t); print(show(P)); dec("the geometry closes at %s" % t, good(P)); S = higgs(P.G["cst"]); v = [m1 for a, b in lines_of(N) for _, m1 in P.ratios("lep", a, b, {"S": S, "St": tilde(S)}).values()]
        print("order %d: %d lines, lepton m1/m3 from %.2e to %.2e" % (N, len(lines_of(N)), min(v), max(v))); dec("order 12: m1/m3 below 1e-12 on all 48" if N == 12 else "order 9: m1/m3 above 1e-8 on all 36", (len(v) == 192 and max(v) < 1e-12) if N == 12 else (len(v) == 144 and min(v) > 1e-8))
    print("== the identities: c = 0.3 + 0.2i and L = 1.3, both wrong, a random Higgs; for row 315 random positive norms"); P = Point(complex(.35, 2.75), wrong=(.3+.2j, 1.3)); w = [0., 0., 0.]
    for _ in range(3):
        h = rng.normal(size=3)+1j*rng.normal(size=3); S = sum(x*C[k] for x, k in zip(h, "ijk"))
        for a, b in lines_of(5): d, l = P.ratios("down", a, b, {"S": S}), P.ratios("lep", a, b, {"S": S}); w[0] = max([w[0]]+[abs(x/y-1) for k in d for x, y in zip(d[k], l[k])])
        for N in (4, 12): w[1] = max([w[1]]+[v[1] for a, b in lines_of(N) for v in P.ratios("lep", a, b, {"S": S}).values()])
        for a, b in tied: w[2] = max([w[2]]+[abs(spectrum(C[TIE[(-3*a) % 1, (3*b) % 1]], np.sqrt(rng.uniform(.1, 9, 4))*P.channels(sec, a, b)[0])[0]-1) for sec in SEC])
    print("order 5: largest |R - 1| %.1e; orders 4 and 12: largest lepton m1/m3 %.1e; row 315: largest |m2/m3 - 1| %.1e" % tuple(w)); dec("order 5, orders 4 and 12 and row 315 hold with c, the horoball, the Higgs or the norms wrong on purpose", w[0] < 1e-8 and w[1] < 1e-12 and w[2] < 1e-10)
    json.dump({str(k): v for k, v in res.items()}, open(os.path.join(HERE, "rows_every_line.json"), "w"), indent=1); print("DECISIVE: verdict: %s" % ("every test holds" if all(D) else "a test fails")); sys.exit(0 if all(D) else 1)
if __name__ == "__main__": main()
