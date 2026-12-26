"""Which disturbance is it that comes back?  The shares that nine rings take in the tones of the rule, beside the known forms of the surface of all shapes, summed along the same rings.
    python3 along_the_rings.py m"""
import cmath, math, sys
import numpy as np
RINGS = ('llrlrr', 'lllrlrr', 'lllrrlr', 'llrlrrr', 'llrlrlrr', 'lllrlrrr', 'llllrlrr', 'lllrrlrr', 'llrrlrlr'); powers = lambda n, p: sum(d**p for d in range(1, n + 1) if n % d == 0)
FOUR = [1] + [240*powers(n, 3) for n in range(1, 24)]; SIX = [1] + [-504*powers(n, 5) for n in range(1, 24)]
def form(k, z):
    """the form of weight 2k, k = 6, 8, 10, with nothing at the hole: Ramanujan's of weight twelve, and that times the one of weight four, once and twice"""
    f = 1
    while True:
        z -= round(z.real)
        if abs(z) >= 1 - 1e-12: break
        f *= z**(-2*k); z = -1/z                                                # carried to where the series runs fast
    q = cmath.exp(2j*math.pi*z); e, s = (sum(a*q**n for n, a in enumerate(c)) for c in (FOUR, SIX)); return f*(e**3 - s*s)/1728*e**{6: 0, 8: 1, 10: 2}[k]
def along(k, w, n=400):
    """the form of weight 2k along the ring w: at each point it takes the direction of the way k times"""
    M = np.eye(2, dtype=object)
    for c in w: M = M.dot(np.array([[1, 1], [0, 1]] if c == 'l' else [[1, 0], [1, 1]], dtype=object))
    (a, b), (c, d) = M; t = a + d; r = math.sqrt(t*t - 4); x, y = (a - d + r)/(2*c), (a - d - r)/(2*c); size = 2*math.acosh(t/2); s = 0
    for j in range(n): u = 1j*math.exp(size*((j + .5)/n - .5)); s += form(k, (y + x*u)/(1 + u))*(u*(x - y)/(1 + u)**2)**k
    return s*size/n
def by_the_rule(m):
    import come_back as c
    f, B, st = at = c.fixed(m); w, V = c.tones(m, 6, vectors=True, at=at); return w, [np.array([v[c.z.places(r, m)].sum() for r in RINGS]) for v in V.T]
if __name__ == '__main__':
    m = int(sys.argv[1]); w, S = by_the_rule(m); print('%-34s' % '', ' '.join('%8s' % r for r in RINGS))
    for k in (6, 8, 10):
        I = np.array([along(k, r).imag for r in RINGS]); j = min((i for i in range(len(w)) if w[i] > 0), key=lambda i: abs(w[i] - 2/(k*(k - 1))))
        print('%-34s' % ('the form of weight %d, along it' % (2*k)), ' '.join('%8.4f' % x for x in I/I[0])); print('%-34s' % ('what comes back as %.4f' % w[j]), ' '.join('%8.4f' % x for x in S[j]/S[j][0]), flush=True)
