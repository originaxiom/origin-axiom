"""The hand of a natural field on a closed odd history without an axis. A field here has numbers that turn like tensors (pieces (l, p): 2l + 1 numbers, sign p under x -> -x, no lifts), and a linear law of first order from its left
half V+ to its right half V- that fails in no direction. The law sends (l, p) to (l', -p) with |l - l'| <= 1 and not 0 to 0, so a field falls into parts on which x -> -x is one sign on V+ and the opposite on V-.
 1. Each special point gives (tr V+ - tr V-)/(2 det(1 - (-1))) = (d + d)/16; the two together d/4 = (numbers in all)/8. Checked by the traces themselves on the turned three-sphere, the tick closed with no axis, summed over all its waves.
 2. Which kinds there are for a given size: the law's matrix along a direction, for a turn number mu about it, is invertible for general coefficients. Found by exact rank modulo a prime. No data."""
import itertools, random
P = 1000003; random.seed(11)
def rank(M):
    M = [r[:] for r in M]; r = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c] % P), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; d = pow(M[r][c], -1, P); M[r] = [x*d % P for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]: f = M[i][c]; M[i] = [(x - f*y) % P for x, y in zip(M[i], M[r])]
        r += 1
    return r
def has_law(kind):
    """kind: the l's of V+ (V- has the same). Along a direction the law keeps mu. Between l and l+1 it is c sqrt((l+1)^2 - mu^2) and between l and l it is c mu, up to numbers that do not vanish: squares are put in for the roots, one side only"""
    n = len(kind); c = [[random.randrange(1, P) for _ in kind] for _ in kind]
    for mu in range(max(kind) + 1):
        ix = [i for i in range(n) if kind[i] >= mu]; M = []
        for i in ix:
            row = []
            for j in ix:
                a, b = kind[i], kind[j]; row.append(c[i][j]*mu % P if a == b else c[i][j]*((max(a, b)**2 - mu**2) if a < b else 1) % P if abs(a - b) == 1 else 0)
            M.append(row)
        if rank(M) < len(ix): return False
    return True
def kinds(d, lmax=6):
    out = []
    def go(l, left, k):
        if left == 0: out.append(tuple(k)); return
        if l > lmax: return
        for m in range(left//(2*l + 1) + 1): go(l + 1, left - m*(2*l + 1), k + [l]*m)
    go(0, d, []); return [k for k in out if has_law(k)]
# 1, on the turned three-sphere: on the l-piece of the waves of degree k (k >= l) the inversion has the trace p (-1)^k (k + 1) times a sign that is the same for all k up to (-1)^k; summed by Abel
from fractions import Fraction as Q
def abel(l): return Q(1, 4) - sum(Q((-1)**k*(k + 1)) for k in range(l))              # the whole sum over k >= 0 is 1/4 (Abel)
def share(l):
    """trace of the inversion on sections of the piece (l, +) over the round sphere: by the fixed points, 2 (2l + 1)/8"""
    return Q(2*(2*l + 1), 8)
def by_waves(l):
    """the same by the waves: the SO(4) kinds (k/2, k/2), k >= l, hold the piece l once; the inversion acts on it by (-1)^l times what it does on harmonic polynomials of degree k, whose trace is (-1)^k (k + 1)"""
    return (-1)**l*abel(l)
if __name__ == "__main__":
    print('numbers in each half, and the kinds that have a law (the l of their pieces); numbers in all; hand = an eighth')
    for d in range(1, 17):
        k = kinds(d); print('  %2d: %s' % (d, 'none' if not k else '%s; %d; %s' % (k, 2*d, d/4))); assert not k or d % 4 == 0
    print('the inversion summed over all waves of a piece, by the two poles and by the waves:', [(l, str(share(l)), str(by_waves(l))) for l in range(5)], all(share(l) == by_waves(l) for l in range(8)))
    names = {(0, 1): 'all the forms', (0, 1, 1, 2): 'the forms with a direction', (1, 2): 'one more', (2, 3): 'and one', (0, 0, 0, 1, 1, 1): 'three times the forms'}
    for k, s in names.items(): print('%-28s l = %s: numbers %d, hand %s' % (s, k, 2*sum(2*l + 1 for l in k), Q(sum(2*l + 1 for l in k), 4)))
