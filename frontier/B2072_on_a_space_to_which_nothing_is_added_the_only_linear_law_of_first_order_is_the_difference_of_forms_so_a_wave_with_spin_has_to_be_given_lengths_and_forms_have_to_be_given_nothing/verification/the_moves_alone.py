"""What the moves alone allow. The moves change the two records linearly; a law of constant coefficients that every move leaves as it is is one that every linear change of determinant 1 leaves as it is
(the moves with an even number of swaps are dense there in Zariski's sense). For fields that are symmetric tensors of rank k in two dimensions this counts the laws of first order by exact algebra: equivariant maps from
V* (x) Sym^k to an irreducible target. It also tries the weights of every irreducible of gl(3) in a range against the condition the proof ends with. No data."""
import itertools
from math import comb
def parts(k):
    """the irreducible parts of Sym^1 (x) Sym^k by counting weights, highest first"""
    w = {}
    for a in (1, -1):
        for b in range(-k, k + 1, 2): w[a + b] = w.get(a + b, 0) + 1
    out = []
    while any(w.values()):
        t = max(x for x, m in w.items() if m); out.append(t)
        for x in range(-t, t + 1, 2): w[x] -= 1
    return out
print('laws of first order on symmetric tensors of rank k that every move leaves as they are, by the rank of the target:', {k: parts(k) for k in range(7)})
def weights(lam):
    """the weights of the irreducible of gl(3) of highest weight lam: all of its class inside the hexagon of lam"""
    s = sum(lam); out = set(); lo, hi = lam[2], lam[0]
    for a, b in itertools.product(range(lo, hi + 1), repeat=2):
        c = s - a - b
        if lo <= c <= hi and max(a + b, a + c, b + c) <= lam[0] + lam[1]: out.add((a, b, c))
    return out
ok = [lam for lam in itertools.product(range(5, -7, -1), repeat=3) if lam[0] >= lam[1] >= lam[2] and all(0 in w and set(w) <= {0, -1} for w in weights(lam))]
print('irreducibles of gl(3) with highest weight between 5 and -6 all of whose weights are 0 or -1, and not all -1:', ok); assert ok == [(0, 0, 0), (0, 0, -1), (0, -1, -1)]
one = [lam for lam in itertools.product(range(5, -7, -1), repeat=3) if lam[0] >= lam[1] >= lam[2] and all(0 in w for w in weights(lam))]
print('those that pass the first step of the proof only (every weight has a 0 in it):', one)
