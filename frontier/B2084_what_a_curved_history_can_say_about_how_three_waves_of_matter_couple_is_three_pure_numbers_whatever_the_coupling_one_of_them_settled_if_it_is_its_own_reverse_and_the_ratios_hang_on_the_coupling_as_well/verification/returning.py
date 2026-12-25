"""B2084, section 4: the three strengths for one coupling, the volume, and directions v of the giver that return themselves, C(v, v, .) along v.  From the numbers of the_volume_answers_out.txt.
Beside the size alone there is one direction for each angle t at which c(t) = Re(a e^(3 i t) + b e^(i t)) stands still, up to the sign of all of v (the closed line's reader); with k = c there and k'' its second
derivative the strengths are sqrt3 y0, |3 y0^2 - 1|/(sqrt3 y0) and |-y0/sqrt3 + r (k'' + 3 k)|.  Each is held against the matrix of second derivatives itself.  Floating point.     python3 returning.py"""
import pathlib, re
import numpy as np
S3 = 3**.5; HERE = pathlib.Path(__file__).resolve().parent
def table():
    """run -> (|a|, |b|, angle in parts of a circle) at the finer order"""
    T = {}
    for l in (HERE/'the_volume_answers_out.txt').read_text().splitlines():
        if ': volume' in l: run = l.split(':')[0]; continue
        m = re.search(r'\|a\| ([\d.]+) \| \|b\| ([\d.]+) \| angle (\S+)', l); a, b = (0.0 if float(v) < 1e-4 else float(v) for v in m.groups()[:2]); T[run] = (a, b, 0.0 if m[3] == '-' else float(m[3]))
    return T
def matrix(v, a, b, g):
    """second derivatives of N = x^3/(3 sqrt3) - x (y^2 + z^2)/(2 sqrt3) + Re(a w^3 + b w^2 w*) at v, a = |a| e^(2 pi i g), b real"""
    x, y, z = v; A = a*np.exp(2j*np.pi*g); w = y + 1j*z; ww, wc, cc = 6*A*w + 2*b*w.conjugate(), 2*b*w, 0*w                       # d/dw d/dw, d/dw d/dw*, d/dw* d/dw*
    yy, zz, yz = (ww + 2*wc + cc).real, (-ww + 2*wc - cc).real, (1j*(ww - cc)).real; return np.array([[2*x/S3, -y/S3, -z/S3], [-y/S3, -x/S3 + yy, yz], [-z/S3, yz, -x/S3 + zz]])
def returning(a, b, g):
    c = lambda t, d=0: (a*(3j)**d*np.exp(3j*t + 2j*np.pi*g) + b*(1j)**d*np.exp(1j*t)).real; t = np.linspace(0, 2*np.pi, 7201)[:-1] + 1e-4; f = c(t, 1); out = []
    for i in np.nonzero(f*np.roll(f, -1) < 0)[0]:
        lo, hi = t[i], t[i] + 2*np.pi/7200
        for _ in range(60): mid = (lo + hi)/2; lo, hi = (mid, hi) if c(lo, 1)*c(mid, 1) > 0 else (lo, mid)
        k, kk = c(lo), c(lo, 2); q = (3*S3*k + (27*k*k + 4)**.5)/4; r = 1/(1 + q*q)**.5; y0 = q*r                             # 2 q^2 - 3 sqrt3 k q - 1/2 = 0 for q = y0/r, the root above 0
        v = np.array([y0, r*np.cos(lo), r*np.sin(lo)]); s = sorted((S3*y0, abs(3*y0*y0 - 1)/(S3*y0), abs(-y0/S3 + r*(kk + 3*k))), reverse=True); M = matrix(v, a, b, g); e = np.linalg.eigvalsh(M)
        assert np.allclose(sorted(abs(e), reverse=True), s, atol=1e-9) and np.linalg.norm(np.cross(M @ v, v)) < 1e-9; out.append((y0, s, e.sum()))
    return sorted(out, key=lambda o: o[0])
def lines():
    yield 'three ticks (a = 1/(3 sqrt6), b = 0): ' + '; '.join('%.3f : %.3f : %.3f' % tuple(s) for _, s, _ in returning(1/(3*6**.5), 0, 0)) + '; and the size alone, 1.155 : 0.577 : 0.577'
    for run, (a, b, g) in table().items():
        if a == b == 0: yield '%-10s nothing of its own: the size alone, 2 : 1 : 1, and a ring, 3 : 2 : 1' % run; continue
        yield '%-10s' % run + '; '.join('%.3f : %.3f : %.3f' % tuple(s) for _, s, _ in returning(a, b, g))
if __name__ == '__main__': print('\n'.join(lines()))
