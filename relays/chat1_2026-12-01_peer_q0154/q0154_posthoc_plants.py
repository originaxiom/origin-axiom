"""The post-hoc plant trial after run 1 (whose H1 plant, X left out, was inert), as run inline then and written to this
file afterwards, unchanged in substance, so that q0154_posthoc_plants.txt has its code. Each line gives the largest
distance (k = 3..6) under a candidate wrong input: 'no inverses' = the moves L, R, X only (directed); 'from p0 only' =
distances from (3, 3, 3) alone in place of Fix(C) (run 2's plant); 'L, R and inverses' = X left out (run 1's inert
plant); 'X as C o L' = X replaced by C o L (and its inverse by L^-1 o C^-1). Run from this folder."""
import sys; sys.path.insert(0, '.')
import q0154_check as Q
from collections import deque


def diam(k, words, srcs=None):
    pts, mv = Q.orbit(k)
    fs = [Q.word_map(mv, w, 'map') for w in words]
    src = srcs if srcs else Q.fixc(pts)
    dist = {u: 0 for u in src}
    todo = deque(dist)
    while todo:
        u = todo.popleft()
        for f in fs:
            v = f(u)
            if v not in dist:
                dist[v] = dist[u] + 1
                todo.append(v)
    return max(dist.values()) if len(dist) == len(pts) else None


for name, words, srcs in [('no inverses', [['L'], ['R'], ['C', 'L', 'Ci']], None),
                          ('from p0 only', Q.SIX['map'], [(3, 3, 3)]),
                          ('L, R and inverses', [['L'], ['R'], ['Li'], ['Ri']], None),
                          ('X as C o L', [['L'], ['R'], ['C', 'L'], ['Li'], ['Ri'], ['Li', 'Ci']], None)]:
    print(name, {k: diam(k, words, [(3, 3, 3)] if srcs else None) for k in (3, 4, 5, 6)})
