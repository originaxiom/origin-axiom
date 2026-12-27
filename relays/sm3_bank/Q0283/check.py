"""sm3 (fam1-v1-unset-06): banking recomputation for Q0283, from the card's written definitions, own code.
python3 relays/sm3_bank/Q0283/check.py [--control]    the control puts plus on all three walls in place of (+,-): exit 1

The triangle 0 < x < 1/2, x^2 + y^2 > 1; L_0 = - y^2 (d_x^2 + d_y^2), area dx dy / y^2.
Finite elements: K the matrix of the energy (it does not know the scale of the metric), M the areas of the places.
S = 2 (wM)^(1/2) K^-1 (wM)^(1/2);  q w M = the diagonal of h(S), h(t) = t^2/(1 + t)."""
import sys
from fractions import Fraction as Fr
import mpmath as mp
import numpy as np

CONTROL = "--control" in sys.argv[1:]
ok = True


def say(text, good):
    global ok
    ok = ok and bool(good)
    print("DECISIVE: %s: %s" % (text, bool(good)))


def info(*a):
    print("  ", *a, flush=True)


# ---------------------------------------------------------------- the bound on the strip, by an inequality
def strip_bound():
    """Row square of the strip with cross mode k at height y, t = k y:  F(t)/k,
    F = e^(-2t) J(t) + sinh(t)^2 I(t),  J = int_0^t sinh^2 s/s^2 ds,  I = int_t^oo e^(-2s)/s^2 ds <= e^(-2t)/(2 t^2).
    J <= c e^(2t)/(8 t^2) from t0 on, if at t0 and if c (1 - 1/t0) >= 1 (compare the slopes); c is taken as the larger of
    what the two ask for.  So 4 t^2 F <= (1 + c)/2."""
    def kappa(t0):
        J = mp.quad(lambda s: (mp.sinh(s)/s)**2 if s else mp.mpf(1), [0, t0/3, 2*t0/3, t0])
        c = max(1/(1-1/mp.mpf(t0)), J*(8*t0**2)/mp.exp(2*t0))*(1+mp.mpf(10)**-9)
        return (1+c)/2
    h = mp.sqrt(3)/2
    # a term is  4 cos^2 or 4 sin^2  times F/k <= (1 + c)/2 / (k^3 y^2)
    a = kappa(mp.pi*h)                        # every mode, every height of the triangle
    z3 = mp.zeta(3)
    first = a/mp.pi**3                            # cos^2(pi x) <= (1 - 4 x^2)^2 <= 1 - x^2 <= y^2
    rest = a/mp.pi**3*(7*z3/8-1)/h**2
    other = a/(2*mp.pi)**3*z3/h**2
    x = [mp.mpf(i)/400 for i in range(201)]
    g2 = all(mp.cos(mp.pi*u) <= 1-4*u*u+mp.mpf(10)**-12 for u in x)
    return first+rest, other, g2


# ---------------------------------------------------------------- finite elements
def grid(nx, ys):
    """x = i/(2 nx); y = height of the arc, and from it up to ys[-1]"""
    xs = np.linspace(0, .5, nx+1)
    X = np.repeat(xs[:, None], len(ys), 1)
    base = np.sqrt(1-xs**2)[:, None]
    Y = base+(ys[-1]-base)*(np.asarray(ys)[None, :]-ys[0])/(ys[-1]-ys[0])
    n, m = X.shape
    idx = np.arange(n*m).reshape(n, m)
    P = np.stack([X.ravel(), Y.ravel()], 1)
    K, M = np.zeros((n*m, n*m)), np.zeros(n*m)
    for i in range(n-1):
        for j in range(m-1):
            a, b, c, d = idx[i, j], idx[i+1, j], idx[i+1, j+1], idx[i, j+1]
            for tri in (((a, b, c), (a, c, d)) if (i+j) % 2 else ((a, b, d), (b, c, d))):
                p = P[list(tri)]
                e = np.stack([p[2]-p[1], p[0]-p[2], p[1]-p[0]])
                area = abs(e[0, 0]*e[1, 1]-e[0, 1]*e[1, 0])/2
                K[np.ix_(tri, tri)] += e @ e.T/(4*area)
                M[list(tri)] += area/3/p[:, 1]**2
    wall = {"0": idx[0], "half": idx[-1], "arc": idx[:, 0], "top": idx[:, -1]}
    return P, K, M, wall


