#!/usr/bin/env python3
"""M111: what is left without weight, counted by ranks (fractions); and which terms keep a half and three halves apart. python3 left.py"""
from fractions import Fraction as Q
from itertools import permutations, product, combinations
def rank(M):
    M = [[Q(x) for x in r] for r in M]; k = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(k, len(M)) if M[i][c]), None)
        if p is None: continue
        M[k], M[p] = M[p], M[k]; M[k] = [x/M[k][c] for x in M[k]]
        M = [r if i == k else [x - r[c]*y for x, y in zip(r, M[k])] for i, r in enumerate(M)]; k += 1
    return k
def count(kind, what):                                   # kind[i]: the label's part in which family i sits; a phase is a row (tens a, five-bars b, neutrals r, the weak turn t)
    K = max(kind) + 1; e = lambda **q: [q.get("a", {}).get(k, 0) for k in range(K)] + [q.get("b", {}).get(k, 0) for k in range(K)] + [q.get("r", {}).get(k, 0) for k in range(K)] + [q["t"]]
    def add(*ks): d = {}; [d.__setitem__(k, d.get(k, 0) + 1) for k in ks]; return d
    P = list(permutations(range(3))) if len(kind) == 3 else [(0,)]; inv = [p for p in P]; out = set()
    for p, q, s in product(inv, P if "d" in what else [None], P if "n" in what else [None]):
        rows = [e(a=add(kind[i], kind[p[i]]), t=1) for i in range(len(kind))]
        if q: rows += [e(a=add(kind[i]), b=add(kind[q[i]]), t=-1) for i in range(len(kind))]
        if s: rows += [e(b=add(kind[i]), r=add(kind[s[i]]), t=1) for i in range(len(kind))]
        n = 3*K; phases = rank([r for r in rows]); weak = 1
        # turnings that the force does not spoil: 3 (sum a) + (sum b) = 0.  Things left: how many phases these can move, less what the weak turn moves alone
        gens = [[1 if j == i else 0 for j in range(n)] for i in range(n)]; f = [3]*K + [1]*K + [0]*K
        keep = [[Q(g[j])*f[K] - Q(sum(x*y for x, y in zip(g, f)))*(1 if j == K else 0) for j in range(n)] + [0] for g in gens] + [[0]*n + [1]]
        move = lambda G: rank([[sum(x*y for x, y in zip(g, r)) for r in rows] for g in G])
        out.add((move(keep) - weak, move([[1 if j == i else 0 for j in range(n+1)] for i in range(n+1)]) - weak))
    return sorted(out, reverse=True)
print("left without weight, and in brackets with the one that the force spoils")
for name, kind in (("one family alone", (0,)), ("three signs", (0,1,2)), ("a direction, one and two", (0,1,1)), ("one kind that holds all three", (0,0,0))):
    print(f"   {name:32s}", " | ".join(f"{w}: " + " or ".join(f"{x} ({y})" for x, y in count(kind, k)) for w, k in (("u alone", "u"), ("u, d, e", "ud"), ("neutrals too", "udn"))))
# own spin a half times a direction: which terms go through with the parts a half and three halves
def mul(A, B): return [[sum(a*b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
def kron(A, B): return [[a*b for a in r for b in s] for r in A for s in B]
I = lambda n: [[1.0*(i == j) for j in range(n)] for i in range(n)]
s = [[[0,.5],[.5,0]], [[0,-.5j],[.5j,0]], [[.5,0],[0,-.5]]]; eps = lambda i,j,k: (i-j)*(j-k)*(k-i)/2
T = [[[-1j*eps(i,j,k) for k in range(3)] for j in range(3)] for i in range(3)]
plus = lambda *M: [[sum(x) for x in zip(*r)] for r in zip(*M)]
# spaces: true spin x own spin x direction
S = [kron(kron(x, I(2)), I(3)) for x in s]; O = [kron(kron(I(2), x), I(3)) for x in s]; V = [kron(kron(I(2), I(2)), x) for x in T]
OV = plus(*[mul(o, v) for o, v in zip(O, V)])            # 1/2 on three halves, - 1 on a half
comm = lambda A, B: max(abs(x - y) for r, q in zip(mul(A, B), mul(B, A)) for x, y in zip(r, q))
print("\ndoes it go through with the parts a half and three halves?")
for name, L in (("the room's carrying, at rest or bent (own spin and direction turned together)", [plus(o, v) for o, v in zip(O, V)]), ("own spin with direction", [OV]), ("the turn at a point (a number on each)", [[[-x for x in r] for r in I(12)]]),
                ("true spin with direction", [plus(*[mul(a, v) for a, v in zip(S, V)])]), ("a step along the direction, or a carrying of the label's own", V), ("true spin with own spin (the forms' own degree)", [plus(*[mul(a, o) for a, o in zip(S, O)])])):
    print(f"   {'yes' if max(comm(A, OV) for A in L) < 1e-12 else 'NO ':4s}{name}")
