"""K14 (b). If what is on a closed odd history carries one of the sets that the rule brings, how many stand, net? By the ladder of M12 and B2090's formula, on the 42 closed odd runs of up to eight letters,
closed without an axis. A set is carried by the run as the moves carry it; the records leave it alone, but where the set is read as signs. Exact. No data.    python3 what_stands.py [planted]"""
import itertools, pathlib, sys
from collections import Counter
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.parent/'M12')); PLANT = len(sys.argv) > 1; sys.argv = sys.argv[:1]
from ladder import ladder, moves, runs, small
p = 1000003; K = ['a', 'b', '-']; swap = {'L': {'a': '-', '-': 'a', 'b': 'b'}, 'P': {'a': 'b', 'b': 'a', '-': '-'}}      # an add of a, and the exchange of the letters
def on_kinds(run):
    q = {k: k for k in K}
    for m in run: q = {k: swap[m][q[k]] for k in K}
    M = np.zeros((3, 3), dtype=np.int64)
    for k in K: M[K.index(q[k]), K.index(k)] = 1
    return M
def on_signs(run):
    """the signs of the two records as signs: a, b act by them, T takes the sign s to s o run"""
    from ladder import after
    S = [(1, -1), (-1, 1), (-1, -1)]; A, B = np.diag([s[0] for s in S]).astype(np.int64), np.diag([s[1] for s in S]).astype(np.int64); A1, B1, _ = after(run, A, B, p); T = np.zeros((3, 3), dtype=np.int64)
    for i in range(3):
        for j in range(3): T[i, j] = int((A1[i, i] - A[j, j]) % p == 0 and (B1[i, i] - B[j, j]) % p == 0)
    return A, B, T
def sgn(M): return int(round(np.linalg.det(M)))
def add(*Ms): n = sum(len(M) for M in Ms); R = np.zeros((n, n), dtype=np.int64); i = 0; [None for M in Ms if [R.__setitem__((slice(j, j + len(M)), slice(j, j + len(M))), M) for j in [sum(len(x) for x in Ms[:[id(y) for y in Ms].index(id(M))])]]]; return R
I = lambda n: np.eye(n, dtype=np.int64); X = np.array([[0, 1], [1, 0]]); perms = list(itertools.permutations(range(3))); out = {}; ok = True
for w in [w for w in runs(8) if w.count('F') % 2]:
    r = moves(w); M = on_kinds(r); s = sgn(M); sixes = np.zeros((6, 6), dtype=np.int64); img = [int(np.nonzero(M[:, k])[0][0]) for k in range(3)]
    for j, q in enumerate(perms): sixes[perms.index(tuple(img[x] for x in q)), j] = 1
    A, B, T = on_signs(r); typ = 'all three back' if (M == I(3)).all() else 'two exchanged' if (M @ M == I(3)).all() else 'three in a ring'
    sets = {'nothing': (I(1), I(1), I(1)), 'the letters': (I(2), I(2), X if r.count('P') % 2 else I(2)), 'the kinds, as names': (I(3), I(3), M), 'the kinds, as signs': (A, B, T), 'the ways of reading': (I(2), I(2), I(2)),
            'the ways round': (I(2), I(2), I(2) if s == 1 else X), 'the classes, as names': (I(4), I(4), add(I(1), M)), 'the classes, as signs': (add(I(1), A), add(I(1), B), add(I(1), T)), 'the orders': (I(6), I(6), sixes)}
    for name, (a, b, t) in sets.items():
        if (t @ t != I(len(t))).any(): res = 'does not close'
        else:
            z = ladder(r, a, b, t if not PLANT else -t @ t @ t, p, 1, 2); net = z[2]; ok &= z[0] and net == small(z[3], p) and (name != 'nothing' or net == 1); res = '%d' % net
        out.setdefault(name, {}).setdefault(typ, Counter())[res] += 1
types = ['all three back', 'two exchanged', 'three in a ring']; print('how many stand, net, by what the history does to the three kinds (runs)'); print('%-24s %s' % ('carried', ''.join('%-26s' % t for t in types)))
for name, d in out.items(): print('%-24s %s' % (name, ''.join('%-26s' % ', '.join('%s (%d)' % x for x in sorted(d[t].items())) for t in types)))
print('DECISIVE: on the histories that bring all three kinds back three stand for the kinds, and two and four as easily for other sets of the rule: %s' % ('yes' if ok and out['the kinds, as signs'][types[0]] == Counter({'3': 5}) and out['the ways round'][types[0]] == Counter({'2': 5}) and out['the classes, as signs'][types[0]] == Counter({'4': 5}) else 'NO'))
sys.exit(0 if ok else 1)
