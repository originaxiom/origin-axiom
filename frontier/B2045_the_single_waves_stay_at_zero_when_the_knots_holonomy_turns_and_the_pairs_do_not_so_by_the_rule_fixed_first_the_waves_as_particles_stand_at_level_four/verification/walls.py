# Predicted walls: x where some part j of the bundle has a zero frequency at the cusp: tm_j + x in Z with sy*tl_j = 1/2 mod 1.
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fluxlib as FX
from fluxmat2 import bundle
D = FX.D
obs = {("2''", 15): (0.2, 0.3), ("2", 9): (0.1, 0.2), ("2''", 2): (0.1, 0.25), ("2'", 3): (0.04, 0.1), ("2", 0): (0.1567, 0.1767), ("1", 0): None}
for (f, i), seen in obs.items():
    if f == "1": Rr = {'a': np.eye(1), 'b': np.eye(1)}
    else: Rr, cut = bundle(f, i)
    Rr = {k: np.asarray(v, complex) for k, v in Rr.items()}; R2 = {**Rr, 'A': np.linalg.inv(Rr['a']), 'B': np.linalg.inv(Rr['b'])}
    Lm = D.value(D.LONG, R2); sy = int(np.sign(D.LSH.imag))
    _, V = np.linalg.eig(Rr['a'] + .314159*Lm); Vi = np.linalg.inv(V); tm, tl = (np.angle(np.diag(Vi@X@V))/(2*np.pi) for X in (Rr['a'], Lm))
    half = [j for j in range(len(tm)) if abs(((sy*tl[j] + .5) % 1)) < 1e-6 or abs(((sy*tl[j] + .5) % 1) - 1) < 1e-6]
    walls = sorted(set(round((-tm[j]) % 1, 6) for j in half))
    pos = [w for w in walls if w > 1e-9]; neg = [w - 1 for w in walls if w > 1e-9]
    print('%-3s x %2d: rank %2d | parts with longitude phase 1/2: %d | walls at x = %s | nearest above 0: %s | seen: protected to %s, gone by %s' % (
        f, i, len(tm), len(half), walls[:8], (min(pos) if pos else None), *(seen if seen else ('-', '-'))))
