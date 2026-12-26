"""All paths together on a history that closes on itself.  There the lengths are fixed and have an angle beside, so that the shares 1/(1 + e^length) are complex; each path is counted once for each round.
Bowditch 1997: over a round that keeps the order of the two records (an even number of exchanges) the sum is nothing, and one side of the track alone gives one over the shape of the end.
Here: the same made again, and what is left after ONE round of a history that closes with the two exchanged.
A history is given by its choices in one round, c; the next round has the two exchanged, c'. The end's shape is made from the motions themselves: the shift of the loop round both, over the shift that c c' makes at the hole.   python3 closed_rounds.py"""
import cmath
import numpy as np
exchanged = lambda c: ''.join('R' if x == 'L' else 'L' for x in c)
class TooMany(Exception): pass
def share(t):
    """1/(1 + e^length), t = 2 cosh(length/2), the length with a positive real part"""
    r = cmath.sqrt(t*t - 4); e = (t + r)/2; e = e if abs(e) > 1 else (t - r)/2; return 1/(1 + e*e)
def between(x, y, w, eps, n):
    """the shares of all paths strictly between two neighbours u and v: x = t(u), y = t(v), w = t(u v^-1); t(uv) = x y - w"""
    todo = [(x, y, w)]; s = 0
    while todo:
        x, y, w = todo.pop(); z = x*y - w; h = share(z); s += h; n[0] += 1
        if n[0] > 40000: raise TooMany
        if abs(h) > eps: todo += [(x, z, y), (z, y, x)]
    return s
def go(word, t, eps=1e-9):
    """along the history: at each choice the path uv is new; the track goes on between u and uv (L) or uv and v (R), and the other side hangs off. (sum on the one side, on the other)"""
    x, y, w = t; left = right = 0; n = [0]
    for c in word:
        z = x*y - w; h = share(z)
        if c == 'L': right += h + between(z, y, x, eps, n); x, y, w = x, z, y
        else: left += h + between(x, z, y, eps, n); x, y, w = z, y, x
    return left, right
def step(word, t):
    x, y, w = t
    for c in word: z = x*y - w; x, y, w = (x, z, y) if c == 'L' else (z, y, x)
    return x, y, w
BEGIN = {'L': (1.5+0.87j, 1.5-0.87j, 1.5+0.87j), 'LL': (1.55+0.64j, 1.55-0.64j, 1.41+1.41j), 'LLL': (1.62+0.44j, 1.62-0.44j, 1.41+1.70j), 'LRR': (1.62+0.44j, 1.41-1.70j, 1.41-1.70j), 'LLLL': (1.69+0.29j, 1.69-0.29j, 1.47+1.84j)}
def kept(word, t):
    """the triple x^2 + y^2 + w^2 = xyw that the word keeps, by going down from a rough beginning: four equations for three numbers"""
    t = np.array(t); F = lambda t: np.array([p - q for p, q in zip(step(word, t), t)] + [t[0]**2 + t[1]**2 + t[2]**2 - t[0]*t[1]*t[2]])
    for _ in range(50):
        f = F(t); J = np.array([(F(t + e) - F(t - e))/2e-6 for e in np.eye(3)*1e-6]).T; d = np.linalg.lstsq(J, -f, rcond=None)[0]; t = t + d
        if abs(d).max() < 1e-13: break
    assert abs(F(t)).max() < 1e-9, word; return tuple(map(complex, t))
def end(word, t):
    """the shape of the end: the motion C with C u C^-1 = u' and C v C^-1 = v' after the word, is a shift at the hole, and so is the loop round u and v: the second over the first"""
    x, y, w = t; z = x*y - w; A = np.array([[x - y/z, x/z**2], [x, y/z]]); B = np.array([[y - x/z, -y/z**2], [-y, x/z]]); I = np.linalg.inv; u, v = A, B; K = A @ B @ I(A) @ I(B)
    for c in word: u, v = (u, v @ u) if c == 'L' else (u @ v, v)
    rows = [np.kron(np.eye(2), M.T) - np.kron(N, np.eye(2)) for M, N in ((A, u), (B, v))]; C = np.linalg.svd(np.concatenate(rows))[2][-1].conj().reshape(2, 2); C = C/np.sqrt(np.linalg.det(C))
    assert abs(C[1, 0]) < 1e-6 and abs(abs(C[0, 0]) - 1) < 1e-6 and abs(K[1, 0]) < 1e-6; return (K[0, 1]/K[1, 1])/(C[0, 1]/C[1, 1])
def one(c):
    """for the choices c of one round: what is left after one round, after two, one side alone after two, and the end's shape"""
    w = c + exchanged(c); t = kept(w, BEGIN[c]); (l1, r1), (l2, r2) = go(c, t), go(w, t); return l1 + r1, l2 + r2, l2, end(w, t)
def main():
    for c in BEGIN:
        s1, s2, side, s = one(c); print('%-5s after one round %.6f of i, real part below 1e-6: %s ; after two, below 1e-6: %s ; one side alone %.6f, the shape of the end %.6f, the one times the other %.6f' % (c, abs(s1.imag), abs(s1.real) < 1e-6, abs(s2) < 1e-6, abs(side), abs(s), abs(side*s)))
    print('the tick: 1/(2 sqrt 3) = %.6f and 2 sqrt 3 = %.6f' % (1/(2*3**0.5), 2*3**0.5))
if __name__ == '__main__': main()
