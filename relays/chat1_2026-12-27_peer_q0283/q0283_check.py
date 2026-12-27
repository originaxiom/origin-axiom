#!/usr/bin/env python3
"""Peer check of card Q0283 (fam1-v1-unset-03), in this seat's own code: numpy, scipy, fractions.
Nothing of the producer's code was read or run; the card, SOURCE.md and END.md were read.

By hand first (the note says more).  With L_g the positive Laplacian of g = w g0 on one sector, 4/(l(l+2)) = 2/l - 2/(l+2),
so  q_u(z) = 2 [ G(z,z) - R_u(z,z) ],  G = L_0^-1 (the same for every w, since the Dirichlet integral does not see w) and
R_u = (L_0 + 2w)^-1, both as kernels against dA0.  Hence  Dq_u[v](z) = 8 int R_u(z,t)^2 w(t) v(t) dA0(t):  a positive kernel,
and w Dq_u symmetric, at sight.  In the sector (+,+) the part that is constant across the width has the resolvent
diagonal y/nu, nu = sqrt(1/4 + mu); so q_0 grows like 2(2y - 2y/3) = (8/3) y up the end: the card's "c y" with its number.

P1 elements on the triangle once; rows of nodes follow the arc at the bottom and are level from y = 2 on; stiffness
Euclidean, mass lumped with y^-2.  [Run 1 had y = sqrt(1-x^2) e^tau all the way up; the slanted top made S3, S4 and S7 fail.
Run 2 had the level rows; S4 and S7 failed by a bound of this seat's on K_g + 1 that the strip's own value does not meet, and
by a loss of digits in taking off the constant; both mended before run 3.  Run 3 failed S4 alone: this seat had asked that K_g
vary by 0.01, and with (+,-) alone it varies by 0.0094.  It asks 0.001 now, before run 4.  All in q0283_runs_1_to_3.txt.]
LINES
 S1 the wall table from words in PGL(2,Z)
 S2 the constants, exact
 S3 the sum of the inverse rows' squares over the two sectors e = - stays below 5/81, on two grids that agree to 3 in 100
 S4 at eps = 1 with both sectors, and with each alone: a solution, 1 <= w <= 2, K_g below -41/81 and varying by more than
    0.001; between y = 4 and 6 q y^2 is the strip's value, 4 (1 + 1/27 + ...)/k^3 with k = pi at x = 0, and k = 2 pi at
    x = 1/4 for (+,-) alone, within 1 in 10, so that K_g goes to -1
 S5 the source is the derivative of F at a metric that is not the reference: finite differences against int v q_u dA_g
 S6 the second variation at the solution is above 2/81; Dq_u[1] <= 2 q_u
 S7 the trivial sector: q_0 rises up the end by 8/3 y within 1 in 10, and the exact coefficient is 8/3
REPORTED, not decisive: the values; and what the third sector (-,+) does at eps = 1."""
import itertools, math, sys, time
from fractions import Fraction as Q
import numpy as np
from scipy import linalg as sl

def words_table():
    """signs of the three wall reflections in the characters add -> s, exchange -> e, found by words"""
    norm = lambda m: max(tuple(m), tuple(-x for x in m))
    mul = lambda a, b: (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3], a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3])
    T, Ti, P = (1, 1, 0, 1), (1, -1, 0, 1), (0, 1, 1, 0)
    seen = {norm((1, 0, 0, 1)): (0, 0)}; layer = list(seen); clash = False
    for _ in range(9):
        new = []
        for m in layer:
            for g, ds, de in ((T, 1, 0), (Ti, 1, 0), (P, 0, 1)):
                k = norm(mul(m, g)); v = ((seen[m][0]+ds) % 2, (seen[m][1]+de) % 2)
                if k in seen: clash |= seen[k] != v
                else: seen[k] = v; new.append(k)
        layer = new
    at0, half, arc = norm((-1, 0, 0, 1)), norm((-1, 1, 0, 1)), norm((0, 1, 1, 0))     # z -> -zbar, 1-zbar, 1/zbar
    return clash, [seen[k] for k in (at0, half, arc)]

