"""A history whose hole is closed, along the turn done twice or in another way.  l: the loop round both records, with the length L (it has an angle beside: a complex number).
N: how far the motion of two rounds goes along l.  Closed as this line closes: two rounds are nothing, n N = 2 pi i, with n the order of the axis.  Closed otherwise: two rounds and k times l together are nothing, N + k L = 2 pi i.
What do the paths of one side add up to, each with log((e^(L/2) + e^p)/(e^(-L/2) + e^p)), p its length?  N, both times (known: Tan, Wong and Zhang).  So on the first closing a part of a turn, and on the others something with a real part.
The other closings are there only for a history that keeps the order of the two records: one round of c c'.  An exchange turns l round, and then T T = l^-k gives l^(2k) = 1.   python3 other_closings.py"""
import cmath
from math import pi
import numpy as np
import closed_rounds as c
def big(x): s = x*x - 2; r = cmath.sqrt(s*s - 4); return max((s + r)/2, (s - r)/2, key=abs)                                              # e to the length of the path with trace x
def motions(t):
    x, y, w = t; lam = (x + cmath.sqrt(x*x - 4))/2; z = x*y - w; p = (z - y/lam)/(lam - 1/lam); q = y - p; return np.array([[lam, 0], [0, 1/lam]]), np.array([[p, 1], [p*q - 1, q]])
def at(word, L, t):
    """the traces that the two rounds keep if l has the length L, found from t on"""
    t = np.array(t, complex); F = lambda t: np.array([p - q for p, q in zip(c.step(word, t), t)] + [t[0]**2 + t[1]**2 + t[2]**2 - t[0]*t[1]*t[2] - 2 + 2*cmath.cosh(L/2)])
    for _ in range(60):
        f = F(t); J = np.array([(F(t + e) - F(t - e))/2e-6 for e in np.eye(3)*1e-6]).T; d = np.linalg.lstsq(J, -f, rcond=None)[0]; t = t + d
        if abs(d).max() < 1e-13: break
    assert abs(F(t)).max() < 1e-9; return t
def along(word, L, t):
    """N, up to full turns, from the motions themselves"""
    A, B = motions(t); I = np.linalg.inv; u, v = A, B; l = A @ B @ I(A) @ I(B)
    for ch in word: u, v = (u, v @ u) if ch == 'L' else (u @ v, v)
    C = np.linalg.svd(np.concatenate([np.kron(np.eye(2), M.T) - np.kron(N, np.eye(2)) for M, N in ((A, u), (B, v))]))[2][-1].conj().reshape(2, 2); C = C/np.sqrt(np.linalg.det(C)); ev, V = np.linalg.eig(l); i = int(np.argmin([abs(e + cmath.exp(L/2)) for e in ev]))
    return 2*cmath.log((I(V) @ C @ V)[i, i])
def sides(word, L, t, eps=1e-11):
    """what the paths of the one side of the track add up to, and those of the other"""
    a, b = cmath.exp(L/2), cmath.exp(-L/2); g = lambda x: (lambda e: cmath.log(1 + (a - b)/(b + e)))(big(x))
    def between(x, y, w):
        todo = [(x, y, w)]; s = 0
        while todo:
            x, y, w = todo.pop(); z = x*y - w; h = g(z); s += h
            if abs(h) > eps: todo += [(x, z, y), (z, y, x)]
        return s
    x, y, w = t; left = right = 0
    for ch in word:
        z = x*y - w; h = g(z)
        if ch == 'L': right += h + between(z, y, x); x, y, w = x, z, y
        else: left += h + between(x, z, y); x, y, w = z, y, x
    return left, right
turns = lambda z: z - 2j*pi*round((z/(2j*pi)).real)                                                                                       # without the full turns
def close(w, k, n=1):
    """the history of the choices w and w exchanged, closed: k = 0, two rounds n times are nothing; else two rounds and k times l.  (L, N, one side, the other)"""
    word = w + c.exchanged(w); t0 = c.kept(word, c.BEGIN[w]); s = c.end(word, t0)
    for sign in (1, -1):
        goal = 2j*pi/(k + sign/s) if k else 2j*pi*sign*s/n; t = t0; N = 0
        for j in range(1, 41):
            L = goal*j/40; t = at(word, L, t); M = along(word, L, t); N = M + 2j*pi*round(((N + (sign*goal/s)/40 - M)/(2j*pi)).real)
            if k == 0 and abs(N) > 2*pi/n: break                                                  # far enough
        for _ in range(40):
            f = n*N + k*L - 2j*pi*(1 if k else sign*np.sign((goal/s/(2j*pi)).real) or 1); e = 1e-5; M = along(word, L + e, at(word, L + e, t)); M += 2j*pi*round(((N - M)/(2j*pi)).real); d = -f/(n*(M - N)/e + k); d *= min(1, .2/max(abs(d), 1e-300)); was = N + (M - N)/e*d; L += d; t = at(word, L, t); N = along(word, L, t); N += 2j*pi*round(((was - N)/(2j*pi)).real)
            if abs(d) < 1e-11: break
        if abs(d) < 1e-9: return (L, N) + sides(word, L, t)
if __name__ == '__main__':
    show = lambda z: '%.6f%+.6f i' % (z.real + 0.0, z.imag + 0.0)
    for w, k, n in (('LL', 0, 3), ('LLL', 0, 3), ('L', 0, 4), ('LL', 3, 1), ('LL', 4, 1), ('LL', 5, 1), ('LLL', 3, 1), ('LLL', 4, 1), ('LLL', 5, 1), ('LLLL', 4, 1)):
        try: r = close(w, k, n)
        except (AssertionError, KeyError, ValueError, OverflowError, np.linalg.LinAlgError) as e: print(w, k, n, type(e).__name__, e); continue
        if r is None: print(w, k, n, 'not found'); continue
        L, N, a, b = r; miss = min(abs(turns(a - N)), abs(turns(b - N)), abs(turns(a + N)), abs(turns(b + N)))
        print('%-5s %-34s : l has the length %s ; one side of all paths %s ; the way along l without full turns %s ; they differ by less than 1e-7: %s' % (w, 'two rounds %d times are nothing' % n if k == 0 else 'two rounds and %d times l are nothing' % k, show(L), show(turns(a)), show(turns(N)), miss < 1e-7), flush=True)
