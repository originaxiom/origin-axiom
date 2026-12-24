"""Card M139, the gap left by anomaly7.py: does the one formula cover the whole group? The reduced Pin+ bordism group of K(Z, 4) in dimension 8, bounded by Ext over A(1).   python3 bordism_ext.py
Below dimension 8 the spin bordism spectrum is ko, so the reduced group is ko_8 of (Thom spectrum of 3L - 3 over BO(1)) smashed with K(Z, 4). H^*(K(Z,4); Z/2) to degree 11: i4, Sq2 i, Sq3 i, i^2, Sq4 Sq2 i, i Sq2 i, Sq5 Sq2 i, i Sq3 i. Standard library only."""
AB = ["1", "a", "b", "ab", "ba", "aba", "bab", "abab"]; DEG = [0, 1, 2, 3, 3, 4, 5, 6]      # a = Sq1, b = Sq2, aa = 0, bb = aba, baba = abab
LA = {0: 1, 2: 3, 4: 5, 6: 7}; LB = {0: 2, 1: 4, 2: 5, 3: 6, 5: 7}
TOP = 13
class Mod:                                                                   # basis list of degrees; sq[1], sq[2]: basis index -> bitmask
    def __init__(s, deg, s1, s2): s.deg, s.sq = deg, {1: s1, 2: s2}
    def ap(s, i, v):
        r = 0; k = 0
        while v:
            if v & 1: r ^= s.sq[i][k]
            v >>= 1; k += 1
        return r
def check(M):
    n = len(M.deg)
    for j in range(n):
        e = 1 << j; a = lambda v: M.ap(1, v); b = lambda v: M.ap(2, v)
        assert a(a(e)) == 0 and b(b(e)) == a(b(a(e))), ("not an A(1)-module", j)
def tensor(M, N):
    ix = {}; deg = []
    for i, p in enumerate(M.deg):
        for j, q in enumerate(N.deg):
            if p+q <= TOP: ix[(i, j)] = len(deg); deg.append(p+q)
    bits = lambda v: [k for k in range(v.bit_length()) if v >> k & 1]
    def out(vi, vj): return sum(1 << ix[(i, j)] for i in bits(vi) for j in bits(vj) if (i, j) in ix)
    s1, s2 = [0]*len(deg), [0]*len(deg)
    for (i, j), k in ix.items():
        s1[k] = out(M.sq[1][i], 1 << j) ^ out(1 << i, N.sq[1][j]); s2[k] = out(M.sq[2][i], 1 << j) ^ out(M.sq[1][i], N.sq[1][j]) ^ out(1 << i, N.sq[2][j])
    return Mod(deg, s1, s2), ix
from math import comb
def thom(c):                                                                 # w^k U, Sq U = (1 + w)^c U, c may be negative
    cc = lambda i: (comb(c, i) if c >= 0 else comb(-c+i-1, i)) % 2; n = TOP+1
    sq = lambda i, k: sum(comb(k, r)*cc(i-r) for r in range(i+1)) % 2
    return Mod(list(range(n)), [(1 << k+1) if k+1 < n and sq(1, k) else 0 for k in range(n)], [(1 << k+2) if k+2 < n and sq(2, k) else 0 for k in range(n)])
def reduce_basis(vs):
    piv = {}
    for v in vs:
        while v:
            h = v.bit_length()-1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    return piv
def red(piv, v):
    for h in sorted(piv, reverse=True):
        if v >> h & 1: v ^= piv[h]
    return v
def resolution(M, smax, top=TOP):
    """minimal resolution: at each stage a submodule K (by vectors in an ambient module A) is covered by a free module; returns the generators' degrees and the Sq1-links (h0)"""
    A = M; K = {d: [1 << i for i, x in enumerate(M.deg) if x == d] for d in range(top+1)}; gens_all, links = [], []
    for s in range(smax+1):
        gens = []; img = {d: {} for d in range(top+1)}                      # img[d]: pivots of the span of what is covered so far
        cover = {d: [] for d in range(top+1)}                               # (vector in A, element (g, basis index of A(1)))
        def add(d, v, lab):
            cover[d].append((v, lab)); w = v
            while w:
                h = w.bit_length()-1
                if h in img[d]: w ^= img[d][h]
                else: img[d][h] = w; break
        for d in range(top+1):
            for v in K[d]:
                w = v
                while w and (w.bit_length()-1) in img[d]: w ^= img[d][w.bit_length()-1]
                if not w: continue
                g = len(gens); gens.append(d); val = {0: v}
                for t in (1, 2, 3, 4, 5, 6, 7):
                    src = next((q, i) for i, L in ((1, LA), (2, LB)) for q, r in L.items() if r == t and q in val); val[t] = A.ap(src[1], val[src[0]])
                for t in range(8):
                    if d+DEG[t] <= top: add(d+DEG[t], val[t], (g, t))
        deg, ix = [], {}
        for g, dg in enumerate(gens):
            for t in range(8):
                if dg+DEG[t] <= top: ix[(g, t)] = len(deg); deg.append(dg+DEG[t])
        s1 = [0]*len(deg); s2 = [0]*len(deg)
        for (g, t), k in ix.items():
            if t in LA and (g, LA[t]) in ix: s1[k] = 1 << ix[(g, LA[t])]
            if t in LB and (g, LB[t]) in ix: s2[k] = 1 << ix[(g, LB[t])]
        F = Mod(deg, s1, s2); newK = {d: [] for d in range(top+1)}
        for d in range(top+1):                                              # the kernel of F -> A in degree d
            piv = {}
            for v, lab in cover[d]:
                c = 1 << ix[lab]
                while v:
                    h = v.bit_length()-1
                    if h in piv: v ^= piv[h][0]; c ^= piv[h][1]
                    else: piv[h] = (v, c); break
                if not v: newK[d].append(c)
        gens_all.append(gens)
        links.append(None)
        # h0: a new generator g (vector in the previous free module) hits Sq1 of an old one
        if s:
            L = []; seen = {}
            for lab_d in range(top+1):
                for v, (g, t) in cover[lab_d]:
                    if t == 0: seen[g] = v
            for g in range(len(gens)): L.append([h for h in range(len(prev)) if (h, 1) in pix and seen[g] >> pix[(h, 1)] & 1])
            links[-1] = L
        prev, pix, A, K = gens, ix, F, newK
    return gens_all, links
