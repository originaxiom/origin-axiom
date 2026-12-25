"""K10: the lines the page rests on, for five histories at order 14 (about a minute; needs SnapPy). Floating point, tested against bounds. No data.
With any argument the determinant is replaced by the permanent, a planted error that must be caught."""
import sys
import numpy as np
import coupling as K
from two_waves import Space
if len(sys.argv) > 1:
    def form(H, dV):
        per = lambda M: sum(M[:, 0, i]*M[:, 1, j]*M[:, 2, k] for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (1, 0, 2), (2, 1, 0))); d = lambda a, b: np.sqrt(dV.sum())*(dV @ per(a*H[..., 0] + b*H[..., 1])); p, q, r, s = d(1, 0), d(0, 1), d(1, 1), d(1, -1); return np.array([p, (r - s)/2 - q, (r + s)/2 - p, q])
    K.form = form
WANT = {'FFFFF': (0, 0, None), 'LFLFLF': (.1211, 0, None), 'LLFFFFF': (.0502, .0837, 'mirror'), 'LFFLFFF': (.0254, .1141, 'mirror'), 'LLFLFFFF': (.1008, .0323, 'none')}
ok = True
for run, (a, b, sym) in WANT.items():
    sp = Space(run, tries=25); H, dV, low = K.waves(sp, 14, 6, 10); A, B = K.parts(K.form(H, dV)); ang = abs(np.angle(A*np.conj(B)**3)) if sym else None
    good = low[1] < low[2]/20 and abs(abs(A) - a) < 5e-4 and abs(abs(B) - b) < 5e-4 and (sym is None or (min(ang, np.pi - ang) < .02) == (sym == 'mirror')); ok &= bool(good)
    n2 = np.einsum('n,nija,nijb->ab', dV, H, H); tr = np.abs(np.einsum('niia->na', H)).max()
    print('DECISIVE: %-9s two waves and no third near; A within 0.0005 of %.4f and B of %.4f%s; no trace below 1e-6: %s; as stated: %s' % (run, a, b, '' if sym is None else ', a mirror' if sym == 'mirror' else ', no mirror', bool(tr < 1e-6), bool(good)), flush=True); ok &= bool(tr < 1e-6 and np.abs(n2 - np.eye(2)).max() < 1e-9)
def strengths(c, v): g, h = K.grad_hess(np.array(c, float), np.array(v, float)); lam = g @ v; assert np.abs(g - lam*np.array(v)).max() < 1e-9; return np.sort(np.abs(np.linalg.eigvalsh(h)))[::-1]
r = K.np.random.default_rng(0); s = [strengths(r.normal(size=4), [1, 0, 0]) for _ in range(20)]; one = all(np.allclose(x/x[2], [2, 1, 1]) for x in s); y = np.sqrt(.2); q = [strengths([0]*4, [y, np.sqrt(.8)*np.cos(t), np.sqrt(.8)*np.sin(t)]) for t in (0, 1, 2)]; three = all(np.allclose(x/x[2], [3, 2, 1]) for x in q)
xyz = [2**-.5/3**.5*k for k in (1/3, 0, -1, 0)]; t = K.returning(np.array(xyz)); print('DECISIVE: along g the strengths are 2 : 1 : 1 whatever the form c: %s; where c = 0 they are 3 : 2 : 1 on a ring: %s; for the form x y z of three ticks there are %d returning directions, one 2 : 1 : 1 kind and one 1 : 1 : 0 kind: %s' % (one, three, len(t), all(np.allclose(o[1]/o[1][0], [1, .5, .5]) or np.allclose(o[1]/o[1][0], [1, 1, 0], atol=1e-6) for o in t)))
ok &= one and three; print('DECISIVE: all as stated: %s' % ('yes' if ok else 'NO')); sys.exit(0 if ok else 1)