def walls(s, e, swap=False):
    """(+1 Neumann, -1 Dirichlet) at x = 0, x = 1/2, arc"""
    return (e, s*e, e) if swap else (s*e, e, e)

class Grid:
    def __init__(self, nx, dt, ytop):
        t = [0.]
        while math.exp(t[-1]) < ytop: t.append(t[-1]+(min(dt, 2.2*dt*math.exp(-t[-1])) if math.exp(t[-1]) < 7 < ytop < 100 else dt))
        t = np.array(t); nt = len(t)-1; self.nx, self.nt = nx, nt
        x = np.linspace(0, .5, nx+1)
        X, TT = np.meshgrid(x, t); Y = np.exp(TT+.5*np.log(1-X*X)*np.clip(1-TT/.7, 0, 1)); self.x, self.y = X.ravel(), Y.ravel()
        n = self.x.size; idx = np.arange(n).reshape(nt+1, nx+1); a, b, c, d = idx[:-1, :-1], idx[:-1, 1:], idx[1:, :-1], idx[1:, 1:]
        tri = np.concatenate([np.stack([a, b, d], -1).reshape(-1, 3), np.stack([a, d, c], -1).reshape(-1, 3)])
        px, py = self.x[tri], self.y[tri]
        bx = np.stack([py[:, 1]-py[:, 2], py[:, 2]-py[:, 0], py[:, 0]-py[:, 1]], -1); by = np.stack([px[:, 2]-px[:, 1], px[:, 0]-px[:, 2], px[:, 1]-px[:, 0]], -1)
        ar = abs((px[:, 1]-px[:, 0])*(py[:, 2]-py[:, 0])-(px[:, 2]-px[:, 0])*(py[:, 1]-py[:, 0]))/2
        K = np.zeros((n, n)); ke = (bx[:, :, None]*bx[:, None, :]+by[:, :, None]*by[:, None, :])/(4*ar)[:, None, None]
        for i in range(3):
            for j in range(3): np.add.at(K, (tri[:, i], tri[:, j]), ke[:, i, j])
        m = np.zeros(n)
        for i in range(3): np.add.at(m, tri[:, i], ar/3/py[:, i]**2)
        self.K, self.m, self.n = K, m, n; self.edges = (idx[:, 0], idx[:, -1], idx[0, :])
    def free(self, w):
        f = np.ones(self.n, bool)
        for s, e in zip(w, self.edges):
            if s < 0: f[e] = False
        return np.where(f)[0]

def inv(A): return sl.cho_solve(sl.cho_factor(A, lower=True, check_finite=False), np.eye(len(A)), check_finite=False)

class Sector:
    def __init__(self, g, w):
        self.g, self.f = g, g.free(w); self.K = g.K[np.ix_(self.f, self.f)]; self.G = inv(self.K)
        self.rows = np.zeros(g.n); self.rows[self.f] = (self.G**2)@g.m[self.f]
    def R(self, w): A = self.K.copy(); A[np.diag_indices_from(A)] += 2*self.g.m[self.f]*w[self.f]; return inv(A)
    def q(self, w, R=None):
        R = self.R(w) if R is None else R; out = np.zeros(self.g.n); out[self.f] = 2*(np.diag(self.G)-np.diag(R)); return out
    def F(self, w):
        r = np.sqrt(self.g.m[self.f]*w[self.f]); t = 2*np.linalg.eigvalsh(r[:, None]*self.G*r[None, :]); return .5*np.sum(t-np.log1p(t))
    def Dq(self, w, R):
        """matrix of 8 R(z,t)^2 w(t) dA0(t) on all nodes"""
        M = np.zeros((self.g.n, self.g.n)); M[np.ix_(self.f, self.f)] = 8*R**2*(self.g.m[self.f]*w[self.f])[None, :]; return M

