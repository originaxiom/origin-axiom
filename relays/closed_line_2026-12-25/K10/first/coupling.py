"""K10, first computation: the coupling of the three waves of matter with a direction on a closed hyperbolic history with no axis, three rods-changes at a time.
The two bendings are found by main's program of B2080 (two_waves.py and how_many.py beside this file are copies of it). New here: the form
c(y) = sqrt(V) x the integral of det(y1 h1 + y2 h2), the h of norm 1 and square to each other; its parts A (goes round three times) and B (once), which do not hang on the
choice of h1, h2; the whole form C = y0^3/(3 sqrt3) - y0 r^2/(2 sqrt3) + c; and its directions that return themselves, with the three strengths there.
    python3 coupling.py RUN L [points across] [points along]          floating point; no data"""
import warnings; warnings.filterwarnings('ignore')
import json, sys, time
import numpy as np
from two_waves import Space, solve, points, tensor, up
def waves(sp, L, across, along):
    scale, s, N, nc, shape = solve(sp, L); keep = np.array([l >= 2 for l in range(L + 1) for m in range(-l, l + 1)]); u, q, _ = np.linalg.svd(np.where(keep[:, None], N[:6, :nc].T, 0), full_matrices=False)
    U, dV = points(sp, across, along); H = np.concatenate([tensor(L, scale, u[:, :2], up(U[k:k + 1500])) for k in range(0, len(U), 1500)])
    ev, ew = np.linalg.eigh(np.einsum('n,nija,nijb->ab', dV, H, H)); return H @ (ew/np.sqrt(ev)), dV, s[4:8]
def form(H, dV):
    """coefficients of y1^3, y1^2 y2, y1 y2^2, y2^3 in sqrt(V) int det(y1 h1 + y2 h2)"""
    rV = np.sqrt(dV.sum()); d = lambda a, b: rV*(dV @ np.linalg.det(a*H[..., 0] + b*H[..., 1])); p, q, r, s = d(1, 0), d(0, 1), d(1, 1), d(1, -1)
    return np.array([p, (r - s)/2 - q, (r + s)/2 - p, q])
def parts(c):
    """c(cos t, sin t) = Re(A e^(-3it) + B e^(-it)): sizes of A and B, and the angle that is left when the axes are turned"""
    t = 2*np.pi*np.arange(16)/16; v = c[0]*np.cos(t)**3 + c[1]*np.cos(t)**2*np.sin(t) + c[2]*np.cos(t)*np.sin(t)**2 + c[3]*np.sin(t)**3; f = np.fft.fft(v)/16*2
    return f[3], f[1]
S3 = np.sqrt(3)
def grad_hess(c, y):
    y0, a, b = y; g = np.array([y0*y0/S3 - (a*a + b*b)/(2*S3), -y0*a/S3 + 3*c[0]*a*a + 2*c[1]*a*b + c[2]*b*b, -y0*b/S3 + c[1]*a*a + 2*c[2]*a*b + 3*c[3]*b*b])
    m01, m02 = -a/S3, -b/S3; return g, np.array([[2*y0/S3, m01, m02], [m01, -y0/S3 + 6*c[0]*a + 2*c[1]*b, 2*c[1]*a + 2*c[2]*b], [m02, 2*c[1]*a + 2*c[2]*b, -y0/S3 + 2*c[2]*a + 6*c[3]*b]])
def returning(c):
    """unit directions v with C(v, v, .) along v, up to sign, by Newton from many starts; with the strengths: the sizes of the three numbers of C(v, ., .)"""
    out = []
    for z in np.linspace(0, 1, 13):
        for t in 2*np.pi*(np.arange(36) + .37)/36:
            y = np.array([z, np.sqrt(1 - z*z)*np.cos(t), np.sqrt(1 - z*z)*np.sin(t)]); lam = grad_hess(c, y)[0] @ y
            for _ in range(60):
                g, h = grad_hess(c, y); F = np.append(g - lam*y, (1 - y @ y)/2); J = np.zeros((4, 4)); J[:3, :3] = h - lam*np.eye(3); J[:3, 3] = -y; J[3, :3] = -y
                step = np.linalg.lstsq(J, -F, rcond=1e-10)[0]; y = y + step[:3]; lam += step[3]
                if np.abs(step).max() < 1e-13: break
            g, h = grad_hess(c, y)
            if np.abs(g - lam*y).max() > 1e-10 or abs(y @ y - 1) > 1e-10: continue
            if y[0] < -1e-9 or (abs(y[0]) <= 1e-9 and (y[1] < -1e-9 or (abs(y[1]) <= 1e-9 and y[2] < 0))): y = -y; h = -h
            if all(np.abs(y - o[0]).max() > 1e-6 for o in out): out.append((y, np.sort(np.abs(np.linalg.eigvalsh(h)))[::-1]))
    return sorted(out, key=lambda o: -o[0][0])
if __name__ == '__main__':
    t0 = time.time(); run, L = sys.argv[1], int(sys.argv[2]); grid = tuple(map(int, sys.argv[3:5])) or (8, 14); sp = Space(run); H, dV, low = waves(sp, L, *grid); c = form(H, dV); A, B = parts(c)
    row = dict(run=run, L=L, V=sp.V, low=[float(x) for x in low], c=c.tolist(), A=abs(A), B=abs(B), angle=float(np.angle(A*np.conj(B)**3)) if min(abs(A), abs(B)) > 1e-4 else None, trace=float(np.abs(np.einsum('niia->na', H)).max()))
    d = returning(c) if max(abs(A), abs(B)) > 1e-4 else None; row['directions'] = None if d is None else [dict(v=o[0].tolist(), s=o[1].tolist()) for o in d]
    print('%-10s L %d V %.4f  waves %.0e %.0e | next %.0e  A %.6f  B %.6f  angle %s   (%.0f s)' % (run, L, sp.V, *low[:3], abs(A), abs(B), '%.4f' % row['angle'] if row['angle'] is not None else '-', time.time() - t0))
    for o in d or []: print('     v = (%.4f; %.4f, %.4f)   strengths %s   %s' % (*o[0], ' '.join('%.5f' % x for x in o[1]), ' : '.join('%.3f' % (x/max(o[1][-1], 1e-12)) if o[1][-1] > 1e-7 else ('%.3f' % (x/o[1][1])) for x in o[1])))
    if len(sys.argv) > 5: json.dump(row, open(sys.argv[5], 'w'))
