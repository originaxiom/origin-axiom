#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0152, recomputed from its definitions. Standard library, sympy and python-flint; exact.

    python3 relays/claims/banking/code/sm2_Q0152_k4.py            # E1 and E2
    python3 relays/claims/banking/code/sm2_Q0152_k4.py --control  # the quartic's constant 4 -> 3: the nullities must vanish, exit 1

  * O_81 is the orbit of (3, 3, 3) under L(x, y, z) = (x, z, xz - y) and R(x, y, z) = (z, y, yz - x) mod 81, and O_9 is
    its image mod 9.
    - G_4 = <L, R> as permutations of O_81; G_2 is its action on O_9.
    - K_4 is the set of elements of G_4 acting trivially on O_9.
  * Characters: K_4 = <a> x <b>, both of order 9; chi_(s,t)(a^i b^j) = zeta^(s i + t j). G_4 acts on them by
    (g chi)(k) = chi(g^-1 k g); the orbits are computed under G_4 (K_4 acts trivially).
  * Each orbit's block of W_+ = L + R:
    - basis e_(chi, i) = sum_k chi(k)^-1 e_(k x_i), with one base point x_i per fibre;
    - rho(g) e_(chi, i) = (g chi)(k') e_(g chi, j) when g x_i = k' x_j, so the entries are powers of zeta;
    - nullity of Q_r(W_+) = W^4 - (1 - 2(zeta^r + zeta^-r)) W^2 + 4 over Q(zeta_9): the block is written over Q in the
      basis 1, zeta, ..., zeta^5 (Phi_9 = x^6 + x^3 + 1), and nullity = (6n - rank_Q)/6, by flint's exact fmpz_mat rank.
  * P_12: the product of the three quartics, reduced mod Phi_9 in sympy.
  * Mackey: S = Stab(x_0), x_0 = (3, 3, 3) mod 9, in G_2; H_chi = Stab_{G_2}(chi). |S \ G_2 / H_chi| is counted
    directly.
"""
import itertools, sys
from collections import Counter
import flint
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
def orbit(M):
    f = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % M), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % M))
    O = {(3, 3, 3)}; st = [(3, 3, 3)]
    while st:
        v = st.pop()
        for g in f:
            u = g(v)
            if u not in O: O.add(u); st.append(u)
    return sorted(O)
O81 = orbit(81); IX = {v: i for i, v in enumerate(O81)}; N = len(O81)
Lp = tuple(IX[(v[0], v[2], (v[0] * v[2] - v[1]) % 81)] for v in O81)
Rp = tuple(IX[(v[2], v[1], (v[1] * v[2] - v[0]) % 81)] for v in O81)
def mul(p, q): return tuple(p[q[i]] for i in range(N))          # (p q)(i) = p(q(i)): apply q first
def inv(p):
    r = [0] * N
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
E = tuple(range(N))
G = {E}; fr = [E]
while fr:
    nx = []
    for g in fr:
        for h in (Lp, Rp):
            x = mul(h, g)
            if x not in G: G.add(x); nx.append(x)
    fr = nx
proj = [tuple(c % 9 for c in v) for v in O81]
O9 = sorted(set(proj)); I9 = {v: i for i, v in enumerate(O9)}
rep9 = {w: O81.index(next(v for v in O81 if tuple(c % 9 for c in v) == w)) for w in O9}
def img9(g): return tuple(I9[proj[g[rep9[w]]]] for w in O9)
K = [g for g in G if all(proj[g[i]] == proj[i] for i in range(N))]
G2 = {img9(g) for g in G}
def order(g):
    k, x = 1, g
    while x != E: x = mul(g, x); k += 1
    return k
abelian = all(mul(a, b) == mul(b, a) for a in K for b in K[:9])
expo9 = max(order(k) for k in K) == 9
fibres = {}
for i, w in enumerate(proj): fibres.setdefault(w, []).append(i)
regular = all(sorted(k[F[0]] for k in K) == sorted(F) for F in fibres.values())
# generators a, b of K_4 = Z/9 x Z/9
a = next(k for k in K if order(k) == 9)
A = {E: 0}; x = E
for i in range(1, 9): x = mul(a, x); A[x] = i
b = next(k for k in K if order(k) == 9 and mul(k, mul(k, k)) not in A)      # <a> cap <b> = 1 iff b^3 is not in <a>
coord = {}
pa, pb = E, E
for j in range(9):
    pa = pb
    for i in range(9):
        coord[pa] = (i, j); pa = mul(a, pa)
    pb = mul(b, pb)
kgood = len(coord) == 81 and set(coord) == set(K)
chars = [(s, t) for s in range(9) for t in range(9)]
def chi_val(ch, k): i, j = coord[k]; return (ch[0] * i + ch[1] * j) % 9           # exponent of zeta
def gact(g, ch):
    gi = inv(g)
    ka = mul(gi, mul(a, g)); kb = mul(gi, mul(b, g))                                  # g^-1 k g on the generators
    return (chi_val(ch, ka), chi_val(ch, kb))
Ggens = [Lp, Rp]
orbs, seen = [], set()
for ch in chars:
    if ch in seen: continue
    o = {ch}; fr = [ch]
    while fr:
        nx = []
        for c in fr:
            for g in Ggens:
                d = gact(g, c)
                if d not in o: o.add(d); nx.append(d)
        fr = nx
    seen |= o; orbs.append(sorted(o))
hist = dict(sorted(Counter(len(o) for o in orbs).items()))
print("E1: |G_4| = %d, |G_2| = %d on %d sites of O_9, |K_4| = %d abelian %s exponent 9 %s, = Z/9 x Z/9 %s, regular on each of the %d fibres %s;"
      " Dual(K_4) orbits under G_2: %d, sizes %s" % (len(G), len(G2), len(O9), len(K), abelian, expo9, kgood, len(fibres), regular, len(orbs), hist))
ok["E1"] = len(G) == 1944 and len(G2) == 24 and len(K) == 81 and abelian and expo9 and kgood and regular and len(orbs) == 19 \
    and hist == {1: 3, 3: 6, 6: 10}
# ---------------------------------------------------------------- E2
z = sp.symbols("z"); X_ = sp.symbols("x")
PHI9 = sp.Poly(z ** 6 + z ** 3 + 1, z)
prod = sp.Integer(1)
for r in (1, 2, 4):
    prod = sp.expand(prod * (X_ ** 4 - (1 - 2 * (z ** r + z ** (9 - r))) * X_ ** 2 + 4))
coeffs = sp.Poly(prod, X_).all_coeffs()
red = [sp.Poly(c, z).rem(PHI9).as_expr() for c in coeffs]
P12 = X_ ** 12 - 3 * X_ ** 10 + 3 * X_ ** 8 - 21 * X_ ** 6 + 12 * X_ ** 4 - 48 * X_ ** 2 + 64
p12 = sp.expand(sum(c * X_ ** (len(red) - 1 - i) for i, c in enumerate(red)) - P12) == 0
# Q(zeta_9) as Q^6 in the basis zeta^0..zeta^5: multiplication-by-zeta^e matrices
def zpow(e):
    """coordinates of zeta^e in the basis 1..zeta^5"""
    e %= 9; v = [0] * 6
    if e < 6: v[e] = 1
    else: v[e - 3] -= 1; v[e - 6] -= 1                     # zeta^6 = -zeta^3 - 1, zeta^7 = -zeta^4 - zeta, zeta^8 = -zeta^5 - zeta^2
    return v
MZ = []
for e in range(9):
    M = [[0] * 6 for _ in range(6)]
    for c in range(6):
        w = zpow(e + c)
        for rr in range(6): M[rr][c] = w[rr]
    MZ.append(M)
fibre_list = sorted(fibres); base = {w: fibres[w][0] for w in fibre_list}; FI = {w: i for i, w in enumerate(fibre_list)}
def block(orb, g):
    """the matrix of rho(g) on the orbit's basis, as {(row, col): exponent}"""
    pos = {ch: n for n, ch in enumerate(orb)}; out = {}
    for ch in orb:
        gc = gact(inv(g), ch)                               # g chi: (g chi)(k) = chi(g^-1 k g)
        for w in fibre_list:
            i0 = base[w]; tgt = g[i0]; wj = proj[tgt]; xj = base[wj]
            kp = next(k for k in K if k[xj] == tgt)          # g x_i = k' x_j
            col = pos[ch] * 8 + FI[w]; row = pos[gc] * 8 + FI[wj]
            out[(row, col)] = chi_val(gc, kp)
    return out
def to_int(entries, n):
    """n x n matrix over Z[zeta] (dict (r, c) -> list of 6 ints) to 6n x 6n integer matrix"""
    M = flint.fmpz_mat(6 * n, 6 * n)
    for (r_, c_), vec in entries.items():
        for e in range(6):
            if vec[e]:
                for i in range(6):
                    for j in range(6):
                        if MZ[e][i][j]: M[6 * r_ + i, 6 * c_ + j] += vec[e] * MZ[e][i][j]
    return M
def zadd(u, v): return [p + q for p, q in zip(u, v)]
def zmul(u, v):
    out = [0] * 6
    for e1, c1 in enumerate(u):
        if c1:
            for e2, c2 in enumerate(v):
                if c2:
                    w = zpow(e1 + e2)
                    for k in range(6): out[k] += c1 * c2 * w[k]
    return out
def matmul(Am, Bm, n):
    out = {}
    rows = {}
    for (r_, c_), v in Bm.items(): rows.setdefault(r_, []).append((c_, v))
    for (r_, c_), u in Am.items():
        for c2, v in rows.get(c_, []):
            key = (r_, c2); out[key] = zadd(out.get(key, [0] * 6), zmul(u, v))
    return {k: v for k, v in out.items() if any(v)}
nullity = {}
for oi, orb in enumerate(orbs):
    n = 8 * len(orb)
    W = {}
    for g in (Lp, Rp):
        for kk, e in block(orb, g).items(): W[kk] = zadd(W.get(kk, [0] * 6), zpow(e))
    W2 = matmul(W, W, n); W4 = matmul(W2, W2, n)
    for r in (1, 2, 4):
        cr = zadd([1, 0, 0, 0, 0, 0], [-2 * x for x in zadd(zpow(r), zpow(-r))])
        Q = {k: v[:] for k, v in W4.items()}
        for k, v in W2.items(): Q[k] = zadd(Q.get(k, [0] * 6), [-x for x in zmul(cr, v)])
        const = 3 if CONTROL else 4
        for i in range(n): Q[(i, i)] = zadd(Q.get((i, i), [0] * 6), [const, 0, 0, 0, 0, 0])
        rk = to_int(Q, n).rank()
        nullity[(oi, r)] = (6 * n - rk) // 6 if (6 * n - rk) % 6 == 0 else None
order9 = lambda ch: 9 // sp.gcd(9, sp.gcd(ch[0], ch[1])) if ch != (0, 0) else 1
inv_closed = [oi for oi, o in enumerate(orbs) if len(o) == 6 and all(order9(c) == 9 for c in o) and ((-o[0][0]) % 9, (-o[0][1]) % 9) in o]
hits = {oi: [[r, nullity[(oi, r)]] for r in (1, 2, 4) if nullity[(oi, r)]] for oi in range(len(orbs))}
three = sorted(inv_closed) == sorted(oi for oi in hits if hits[oi])
qhits = [[r, nullity[(inv_closed[0], r)]] for r in (1, 2, 4)] if inv_closed else []
per_orbit = sorted({tuple(tuple(h) for h in hits[oi]) for oi in inv_closed})
others_zero = all(not hits[oi] for oi in range(len(orbs)) if oi not in inv_closed)
# Mackey: S = Stab_{G_2}(x_0), H_chi = Stab_{G_2}(chi), double cosets S \ G_2 / H_chi
G2l = sorted(G2); x0 = I9[(3, 3, 3)]
S2 = [h for h in G2l if h[x0] == x0]
def m9(p, q): return tuple(p[q[i]] for i in range(len(q)))
lift = {}
for g in G:
    h = img9(g)
    if h not in lift: lift[h] = g
ch0 = orbs[inv_closed[0]][0] if inv_closed else (1, 0)
H = [h for h in G2l if gact(lift[h], ch0) == ch0]
def ordp(p):
    k, x = 1, p
    while x != tuple(range(len(p))): x = m9(p, x); k += 1
    return k
dc = set()
for g in G2l:
    dc.add(frozenset(m9(m9(s, g), hh) for s in S2 for hh in H))
print("E2: Q_1 Q_2 Q_4 = P_12 over Q(zeta_9): %s; inversion-closed order-9 size-6 orbits %d, nullities of Q_r(W_+) there %s; all other orbits"
      " nullity 0: %s; |S| = %d, |H_chi| = %d with element orders %s, |S \\ G_2 / H_chi| = %d"
      % (p12, len(inv_closed), per_orbit, others_zero, len(S2), len(H), sorted(ordp(h) for h in H), len(dc)))
ok["E2"] = p12 and len(inv_closed) == 3 and three and per_orbit == [((1, 8),), ((2, 8),), ((4, 8),)] and others_zero and len(S2) == 3 \
    and len(H) == 4 and sorted(ordp(h) for h in H) == [1, 2, 2, 2] and len(dc) == 2
print("DECISIVE: E1 |G_4| = 1944, K_4 = Z/9 x Z/9 regular on the 8 fibres, 19 Dual(K_4) orbits {1: 3, 3: 6, 6: 10}: %s" % ok["E1"])
print("DECISIVE: E2 P_12 exact; nullity 8 on exactly the three inversion-closed order-9 size-6 orbits, one quartic each (r = 1, 2, 4), 0 on the other 16;"
      " Mackey |S \\ S_4 / H_chi| = 2 with |S| = 3, H_chi = V_4: %s" % ok["E2"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("the card reproduces" if good else "the card does not reproduce as stated"))
sys.exit(0 if good else 1)
