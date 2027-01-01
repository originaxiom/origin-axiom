"""A222: arrow and opposite in three settings. Exact counts."""
from fractions import Fraction as F
from collections import defaultdict
mm = lambda A, B: (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
L, R, N, E = (1, 1, 0, 1), (1, 0, 1, 1), (-1, 0, 0, -1), (1, 0, 0, 1)
S = {E}; fr = [E]
for _ in range(9):
    nx = []
    for m in fr:
        for g in (L, R, N):
            t = mm(m, g)
            if t not in S: S.add(t); nx.append(t)
    fr = nx
inv = lambda m: (m[3], -m[1], -m[2], m[0])
print("1. add, add, negate both; products of up to nine:", len(S), "; the opposite reached:", N in S, "; of one sign throughout:", all(min(m) >= 0 or max(m) <= 0 for m in S),
      "; those whose undoing could ever be made (one sign as well):", sorted(m for m in S if min(inv(m)) >= 0 or max(inv(m)) <= 0))
def back(steps, mul, one, n):
    """chance to be at the start after 2, 4, ... 2n steps (the walk is its own mirror, so p_2k = sum of squares), and ever back: 1 - 1/(sum)"""
    p = {one: F(1)}; out = []
    for k in range(n):
        q = defaultdict(F)
        for m, v in p.items():
            for s in steps: q[mul(m, s)] += v/4
        p = q; out.append(sum(v*v for v in p.values()))
    G = 1+sum(out); return [round(float(x), 5) for x in out], float(1-1/G), len(p)
a = back((L, R, inv(L), inv(R)), mm, E, 11); print("2. with undoing, order matters: at the start after 2, 4, .. 22 steps:", a[0], "; ever back, up to 22 steps:", round(a[1], 4), "; places", a[2])
r = a[0][-1]/a[0][-2]; G = 1+sum(a[0])+a[0][-1]*r/(1-r); print("   going on at the last rate, ever back at most about:", round(1-1/G, 3))
b = back(((1, 0), (0, 1), (-1, 0), (0, -1)), lambda x, y: (x[0]+y[0], x[1]+y[1]), (0, 0), 200); print("3. control, order does not matter: ever back, up to 22 steps:", round(1-1/(1+sum(b[0][:11])), 4), "; up to 400:", round(b[1], 4), "(goes to one, slowly)")