def free(walls, s, e, n):
    keep = np.ones(n, bool)
    for name, sign in (("0", s*e), ("half", e), ("arc", e)):
        if sign < 0:
            keep[walls[name]] = False
    if e < 0:
        keep[walls["top"]] = False
    return np.where(keep)[0]


def spectrum(K, M, w, f):
    r = np.sqrt((w*M)[f])
    A = K[np.ix_(f, f)]/np.outer(r, r)
    return r, *np.linalg.eigh(A)


def qw(K, M, w, sets, second=False):
    """q w at each place (the area diagonal of the sum), and if asked the matrix  M w R^2 w M  of the second variation"""
    out, B, F = np.zeros(len(M)), np.zeros((len(M),)*2) if second else None, 0.0
    for f in sets:
        r, lam, V = spectrum(K, M, w, f)
        t = 2/lam
        out[f] += (V*V) @ (t*t/(1+t))
        F += (t-np.log1p(t)).sum()/2
        if second:
            B[np.ix_(f, f)] += ((V*(t/(1+t))) @ V.T)**2
    return out/M, F, B


def solve(K, M, sets, eps=1.0):
    A = K+4*np.diag(M)
    C = np.linalg.cholesky(A)
    step = lambda b: np.linalg.solve(C.T, np.linalg.solve(C, b))
    u, moved, rate = np.zeros(len(M)), [], 0
    for _ in range(40):
        w = np.exp(2*u)
        v = step(M*(4*u-(w-1)+eps*qw(K, M, w, sets)[0]))
        moved.append(abs(v-u).max())
        u = v
        if moved[-1] < 1e-11:
            break
    rate = max(b/a for a, b in zip(moved, moved[1:]) if a > 1e-9)
    return u, rate, moved[-1]


