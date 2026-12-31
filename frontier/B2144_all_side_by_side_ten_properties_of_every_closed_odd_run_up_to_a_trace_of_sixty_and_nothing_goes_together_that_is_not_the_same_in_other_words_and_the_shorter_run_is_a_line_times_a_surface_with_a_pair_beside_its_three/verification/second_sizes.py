"""B2144: the open sizes a second time, by another way than SnapPy's gluing equations: the greatest
volume over all ways of giving angles to the layers (Casson and Rivin; the angles are Gueritaud's, for
bundles of a holed torus).  The volume is concave there, so there is one top, and Newton finds it.
python3 second_sizes.py PART PARTS"""
import json, sys
import numpy as np
from scipy.optimize import linprog
from scipy.special import zeta
part, parts = int(sys.argv[1]), int(sys.argv[2])
N = np.arange(1, 41); Z = np.array([zeta(2*n) for n in N])
def lob(x):                                                # Lobachevsky's function
    x = np.mod(x + np.pi/2, np.pi) - np.pi/2; y = np.abs(x) + 1e-300
    s = 1 - np.log(2*y) + sum(Z[n - 1]/(n*(2*n + 1))*(y/np.pi)**(2*n) for n in N)
    return np.sign(x)*y*s
def layers(run):
    w, flip = '', 0
    for m in run*2: w += 'LR'[flip]*m; flip ^= 1
    return w
def size(run):
    w = layers(run); n = len(w); I = np.eye(n); X = np.zeros((n, n))
    for i in range(n):                                     # layer i lies between letters i and i+1
        p, q = (i - 1) % n, (i + 1) % n
        if w[i] == w[q]: X[i, p] += .5; X[i, q] += .5
        else: X[i, p] += .5; X[i, i] += .5; X[i, q] -= .5
    G = np.vstack([X, I - X, -I]); h = np.concatenate([np.zeros(2*n), np.full(n, np.pi)])   # all angles = G u + h
    r = linprog(np.append(np.zeros(n), -1), A_ub=np.column_stack([-G, np.ones(3*n)]), b_ub=h, bounds=[(0, np.pi)]*n + [(0, None)])
    u = r.x[:n]; assert r.x[n] > 1e-9, ('no angles', run)
    val = lambda u: lob(G@u + h).sum()
    for _ in range(200):
        t = G@u + h; g = -G.T@np.log(2*np.sin(t)); H = -G.T@(G/np.tan(t)[:, None]); step = np.linalg.solve(H - 1e-13*I, -g); s = 1.0
        while (G@(u + s*step) + h).min() <= 0 or val(u + s*step) < val(u) - 1e-12:
            s /= 2
            if s < 1e-14: break
        u = u + s*step
        if np.abs(step).max() < 1e-12: break
    return val(u), np.abs(g).max()
if __name__ == '__main__':
    if len(sys.argv) > 3: print(size([1])); sys.exit()
    D = json.load(open('table_60.json'))[part::parts]; worst = (0, None); slope = 0
    for d in D:
        v, g = size(d['run']); e = abs(v/2 - d['open']); slope = max(slope, g)
        if e > worst[0]: worst = (e, d['run'])
    print('part', part, len(D), 'runs; largest difference from the table', '%.1e' % worst[0], worst[1], '; slope left %.0e' % slope)
