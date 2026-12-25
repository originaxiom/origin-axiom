"""Hostile reading of K10, point 5: is the small strength an accident?  At every place det h <= |h|^3/(3 sqrt6), with equality where h is stretched one way and squeezed alike the two others.  So along any wave
   c <= sqrt(W) / (3 sqrt6),   W = V int |h|^4 / (int |h|^2)^2,  the number of B2080, section 3.
v's own strength is 0 where the greatest c is 1/(3 sqrt6).  How near is the greatest c to its bound?      python3 bound.py RUN [RUN ...]"""
import sys
import numpy as np
from third_route import solve
if __name__ == '__main__':
    for run in sys.argv[1:]:
        d = solve(run, 800); W, h, V = d['W'], d['h'], d['W'].sum(); best = max((np.sqrt(V)*(W @ np.linalg.det(np.cos(t)*h[..., 0] + np.sin(t)*h[..., 1])), t) for t in np.linspace(0, 2*np.pi, 721)); k = np.cos(best[1])*h[..., 0] + np.sin(best[1])*h[..., 1]
        s = np.einsum('nij,nij->n', k, k); w = V*(W @ s**2); top = 1/(3*6**.5); print('%-10s greatest c %.4f = %.2f of 1/(3 sqrt6);  W of that wave %.4f, the bound %.4f;  c is %.2f of its bound' % (run, best[0], best[0]/top, w, top*w**.5, best[0]/top/w**.5), flush=True)