def main():
    five = Fr(5, 81)
    b1, b2, good = strip_bound()
    info("bound on the strip: plus at x = 0, (-,-): %s; minus there, (+,-): %s; sum %s; 5/81 = %s"
         % (mp.nstr(b1, 6), mp.nstr(b2, 6), mp.nstr(b1+b2, 6), mp.nstr(mp.mpf(5)/81, 6)))
    say("on the strip the summed row squares are bounded by an inequality below 5/81", good and b1+b2 < mp.mpf(5)/81)
    # the constants that follow from it
    q = 4*2*five
    worst = max(Fr(4)-2*w+w*4*q for w in (Fr(1), Fr(2)))/4        # linear in w, so the ends are enough
    say("q <= 40/81, contraction <= 161/162, the range 1 <= w <= 2 is kept, 1 - 2 q >= 1/81",
        q == Fr(40, 81) and worst == Fr(161, 162) and 2*q < 1 and 1-2*q == Fr(1, 81))

    nx, ys = 16, np.r_[np.linspace(1, 2.2, 34), np.linspace(2.27, 5, 26)]
    P, K, M, W = grid(nx, ys)
    n = len(M)
    one = np.ones(n)
    other = (1, 1) if CONTROL else (1, -1)
    odd = {"(-,-)": free(W, -1, -1, n), "(+,-)": free(W, *other, n)}
    if CONTROL:
        odd["(+,-)"] = np.arange(1, n)            # plus on every wall; one place held, so that K can be undone
    rows = np.zeros(n)
    for name, f in odd.items():
        r, lam, V = spectrum(K, M, one, f)
        mine = np.zeros(n)
        mine[f] = (V*V) @ (1/lam**2)/M[f]
        rows += mine
        info("%s lowest eigenvalues %s, largest row square %.6f" % (name, np.round(lam[:3], 2), mine.max()))
    info("largest summed row square on the triangle %.6f at %s" % (rows.max(), np.round(P[rows.argmax()], 3)))
    say("on the triangle itself the summed row squares are below the bound of the strip", rows.max() < b1+b2)
    if CONTROL:
        return
    # the variation: F by differences against the integral of q w dv
    rng = np.random.default_rng(283)
    shape = lambda: sum(rng.normal()*np.cos(2*np.pi*a*P[:, 0])*np.exp(-b*(P[:, 1]-1)) for a in (0, 1, 2) for b in (.5, 1.5))
    u, v = .1*shape(), shape()
    F = lambda t: qw(K, M, np.exp(2*(u+t*v)), odd.values())[1]
    d = (8*(F(1e-3)-F(-1e-3))-(F(2e-3)-F(-2e-3)))/12e-3
    by = (M*qw(K, M, np.exp(2*u), odd.values())[0]*v).sum()
    say("the variation of F is the integral of q w against the change of u (relative difference below 1e-7)", abs(d/by-1) < 1e-7)

    allgood = True
    for name, sets in (("(-,-)", [odd["(-,-)"]]), ("(+,-)", [odd["(+,-)"]]), ("both", list(odd.values()))):
        u, rate, left = solve(K, M, sets)
        w = np.exp(2*u)
        s, _, B = qw(K, M, w, sets, True)
        curv = -1+s/w
        res = abs(K @ u+M*(w-1)-M*s).max()
        # second variation: K + 2 w M - (2 q w M + 2 B), against M
        H = K+np.diag(2*w*M-2*s*M)-2*B
        rt = np.sqrt(M)
        least = np.linalg.eigvalsh(H/np.outer(rt, rt))[0]
        bound = (2*w*(1-2*s/w)).min()
        info("%s: 1 <= w <= %.6f (least %.9f), curving from %.6f to %.6f, step shrinks by %.3f, left %.0e, second variation >= %.4f (by the inequality %.4f)"
             % (name, w.max(), w.min(), curv.min(), curv.max(), rate, max(res, left), least, bound))
        allgood &= w.min() >= 1 and w.max() <= 2 and curv.max()-curv.min() > 1e-3 and rate < 161/162 and res < 1e-9 and least >= bound > 0
    say("each of the three choices has its solution at unit strength, with 1 <= w <= 2, a curving that varies, and a second variation above nought", allgood)

    # the free end
    ys = np.exp(np.linspace(0, np.log(3000), 170))
    xs = 6
    P, K, M, W = grid(xs, ys)
    rows = []
    for tilt in (0.0, 0.3):                       # the plain metric, and a bounded change of it
        w = np.exp(2*tilt*np.cos(3*np.log(P[:, 1]))*np.cos(2*np.pi*P[:, 0]))
        r, lam, V = spectrum(K, M, w, np.arange(len(M)))
        t = 2/lam[1:]
        dg = lambda c: ((V[:, 1:]**2) @ c)/(w*M)
        hh, tt = dg(t*t/(1+t)), dg(t*t)
        at = [abs(P[:, 1]-y).argmin() for y in (5, 10, 20, 40, 80)]
        info("free end, change %.1f: q/y at y = 5 to 80: %s;  row square / y: %s;  eigenvalues near %s"
             % (tilt, np.round(hh[at]/P[at, 1], 3), np.round(tt[at]/4/P[at, 1], 3), np.round(lam[1:4], 3)))
        rows.append((hh[at]/P[at, 1]).min())
    say("with plus on all walls q off the constant grows at least as the height, for the plain metric and for a bounded change of it", min(rows) > .3)


if __name__ == "__main__":
    main()
    print("all hold" if ok else "something fails")
    sys.exit(0 if ok else 1)