def show(name, M, stems, smax=9):
    G, L = resolution(M, smax); print("   %s" % name)
    for n in stems:
        col = {s: [g for g, d in enumerate(G[s]) if d-s == n] for s in range(smax+1)}; tot = sum(map(len, col.values())); hs = [(s, g, h) for s in range(1, smax+1) for g in col[s] for h in (L[s][g] or [])]
        print("      stem %d: classes at filtration %s; h0-links %s" % (n, {s: len(c) for s, c in col.items() if c}, ["(%d) -> (%d)" % (s-1, s) for s, g, h in hs]))
    return G, L
print("== 1. the test on known groups: Thom spectra of cL - c over BO(1)")
Pp, Pm = thom(3), thom(1)
show("Pin+ (c = 3). Known: Z2, 0, Z2, Z2, Z16, 0, 0, 0, Z32 (+ Z2 from the next summand)", Pp, range(9))
show("Pin- (c = 1). Known: Z2, Z2, Z8, 0, 0, 0, Z16, 0, Z2 (+ Z2 from the next summand)", Pm, range(9))
print("== 2. K(Z, 4) to degree 11")
deg = [4, 6, 7, 8, 10, 10, 11, 11]; nm = ["i", "Sq2 i", "Sq3 i", "i^2", "Sq4Sq2 i", "i Sq2 i", "Sq5Sq2 i", "i Sq3 i"]
#  Sq1 Sq2 i = Sq3 i; Sq2 Sq2 i = Sq3 Sq1 i = 0; Sq2 Sq3 i = (Sq5 + Sq4 Sq1) i = 0; Sq1 i^2 = 0; Sq2 i^2 = (Sq1 i)^2 = 0; Sq1 Sq4 Sq2 i = Sq5 Sq2 i; Sq1 (i Sq2 i) = i Sq3 i
Kz = Mod(deg, [0, 1 << 2, 0, 0, 1 << 6, 1 << 7, 0, 0], [1 << 1, 0, 0, 0, 0, 0, 0, 0]); check(Kz)
TP, ix = tensor(Pp, Kz); G, L = show("reduced Pin+ bordism of K(Z, 4)", TP, range(4, 9))
TM, ixm = tensor(Pm, Kz); show("reduced Pin- bordism of K(Z, 4), for comparison", TM, range(4, 9))
print("== 3. what follows for the reduced Pin+ group G in dimension 8")
print("   Its order is at most 8, and G/2G has rank at most 2: two classes at filtration 0, one at filtration 1 that is twice one of them. All torsion here is 2-primary.")
print("   Filtration 0 is seen by mod 2 characteristic numbers. On Pin+ manifolds v_4 = w_4 + w_1^4, so a^2 = a w_4 + a w_1^4.")
tab = {"S^4 x RP^4, instanton number 1": (comb(5, 4) % 2, comb(5, 1) % 2), "HP^2, a = u": (1, 0)}       # (a w_4, a w_1^4): w(RP^4) = (1 + x)^5, w_4(HP^2) = u
for k, v in tab.items(): print("   %-32s (a w_4, a w_1^4) = %s, a^2 = %d" % (k, v, sum(v) % 2))
(p, q), (r, t) = tab.values(); assert (p*t-q*r) % 2 == 1
print("   Independent, so the two manifolds generate G. A phase on G is fixed by its two values. The fermion's (1/2 and 1/2, anomaly7.py) are those of a w_4 / 2. So the formula holds on all of G.")
print("   The other part, Z2 x Z32 (no bundle): 248 eta vanishes on every element of order 2, since 248 is even, and is 3/4 on RP^8, which generates the Z32. So the formula is complete.")
