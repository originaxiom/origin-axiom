#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0095's checkable parts (the second refiling of Q0065, after Q0082): the exact-order-30 points under M = LR and the set P96;
the cube matrices W(T), W(S), W(M); the D_5 cover 8^3_4 of m004 and its cusps. The standard library only.

    python3 relays/claims/banking/code/sm2_Q0095_cube.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0095_cube.py --control  # W(S) = I in place of the swap: the group orders must fail
"""
import math, sys
from fractions import Fraction as Fr
CONTROL = "--control" in sys.argv
ok = {}
N = 30
pts = [(a, b) for a in range(N) for b in range(N) if math.lcm(N // math.gcd(a, N), N // math.gcd(b, N)) == N]
act = lambda v, k: v if k == 0 else act(((v[0] * 2 + v[1] * 1) % N, (v[0] * 1 + v[1] * 1) % N), k - 1)   # (a, b) M, M = [[2,1],[1,1]]
def ordM():
    v = [(1, 0), (0, 1)]
    for k in range(1, 200):
        if all(act(u, k) == u for u in v): return k
o = ordM()
fixed = {k: [v for v in pts if act(v, k) == v] for k in range(1, 60) if 60 % k == 0}
kmin = min(k for k in fixed if fixed[k])
P96 = {((6 * j + 15 * e2a + 10 * e3a) % N, (12 * j + 15 * e2b + 10 * e3b) % N)
       for j in range(1, 5) for (e2a, e2b) in ((1, 0), (0, 1), (1, 1)) for (e3a, e3b) in ((x, y) for x in range(3) for y in range(3) if (x, y) != (0, 0))}
same = set(fixed[kmin]) == P96
F = set(fixed[kmin]); orbits = []
while F:
    v = min(F); o_ = []; u = v
    while True:
        o_.append(u); u = act(u, 1)
        if u == v: break
    F -= set(o_); orbits.append((len(o_), o_[0]))
print("DECISIVE: %d exact-order-30 points; ord(M mod 30) = %d; least divisor k < 60 of 60 with a fixed point %d, fixing %d points, equal "
      "to P96 as defined: %s; orbits %d of sizes %s; min(P96) = %s (the card says (1/30, 7/30), which is in P96: %s)" % (len(pts), o, kmin,
      len(fixed[kmin]), same, len(orbits), sorted({s for s, _ in orbits}), "(%s, %s)" % tuple(Fr(t, N) for t in min(P96)), (1, 7) in P96))
ok["cover"] = len(pts) == 576 and o == 60 and kmin == 12 and len(fixed[12]) == 96 and same and len(orbits) == 8 and {s for s, _ in orbits} == {12}
mm = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)) for i in range(3))
I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
WT = ((0, 0, 1), (0, 1, 0), (-1, 0, 0)); WS = I3 if CONTROL else ((0, 1, 0), (1, 0, 0), (0, 0, 1)); WM = ((0, 1, 0), (0, 0, -1), (-1, 0, 0))
G = {I3}; st = [I3]
while st:
    g = st.pop()
    for h in (WT, WS):
        u = mm(h, g)
        if u not in G: G.add(u); st.append(u)
neg = lambda A: tuple(tuple(-x for x in r) for r in A)
proj = {min(g, neg(g)) for g in G}
def order(A):
    P, k = A, 1
    while P != I3: P, k = mm(P, A), k + 1
    return k
print("DECISIVE: |<W(T), W(S)>| = %d, modulo +-I_3 %d; ord W(M) = %d; W(M) in the group: %s" % (len(G), len(proj), order(WM), WM in G))
ok["cube"] = len(G) == 48 and len(proj) == 24 and order(WM) == 3
# 8^3_4: the D_5 cover of m004
pa, pb = (0, 4, 3, 2, 1), (1, 0, 4, 3, 2)
inv = lambda p: tuple(sorted(range(5), key=lambda i: p[i]))
gen = {"a": pa, "b": pb, "A": inv(pa), "B": inv(pb)}
def word(w_):                  # left to right: the permutation of the word read as a right action
    p = tuple(range(5))
    for c in w_: p = tuple(gen[c][p[i]] for i in range(5))
    return p
rel = word("aBAbaBabAB") == tuple(range(5))
pl = word("bABaaBAb")
H = {tuple(range(5))}; st = [tuple(range(5))]
while st:
    g = st.pop()
    for h in (pa, pb):
        u = tuple(h[g[i]] for i in range(5))
        if u not in H: H.add(u); st.append(u)
seen, degs = set(), []
for i in range(5):
    if i in seen: continue
    o_ = {i}; st = [i]
    while st:
        j = st.pop()
        for p in (pa, pl):
            if p[j] not in o_: o_.add(p[j]); st.append(p[j])
    seen |= o_; degs.append(len(o_))
print("DECISIVE: 8^3_4: the relator a B A b a B a b A B is the identity on (p_a, p_b): %s; the group has order %d, transitive; p_l = id: %s; "
      "cusps (orbits of <p_a, p_l>) of degrees %s" % (rel, len(H), pl == tuple(range(5)), sorted(degs)))
ok["cover834"] = rel and len(H) == 10 and pl == tuple(range(5)) and sorted(degs) == [1, 2, 2]
print("NOT COMPUTED: the Frame C readout Y_hat_sec, its SL(2, Z) covariance to 1e-28, the cut-free Floquet values 0.98344 and 0.20276 and "
      "the Haar and inversion checks: the card does not define the Green kernel F_u, and the Lame collar L_2 needs an accessory-parameter solve")
print("RESULT: %s; the card is not decidable as filed" % ", ".join("%s %s" % (k, "holds" if v else "fails") for k, v in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