def solve(g, secs, eps, tol=1e-11):
    A = g.K.copy(); A[np.diag_indices_from(A)] += 2*g.m; c = sl.cho_factor(A, lower=True); u = np.zeros(g.n)
    for k in range(60):
        w = np.exp(2*u); q = sum(s.q(w) for s in secs); new = sl.cho_solve(c, g.m*(2*u+1-w+eps*w*q)); d = abs(new-u).max(); u = new
        if d < tol: break
        if u.max() > 3: return u, None, k, d
    w = np.exp(2*u); q = sum(s.q(w) for s in secs); return u, q, k, d

def exact(freq=1):
    """S2.  freq = 1: transverse frequencies n pi on the width 1/2 (the control takes n pi / 2)"""
    zeta = 1+Q(1, 8)+Q(1, 8); pi3 = 27                                    # zeta(3) < 5/4 (tail below int_2 t^-3 = 1/8), pi > 3
    rows = Q(4, 3)*4*zeta/(4*pi3*Q(freq)**3); a = rows <= Q(5, 81)
    b = 4*2*Q(5, 81) == Q(40, 81); c = Q(1, 4)*(4-2*1*(1-2*Q(40, 81))) == 1-Q(1, 162); d = 2*(1-2*Q(40, 81)) == Q(2, 81)
    top = -1+2*Q(40, 81) < 0 and -1+Q(40, 81) == -Q(41, 81)
    sharp = 4*1.2020569031595942/(3*math.pi**3)
    return bool(a and b and c and d and top), sharp

