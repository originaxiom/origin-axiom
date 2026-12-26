"""Does the sign of three shares say which way round? Expected: no, since a share is the same from both sides.
And what in two-by-two matrices does turn over when the round is gone the other way? Expected: det(1, A, B, C), so four parts."""
import sys, io, contextlib, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "chat1_2026-12-26_a181"))
with contextlib.redirect_stdout(io.StringIO()):
    from two_who_part_mended import *
share = lambda g, h: np.trace(np.linalg.inv(g)@h)/2
def product(gs): n = len(gs); return np.prod([share(gs[i], gs[(i+1) % n]) for i in range(n)])
worst = 0
for _ in range(2000):
    gs = [rand_sl2() for _ in range(3)]; worst = max(worst, abs(product(gs)-product(gs[::-1])))
print("three parts, any matrices of determinant 1: product one way less product the other way, at most", f"{worst:.0e}")
for ws in (('', 'lr', 'rl'), ('', 'lr', 'llrl')):
    gs = [implement(*act(w)) for w in ws]; print(ws, "one way", round(product(gs).real, 3), "the other way", round(product(gs[::-1]).real, 3))
def det4(gs):
    A = [np.linalg.inv(gs[0])@g for g in gs[1:]]; return np.trace(A[0]@A[1]@A[2])-np.trace(A[0]@A[2]@A[1])
flip = max(abs(det4([g, a, b, c])+det4([g, a, c, b])) for g, a, b, c in ([rand_sl2() for _ in range(4)] for _ in range(500)))
pairs_same = True
print("four parts: tr ABC - tr ACB turns its sign if two of them change places, worst error", f"{flip:.0e}")
from itertools import combinations
U = [implement(*act(w)) for w, p in turns.values()]
n = sum(1 for q in combinations(range(24), 3) if abs(det4([U[0]]+[U[i] for i in q])) > 1e-9 and 0 not in q); m = sum(1 for q in combinations(range(24), 3) if 0 not in q)
print("on the 24 turns, sets of four with 'nothing' among them that have such a sign:", n, "of", m)
