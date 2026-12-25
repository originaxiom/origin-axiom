"""The hostile reader's check of the draft's words "E16: out, it follows" and "exactly one thing stands".

The draft's theorem lets a field run along the run T only. A closed odd history also has its two records a, b. A phase psi on them
that the run keeps (psi o run = psi) is a flat field too. Here: how many such phases a history keeps, and what hand a state that
carries one has, by the group's cohomology (cocycles on a, b, T; whole numbers modulo a prime that has the roots needed).

Runs: L: a -> a, b -> b a;  F (the tick): a -> b a, b -> a. Both keep the loop l = a b A B up to its sense, and that is tested.
Closed with no axis: T a T^-1 = run(a), T b T^-1 = run(b), T T = 1.
Hand: harmonic forms of even degree less those of odd degree, that T keeps. h0, h1 by cocycles; h2(psi, s) = h1(1/psi, -s) and
h3(psi, s) = h0(1/psi, -s) by duality, since T turns the space over. s is the number T has on the state (here 1: nothing along T).
Standard library only. No data."""
import itertools
from math import gcd

A = {'L': {'a': 'a', 'b': 'ba'}, 'F': {'a': 'ba', 'b': 'a'}}
inv = lambda w: w[::-1].swapcase()
def red(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase(): out.pop()
        else: out.append(c)
    return ''.join(out)
def sub(phi, w): return red(''.join(phi[c] if c.islower() else inv(phi[c.lower()]) for c in w))
def run_of(word):
    phi = {'a': 'a', 'b': 'b'}
    for c in word: phi = {g: sub(phi, A[c][g]) for g in 'ab'}      # phi after the letter c
    return phi
ab = lambda w: (w.count('a') - w.count('A'), w.count('b') - w.count('B'))

def isprime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True
def prime_with(order):
    p = 10**6 - 10**6 % order + 1
    while not isprime(p): p += order
    return p
def root(order, p):
    for g in range(2, p):
        w = pow(g, (p - 1) // order, p)
        if all(pow(w, d, p) != 1 for d in range(1, order) if order % d == 0): return w
def rank(M, p):
    M = [r[:] for r in M]; rk = 0
    for c in range(len(M[0])):
        k = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if k is None: continue
        M[rk], M[k] = M[k], M[rk]; iv = pow(M[rk][c], -1, p); M[rk] = [x * iv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p: M[i] = [(x - M[i][c] * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
def fox(w, val, p):                                  # value and derivatives of a word in a, b
    v, d = 1, {'a': 0, 'b': 0}
    for c in w:
        g = c.lower(); x = val[g]
        if c.islower(): d[g] = (d[g] + v) % p; v = v * x % p
        else: xi = pow(x, -1, p); v = v * xi % p; d[g] = (d[g] - v) % p
    return v, d
def h01(phi, val, s, p):
    rowsM = []
    for g in 'ab':                                   # T g T^-1 = phi(g): c(T) + s c(g) - val(g) c(T) = c(phi(g))
        v, d = fox(phi[g], val, p); assert v == val[g]
        r = {'a': -d['a'], 'b': -d['b']}; r[g] += s
        rowsM.append([r['a'] % p, r['b'] % p, (1 - val[g]) % p])
    rowsM.append([0, 0, (1 + s) % p])                # T T = 1
    trivial = val['a'] == 1 and val['b'] == 1 and s % p == 1
    z = 3 - rank(rowsM, p); return (1, z) if trivial else (0, z - 1)
def net(phi, val, s, p):
    bar = {g: pow(val[g], -1, p) for g in 'ab'}
    h0, h1 = h01(phi, val, s, p); k0, k1 = h01(phi, bar, -s, p)
    return h0 + k1 - h1 - k0, (h0, h1, k1, k0)

def matrix(word):
    m = [[1, 0], [0, 1]]
    for c in word:
        g = ((1, 1), (0, 1)) if c == 'L' else ((1, 1), (1, 0)); m = [[sum(m[i][k] * g[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    return m
def kept(phi, t):                                    # pairs (x, y) modulo t with psi(a) = w^x, psi(b) = w^y kept; the kept group has t members
    ea, eb = ab(phi['a']), ab(phi['b'])
    return [(x, y) for x in range(t) for y in range(t) if (ea[0] * x + ea[1] * y - x) % t == 0 and (eb[0] * x + eb[1] * y - y) % t == 0]

print('1. Every closed odd history with no axis, up to eight letters: phases on the records that the run keeps, and the hand of a state that carries one (T acting as 1)')
seen = {}; bad = 0; n_hist = 0
for k in range(1, 9):
    for w in itertools.product('LF', repeat=k):
        if w.count('F') % 2 == 0: continue
        word = min(''.join(w[i:] + w[:i]) for i in range(k))
        if word in seen: continue
        seen[word] = 1; n_hist += 1
        phi = run_of(word); t = sum(matrix(word)[i][i] for i in (0, 1)); assert sub(phi, 'abAB') == inv('abAB')
        ks = kept(phi, t); assert len(ks) == t
        if t > 60: ks = ks[:60]
        p = prime_with(2 * t); g = root(t, p) if t > 1 else 1
        for x, y in ks:
            nn, hs = net(phi, {'a': pow(g, x, p), 'b': pow(g, y, p)}, 1, p)
            bad += nn != 1
        if k <= 3: print('   %-4s trace %2d: %2d phases kept, all with one wave of the one hand: %s' % (word, t, t, all(net(phi, {'a': pow(g, x, p), 'b': pow(g, y, p)}, 1, p)[0] == 1 for x, y in ks)))
print('   histories: %d; states tried that have not exactly one net wave of the one hand: %d; histories that keep no phase but none: %s' % (n_hist, bad, [w for w in seen if sum(matrix(w)[i][i] for i in (0, 1)) == 1]))

print('2. So a field diag(psi_1, ..., psi_5) on the records, of product 1, with nothing along T, leaves all sixteen states of five things with one hand:')
print('   no anomaly in four further dimensions, one whole generation, and a smaller group. How many such fields (up to the order of the five):')
def count(word):
    phi = run_of(word); t = sum(matrix(word)[i][i] for i in (0, 1)); ks = kept(phi, t)
    # multisets of five kept phases with sum 0, counted by (1/|A|) sum over the characters is longer; a direct count for small t
    if t <= 12: return t, sum(1 for c in itertools.combinations_with_replacement(range(len(ks)), 5) if sum(ks[i][0] for i in c) % t == 0 and sum(ks[i][1] for i in c) % t == 0)
    return t, None
for name, word in (('the tick', 'F'), ('L F, the least with room', 'LF'), ('L L F', 'LLF'), ('three ticks', 'FFF'), ('L F F F', 'LFFF')):
    print('   %-22s %-5s trace %d: %d fields, no field among them' % ((name, word) + count(word)))

print('3. The nine histories of K7 (words from its first computation): the three signs on the records and the hand of a state that carries one')
nine = ['LLFLLFLLF', 'FFFFFFFFF', 'LLFFLFLFF', 'LFFLFFFFF', 'FFFFLLLFLLL', 'FFLLFLFLFLL', 'FFFFLFLFLFL', 'FFFLFLLLFLL', 'FFFLLFLLLFL']
for w in nine:
    phi = run_of(w); t = sum(matrix(w)[i][i] for i in (0, 1)); p = 1000003
    out = []
    for x, y in ((0, 1), (1, 0), (1, 1)):
        val = {'a': p - 1 if x else 1, 'b': p - 1 if y else 1}
        assert all(fox(phi[g], val, p)[0] == val[g] for g in 'ab')
        out.append(net(phi, val, 1, p)[0])
    print('   %-12s trace %3d, phases kept %3d; hands of the three signs: %s' % (w, t, t, out))

print('4. The board\'s E12: the history read up to the half-turn, matter in both versions (B2074, section 2). S along the half-turn, T along the run, S S = T T = 1.')
print('   A pair can stand if no two charged states with the same s have opposite z.')
st = [S for r in (2, 4) for S in itertools.combinations(range(5), r)]
tot = ok = 0; keep = []
for c in itertools.combinations_with_replacement(((1, 1), (1, -1), (-1, 1), (-1, -1)), 5):
    s1 = t1 = 1
    for a, b in c: s1 *= a; t1 *= b
    if s1 != 1 or t1 != 1: continue
    tot += 1; seen2 = {}
    for S in st:
        s = z = 1
        for i in S: s *= c[i][0]; z *= c[i][1]
        seen2.setdefault(s, set()).add(z)
    if all(len(v) == 1 for v in seen2.values()): ok += 1; keep.append(('S has %d minus' % sum(a < 0 for a, b in c), 'T is one' if all(b == 1 for a, b in c) else 'T = S' if all(a == b for a, b in c) else 'T other'))
print('   %d of %d stand: %s' % (ok, tot, keep))