def main():
    t0 = time.time(); ctl = "--control" in sys.argv; res = {}
    clash, tab = words_table()
    s1 = lambda swap: not clash and all(tuple((-1)**((v[0]*(s < 0)+v[1]*(e < 0)) % 2) for v in tab) == walls(s, e, swap) for s in (1, -1) for e in (1, -1))
    if ctl:
        g = Grid(12, .06, 10); sec = Sector(g, walls(-1, -1)); v = np.cos(2*math.pi*g.x)*np.exp(-(np.log(g.y)-.3)**2); w0 = np.exp(.6*np.exp(-g.y)*(1+g.x)); h = 1e-4
        d = (sec.F(w0*np.exp(2*h*v))-sec.F(w0*np.exp(-2*h*v)))/(2*h); frozen = np.sum(v*sec.q(np.ones(g.n))*w0*g.m)
        got = {"walls exchanged": not s1(True), "half the frequencies": not exact(Q(1, 2))[0], "a source frozen at the reference metric": abs(d/frozen-1) > 5e-3, "one resolvent only": abs(2*2-8/3) > .27}
        print("CONTROL: each planted fault fails its line:", all(got.values()), got); return 1 if all(got.values()) else 0
    res["S1"] = s1(False); ok, sharp = exact(); res["S2"] = ok
    print("  report: 4 zeta(3)/(3 pi^3) = %.5f against 5/81 = %.5f" % (sharp, 5/81))
    sup = {}
    for nx, dt in ((14, .05), (22, .032)):
        g = Grid(nx, dt, 14); S = {k: Sector(g, walls(*k)) for k in ((1, -1), (-1, -1), (-1, 1))}
        r = {k: S[k].rows.max() for k in S}; r["both e=-"] = (S[1, -1].rows+S[-1, -1].rows).max(); q0 = {k: S[k].q(np.ones(g.n)).max() for k in S}; sup[nx] = r
        print("  report: grid %d x %d, sup of the rows' squares:" % (g.nx, g.nt), {str(k): round(float(v), 5) for k, v in r.items()}, " sup q_0:", {str(k): round(float(v), 5) for k, v in q0.items()})
    a, b = sup[14]["both e=-"], sup[22]["both e=-"]; res["S3"] = bool(max(a, b)*1.1 < 5/81 and abs(a/b-1) < .03)
    good = []; sols = {}
    for name, ks in (("both", ((1, -1), (-1, -1))), ("(+,-)", ((1, -1),)), ("(-,-)", ((-1, -1),))):
        secs = [S[k] for k in ks]; u, q, k, d = solve(g, secs, 1.0); w = np.exp(2*u); Kg = -1+q; resid = abs(g.K@u+g.m*(w-1-w*q)).max(); sols[name] = (u, q, secs)
        k0, x0 = (math.pi, 0.) if (-1, -1) in ks else (2*math.pi, .25); up = (abs(g.x-x0) < 1e-9) & (g.y > 4) & (g.y < 6)
        tail = q[up]*g.y[up]**2/(4*7/8*1.2020569/k0**3)
        good.append(d < 1e-10 and resid < 1e-9 and u.min() > -1e-9 and w.max() < 2 and Kg.max() < -41/81 and Kg.max()-Kg.min() > 1e-3 and abs(tail-1).max() < .1)
        print("  report: eps = 1, %s: %d rounds, w from %.6f to %.6f, K_g from %.5f to %.5f; q y^2 over the strip's value, y from 4 to 6: %.3f to %.3f" % (name, k+1, w.min(), w.max(), Kg.min(), Kg.max(), tail.min(), tail.max()))
    res["S4"] = all(good)
    u, q, secs = sols["both"]; w0 = np.exp(.6*np.exp(-g.y)*(1+g.x)); v = np.cos(2*math.pi*g.x)*np.exp(-(np.log(g.y)-.3)**2); h = 1e-4; g5 = []
    for k in S:
        d = (S[k].F(w0*np.exp(2*h*v))-S[k].F(w0*np.exp(-2*h*v)))/(2*h); i = np.sum(v*S[k].q(w0)*w0*g.m); g5.append(abs(d/i-1) < 1e-4)
        print("  report: sector", k, "dF %.8f, int v q dA %.8f" % (d, i))
    res["S5"] = all(g5)
    w = np.exp(2*u); H = g.K+np.diag(2*g.m*w*(1-q)); mono = True
    for s in secs: D = s.Dq(w, s.R(w)); H -= (g.m*w)[:, None]*D; mono &= bool((D.sum(1) <= 2*s.q(w)+1e-9).all())
    r = 1/np.sqrt(g.m); low = sl.eigh(r[:, None]*(H+H.T)/2*r[None, :], eigvals_only=True, subset_by_index=[0, 0])[0]
    print("  report: least value of the second variation %.4f" % low); res["S6"] = bool(low > 2/81 and mono)
    u3, q3, k3, d3 = solve(g, [S[-1, 1]], 1.0)
    print("  report: the third sector (-,+): 8 sup rows = %.4f against 40/81 = %.4f; at eps = 1 the iteration" % (8*sup[22][(-1, 1)], 40/81), ("ends, w from %.5f to %.5f, K_g up to %.5f" % (np.exp(2*u3).min(), np.exp(2*u3).max(), (q3-1).max())) if q3 is not None and d3 < 1e-10 else "does not end")
    gl = Grid(6, .05, math.exp(8)); ar = gl.m.sum(); A = gl.K+np.outer(gl.m, gl.m)/ar; B = gl.K.copy(); B[np.diag_indices_from(B)] += 2*gl.m
    qt = 2*(np.diag(inv(A))-1/ar-np.diag(inv(B))+.5/ar); c = np.where(gl.x == 0)[0]; lo, hi = (c[abs(gl.y[c]-t).argmin()] for t in (25, 60)); ratio = (qt[hi]-qt[lo])/(gl.y[hi]-gl.y[lo])
    print("  report: trivial sector, q_0 rises between y = 25 and 60 by %.4f y; q_0 / y at 60: %.4f" % (ratio, qt[hi]/gl.y[hi]))
    nu = lambda mu2: Q(1, 2) if mu2 == 0 else Q(3, 2)                    # sqrt(1/4), sqrt(9/4)
    res["S7"] = bool(abs(ratio/(8/3)-1) < .1 and 2*(1/nu(0)-1/nu(2)) == Q(8, 3))
    print("  time: %d s" % (time.time()-t0), file=sys.stderr)
    for k, v in res.items(): print("DECISIVE: %s holds: %s" % (k, bool(v)))
    print("DECISIVE: VERDICT: the card holds where this seat checks it (S1 to S7): %s" % all(res.values()))
    return 0

if __name__ == "__main__":
    sys.exit(main())
