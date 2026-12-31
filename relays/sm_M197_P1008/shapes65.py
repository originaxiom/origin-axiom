"""The even shapes of all evenly curved closed runs of B2144's table, forwards and (where that is another run) backwards: from the open shape by letting the angle
about the closing way grow from nothing to a whole round.  The size is reckoned on the way by Schlaefli's rule (the size falls by half the length of the way for each
part of the angle) and laid beside main's table.   python3 shapes65.py [part] [of]     (what it found is in shapes65.json; curved65.json: trace, rows, closed size, open size, from B2144)"""
import itertools, json, sys, warnings
import numpy as np
import os
for f in ("sm_M191_B2144", "sm_M196_P1007"): sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", f))
warnings.simplefilter("ignore")
import one_alone as O
from shapes import letters, go, jac, kappa, solve, one_way
def open_shape(r):
    import snappy
    run = letters(r); w = "".join("LR"[i % 2] * n for i, n in enumerate(r + r)); Z = [complex(z) for z in snappy.ManifoldHP("b++" + w).tetrahedra_shapes("rect")]; kinds = lambda z: (z, 1 / (1 - z), 1 - 1 / z); n = len(Z)
    for off in range(n):
        for u1, u2 in itertools.product(kinds(Z[off]), kinds(Z[(off + 1) % n])):
            for e1, e2, cj in itertools.product((1, -1), (1, -1), (0, 1)):
                p, q = np.sqrt((-u1) ** e1 + 0j), np.sqrt((-u2) ** e2 + 0j)
                if cj: p, q = p.conjugate(), q.conjugate()
                for s1, s2 in itertools.product((1, -1), repeat=2):
                    P, Q = s1 * p, s2 * q; x = (1 + P * P + Q * Q) / (P * Q)
                    for v in itertools.permutations((x, P * x, Q * x)):
                        v = np.array(v); im = go(run, v)
                        if not np.all(np.abs(np.abs(im) - np.abs(v)) < 1e-6 * (1 + np.abs(v))) or np.abs(v).min() < .05: continue
                        for sg in itertools.product((1, -1), repeat=2):
                            if np.abs(im - np.array([sg[0], sg[1], sg[0] * sg[1]]) * v.conj()).max() < 1e-6 and one_way(run + run, v): yield v, sg
def close(r, size_open):
    run = letters(r)
    for v, sg in open_shape(r):
        v, res = solve(run, v, sg, -2.)
        for way in (-1, 1):
            u, k, h, start, pts = v.copy(), -2., .003 * way, None, [(0., 0.)]
            for n in range(1500):
                if abs(h) < 1e-8 or abs(k) > 60: break
                nu, res = solve(run, u, sg, k + h)
                if res > 1e-9 or np.abs(nu - u).max() > .15: h /= 2; continue
                u, k = nu, k + h; h = min(abs(h) * 1.25, .06) * way; G = O.turn(run, u, sg)[0]; S = G @ G.conj(); tr = np.trace(S).real
                if start is None: start = np.sign(tr)
                ang, L = 2 * np.arccos(np.clip(start * tr / 2, -1, 1)), 2 * np.arccosh(max(1., -k / 2)); 
                if pts and ang < pts[-1][0] - 1e-9 and pts[-1][0] > 5:                                # the whole round lies between this step and the one before
                    X, off = O.polish(run, u, sg)
                    if off < 1e-7 and np.abs(X - u).max() < .3:
                        k1 = kappa(X).real; pts.append((2 * np.pi, 2 * np.arccosh(-k1 / 2))); a, l = np.array(pts).T; return X, sg, off, 2 * size_open - np.sum((l[1:] + l[:-1]) / 2 * np.diff(a)) / 2
                pts.append((ang, L))
    return None
if __name__ == "__main__":
    part, of = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, 1); table = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "curved65.json"))); least = lambda r: min(r[i:] + r[:i] for i in range(len(r))); jobs = []
    for t, r, closed, opened in table:
        r = tuple(r); jobs.append((t, r, closed, opened, "forwards"))
        if least(r) != least(r[::-1]): jobs.append((t, least(r[::-1]), closed, opened, "backwards"))
    out = []
    for t, r, closed, opened, way in jobs[part::of]:
        got = close(r, opened)
        if got is None: out.append(dict(t=t, run=r, way=way, X=None)); print("NOT CLOSED", r, flush=True); continue
        X, sg, off, size = got; out.append(dict(t=t, run=r, way=way, X=[[float(c.real), float(c.imag)] for c in X], off=float(off), size=float(size / 2), main=closed))
    print("part %d: %d shapes, greatest fault of a relation %.0e, sizes beside main's: farthest %.4f" % (part, sum(o["X"] is not None for o in out), max(o.get("off", 0) for o in out), max(abs(o["size"] - o["main"]) for o in out if o["X"])))
