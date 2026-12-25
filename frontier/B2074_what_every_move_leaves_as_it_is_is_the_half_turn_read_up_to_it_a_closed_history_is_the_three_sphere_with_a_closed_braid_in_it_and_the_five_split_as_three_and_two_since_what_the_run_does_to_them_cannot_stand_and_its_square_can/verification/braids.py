"""The half-turn turns the punctured torus into a disc with three marked points (its own fixed points), and the adds L, R into the two exchanges s1, 1/s2 of neighbouring points. So a run done twice, L^a1 R^a2 ..., is a closed
braid of three strands, and the closed two-sided history is the double cover of the three-sphere branched over it. This checks it on the shortest runs with SnapPy's links. (The braid picture was put to main as a thought by the session of 2026-12-25.)"""
import warnings, snappy, itertools
from math import isclose
def word(a): return [s for i, x in enumerate(a + a) for s in ([1] if i % 2 == 0 else [-2])*x]
def name(L):
    try: return [str(x) for x in L.exterior().identify()][:4]
    except Exception as e: return str(e)[:60]
runs = {'the tick': (1,), 'L L P': (2,), 'L L L P': (3,), 'three ticks': (1, 1, 1), 'L L P L P L P': (2, 1, 1)}
for n, a in runs.items():
    w = word(a); K = snappy.Link(braid_closure=w); K.simplify('global'); M = ((1, 0), (0, 1))
    for i, x in enumerate(a + a): B = ((1, x), (0, 1)) if i % 2 == 0 else ((1, 0), (x, 1)); M = tuple(tuple(sum(M[r][k]*B[k][c] for k in (0, 1)) for c in (0, 1)) for r in (0, 1))
    tr = M[0][0] + M[1][1]; print('%-14s braid %-28s pieces %d, crossings %d; |2 - trace| = %d' % (n, w, len(K.link_components) or 1, len(K.crossings), abs(2 - tr)), '; the closed braid:', 'the unknot' if len(K.crossings) == 0 else name(K))
two = snappy.Link(braid_closure=[1, -2, 1, -2]); print('two ticks, an even run: the braid done once is', [str(x) for x in two.exterior().identify()][:4]); print('the open history of the tick, two-sided, is', [str(x) for x in snappy.Manifold('b++LR').identify()][:4])
# the Borromean rings, each with a half-turn about it, and the figure-eight knot with a third of a turn: volumes 0 (flat)
B = snappy.Link(braid_closure=[1, -2]*3).exterior(); [B.dehn_fill((2, 0), i) for i in range(3)]; E = snappy.Manifold('4_1'); vols = []
for k in (3, 4, 5, 6): F = E.copy(); F.dehn_fill((k, 0)); vols.append((k, F.solution_type(), round(float(F.volume()), 5) + 0.0))
print('the Borromean rings with a half-turn about each:', B.solution_type(), round(float(B.volume()), 5) + 0.0); print('the figure-eight knot with a k-th of a turn about it:', vols)
C = B.covers(2) if False else None
