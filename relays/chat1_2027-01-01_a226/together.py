"""A226. N walks from a hidden start; the start is looked for from the relations to the first of them alone."""
import random
from collections import defaultdict
src = open(__file__.replace("chat1_2027-01-01_a226/together.py", "chat1_2027-01-01_a223/hand_on_the_drift.py")).read().split("def core(")[0]; exec(src)
def rel(a, b):
    w = []
    for x in reversed(a): put(w, x if x == "S" else 3-x)
    for x in b: put(w, x)
    return w
flip = lambda w: [x if x == "S" else 3-x for x in w]
def go(n, swap):
    w = []; f = False
    for _ in range(n):
        if swap and random.random() < .2: f = not f; continue
        for x in random.choice(ST)[1]: put(w, (x if x == "S" or not f else 3-x))
    return w                                          # with the exchange: the place reached; which way it faces is dropped
def crowd(N, n, swap):
    W = [go(n, swap) for _ in range(N)]; R = [rel(W[0], w) for w in W]        # all that is used from here on is R
    share = defaultdict(int); tri = defaultdict(set)
    for r in R[1:]:
        for i, x in enumerate(r):
            if x == "S": share[tuple(r[:i])] += 1                             # the half-turn edge after the prefix
            else: tri[tuple(r[:i])].add(x)
    best = min(share.items(), key=lambda kv: (abs(2*kv[1]-N), random.random()))[0]
    true = rel(W[0], []); cand = {tuple(true), tuple(true[:-1]) if true and true[-1] == "S" else tuple(true)+("S",)}
    hit = best in cand or (best+("S",)) in cand
    places = sum(len(s) for s in tri.values())-len(tri)                       # two turns seen at a triangle: a parting of three ways
    def dist(a, b): return sum(x != "S" for x in rel(list(a), list(b)))
    return hit, min(dist(best, c) for c in cand), places
if __name__ == "__main__":
    random.seed(19)
    for swap in (False, True):
        for N, K in ((3, 4000), (10, 3000), (30, 1500), (100, 500), (300, 150)):
            r = [crowd(N, 400, swap) for _ in range(K)]
            print("exchange among the steps" if swap else "no exchange", f"| N {N}: the start found {sum(x[0] for x in r)/K:.3f}; off by more than one letter {sum(x[1] > 1 for x in r)/K:.3f}; places of parting N - 2 in {sum(x[2] == N-2 for x in r)/K:.3f}", flush=True)
