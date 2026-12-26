"""M138: (1) how many of the odd runs of up to nine adds keep all three signs, one or none (sm3's count, by other code); (2) on every run that keeps all three: do the three signs together, a -> diag(1, -1, -1), b -> diag(-1, 1, -1), come from spin one half on the closed double run, that is, do a -> i, b -> j keep its relations?  Then the label's own turning can come to rest there, flat; it needs no strength at any place.   python3 count_and_lift.py"""
import sys, itertools
sys.path.insert(0, "../sm_thoughts_2026-12-24/without_the_waves")
from pairs import told
from collections import Counter
neck = lambda r: min(r[i:] + r[:i] for i in range(len(r))); R = [r for n in range(1, 10) for r in sorted({neck("".join(t)) for t in itertools.product("FL", repeat=n) if t.count("F") % 2})]; keep = {r: len(told(r)[0]) for r in R}; print(len(R), "odd runs of up to nine adds; signs kept:", dict(Counter(keep.values())), "| the shortest that keep three:", [r for r in R if keep[r] == 3][:4])
# unit quaternions as (w, x, y, z)
def q(a, b): w, x, y, z = a; p, i, j, k = b; return (w * p - x * i - y * j - z * k, w * i + x * p + y * k - z * j, w * j - x * k + y * p + z * i, w * k + x * j - y * i + z * p)
def twice(r):
    a, b = (0, 1, 0, 0), (0, 0, 1, 0)
    for m in r + r: a, b = (a, q(b, a)) if m == "L" else (q(b, a), a)
    return (a, b) == ((0, 1, 0, 0), (0, 0, 1, 0))
def once(r):
    a, b = (0, 1, 0, 0), (0, 0, 1, 0)
    for m in r: a, b = (a, q(b, a)) if m == "L" else (q(b, a), a)
    return a, b
T = [r for r in R if keep[r] == 3]; print("of the", len(T), "that keep three signs, after the run done twice i and j come back as themselves on", sum(twice(r) for r in T), "| after the run done once they come back up to a sign on", sum(all(sum(abs(x) for x in v) == 1 and [abs(x) for x in v] == w for v, w in zip(once(r), ([0, 1, 0, 0], [0, 0, 1, 0]))) for r in T))
