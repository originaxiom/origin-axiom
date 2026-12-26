#!/usr/bin/env python3
"""PLAN.md, half A: every page that the language can write, and what it costs to reach each world. Exact. python3 worlds.py
Net content by the traces at the two special points: a product S of letters counts c (copies) x h (own spin and directions) x (sign of the turn on S)."""
import itertools
from collections import defaultdict
from functools import lru_cache
NMAX, DMAX = 11, 26
CH = {N: [t[:N - 1] + [-sum(t[:N - 1])] for t in ([3, -5, 7, 11, -13, 17, 19, -23, 29, 31], [2, 9, -4, 15, 6, -21, 10, 33, -8, 5], [-1, 8, 12, -7, 25, 3, -16, 5, 14, -29])] for N in range(2, NMAX + 1)}
@lru_cache(None)
def sums(N, m, prod):                                       # sum over the products of (sign) (charge)^p; m letters turned (the first m)
    out = []
    for x in CH[N]:
        v = [0] * (DMAX // 2 + 2)
        for S in range(1 << N):
            k = bin(S).count("1")
            if prod != "all" and k % 2: continue
            q = sum(x[i] for i in range(N) if S >> i & 1); s = (-1) ** bin(S & ((1 << m) - 1)).count("1"); w = s
            for p in range(len(v)): v[p] += w; w *= q
        out.append(v)
    return out
@lru_cache(None)
def net(N, m, prod, D):                                     # families of the charged even products: a common number if all alike, else None. An opposite counts with the other hand if four divides D
    r = set()
    for S in range(1 << N):
        k = bin(S).count("1")
        if k % 2 or k == 0 or k == N: continue
        sg = lambda T: (-1) ** bin(T & ((1 << m) - 1)).count("1"); C = ((1 << N) - 1) ^ S; o = -1 if D % 4 == 0 else 1; n = sg(S)
        if prod == "all" or (prod == "even" and N % 2 == 0): n += o * sg(C)
        r.add(n)
    return r
def turned(N, turn, prod, D):                               # how many letters the turn takes over, or None if the words do not go together
    m = {"none": 0, "all": N}.get(turn, turn)
    if prod == "own" and turn == "same": m = N if (D % 4 == 0 and N % 2) else 0 if D % 4 == 2 else None
    elif turn == "same": return None
    if m is None or m > N or (isinstance(turn, int) and m == N): return None
    if prod == "own" and (m % 2 == 1) != (D % 4 == 0): return None
    return m
@lru_cache(None)
def free(N, turn, prod):                                    # numbers of dimensions with a hand and no anomaly
    out = []
    for D in range(2, DMAX + 1, 2):
        m = turned(N, turn, prod, D)
        if m is None: continue
        if net(N, m, prod, D) <= {0}: continue
        if all(v[p] == 0 for v in sums(N, m, prod) for p in range(D // 2 + 1, -1, -2)): out.append(D)
    return tuple(out)
@lru_cache(None)
def letters(rule, turn, prod):                              # the N that a rule picks; only if it is one
    if isinstance(rule, int): return rule
    if rule == "least": return next((N for N in range(2, NMAX + 1) if free(N, turn, prod)), None)
    n = [N for N in range(2, NMAX + 1) if len(free(N, turn, prod)) == {"one": 1, "two": 2}[rule]]; return n[0] if len(n) == 1 else None
SPIN = {"1/2": 1, "3/2": 2, "5/2": 3, "7/2": 4, "9/2": 5}; BES = {"nothing": (1, 0, 0), "a direction": (3, 1, 0), "two directions": (9, 1, 1), "two alike, no trace": (5, 1, 1)}
PART = [("none", 0)] + [("sign", m) for m in (2, 4, 6, 8, 10)] + [("order three", m) for m in (3, 6, 9)]
best = {1: {}, 2: {}}; pages = defaultdict(set); total = 0
for rule in ["one", "two", "least"] + list(range(2, 10)):
    for prod in ("own", "even", "all"):
        for turn in ["same", "none", "all"] + list(range(1, 9)):
            N = letters(rule, turn, prod)
            if not N: continue
            Ds = free(N, turn, prod)
            if not Ds: continue
            for which in ([""] if len(Ds) == 1 else ["least", "greatest"]):
                if which == "greatest" and Ds[-1] > DMAX - 6: continue           # no greatest
                D = Ds[0] if which != "greatest" else Ds[-1]; m = turned(N, turn, prod, D); r = net(N, m, prod, D)
                for (sp, h1), (b, (h2, w, rung)), c, (pt, pm) in itertools.product(SPIN.items(), BES.items(), range(1, 6), PART):
                    if pm >= N: continue
                    total += 1; fam = abs(next(iter(r))) * h1 * h2 * c if len(r) == 1 else None
                    if fam is None: continue
                    blocks = defaultdict(int)
                    for i in range(N): blocks[(i < m if 0 < m < N else 0, i >= N - pm)] += 1
                    force = tuple(sorted(blocks.values(), reverse=True)); W = (fam, force, D)
                    p1 = 1 + bool(which) + 1 + w + (c > 1) + 1 + 1 + 2 * (pt != "none")
                    p2 = p1 + (rule - 1 if isinstance(rule, int) else 0) + (h1 - 1) + rung + (c - 1) + (turn - 1 if isinstance(turn, int) else 0) + (pm - 1 if pm else 0)
                    txt = "letters: %s%s; own spin %s; beside: %s%s; products: %s; turn: %s; parting: %s%s" % (rule, " (%s dimensions)" % which if which else "", sp, b, "; copies %d" % c if c > 1 else "", prod, turn, pt, " on %d" % pm if pm else "")
                    for q, p in ((1, p1), (2, p2)):
                        if W not in best[q] or p < best[q][W][0]: best[q][W] = (p, txt, 1)
                        elif p == best[q][W][0]: best[q][W] = (p, best[q][W][1], best[q][W][2] + 1)
WORLDS = {"W0 ours": (3, (3, 2), 4), "W1": (2, (3, 2), 4), "W2": (4, (3, 2), 4), "W3": (5, (3, 2), 4), "W4": (3, (4, 1), 4), "W5": (3, (5,), 4), "W6": (3, (5, 2), 4), "W7": (3, (5, 2), 8), "W8": (3, (2, 2), 4), "W9": (1, (3, 2), 4)}
if __name__ == "__main__":
    print("pages written: %d; different worlds reached: %d" % (total, len(best[1])))
    for q in (1, 2):
        p0 = best[q][WORLDS["W0 ours"]][0]; print("\nPRICE %d" % q)
        for n, W in WORLDS.items(): b = best[q].get(W); print("  %-8s %s: %s" % (n, W, "not reached by any page" if not b else "price %d (%+d against ours), %d page(s) at it; e.g. %s" % (b[0], b[0] - p0, b[2], b[1])))
        F = [best[q].get(WORLDS[w], (99,))[0] - p0 for w in ("W1", "W2", "W3", "W4", "W6", "W7", "W8")]; same = sum(x <= 0 for x in F)
        print("  false worlds at our price or less: %d of 7; within one line: %d; mark: %s" % (same, sum(x <= 1 for x in F), "AGAINST US" if same >= 4 else "NONE" if same else "SOME" if min(F) == 1 else "EVIDENCE"))
        n = [W for W, b in best[q].items() if b[0] <= p0]; parted = [W for W in n if len(W[1]) > 1]; print("  different worlds at our price or less: %d; of them with a parted force: %d; in four dimensions with five letters and a parted force: %d" % (len(n), len(parted), sum(W[2] == 4 and sum(W[1]) == 5 for W in parted)))
        dn = sorted({(sum(W[1]), W[2]) for W in n}); print("  (letters, dimensions) among them:", dn)
    # what line 4 does by itself: the same with the letters' rule said by a word (no number)
    w = defaultdict(set)
    for q, d in best.items():
        for W, b in d.items():
            if "letters: one" in b[1]: w[q].add((sum(W[1]), W[2]))
    print("\nworlds whose cheapest page uses 'exactly one' have (letters, dimensions):", {q: sorted(s) for q, s in w.items()})
