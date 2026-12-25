"""Hostile reading of K10, points 3 and 5.  A, B and the angle of each history go in to six places (the second program's numbers, 1200 plane waves; for the four histories that it had not done it was run by
the reader).  Everything after that is by a closed formula of the reader's own, tested against eigenvalues.
Where c on the circle, k(t), is stationary, and only there, a direction returns itself: y0/r = s + sqrt(s^2 + 1/4), s = 3 sqrt3 k/4.  Its three strengths (as the draft norms them) are
   sqrt3 y0,   |3 y0^2 - 1| / (sqrt3 y0),   |-y0/sqrt3 + r (k'' + 3 k)|.          The second is v's own, C(v, v, v).      python3 strengths.py"""
import numpy as np
S3 = 3**.5; TOP = 1/(3*6**.5)
LIST = [('LFLFLF', .121059, 0, 0), ('LLFLFLF', .108058, .025972, 0), ('LLFFFFF', .050209, .083721, 0), ('LLLLFLFLF', .090742, .055275, 0), ('LFFLFFF', .025405, .114067, np.pi), ('LLFLLFLF', .092875, .060064, np.pi),
        ('LFLLFFFF', .100805, .032197, 1.295517), ('LFLFLFFF', .092230, .035623, np.pi), ('LFFFFFFF', .045000, .044928, 0)]
def stationary(A, B, d):
    """k = Re(A e^{i(3t + d)} + B e^{it}), the angles where it stands still"""
    p = np.array([3j*A*np.exp(1j*d), 0, 1j*B, 0, -1j*B, 0, -3j*A*np.exp(-1j*d)]); p = p[np.argmax(np.abs(p) > 1e-14):]; z = np.roots(p); return np.angle(z[np.abs(np.abs(z) - 1) < 1e-7])
def directions(A, B, d):
    out = []
    for t in stationary(A, B, d):
        k = A*np.cos(3*t + d) + B*np.cos(t); k2 = -9*A*np.cos(3*t + d) - B*np.cos(t); s = 3*S3*k/4; q = s + np.sqrt(s*s + .25); r = 1/np.sqrt(1 + q*q); y = q*r
        out.append((y, t, S3*y, abs(3*y*y - 1)/(S3*y), abs(-y/S3 + r*(k2 + 3*k)), k))
    return out
def by_eigenvalues(A, B, d, y, t):
    """the same strengths from the matrix C(v, ., .) itself"""
    a, b, c = y, *(np.sqrt(1 - y*y)*np.array([np.cos(t), np.sin(t)])); C = lambda v: v[0]**3/(3*S3) - v[0]*(v[1]**2 + v[2]**2)/(2*S3) + A*(np.cos(d)*(v[1]**3 - 3*v[1]*v[2]**2) - np.sin(d)*(3*v[1]**2*v[2] - v[2]**3)) + B*v[1]*(v[1]**2 + v[2]**2)
    e, v = np.eye(3), np.array([a, b, c]); pol = lambda x, y, z: C(x + y + z) - C(x + y) - C(y + z) - C(x + z) + C(x) + C(y) + C(z)
    M = np.array([[pol(v, i, j) for j in e] for i in e]); w = pol(v, v, np.eye(3)[0]), pol(v, v, np.eye(3)[1]), pol(v, v, np.eye(3)[2]); assert np.linalg.norm(np.cross(w, v)) < 1e-6; return np.sort(np.abs(np.linalg.eigvalsh(M)))[::-1]
def count(forms):
    """shares: forms with six directions beside g; directions with a ratio above 10 and 100; forms with one such"""
    six, r10, r100, n, f10, f100 = 0, 0, 0, 0, 0, 0
    for f in forms:
        q = np.array([max(o[2:5])/max(min(o[2:5]), 1e-12) for o in directions(*f)]); six += len(q) == 6; r10 += (q > 10).sum(); r100 += (q > 100).sum(); n += len(q); f10 += (q > 10).any(); f100 += (q > 100).any()
    N = len(forms); return 100*six/N, 100*r10/n, 100*r100/n, 100*f10/N, 100*f100/N
if __name__ == '__main__':
    print('1. Nine shapes (a run and its reverse are one), the directions beside g: y0, strengths, ratio of the largest to the least'); worst = 0; close = 9; big = [0, 0, 0]; orb = [0, 0, 0]
    for run, A, B, d in LIST:
        D = sorted(directions(A, B, d), key=lambda o: -o[0]); seen = []; print('  %-10s' % run, end='')
        for y, t, s1, s2, s3, k in D:
            s = sorted((s1, s2, s3))[::-1]; worst = max(worst, np.abs(np.array(s) - by_eigenvalues(A, B, d, y, t)).max()); close = min(close, (s[0] - s[1])/s[0], (s[1] - s[2])/s[1]); q = s[0]/s[2]; new = all(abs(y - x) > 1e-5 for x in seen); seen.append(y)
            for i, x in enumerate((1, 10, 100)): big[i] += q > x; orb[i] += (q > x) and new
            if new: print(' | %.3f: %.3f %.3f %.3f, %.0f' % (y, *s, q) if q >= 10 else ' | %.3f: %.3f %.3f %.3f, %.1f' % (y, *s, q), end='')
        print(' | greatest c over 1/(3 sqrt6): %.2f' % (max(o[5] for o in D)/TOP))
    print('  formula against eigenvalues: the same to 1e-6: %s.  The least gap between two of the three, as a part of the larger: %.3f' % (worst < 1e-6, close))
    print('  directions: %d, above ten %d, above a hundred %d;  mirror pairs taken as one: %d, %d, %d' % (*big, *orb))
    print('2. The strength that v has with itself is 0 just where a stationary value of c is 1/(3 sqrt6) = %.4f, the number of three ticks.' % TOP)
    R = np.random.default_rng(7); n = 4000; U = lambda m: R.uniform(0, m, n); half = lambda: R.choice([0., np.pi], n); full = lambda: R.uniform(0, 2*np.pi, n); As, Bs = np.array([f[1] for f in LIST]), np.array([f[2] for f in LIST]); g = lambda s: np.abs(R.normal(0, s, n) + 1j*R.normal(0, s, n))
    print('3. Drawn by chance, %d forms each, in percent' % n); print('   %-62s six directions | directions above 10, 100 | forms with one above 10, 100' % 'how drawn')
    for name, f in (('the draft\'s: A, B even up to 0.125, angle 0 or half a turn', (U(.125), U(.125), half())), ('the draft\'s: any angle', (U(.125), U(.125), full())), ('A, B even up to 0.25', (U(.25), U(.25), full())), ('A, B even up to 0.06', (U(.06), U(.06), full())),
                    ('A, B as sizes of random arrows, 0.06 a side', (g(.06), g(.06), full())), ('A of one history with B of another, 0 or half a turn', (R.choice(As, n), R.choice(Bs[1:], n), half()))):
        print('   %-62s %3.0f            | %3.0f, %4.1f                | %3.0f, %4.1f' % (name, *count(list(zip(*f)))))
    h = count([f[1:] for f in LIST]); print('   %-62s %3.0f            | %3.0f, %4.1f                | %3.0f, %4.1f' % ('the nine shapes', *h))
    from math import comb
    for p in (.05, .08, .10): print('   two or more of nine by chance, if one has it in %2.0f of a hundred: %.0f in a hundred' % (100*p, 100*(1 - sum(comb(9, k)*p**k*(1 - p)**(9 - k) for k in (0, 1)))))
    for p in (.66, .70, .84): print('   all nine with one above ten by chance, if a form has one in %2.0f of a hundred: %.0f in a hundred' % (100*p, 100*p**9))
