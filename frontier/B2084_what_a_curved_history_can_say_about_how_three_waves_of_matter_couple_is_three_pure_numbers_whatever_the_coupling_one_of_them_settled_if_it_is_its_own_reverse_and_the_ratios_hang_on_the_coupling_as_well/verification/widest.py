"""B2084, section 4a: how small can the middle strength be beside the greatest, over all values v of the scalar, real or complex, with the volume's coupling?  The strengths are the singular values of N''(v), linear in
v.  Many starts, a simplex search on the ratio; the v where the least is found is printed, so that it can be tried again.  Main's own, after the closed line's K11.  Floating point, under a minute.   python3 widest.py"""
import numpy as np
import returning as rt
R = np.random.default_rng(7)
def forms(a, b, g): return np.array([rt.matrix(e, a, b, g) for e in np.eye(3)])
def ratio(C, v): s = np.linalg.svd(np.tensordot(v, C, 1), compute_uv=False); return s[1]/s[0], s[2]/s[0]
def least(C, cplx, starts):
    f = (lambda p: ratio(C, p[:3] + 1j*p[3:])[0]) if cplx else (lambda p: ratio(C, p)[0]); best = (9, None)
    from scipy.optimize import minimize
    for _ in range(starts):
        r = minimize(f, R.normal(size=6 if cplx else 3), method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-10, maxiter=1500)); best = min(best, (r.fun, tuple(r.x)), key=lambda t: t[0])
    p = np.array(best[1]); v = p[:3] + 1j*p[3:] if cplx else p; v = v/np.linalg.norm(v); return ratio(C, v)[0], v
def line(run, C):
    out = ['%-12s' % run]
    for c, n in ((0, 10), (1, 14)): m, v = least(C, c, n); out.append('%.4f at %s' % (m, ' '.join(('%+.4f%+.4fi' % (z.real, z.imag)) if c else '%+.4f' % z for z in v)))
    return ' | '.join(out)
if __name__ == '__main__':
    print('shape, the least middle strength beside the greatest for a real v and where, and for a complex v and where'); print(line('three ticks', forms(1/(3*6**.5), 0, 0)))
    for run, (a, b, g) in rt.table().items():
        if run != 'FFFFLFLL': print(line(run, forms(a, b, g)), flush=True)
