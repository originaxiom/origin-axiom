"""B2149, the theorem's bones, by main, with moves and turns drawn by lot (exact statements, tried in numbers).
A displacement z is what the two records a and b do: z(uv) = z(u) + c(u) R(u) z(v), eight numbers.  A run acts on them, and with the turn T after it.
1. each add and each exchange has the determinant 1 on the eight;  2. the trace of the run is a sum over the places where a stands in f(a) and b in f(b);
3. an odd motion of the saddle that leaves no place where it is, is a shift by l with a mirror, and has the trace 2 cosh l; one that leaves a place has a trace from -2 to 2;  4. there are t places.   python3 what_the_run_does.py"""
import numpy as np
rng = np.random.default_rng(11); I4, O = np.eye(4), np.zeros((4, 4)); eta = np.diag([1., -1, -1, -1])
P = [np.array(m, complex) for m in ([[1, 0], [0, 1]], [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
def lorentz(g): h = g.conj().T; return np.array([[np.trace(P[i]@g@P[j]@h).real/2 for j in range(4)] for i in range(4)])
def lot(): g = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)); return lorentz(g/np.sqrt(np.linalg.det(g)))
def act(moves, A, B):
    """(images of a and b as words; the eight by eight table of z -> (z(f(a)), z(f(b))); A and B carry the phase)"""
    w = {'a': 'a', 'b': 'b'}
    for m in moves: w = {'a': w['a'], 'b': w['b'] + w['a']} if m == 'L' else {'a': w['b'], 'b': w['a']}
    rows = []
    for g in 'ab':
        pre, row = I4.astype(complex), np.zeros((4, 8), complex)
        for c in w[g]: i = 'ab'.index(c); row[:, 4*i:4*i + 4] += pre; pre = pre@(A, B)[i]
        rows.append(row)
    return w, np.vstack(rows)
ok = lambda b: 'good' if b else 'WRONG'
def main():
    d = []
    for _ in range(20): A, B = (np.exp(2j*np.pi*rng.random())*lot() for _ in range(2)); d += [abs(np.linalg.det(act(m, A, B)[1]) - 1) for m in ('L', 'E')]
    print('1 determinant 1 on the eight, for an add and for an exchange, 40 by lot:', ok(max(d) < 1e-6))
    far = 0
    for moves in ('LLLELLLELLLE', 'LELELELLELL', 'LLELLELLLE'):
        A, B = (np.exp(2j*np.pi*rng.random())*lot() for _ in range(2)); T = lot()@np.diag([1, -1, -1, -1]); w, M = act(moves, A, B); s, n = 0, 0
        for g in 'ab':
            pre = I4.astype(complex)
            for c in w[g]:
                if c == g: s += np.trace(T@pre); n += 1
                pre = pre@(A if c == 'a' else B)
        whole = np.trace(np.kron(np.eye(2), T)@M); far = max(far, abs(whole - s)/abs(whole)); t = (1, 0, 0, 1)
        for m in moves: a, b, c, e = t; t = (a, b, c + a, e + b) if m == 'L' else (c, e, a, b)
        assert n == t[0] + t[3]
    print('2 trace of the run with the turn = the sum over the places, and there are t of them:', ok(far < 1e-9))
    good, still, gone, least = True, 0, 0, 9.
    for _ in range(4000):
        g = lot()@np.diag([1, -1, -1, -1]); s = np.trace(g); u, e, v = np.linalg.svd(g - I4); q = v[-1]
        stays = e[-1] < 1e-9*max(1, e[0]) and q@eta@q > 1e-9                       # a direction of time that is left alone: a place that stands still
        if stays: still += 1; good &= -2 - 1e-9 <= s <= 2 + 1e-9
        else: gone += 1; top = max(abs(np.linalg.eigvals(g))); good &= abs(s - (top + 1/top)) < 1e-6*s and s > 2; least = min(least, s)
    print('3 four thousand odd motions by lot: %d leave a place where it is, and have a trace from -2 to 2; %d leave none, and have 2 cosh l, the least met %.2f:' % (still, gone, least), ok(good))
if __name__ == '__main__': main()
