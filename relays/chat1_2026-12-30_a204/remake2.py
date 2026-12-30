"""A204: R1 of remake.py once more. There the moment where the longest length changes was taken from the nearest step of
the run, and the number is so steep there that a step beside it is already 10^13. Here the moment itself is found, and
the breadth of the dip (where the scalar curvature is positive) is measured against the time from turn to turn."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import remake_core as R
u = (1+5**.5)/2; y0 = R.start(u)
s = solve_ivp(R.rhs, (0, 700), y0, method='DOP853', rtol=1e-12, atol=1e-12, dense_output=True)
T = np.linspace(0, 700, 70001); al = s.sol(T)[:3]; lead = np.argmax(al, axis=0)
def num(a):
    X = np.exp(2*(a-a.max())); d = X[0]*(X[0]-X[1])*(X[0]-X[2])+X[1]*(X[1]-X[2])*(X[1]-X[0])+X[2]*(X[2]-X[0])*(X[2]-X[1])
    return d/np.prod(X)
def curv(a):
    X = np.exp(2*(a-a.max())); return 2*(X[0]*X[1]+X[1]*X[2]+X[2]*X[0])-X@X
for i in [i for i in range(1, len(T)) if lead[i] != lead[i-1]]:
    p, q = lead[i-1], lead[i]
    t = brentq(lambda v: s.sol(v)[p]-s.sol(v)[q], T[i-1], T[i], xtol=1e-13)
    a = s.sol(t)[:3]; r = 3-p-q; z = float(np.exp(2*(a[r]-a[p])))
    w = 2*np.sqrt(z)/abs(s.sol(t)[3+p]-s.sol(t)[3+q])      # (x-y)^2 < 4 x z, by hand
    a1 = s.sol(t+0.5*w)[:3]; a2 = s.sol(t+2*w)[:3]
    print(f'longest changes {"abc"[p]}->{"abc"[q]} at {t:.4f}: by hand (1-z/x)^2 = {(1-z)**2:.12f}; from the run {num(a):.6f}; '
          f'curvature > 0: {curv(a) > 0}; half breadth of the dip {w:.1e}; curvature > 0 inside {curv(a1) > 0}, outside {curv(a2) > 0}')
