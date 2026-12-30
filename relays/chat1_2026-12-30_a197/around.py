#!/usr/bin/env python3
"""P-993: a history that is our space. Exact, whole numbers only; nothing measured.
(1) Letters: SU(N) on the products of an even number of N letters, left-handed in four dimensions. A hand: is it unlike its own opposite?
    Sum: the anomaly, by the cube of a general diagonal charge. Which N pass, and which is the least? The odd products too.
(2) Signs on two records: how the add L (x -> x, y -> x y) and the exchange P act on the three signs; the tick; is matter with the three signs one thing
    that cannot be taken apart (the group made by diag of signs and the ring)? For all runs of up to eight adds: does the run turn the three round
    (one thing), exchange two (one and two), or leave each (three things)?
(3) On which closed spaces do the three signs live? (a) left open; (b) closed with 'done twice is nothing'; there a sign has to be kept by the run."""
import itertools, sympy as sp
from math import comb
print("(1)")
def cubes(N, par):
    q = [3*i*i + i + 1 for i in range(N - 1)]; q.append(-sum(q)); return sum(sum(s)**3 for k in range(par, N + 1, 2) for s in itertools.combinations(q, k))
def hand(N, par):
    q = [3*i*i + i + 1 for i in range(N - 1)]; q.append(-sum(q)); w = sorted(sum(s) for k in range(par, N + 1, 2) for s in itertools.combinations(q, k)); return w != sorted(-v for v in w)
for N in range(2, 10): print(f"    {N} letters: even products: hand {hand(N,0)}, sum vanishes {cubes(N,0)==0} | odd products: hand {hand(N,1)}, sum vanishes {cubes(N,1)==0}")
print("    the least with a hand and a sum that vanishes:", min(N for N in range(2, 10) if hand(N, 0) and cubes(N, 0) == 0))
print("(2)")
L = ((1, 1), (0, 1)); P = ((0, 1), (1, 0)); mul = lambda A, B: tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1)); F = mul(L, P)
signs = [(1, 0), (0, 1), (1, 1)]; act = lambda M: tuple(signs.index(tuple(sum(s[i]*M[i][j] for i in (0, 1)) % 2 for j in (0, 1))) for s in signs)
print("    add:", act(L), " exchange:", act(P), " tick:", act(F))
kind = lambda p: {3: "three things", 1: "one and two", 0: "one thing"}[sum(p[i] == i for i in range(3))]
Dx, Dy = sp.diag(-1, 1, -1), sp.diag(1, -1, -1); p = act(F); R = sp.zeros(3); 
for i in range(3): R[i, p[i]] = 1
A = sp.Matrix(3, 3, sp.symbols('a:9')); com = sp.solve(list(A*Dx - Dx*A) + list(A*R - R*A), list(A), dict=True)[0]; print("    what goes with the signs and the tick:", A.subs(com).free_symbols, "number(s) free ->", "cannot be taken apart" if len(A.subs(com).free_symbols) == 1 else "can")
G = {tuple(sp.eye(3))}; fr = [sp.eye(3)]
while fr:
    nx = []
    for g in fr:
        for h in (Dx, Dy, R):
            m = g*h
            if tuple(m) not in G: G.add(tuple(m)); nx.append(m)
    fr = nx
print("    the group they make has", len(G), "elements")
tab = {}
def cyc(w): return min(w[i:] + w[:i] for i in range(len(w)))
seen = set()
for n in range(1, 9):                                        # a run: ticks (F) and adds (L) in a ring; the number of adds in all is its length
    for w in itertools.product("LF", repeat=n):
        w = cyc("".join(w))
        if w in seen: continue
        seen.add(w); M = ((1, 0), (0, 1))
        for ch in w: M = mul(M, L if ch == "L" else F)
        odd = w.count("F") % 2; tr = M[0][0] + M[1][1]; k = kind(act(M)); tab.setdefault((odd, k), []).append((w, tr))
print("(3) runs of up to eight adds, all rings of L and F:")
for (odd, k), v in sorted(tab.items()): print(f"    {'odd ' if odd else 'even'} {k:13s}: {len(v):3d}", "traces mod 2:", {t % 2 for _, t in v}, " first:", [w for w, _ in v[:4]])
