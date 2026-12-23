"""B2037: the wave's flow round the figure-eight. No data, no free number.
J = Psi^* sigma Psi of B2035's wave is conserved. Its flux through the fibre surface equals the integral over the space of J . h, h the harmonic form that a flat change of an
abelian holonomy adds. Divided by the norm, it is the rate at which the zero eigenvalue opens when the holonomy turns: eigenvalue = (angle) x flow, to first order.
Route 1, direct: the flux through the faces of two ideal tetrahedra, with the jumps of the exponent sum; the norm over the Ford domain.
Route 2, closed form: unfold the norm against the Eisenstein series, and the flux against h = E(dx)/2. norm = vol sqrt3/(2 pi) for sum |phi|^2 = 1 over O/4; the flux is a Hecke L-value,
sum over odd-type x of (x/conj x)|x|^(-2s) at s = 0, equal to sqrt3 p(1/2)/(4 pi) with p the Weierstrass function of Z[w]: flow = 3 p(1/2)/(2 pi vol), p(1/2) = Gamma(1/3)^6/((2 pi)^2 4^(1/3)).
Run: python3 flow.py  (writes flow.json)"""
import glob, itertools, json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(glob.glob(os.path.join(HERE, "..", "..", "B2035_*"))[0], "verification"))
from waves import Waves, figure_eight                                   # noqa: E402
from dirac import A_, B_, _inv, _mm, group, num, theta                  # noqa: E402
VOL, S3, AREA = 2.02988321281930725, 3**.5, 2*3**.5                     # the volume is 2 Im(Li_2(e^(i pi/3))) x 1; checked below against the dilogarithm
CLOSED = 3*math.gamma(1/3)**6/(8*2**(2/3)*math.pi**3)
W = Waves(-3); WAVE = next(W.lines[i] for i in range(16) if W.parity[i] < 0 and all(g(W.lines[i]) == W.lines[i] for g in figure_eight(W)))
GL, WL = np.polynomial.legendre.leggauss(56)


def flat(th, z, t):                                                     # Psi / t at many points
    x, f, h = th; e = np.exp(-math.pi*np.multiply.outer(t, np.abs(x)**2)/(2*S3)+4j*math.pi*np.real(np.multiply.outer(z, h*x*x)/(8j*S3)))*f; return e@x, h*(e@x.conj())


def current(th, z, t): p, q = flat(th, z, t); c = p.conj()*q; return 2*c.real, 2*c.imag


def ideal(M, p):
    if p is None: return None if abs(M[1, 0]) < 1e-9 else M[0, 0]/M[1, 0]
    d = M[1, 0]*p+M[1, 1]; return None if abs(d) < 1e-9 else (M[0, 0]*p+M[0, 1])/d


def key(T): return frozenset("inf" if p is None else (round(p.real, 5)+0., round(p.imag, 5)+0.) for p in T)


def corner(th, z0, z1, side):                                           # flux through {over the segment z0 z1, above the unit hemispheres at its ends}, towards the point `side`
    e = z1-z0; n = 1j*e; n = n if ((side-z0)*np.conj(n)).real > 0 else -n; tot = 0.
    for lo in (0., .5):
        s = lo+(GL+1)/4
        for si, wi in zip(s, WL/4): t0 = math.sqrt(1-min(si, 1-si)**2); t = t0+(GL+1)*7; jx, jy = current(th, np.full(len(t), z0+si*e), t); tot += wi*float(np.sum(WL*7*(jx*n.real+jy*n.imag)))
    return tot


def faces():
    G = group(6); ze = np.exp(1j*math.pi/3); T = {1: (None, 0j, 1+0j, ze), 2: (None, 1+0j, ze, 1+ze)}; tess = {}
    for g, w in G.items():
        M = num(g); n = w.count("a")+w.count("b")-w.count("A")-w.count("B")
        for k, Vv in T.items():
            V = tuple(ideal(M, p) for p in Vv); q = key(V); assert tess.setdefault(q, (k, n, V))[:2] == (k, n), "the two tetrahedra are not inequivalent"
    out = []
    for k, Vv in T.items():
        for d in range(4):
            tri = [Vv[i] for i in range(4) if i != d]; far = next(x for q, x in tess.items() if key(tri) < q and q != key(Vv)); apex = next(p for p in far[2] if key([p]) - key(tri)); out.append((k, tri, apex, far[1]))
    return G, out


def flux(hand):
    th = theta(-3, WAVE, hand, 9.)                                      # theta() returns phi with sum |phi|^2 = 1 over O/4
    G, F = faces(); Ms = [num(g) for g in G]; tot, box = 0., {1: 0., 2: 0.}
    for k, tri, apex, jump in F:
        f = 0.
        for i, p in enumerate(tri):
            for M in Ms:                                                # carry this corner to infinity, with the far side's apex to tell the direction
                if ideal(M, p) is None and ideal(M, apex) is not None: break
            q0, q1 = [ideal(M, r) for j, r in enumerate(tri) if j != i]; f += corner(th, q0, q1, ideal(M, apex))
        box[k] += f; tot += jump*f/2
    return tot, max(abs(v) for v in box.values())


def norm(nx, ny):
    th = theta(-3, WAVE, 1, 9.); near = np.array([a+b*np.exp(1j*math.pi/3) for a in range(-6, 8) for b in range(-2, 7)]); xs, ys = (np.arange(nx)+.5)/nx, (np.arange(ny)+.5)/ny*2*S3; tot = 0.
    for y in ys:
        z = xs+1j*y; t0 = np.sqrt(1-np.min(np.abs(z[:, None]-near[None])**2, 1))
        for zi, ti in zip(z, t0): t = ti+(GL+1)*6; p, q = flat(th, np.full(len(t), zi), t); tot += float(np.sum(WL*6*(np.abs(p)**2+np.abs(q)**2)/t))
    return tot*AREA/(nx*ny)


def main():
    from mpmath import mp, polylog, exp, pi as PI
    mp.dps = 20; v = float(2*polylog(2, exp(1j*PI/3)).imag); assert abs(v-VOL) < 1e-12
    fl = {h: flux(h) for h in (1, -1)}; N0 = VOL*S3/(2*math.pi); a, b = norm(36, 124), norm(72, 248)
    out = {"flux through the fibre, by hand": {str(h): float(fl[h][0]) for h in fl}, "largest net flux out of a tetrahedron": float(max(fl[h][1] for h in fl)), "norm, grid 36 x 124 and 72 x 248": [a, b], "norm, closed form": N0,
           "flow x volume, direct": float(fl[1][0]/N0*VOL), "flow x volume, closed form": CLOSED, "flow, closed form": CLOSED/VOL}
    for k, x in out.items(): print("%-46s %s" % (k, x))
    json.dump(out, open(os.path.join(HERE, "flow.json"), "w"), indent=1)


if __name__ == "__main__": sys.exit(main())
