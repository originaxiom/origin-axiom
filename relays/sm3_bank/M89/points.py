"""M89: what a light wave is about a place that the turn keeps, and what a term there does once it spreads (EXPECT_M89).
python3 points.py DIRECTORY RUN [RUN ...] [--control]     DIRECTORY as for M74 (make.py there); the control takes a place that nothing keeps
python3 points.py DIRECTORY RUN [RUN ...] --reversal      where the reversal takes the two special points

Waves as in M74/waves.py, whose functions are used: a bending is a sum of c n n/(-x.n) over directions of light n, a step a sum
of c n/(-x.n).  Seen from a place p with n = s (1, u) the part of spin j about p is the j-th multipole of the weights (c s, or c)."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
M74 = os.path.join(HERE, os.pardir, "M74")
src = open(os.path.join(M74, "waves.py")).read().split('print("run, kept sign')[0]
src = src.replace("os.path.dirname(os.path.abspath(__file__))", repr(M74)).replace("return best[:3] + (float", "return best + (float")
src = src.replace('CONTROL = "--control" in sys.argv', 'CONTROL = False')
exec(src)
CONTROL, REVERSAL = "--control" in sys.argv, "--reversal" in sys.argv
EPS = np.zeros((3, 3, 3))
for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    EPS[i, j, k], EPS[i, k, j] = 1, -1
from scipy.special import sph_harm_y


def back(g):
    return ETA @ g.T @ ETA


def kept_places(a, b, t):
    """the places of the two kinds that a turn of space keeps: T, and T with the way round both records"""
    out = []
    w = [np.eye(4), a, b, back(a), back(b)]
    for g in (t, *(t @ x @ y @ back(x) @ back(y) for x in w[1:] for y in w[1:])):
        if np.abs(g @ g-np.eye(4)).max() < 1e-6 and np.linalg.det(g) < 0:
            e, v = np.linalg.eig(g)
            p = np.real(v[:, np.argmin(abs(e-1))])
            q = p @ ETA @ p
            if q < 0 and np.isclose(np.trace(g), -2, atol=1e-5):
                p = p/np.sqrt(-q)*np.sign(p[0])
                if all(abs(p-o).max() > 1e-4 for o in out):
                    out.append(p)
    return out


def from_place(p, n, c, two):
    """directions u and weights (ray x wave) as seen from p"""
    m = n @ ETA @ boost(p) @ ETA                        # boost(p)^-1 n
    s = m[:, 0]
    return m[:, 1:]/s[:, None], c*s[:, None] if two else c


def spins(u, w, top=5):
    th, ph = np.arccos(np.clip(u[:, 2], -1, 1)), np.arctan2(u[:, 1], u[:, 0])
    return np.array([[np.sqrt(sum(abs((sph_harm_y(j, m, th, ph)*w[:, s]).sum())**2 for m in range(-j, j+1))) for j in range(top+1)] for s in range(w.shape[1])])


def home(X, F, tags):
    """carry points into the cell: x = G y with y in it; also the parities of the records in G and its determinant"""
    G = np.tile(np.eye(4), (len(X), 1, 1))
    t, dt = np.zeros(len(X), int), np.ones(len(X))
    Fi, det = np.array([back(g) for g in F]), np.sign(np.linalg.det(F))
    y = X.copy()
    for _ in range(40):
        near = -(y @ ETA @ F[:, :, 0].T)
        k = near.argmin(1)
        go = near[np.arange(len(y)), k] < y[:, 0]-1e-9
        if not go.any():
            return y, G, t, dt
        y[go] = np.einsum("pij,pj->pi", Fi[k[go]], y[go])
        G[go] = G[go] @ F[k[go]]
        t[go] ^= tags[k[go]]
        dt[go] *= det[k[go]]
    raise SystemExit("not carried home")


def fields(n, c, X, inv, F, tags, q, tau, two):
    """the wave at the points X of the cell's frame, by its values in the cell; inv takes the frame at X to the one that is wanted"""
    y, G, t, dt = home(X, F, tags)
    sg = (-1.0)**(q[0]*(t & 1)+q[1]*(t >> 1 & 1))*np.where(dt < 0, tau, 1)
    d = sg[:, None]/-(y @ ETA @ n.T)
    v = np.einsum("pab,kb->pka", inv @ G, n)[:, :, 1:]
    if two:
        return np.stack([np.einsum("pki,pkj->pij", v*(d*c[:, a])[:, :, None], v) for a in range(c.shape[1])], 1)
    return np.einsum("pk,pki,ks->psi", d, v, c, optimize=True)


