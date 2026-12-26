"""B2079, Theorem 1: which of the three parities have the same length, read off the word alone.  Whole numbers.    python3 parity_rule.py
A run is a cyclic word in L (one record added to the other) and P (the swap); F = L P.  Modulo 2 each letter exchanges two of the three parities.  The cube of the
undisturbed state is turned by L a quarter, by P a half about an edge, by F a third (B2053, B2058): the rotations of the cube are the permutations of its four diagonals."""
RUNS = ['LLFLLFLLF', 'FFFFFFFFF', 'LLFFLFLFF', 'LFFLFFFFF', 'FFFFLLLFLLL', 'FFLLFLFLFLL', 'FFFFLFLFLFL', 'FFFLFLLLFLL', 'FFFLLFLLLFL']
def mul(a, b): return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
M = {'L': ((1, 1), (0, 1)), 'P': ((0, 1), (1, 0))}; E = ((1, 0), (0, 1))
def mat(w):
    m = E
    for c in w: m = mul(m, M[c])
    return m
def mod2(m): return tuple(tuple(x % 2 for x in r) for r in m)
def order(w):
    a, m, k = mod2(mat(w)), mod2(mat(w)), 1
    while m != E: m, k = mod2(mul(m, a)), k + 1
    return k
DIAG = {'L': (1, 2, 3, 0), 'P': (1, 0, 2, 3)}
def cube(w):
    """how often the turn of the cube has to be done to come back: 1 if the run leaves it unturned"""
    a = (0, 1, 2, 3)
    for c in w: a = tuple(a[i] for i in DIAG[c])
    b, k = a, 1
    while b != (0, 1, 2, 3): b, k = tuple(b[i] for i in a), k + 1
    return k
def parts(w):
    """the ways to write the cyclic word as U U' with both their own reverse: the reversals of the run"""
    return [(w[:k], w[k:]) for k in range(1, len(w) + 1) if w[:k] == w[:k][::-1] and w[k:] == w[k:][::-1]]
def alike(run):
    w = run.replace('F', 'LP'); n = len(w); assert order(w) == 1 and w.count('P') % 2 == 1
    for d in range(1, n):                                          # a power of a run that turns the cube by a third
        if n % d == 0 and w[:d]*(n//d) == w and order(w[:d]) == 3: return 'all three'
    swaps = set()
    for r in range(n):
        for U, W in parts(w[r:] + w[:r]):
            assert len(U) % 2 == 1 and order(U) == 2, 'a reversal of an odd run that leaves the cube unturned exchanges two parities'; swaps.add(1)
    return 'two' if swaps else 'none'
def trace(run): m = mat(run.replace('F', 'LP')); return m[0][0] + m[1][1]
def level(run):
    n = trace(run)**2 + 4
    while n % 2 == 0: n //= 2
    return n
def odd_runs(adds):
    """every odd run of so many adds that keeps each of the three parities, once for each cyclic word"""
    from itertools import product
    seen, out = set(), []
    for t in product('LF', repeat=adds):
        r = ''.join(t)
        if r in seen: continue
        seen |= {r[i:] + r[:i] for i in range(adds)}
        if r.count('F') % 2 and order(r.replace('F', 'LP')) == 1: out.append(r)
    return out
if __name__ == '__main__':
    for r in RUNS: print('%-12s %2d adds, trace %3d, own level %4d, equal by the word: %s' % (r, len(r), trace(r), level(r), alike(r)))
    assert [cube(w) for w in ('L', 'P', 'LP', 'LLP', 'LLLLP', 'LPLPLP')] == [4, 2, 3, 4, 2, 1]
    tell = lambda R: '%3d: all three alike on %d, two on %d, none on %d' % (len(R), *([alike(r) for r in R].count(k) for k in ('all three', 'two', 'none')))
    print('odd runs by adds, and what the word says of each:')
    for a in range(1, 14):
        R = odd_runs(a); U = [r for r in R if cube(r.replace('F', 'LP')) == 1]
        if R: print('  %2d adds; that keep each parity %s;   that leave the cube unturned as well %s' % (a, tell(R), tell(U)))
    print('the unturned ones up to 11 adds that are not among the nine:', ' '.join(r for a in range(1, 12) for r in odd_runs(a) if cube(r.replace('F', 'LP')) == 1 and not any(len(r) == len(n) and r in n + n for n in RUNS)))
