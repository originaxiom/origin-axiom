"""sm3's thought (M59), made again by main with its own program.  Exact.
1. A sign on the two records of the tick: after how many ticks does it come back to itself, and with which axes can it sit there?  For runs of up to nine adds: what does the run do to the three signs?
2. The tick closed flat, with its axis of order three: what a field carries beside is a direction, and nothing, or a sign.  The three signs in a ring are the same representation of the rotations as a direction.  How many waves for each product of letters, of which hands?
3. The same waves on three ticks, with one sign alone.   4. Phases of any order on the records, a direction beside: how many families does each ring of them leave there?
5. What moves a letter under the turn of order six, by which letters its third takes: how much stands, doublets that can give mass, coloured triples, states with a quark's colour.   python3 the_tick_and_its_signs.py"""
import itertools, pathlib, sys
from collections import Counter
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; F98, F95 = (next(HERE.parents[1].glob(b + '_*/verification')) for b in ('B2098', 'B2095')); sys.path[:0] = [str(F98), str(F95)]
import what_is_carried as c, whole_list_two as w
L, P = ((1, 1), (0, 1)), ((0, 1), (1, 0)); mul = lambda A, B: tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
def run(word):
    H = ((1, 0), (0, 1))
    for x in word: H = mul(H, L if x == 'L' else P)
    return H
def on_signs(H):
    """how the run takes the three signs of two records into one another: the lengths of its rings"""
    S = [(1, 0), (0, 1), (1, 1)]; go = {s: tuple((s[0]*H[0][j] + s[1]*H[1][j]) % 2 for j in (0, 1)) for s in S}; out, left = [], set(S)
    while left:
        s = left.pop(); n, t = 1, go[s]
        while t != s: left.discard(t); t = go[t]; n += 1
        out.append(n)
    return tuple(sorted(out))
def ring(M, s):
    """the three signs under a motion: the half turns by their signs, the third of a turn takes them in a ring; turned over it does nothing to them.  M = s x (a rotation of the group)"""
    return s*M
def waves(beside, k, third, axis=True):
    """(even degrees, odd degrees): what is the same everywhere, for a product of k letters turning by so many thirds; every letter turned over"""
    G = c.group(axis); out = [0, 0]
    for p in range(4): x = sum(c.forms(M, p)*np.trace(M)*beside(M, s)*(1 if s == 1 else (-1)**k)*np.exp(2j*np.pi*j*third/3) for j, s, M in G)/len(G); assert abs(x - round(x.real)) < 1e-9; out[p % 2] += round(x.real)
    return tuple(out)
one, signs = (lambda M, s: 1), (lambda M, s: np.trace(ring(M, s)))
def rings_of_phases(n):
    """phases of order n on the tick's records that come back after three ticks, in rings of three; on the flat tick they must be kept by three ticks: (a, b) with (a, b) H^3 = (a, b) modulo n"""
    H3 = run('LP'*3); H = run('LP'); go = lambda v, M: tuple(sum(v[i]*M[i][j] for i in (0, 1)) % n for j in (0, 1)); V = [v for v in itertools.product(range(n), repeat=2) if v != (0, 0) and go(v, H3) == v]
    return len(V), len({frozenset((v, go(v, H), go(go(v, H), H))) for v in V})
def letters(angles):
    """changes of a letter that the turn of order six leaves (B2094): angles in sixths"""
    a = lambda s: sum(angles[i] for i in s) % 6; tot = Counter(); n = 0
    for k in range(5):
        for half in (0, 3):
            W = Counter(w.weight(s, x) for s in w.sub(k) for x in range(5) if (a(s) - angles[x]) % 6 == half)
            if k: W.subtract(Counter(w.weight(s) for s in w.sub(k - 1) if a(s) == half))
            W = +W; n += sum(W.values())
            for (d, name, t, y), m in w.kinds(W).items():
                tot['doublets'] += m*(d == 1 and t == 2 and abs(y) == 3); tot['triples'] += m*(d == 3 and t == 1 and abs(y) == 2); tot['with the colour of a quark'] += m*d*t*((int(name.rstrip('bar')) in (3, 6)))
    return n, dict(tot)
if __name__ == '__main__':
    odd = {}
    for n in range(1, 8):
        for x in itertools.product('LP', repeat=n):
            r = ''.join(x)
            if r.count('P') % 2 and 'PP' not in r + r[0]: H = run(r); odd.setdefault((H[0][0] + H[1][1]) % 2, Counter())[on_signs(H)] += 1
    print('1. the tick on the three signs of two records: rings of', on_signs(run('LP')), '; three ticks:', on_signs(run('LP'*3)), '; runs of up to seven moves, by the parity of the trace:', {k: dict(v) for k, v in odd.items()})
    print('2. the tick closed flat, matter with a direction: waves (even degrees, odd degrees) for an even and an odd number of letters, by thirds')
    for name, b in (('no sign', one), ('the three signs in a ring', signs)): print('   %-26s' % name, [waves(b, 0, t) for t in range(3)], [waves(b, 1, t) for t in range(3)])
    sg = np.array([1, -1, -1]); alone = lambda M, s: s*M[0, 0]; print('3. three ticks, no axis, one sign alone:', waves(alone, 0, 0, False), waves(alone, 1, 0, False), '; no sign:', waves(one, 0, 0, False))
    print('4. phases that three ticks keep, by their order: how many, and in how many rings of the tick:', {n: rings_of_phases(n) for n in (2, 3, 4, 5, 7, 8)})
    for name, a in (('the three letters alone', (1, 1, 1, 3, 3)), ('the two alone', (3, 3, 3, 1, 1)), ('both, unlike', (1, 1, 1, 5, 5))): print('5. the third sits on %-24s' % name, letters(a))
