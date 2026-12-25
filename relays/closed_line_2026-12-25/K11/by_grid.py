"""K11, the same bound by another way: no search but a grid over all directions of the scalar's value. Real: 0.3 degrees apart over half the sphere. Complex: v = p cos s + i q sin s with p and q real,
of norm 1 and square to each other (every complex v is that up to a phase), on a coarse grid with two finer ones about its best place. Strengths from the closed formula of a matrix three by three, by eigenvalues of M M*. No data."""
import sys
import numpy as np
from forced import rows, tensor
def ratio(T, v):
    M = np.einsum('nk,kab->nab', v, T); e = np.linalg.eigvalsh(M @ M.conj().transpose(0, 2, 1)); return np.sqrt(np.abs(e[:, 1])/e[:, 2])
def real(T):
    th = np.arange(0, 90.01, .3)*np.pi/180; ph = np.arange(0, 360, .3)*np.pi/180; a, b = [x.ravel() for x in np.meshgrid(th, ph)]; return ratio(T, np.stack([np.cos(a), np.sin(a)*np.cos(b), np.sin(a)*np.sin(b)], 1)).min()
def point(a, b, c, s):
    p = np.stack([np.cos(a), np.sin(a)*np.cos(b), np.sin(a)*np.sin(b)], 1); u = np.stack([-np.sin(a), np.cos(a)*np.cos(b), np.cos(a)*np.sin(b)], 1); w = np.cross(p, u)
    return p*np.cos(s)[:, None] + 1j*(u*np.cos(c)[:, None] + w*np.sin(c)[:, None])*np.sin(s)[:, None]
def cplx(T):
    axes = [np.linspace(0, np.pi/2, 19), np.linspace(0, 2*np.pi, 73), np.linspace(0, np.pi, 37), np.linspace(0, np.pi/4, 10)]; step = [x[1] - x[0] for x in axes]; g = [x.ravel() for x in np.meshgrid(*axes)]
    r = np.concatenate([ratio(T, point(*[x[i:i + 60000] for x in g])) for i in range(0, len(g[0]), 60000)]); best = [(r[i], [x[i] for x in g]) for i in np.argsort(r)[:6]]
    for k in range(5):
        new = []
        for _, c in best:
            h = [x.ravel() for x in np.meshgrid(*[np.linspace(c[j] - step[j], c[j] + step[j], 9) for j in range(4)])]; r = ratio(T, point(*h)); i = r.argmin(); new.append((r[i], [x[i] for x in h]))
        best = new; step = [x/3.5 for x in step]
    return min(b[0] for b in best)
WANT = {'three ticks': (.5, .5), 'FFFFF': (.5, .25), 'LFLFLF': (.5, .474), 'LLFLFLF': (.411, .411), 'LLFFFFF': (.191, .191), 'LLLLFLFLF': (.314, .314), 'LFFLFFF': (.147, .131), 'LLFLLFLF': (.378, .377), 'LLFLFFFF': (.395, .395), 'FFFFFFF': (.5, .25), 'LFLFLFFF': (.426, .4), 'LFFFFFFF': (.302, .276)}
ok = True
for name, a, b, d in rows:
    if len(sys.argv) > 1 and name not in sys.argv[1:]: continue
    T = tensor(a, b, -d); x, y = real(T), cplx(T); w = WANT[name]; good = -.002 < x - w[0] < .006 and -.002 < y - w[1] < .006; ok &= good; print('  %-12s real %.3f   complex %.3f   within the grid of the search: %s' % (name, x, y, 'yes' if good else 'NO'), flush=True)
sys.exit(0 if ok else 1)
