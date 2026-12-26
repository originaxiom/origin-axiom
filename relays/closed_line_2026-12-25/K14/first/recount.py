"""K14, after its hostile reading. (1) Which of the 42 closed odd histories have room for a sign at all (line 13: an even trace), and what the sets leave there. (2) The worlds counted again: a set that leaves
nothing when it is carried gives no families, and the kinds and the signs, one set for two letters, are counted once. Exact. No data.    python3 recount.py [planted]: the kinds one too few, which must be caught"""
import itertools, pathlib, sys
from collections import Counter
import numpy as np
PLANT = len(sys.argv) > 1; sys.argv = sys.argv[:1]; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.parent/'M12')); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ladder import moves, runs
from what_stands_sets import on_kinds, sgn
from worlds import dims, sets
rows = []
for w in [w for w in runs(8) if w.count('F') % 2]:
    H = np.eye(2, dtype=object)
    for m in moves(w): H = H @ (np.array([[1, 0], [1, 1]], dtype=object) if m == 'L' else np.array([[0, 1], [1, 0]], dtype=object))
    M = on_kinds(moves(w)); back = (M == np.eye(3)).all(); rows.append((int(H[0, 0] + H[1, 1]) % 2 == 0, back, (M @ M == np.eye(3)).all(), sgn(M), int(np.trace(M))))
even = [r for r in rows if r[0]]; print('(1) closed odd histories of up to eight letters: %d; with room for a sign: %d; of these a kind leaves three on %d, the ways round leave two on %d, the ways of reading two on %d' % (len(rows), len(even), sum(r[2] and r[4] == 3 for r in even), sum(r[3] == 1 for r in even), len(even)))
S = sets(2); S['the kinds'] -= PLANT
def count(names, families):
    charge = [(S[x],) for x in names] + [tuple(sorted((S[x], S[y]), reverse=True)) for x, y in itertools.combinations(names, 2)]; W = Counter((S[f], q) for f in families for q in charge if sum(q) % 2 and sum(q) >= 5); return W
all_ = list(S); live = [x for x in all_ if x != 'the letters']; once = [x for x in all_ if x != 'the signs']; t = {'ours': (3, (3, 2)), 'two families': (2, (3, 2)), 'four families': (4, (3, 2)), 'four and one': (3, (4, 1)), 'seven as four and three': (3, (4, 3)), 'seven as six and one': (3, (6, 1))}; res = {}
for name, W in (('as in worlds.py', count(all_, all_)), ('a letter gives no families', count(all_, live)), ('and kinds and signs once', count(once, [x for x in live if x != 'the signs']))): res[name] = [W[v] for v in t.values()]; print('(2) %-28s %3d pages: %s' % (name, sum(W.values()), ', '.join('%s %d' % (k, W[v]) for k, v in t.items())))
ok = res['a letter gives no families'][:4] == [12, 12, 6, 2] and res['and kinds and signs once'][:4] == [3, 6, 3, 1] and len(even) == 30; print('DECISIVE: two families by as many pages as ours or more, four and one by fewer: %s' % ('yes' if ok else 'NO')); sys.exit(0 if ok else 1)
