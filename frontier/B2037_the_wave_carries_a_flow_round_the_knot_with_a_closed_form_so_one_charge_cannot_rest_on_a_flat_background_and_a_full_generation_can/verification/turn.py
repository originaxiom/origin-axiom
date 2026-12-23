"""B2037: the same number from a solver that knows nothing of theta series. The Dirac operator on the figure-eight complement with holonomy exp(2 pi i x) on the meridian,
by B2035's collocation. 1: the eigenvalue at small x over the angle 2 pi x, against the closed form of flow.py. 2: the lowest eigenvalue from x = 0 (the wave's spin structure)
to x = 1/2 (the other). No data. Run: python3 turn.py  (writes turn.json)"""
import glob, json, math, os, sys
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize_scalar
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(glob.glob(os.path.join(HERE, "..", "..", "B2035_*"))[0], "verification"))
from dirac import smallest                                              # noqa: E402
FLOW = 3*math.gamma(1/3)**6/(8*2**(2/3)*math.pi**3)/2.02988321281930725


def sig(x, lam, cut, nx, ny): p = np.exp(2j*math.pi*x)*np.eye(1); return smallest({"a": p, "b": p}, lam, cut, .74, nx, ny, 1)[0]


def small(x):
    g = 2*math.pi*x*FLOW; r = minimize_scalar(lambda l: sig(x, l, 20., 12, 40), bounds=(.95*g, 1.02*g), method="bounded", options={"xatol": 1e-9}); return x, float(r.x), float(r.fun)


def lowest(x):
    if x == 0: return 0., 0., float(sig(0., 0., 14., 10, 30))
    h = .1; L = [k*h for k in range(48)]; v = [sig(x, l, 14., 10, 30) for l in L]
    for i in range(1, len(L)-1):
        if v[i] <= v[i-1] and v[i] <= v[i+1]:
            r = minimize_scalar(lambda l: sig(x, l, 14., 10, 30), bounds=(L[i-1], L[i+1]), method="bounded", options={"xatol": 1e-6})
            if r.fun < 1e-3: return x, float(r.x), float(r.fun)
    return x, None, None


if __name__ == "__main__":
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    with Pool(6) as p: a = p.map_async(small, (.002, .005, .01)); b = p.map(lowest, [k/40 for k in range(21)], chunksize=1); a = a.get()
    r = {x: l/(2*math.pi*x) for x, l, _ in a}; ext = (4*r[.005]-r[.01])/3
    for x, l, s in a: print("x = %.3f turns: eigenvalue %.8f (residual %.1e), over the angle %.7f" % (x, l, s, r[x]))
    print("extrapolated to x = 0: %.7f | closed form %.7f" % (ext, FLOW))
    for x, l, s in b: print("x = %.3f: lowest eigenvalue %s (residual %s)" % (x, None if l is None else "%.5f" % l, None if s is None else "%.0e" % s))
    json.dump({"flow, closed form": FLOW, "small angles": [{"x": x, "eigenvalue": l, "residual": s, "over the angle": r[x]} for x, l, s in a], "extrapolated to zero": ext,
               "curve": [{"x": x, "eigenvalue": l, "residual": s} for x, l, s in b], "the wave's flow times the angle": [{"x": k/40, "value": 2*math.pi*k/40*FLOW} for k in range(13)]}, open(os.path.join(HERE, "turn.json"), "w"), indent=1)
