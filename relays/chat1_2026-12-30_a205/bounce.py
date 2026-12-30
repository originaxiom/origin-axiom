"""A205, after remake.py (post hoc, asked by its output): from an instant when the size stands still, a room with a
constant cost of empty space that then grows for ever froze with nothing crossed, 48 times of 48. Tried harder: rooms as
uneven as they come, 1500 that grow. Printed: the largest sqrt(a)/(sqrt(b)+sqrt(c)) at rest and on the way (1 is the edge)."""
import re, numpy as np
src = open('remake.py').read() if False else None
import os, sys
here = os.path.dirname(os.path.abspath(__file__)); code = open(os.path.join(here, 'remake.py')).read()
i = code.index('rng = '); j = code.index('tot = bad0'); pre = 'import numpy as np, sympy as sp\nfrom scipy.integrate import solve_ivp\n'
k = "s = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]\n"
exec(pre+k+code[i:j])
rng = np.random.default_rng(4242)
def edge(L): q = np.sort(np.sqrt(L/L.max(axis=0)), axis=0); return q[2]/(q[0]+q[1])
grew = fell = 0; rest = []; way = []
while grew < 1500 and grew+fell < 30000:
    lam = float(np.exp(rng.uniform(-3, 3))); y = still(lam, float(rng.choice([.3, .8, 1.5, 2.5])))
    r = run(y, lam); e = r.y[:, -1]
    if e[3:].sum() > 0 and e[:3].min() > 4.5:
        grew += 1; E = edge(np.exp(r.y[:3])); rest.append(E[-1]); way.append(E.max())
    else: fell += 1
rest = np.array(rest); way = np.array(way)
print(f'ways that grew for ever {grew}, that fell in {fell}')
print(f'largest at rest {rest.max():.3f}, past the edge at rest: {(rest > 1).sum()}; largest on the way {way.max():.3f}, past the edge on the way: {(way > 1).sum()}')
