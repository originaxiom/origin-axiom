"""N letters, and a turn that done twice is nothing: it takes m of the letters to their opposites.  Matter is what is odd and stands among the changes of places (B2091).
In how many numbers D of further dimensions has nothing an anomaly?  By the parts of (all N: 1 - e^x) + (the m: 1 - e^x)(the others: 1 + e^x), charges adding up to nothing; the parts of degree D/2 + 1, D/2 - 1, ... have to vanish.
Claim: N odd, m even: (N - 3)/2 + max(0, m/2 - 1).  N even, m odd: (N - 2)/2 + max(0, (m - 3)/2).  Both odd or both even: without end.
So exactly one is left in four cases: five letters, none or two turned, D = 4; four letters, one or three turned, D = 2.  If the turn is one of the force's own moves m is even, and if it does something m is not nothing: then only five, two and four.   python3 one_number.py"""
import itertools, random
from fractions import Fraction as F
def charges(N, rng):
    x = [0]
    while 0 in x or len(set(x)) < N: x = [rng.randrange(-15, 16) for _ in range(N - 1)]; x.append(-sum(x))
    return x
def series(x, signs, top):
    """the product of (1 + sign e^x), by degree"""
    p = [F(1)] + [F(0)]*top; f = [F(1)]
    for k in range(1, top + 1): f.append(f[-1]*k)
    for v, s in zip(x, signs): q = [F(s*v**k)/f[k] + (k == 0) for k in range(top + 1)]; p = [sum(p[j]*q[k - j] for j in range(k + 1)) for k in range(top + 1)]
    return p
def free(N, m, D, rng):
    top = D//2 + 1
    for _ in range(2):
        x = charges(N, rng); s = [a + b for a, b in zip(series(x, [-1]*N, top), series(x, [-1]*m + [1]*(N - m), top))]
        if any(s[k] for k in range(top, -1, -2)): return False
    return True
def numbers(N, m, most, seed=5): rng = random.Random(seed); return [D for D in range(2, most + 1, 2) if free(N, m, D, rng)]
def claim(N, m):
    """how many numbers of further dimensions; None: without end"""
    if (N + m) % 2 == 0: return None
    return (N - 3)//2 + max(0, m//2 - 1) if N % 2 else (N - 2)//2 + max(0, (m - 3)//2)
def stands(m, N=5):
    """five letters, the last m turned: (kind, odd or even, degree along the history) -> number, the letters' changes counted with their divergence taken off"""
    sg = lambda s: (-1)**sum(i >= N - m for i in s); out = {}
    for k in range(N + 1):
        ps, lower = list(itertools.combinations(range(N), k)), list(itertools.combinations(range(N), k - 1)) if k else []
        for deg, t, n in ((1, 1, 3), (2, -1, 3)): c = n*sum(t*sg(s) == 1 for s in ps); key = ('places', 'odd' if (deg + k) % 2 else 'even', deg); out[key] = out.get(key, 0) + c
        if k < N:
            for deg, t in ((0, 1), (3, -1)): c = sum(t*sg(s)*sg((a,)) == 1 for s in ps for a in range(N)) - sum(t*sg(s) == 1 for s in lower); key = ('letters', 'odd' if (deg + k + 1) % 2 else 'even', deg); out[key] = out.get(key, 0) + c
    return out
if __name__ == '__main__':
    one = []
    for N in range(3, 10):
        most = 2*N + 4; row = {m: numbers(N, m, most) for m in range(N + 1)}
        for m, r in row.items():
            c = claim(N, m); assert len(r) == c if c is not None else set(range(2 if m % 2 else 4, most + 1, 4)) <= set(r), (N, m, r)
            if c == 1: one.append((N, m, r[0]))
        print('%d letters: ' % N + '; '.join('%d turned: %s' % (m, 'none' if not r else ','.join(map(str, r)) + (' and so on' if claim(N, m) is None else '')) for m, r in row.items()))
    print('exactly one number of further dimensions (letters, turned, dimensions):', one)
    print('   and the turn is one of the force\'s own moves:', [o for o in one if o[1] % 2 == 0]); print('   and it does something:', [o for o in one if o[1] % 2 == 0 and o[1]]); print('   or the measure stands on the history itself:', [o for o in one if o[1] % 2])
    r = stands(2); print('five letters, two turned: what stands', r); print('   matter %d; the letters\' own odd changes, which a clause has to shut out, %d and %d' % (r['places', 'odd', 1] + r['places', 'odd', 2], r['letters', 'odd', 0], r['letters', 'odd', 3]))