rows, odd, corners, sums = [], [], [], []
for nm in runs:
    r, F, tags, x0, vol = cell(nm)
    Bx = boost(np.concatenate([[np.sqrt(1+x0 @ x0)], x0]))
    d = np.load(os.path.join(sys.argv[1], "gen_%s.npz" % nm))
    a, b, t = (back(Bx) @ d[k] @ Bx for k in "ABT")
    dirs = sphere(9000)
    Q = F[:, :, 0]
    with np.errstate(all="ignore"):
        th = (Q[:, 0]-1)[None]/(dirs @ Q[:, 1:].T)
    th[(th <= 0) | (th >= 1)] = np.inf
    face, rho = th.argmin(1), np.arctanh(th.min(1))
    pick = np.arange(0, 9000, 10)
    bd = np.concatenate([np.cosh(rho)[:, None], np.sinh(rho)[:, None]*dirs], 1)[pick]
    x_in = np.concatenate([np.concatenate([np.cosh(f*rho)[:, None], np.sinh(f*rho)[:, None]*dirs], 1)[::60] for f in (.2, .5, .8)])
    H = np.array([[sum(int(np.sign(v)) for v in lift(tuple(int(ch == "F") for ch in nm))[k] if abs(v) == j) for k in (1, 2)] for j in (1, 2)])
    signs = [s for s in ((0, 1), (1, 0), (1, 1)) if tuple(np.array(s) @ H % 2) == s]
    n0, c0, e0 = solve(2, F, tags, x_in, bd, face[pick], (0, 0), 1, 2)
    places = []
    for p in kept_places(a, b, t):
        q_ = home(p[None], F, tags)[0][0]
        if all(min(abs(q_-o).max(), *(abs(g @ q_-o).max() for g in F)) > 1e-4 for o in places):
            places.append(q_)
    if CONTROL:
        o = np.array([.31, -.22, .17])
        places = [boost(p) @ np.concatenate([[np.sqrt(1+o @ o)], o]) for p in places]
    for q in signs:
        n1, c1, e1 = solve(1, F, tags, x_in, bd, face[pick], q, -1, 1)
        n2, c2, e2 = solve(2, F, tags, x_in, bd, face[pick], q, 1, 2)
        if REVERSAL:
            # the wave w (a bending without the sign) that has nothing in the row of the step, by integrals over the cell
            gx, gw = np.polynomial.legendre.leggauss(12)
            R_ = rho[:, None]*(gx+1)/2
            Xc = np.concatenate([np.cosh(R_)[..., None], np.sinh(R_)[..., None]*dirs[:, None]], 2)[::2].reshape(-1, 4)
            Wc = (4*np.pi/9000*np.sinh(R_)**2*gw*rho[:, None]/2)[::2].ravel()*2
            fr = np.array([back(boost(y)) for y in Xc])
            f0, fh = fields(n0, c0, Xc, fr, F, tags, (0, 0), 1, True), fields(n1, c1, Xc, fr, F, tags, q, -1, False)[:, 0]
            rx = np.einsum("pi,ptij,pj->pt", fh, f0, fh)
            v = Wc @ rx
            w = np.array([v[1], -v[0]])
            mean = ((Wc @ (rx @ w)**2)/Wc.sum())**.5
            hm = (Wc @ (fh**2).sum(1))/Wc.sum()
            third = (Wc @ (rx @ w)**3)/(Wc @ abs(rx @ w)**3)
            print("%s: h w h is as often above as below nought (third moment %.4f)" % (nm, third))
            from scipy.optimize import minimize

            def odd_part(y):
                x = np.concatenate([[np.sqrt(1+y @ y)], y])
                u, z = from_place(x, n0, c0, True)
                k = spins(u, z, 3)
                return (k[:, 3]/k[:, 2]).max()
            found = []
            starts = sorted((np.sinh(f*rho[k])*dirs[k] for f in (.15, .4, .65, .9, 1.) for k in range(0, 9000, 90)), key=odd_part)
            for y in starts[:90]:
                o = minimize(odd_part, y, method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-7, maxiter=900))
                x = np.concatenate([[np.sqrt(1+o.x @ o.x)], o.x])
                if o.fun < .02 and x[0] < 1.05*np.cosh(rho.max()):
                    x = home(x[None], F, tags)[0][0]
                    if all(min(abs(x-z).max(), *(abs(g @ x-z).max() for g in F)) > 5e-3 for z in found):
                        found.append(x)
            val = []
            for x in found:
                Bp = boost(x)
                E0 = fields(n0, c0, x[None], back(Bp)[None], F, tags, (0, 0), 1, True)[0]
                hp = fields(n1, c1, x[None], back(Bp)[None], F, tags, q, -1, False)[0, 0]
                special = any(min(abs(x-z).max(), *(abs(g @ x-z).max() for g in F)) < 5e-3 for z in places)
                val.append((special, (np.einsum("i,tij,j->t", hp, E0, hp) @ w)/mean, hp @ hp/hm))
                print("   a place about which the bendings are even: %s; h w h %+.3f, h h %.3f (each beside its mean size)" % ("one of the two special points" if special else "no special point          ", *val[-1][1:]), flush=True)
            continue
        both = []
        for which, p in enumerate(places[:2]):
            u0, w0 = from_place(p, n0, c0, True)
            u1, w1 = from_place(p, n1, c1, False)
            u2, w2 = from_place(p, n2, c2, True)
            z = [spins(u2, w2), spins(u0, w0), spins(u1, w1)]
            wrong = max(np.max(z[0][:, [3]]/z[0][:, [2]]), np.max(z[1][:, [3]]/z[1][:, [2]]), np.max(z[2][:, [2]]/z[2][:, [1]]))
            odd.append(wrong)
            four = max(np.max(z[0][:, 4]/z[0][:, 2]), np.max(z[1][:, 4]/z[1][:, 2]))
            res = []
            for R in (1.0, 1.5):
                e = sphere(900, .7)
                gx, gw = np.polynomial.legendre.leggauss(16)
                rr = R*(gx+1)/2
                Y = np.concatenate([np.concatenate([np.full((len(e), 1), np.cosh(s)), np.sinh(s)*e], 1) for s in rr])
                hat = np.tile(e, (len(rr), 1))
                # a term with one difference spreads like 1/sinh^3; measure sinh^2
                wt = np.repeat(gw*R/2/np.sinh(rr), len(e))*4*np.pi/len(e)
                Bp = boost(p)
                inv_ = np.array([back(boost(y)) @ back(Bp) for y in Y])
                X_ = Y @ Bp.T
                S0 = fields(n0, c0, X_, inv_, F, tags, (0, 0), 1, True)
                S2 = fields(n2, c2, X_, inv_, F, tags, q, 1, True)
                h = fields(n1, c1, X_, inv_, F, tags, q, -1, False)[:, 0]
                at = lambda n, c, q_: fields(n, c, p[None], back(Bp)[None], F, tags, q_, 1, True)[0]
                E0, E2 = at(n0, c0, (0, 0)), at(n2, c2, q)

                def spread(E):                       # the part whose own spin is 1, spin 2 about the place
                    ax = np.cross(hat, hat @ E)
                    return np.einsum("ijk,pk->pij", EPS, ax)
                join3 = lambda A, B: (wt*np.einsum("ikl,pij,pjk,pl->p", EPS, A, B, h, optimize=True)).sum()
                one = np.tile(np.eye(3), (len(Y), 1, 1))
                X = np.array([[join3(spread(E2[s]), S0[:, v]) for v in (0, 1)] for s in (0, 1)])
                Z = np.array([[join3(spread(E0[v]), S2[:, s]) for v in (0, 1)] for s in (0, 1)])
                size = np.sqrt((E2**2).sum((1, 2)).max())*(wt*np.sqrt((h**2).sum(1))).sum()/50
                corners.append(max(abs(join3(spread(E2[s]), one)) for s in (0, 1))/size)
                res.append(np.linalg.norm(X+Z)/np.linalg.norm(X-Z))
            both.append((X+Z, X-Z))
            rows.append((nm, q, which, res))
            print("%-9s %-2s place %d: wrong spins %.0e, spin 4 beside spin 2 up to %.2f; size with a spread bending %.0e; X + Y beside X - Y out to 1.0 and 1.5: %.3f %.3f"
                  % (nm, {(0, 1): "b", (1, 0): "a", (1, 1): "ab"}[q], which+1, wrong, four, max(corners[-2:]), *res), flush=True)
        if len(both) == 2:
            (S1, D1), (S2_, D2) = both
            S, D = S1+S2_, D1+D2
            txt = "the two places together: X + Y beside X - Y %.3f" % (np.linalg.norm(S)/np.linalg.norm(D))
            print("          "+txt, flush=True)
            sums.append(np.linalg.norm(S)/np.linalg.norm(D))
if REVERSAL:
    sys.exit(0)
good = max(odd) < .05 and max(corners) < .01
print("only even differences at the places that the turn keeps, and size with a bending gets nothing though the wave spreads:", good)
if sums:
    print("X + Y of both places together beside X - Y, least and largest: %.3f %.3f" % (min(sums), max(sums)))
sys.exit(0 if good else 1)
