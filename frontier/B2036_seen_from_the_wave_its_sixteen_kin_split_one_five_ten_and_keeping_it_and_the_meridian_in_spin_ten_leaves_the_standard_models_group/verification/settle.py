"""B2036, tried and closed (computed once): does the vacuum energy of the massless fields choose the 3 + 2 split by itself? No data, no fitted number.
In conformal time the energy of massless fields near the cusp grows without bound, and its leading coefficient is that of the flat torus with periods 1 (the meridian) and
2 sqrt3 i (the longitude): -(number of states) x sum over lattice points m + 2 sqrt3 i n of cos(2 pi m x) s^n / |.|^4, x the holonomy's phase on the meridian, s = +1 for
bosons and -1 for spinors (the longitude bounds a surface); fermions enter with the opposite sign. The holonomy runs over the diagonal elements of SU(5); the matter is
Ng copies of 1 + 5bar + 10, in either spin structure of the knot, with or without a five-plet Higgs. Printed: the lowest point and its unbroken pattern, beside 3 + 2.
Run: python3 settle.py  (writes settle.json)"""
import itertools, json, os, sys
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__))
mm, nn = np.meshgrid(np.arange(-60, 61), np.arange(-14, 15)); r2 = mm**2+12.*nn**2; r2[r2 == 0] = np.inf; K = np.arange(61)
CB, CF = (np.array([(s**np.abs(nn)/r2**2)[:, np.abs(mm[0]) == k].sum() for k in K]) for s in (1., -1.)); PR = list(itertools.combinations(range(5), 2))
f = lambda x, c: np.cos(2*np.pi*np.multiply.outer(x, K))@c


def V(t4, Ng, shift, H):
    t = np.append(t4, -np.sum(t4)); d = np.array([t[i]-t[j] for i in range(5) for j in range(5) if i != j]+[0]*4); w = np.concatenate([[0], -t, [t[i]+t[j] for i, j in PR]])+shift
    return -2*f(d, CB).sum()+2*Ng*f(w, CF).sum()-2*H*f(t, CB).sum()


def pattern(t):
    z = np.exp(2j*np.pi*np.append(t, -np.sum(t))); left, out = list(range(5)), []
    while left: c = [i for i in left if abs(z[i]-z[left[0]]) < 1e-3]; out.append(len(c)); left = [i for i in left if i not in c]
    return "+".join(map(str, sorted(out, reverse=True)))


def job(a):
    shift, H, Ng = a; rng = np.random.default_rng(100*Ng+10*H+int(2*shift)); best = min((minimize(V, rng.uniform(0, 1, 4), (Ng, shift, H), method="BFGS") for _ in range(24)), key=lambda r: r.fun)
    return {"spin structure": "the wave's" if shift == 0 else "the other", "Higgs five-plets": H, "generations": Ng, "lowest": round(float(best.fun), 4), "unbroken pattern at the lowest": pattern(best.x), "3 + 2 split": round(float(V(np.array([0, 0, 0, .5]), Ng, shift, H)), 4), "no holonomy": round(float(V(np.zeros(4), Ng, shift, H)), 4)}


if __name__ == "__main__":
    with Pool(4) as p: R = p.map(job, [(s, H, n) for s in (0., .5) for H in (0, 1) for n in range(7)], chunksize=1)
    for r in R: print("; ".join("%s: %s" % x for x in r.items()))
    json.dump(R, open(os.path.join(HERE, "settle.json"), "w"), indent=1); print("cases where the lowest point is 3 + 2:", sum(r["unbroken pattern at the lowest"] == "3+2" for r in R), "of", len(R)); sys.exit(0)
