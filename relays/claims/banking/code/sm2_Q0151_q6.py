#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0151, recomputed from its definitions. Standard library, sympy and python-flint; exact.

    python3 relays/claims/banking/code/sm2_Q0151_q6.py            # E1 and E2
    python3 relays/claims/banking/code/sm2_Q0151_q6.py --control  # W_tot with L alone (no L^-1): the pairing counts move, exit 1

  * O_M is the orbit of (3, 3, 3) under L and R mod M; C(x, y, z) = (y, z, x), which lies in G_M = <L, R>
    (R^-1 L = C over Z).
  * Groups as permutations. The card does not name its map G_3 -> S_3. G_3 has exactly one kernel of a surjection
    onto S_3; that is V_4 K_3, and it fixes N_3.
  * Q_6 is the set of N_3-orbits on O_27. The character check compares |Fix_{O_27}(g)| with |Fix_{Q_6}(g)| on G_3 \ N_3,
    and |Fix_{O_81}(g)| with |Fix_{Q_6}(g mod 27)| on G_4 \ pi^-1(N_3).
  * |G_p^ab| comes from sympy's Schreier-Sims (G_5 and G_7 are far too large to list).
  * W_tot = sum_j C^j (L + L^-1) C^-j, as integer matrices on H_0 (C-invariants: fixed points and orbit sums) and on
    H_ch = ker(1 + C + C^2) (per 3-orbit, e_v - e_Cv and e_Cv - e_C2v).
    - Characteristic polynomials by flint. charpoly(H_1) is the square root of charpoly(H_ch), because H_1 and H_2 are
      conjugate and W_tot is real symmetric.
    - Pairing (multiplicity-aware, which the card's numbers need): an irreducible f of multiplicity e in H_1 pairs
      min(e, e_0) copies, with e_0 the multiplicity of 2^d f(x/2) in H_0. The rest are unpaired.
    - Q_6 x O_p carries L and C diagonally.
Checked at k = 3 (O_135, O_189), and at k = 4 for the character identity. "For all k >= 3" is the card's argument,
not computed here.
"""
import itertools, sys, time
from collections import Counter
import flint
from sympy.combinatorics import Permutation, PermutationGroup

CONTROL = "--control" in sys.argv
ok = {}
def orbit(M):
    f = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % M), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % M))
    O = {(3 % M, 3 % M, 3 % M)}; st = list(O)
    while st:
        v = st.pop()
        for g in f:
            u = g(v)
            if u not in O: O.add(u); st.append(u)
    return sorted(O)
def perms(M):
    O = orbit(M); ix = {v: i for i, v in enumerate(O)}
    L = tuple(ix[(v[0], v[2], (v[0] * v[2] - v[1]) % M)] for v in O)
    R = tuple(ix[(v[2], v[1], (v[1] * v[2] - v[0]) % M)] for v in O)
    C = tuple(ix[(v[1], v[2], v[0])] for v in O) if all((v[1], v[2], v[0]) in ix for v in O) else None
    return O, ix, L, R, C
def mul(p, q): return tuple(p[i] for i in q)       # apply q then p
def group(gens):
    n = len(gens[0]); E = tuple(range(n)); G = {E}; fr = [E]
    while fr:
        nx = []
        for g in fr:
            for h in gens:
                x = mul(h, g)
                if x not in G: G.add(x); nx.append(x)
        fr = nx
    return G
def inv(p):
    r = [0] * len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)

O27, ix27, L3, R3, C3 = perms(27)
G3 = group([L3, R3])
E = tuple(range(len(O27))); wd = {E: ()}; fr = [E]
while fr:
    nx = []
    for g in fr:
        for i, h in enumerate((L3, R3)):
            x = mul(h, g)
            if x not in wd: wd[x] = wd[g] + (i,); nx.append(x)
    fr = nx
S3 = list(itertools.permutations(range(3)))
def m3(p, q): return tuple(p[i] for i in q)
kers = set()
for a, b in itertools.product(S3, repeat=2):
    phi = {}
    for g, w in wd.items():
        x = (0, 1, 2)
        for i in w: x = m3((a, b)[i], x)
        phi[g] = x
    if all(phi[mul(h, g)] == m3(hh, phi[g]) for g in G3 for h, hh in ((L3, a), (R3, b))) and len(set(phi.values())) == 6:
        kers.add(frozenset(g for g in G3 if phi[g] == (0, 1, 2)))
PG3 = PermutationGroup([Permutation(list(L3)), Permutation(list(R3))])
comm = {tuple(p.array_form) for p in PG3.derived_subgroup().generate()}
K = next(iter(kers)); N3 = K & comm
Qs, seen = [], set()
for i in range(len(O27)):
    if i in seen: continue
    o = frozenset(x[i] for x in N3); seen |= o; Qs.append(o)
qix = {i: n for n, q in enumerate(Qs) for i in q}
def onQ(g): return tuple(qix[g[next(iter(q))]] for q in Qs)
fixQC = sum(1 for n in range(len(Qs)) if onQ(C3)[n] == n)
bad3 = sum(1 for g in G3 if g not in N3 and sum(1 for i in range(72) if g[i] == i) != sum(1 for n in range(6) if onQ(g)[n] == n))
fix3 = [g for g in G3 if g not in N3 and sum(1 for n in range(6) if onQ(g)[n] == n) == 3]
conjC = {mul(mul(h, C3), inv(h)) for h in G3} | {mul(mul(h, inv(C3)), inv(h)) for h in G3}
O81, ix81, L4, R4, C4 = perms(81)
G4 = group([L4, R4]); proj = [ix27[tuple(c % 27 for c in v)] for v in O81]
rep = {}
for i, j in enumerate(proj): rep.setdefault(j, i)
def down(g): return tuple(proj[g[rep[j]]] for j in range(72))
bad4 = cnt4 = 0
for g in G4:
    d = down(g)
    if d in N3: continue
    cnt4 += 1
    if sum(1 for i in range(len(O81)) if g[i] == i) != sum(1 for n in range(6) if onQ(d)[n] == n): bad4 += 1
ab = []
for p in (5, 7):
    Op, _, Lp, Rp, Cp = perms(p); PG = PermutationGroup([Permutation(list(Lp)), Permutation(list(Rp))])
    ab.append(PG.order() // PG.derived_subgroup().order())
sizes = {M: (len(orbit(M)), len(orbit(a)) * len(orbit(b))) for M, a, b in ((45, 9, 5), (63, 9, 7), (135, 27, 5), (189, 27, 7))}
print("E1: |G_3| = %d with C in G_3 %s; surjections G_3 -> S_3 have %d kernel(s), of order %s; |[G_3, G_3]| = %d; |N_3| = %d; |Q_6| = %d (orbits of %s);"
      " |Fix_{Q_6}(C)| = %d; G_3 \\ N_3: %d elements, %d mismatches, %d with 3 fixed points, all conjugate to C or C^-1 %s; G_4 \\ pi^-1(N_3): %d"
      " elements, %d mismatches; |G_5^ab|, |G_7^ab| = %s; |O_M| = |O_a||O_b|: %s"
      % (len(G3), C3 in G3, len(kers), [len(k) for k in kers], len(comm), len(N3), len(Qs), sorted({len(q) for q in Qs}), fixQC,
         len(G3) - len(N3), bad3, len(fix3), all(g in conjC for g in fix3), cnt4, bad4, ab, {M: v[0] == v[1] for M, v in sizes.items()}))
ok["E1"] = len(G3) == 216 and C3 in G3 and len(kers) == 1 and len(K) == 36 and len(comm) == 36 and len(N3) == 12 and len(Qs) == 6 \
    and fixQC == 3 and len(G3) - len(N3) == 204 and bad3 == 0 and len(fix3) == 48 and all(g in conjC for g in fix3) \
    and cnt4 == 1836 and bad4 == 0 and ab == [2, 2] and all(v[0] == v[1] for v in sizes.values())
# ---------------------------------------------------------------- E2
def pow_(p, j):
    r = tuple(range(len(p)))
    for _ in range(j): r = mul(p, r)
    return r
def wtot_blocks(n, L, C):
    Li = inv(L); Ci = inv(C)
    gs = []
    for j in range(3):
        gs.append(mul(mul(pow_(C, j), L), pow_(Ci, j)))
        if not CONTROL: gs.append(mul(mul(pow_(C, j), Li), pow_(Ci, j)))
    def apply(vec):
        out = [0] * n
        for g in gs:
            for i in range(n): out[g[i]] += vec[i]
        return out
    orbs, seen = [], set()
    for i in range(n):
        if i in seen: continue
        o = [i, C[i], C[C[i]]]
        if o[1] == i: orbs.append([i]); seen.add(i)
        else: orbs.append(o); seen |= set(o)
    fixd = [o for o in orbs if len(o) == 1]; tri = [o for o in orbs if len(o) == 3]
    B0 = [[o[0]] for o in fixd] + tri
    M0 = flint.fmpz_mat(len(B0), len(B0))
    for c, o in enumerate(B0):
        v = [0] * n
        for i in o: v[i] = 1
        w = apply(v)
        for r, o2 in enumerate(B0): M0[r, c] = w[o2[0]]
    Mc = flint.fmpz_mat(2 * len(tri), 2 * len(tri))
    for t, o in enumerate(tri):
        for k, pat in enumerate(((1, -1, 0), (0, 1, -1))):
            v = [0] * n
            for i, cc in zip(o, pat): v[i] = cc
            w = apply(v)
            for t2, o2 in enumerate(tri):
                aa, bb = w[o2[0]], w[o2[1]]
                Mc[2 * t2, 2 * t + k] = aa; Mc[2 * t2 + 1, 2 * t + k] = aa + bb
    return M0, Mc
def pairing(M0, Mc):
    f0 = list(M0.charpoly().factor()[1]); fc = Mc.charpoly().factor()[1]
    paired, unpaired, unp, prd = 0, 0, Counter(), Counter()
    for f, e in fc:
        if e % 2: return None
        e //= 2; d = f.degree()
        g = flint.fmpz_poly([int(f[i]) * 2 ** (d - i) for i in range(d + 1)])
        c = g.content(); g = g / c if c != 1 else g
        e0 = next((m for h, m in f0 if g == h or g == -h), 0)
        k = min(e, e0); paired += d * k; unpaired += d * (e - k)
        if e - k: unp[str(f)] += e - k
        if k: prd[str(f)] += k
    return paired, unpaired, unp, prd
RES = {}
for M in (45, 63, 135, 189):
    O, ix, L, R, C = perms(M); RES[M] = pairing(*wtot_blocks(len(O), L, C))
for p in (5, 7):
    Op, ixp, Lp, Rp, Cp = perms(p); Lq, Cq = onQ(L3), onQ(C3); m = len(Op)
    Lpr = tuple(Lq[a] * m + Lp[b] for a in range(6) for b in range(m)); Cpr = tuple(Cq[a] * m + Cp[b] for a in range(6) for b in range(m))
    RES[("Q6", p)] = pairing(*wtot_blocks(6 * m, Lpr, Cpr))
if any(r is None for r in RES.values()):
    print("E2: a characteristic polynomial on H_ch is not a square (W_tot not symmetric): no pairing")
    RES = {k: (r if r is not None else (0, 0, Counter(), Counter())) for k, r in RES.items()}
for key, r in RES.items():
    print("   %s: H_1 modes paired %d, unpaired %d; unpaired factors %s" % (key if isinstance(key, tuple) else "O_%d" % key, r[0], r[1], dict(sorted(r[2].items()))))
want63 = Counter({"x + (-1)": 2, "x + 1": 2, "x^2 + (-2)*x + (-1)": 1, "x^2 + 2*x + (-1)": 1})     # (x^2 - 1)^2 in irreducible factors
ok["E2"] = RES[45][0] == 4 and RES[63][0] == 8 and RES[63][3] == want63 and RES[189][0] == 663 and RES[189][1] == 8 \
    and RES[135][1] == 10 and RES[135][2] == RES[("Q6", 5)][2] and RES[189][2] == RES[("Q6", 7)][2] \
    and sorted(RES[189][2].values()) == [1, 1, 1, 1] and all(k.startswith('x^2 ') for k in RES[189][2])
print("O_63's paired factors: %s" % dict(sorted(RES[63][3].items())))
print("DECISIVE: E1 [G_3, G_3] 36, the unique S_3 kernel 36, N_3 12, Q_6 6 with |Fix(C)| = 3; |G_5^ab| = |G_7^ab| = 2; the fixed-point"
      " identity on all 204 elements of G_3 \\ N_3 and all 1836 of G_4 \\ pi^-1(N_3), the 48 fix-3 elements conjugate to C^+-1: %s" % ok["E1"])
print("DECISIVE: E2 (multiplicity-aware pairing) O_45 4 paired, O_63 8 paired ((x^2 - 1)^2 (x^2 - 2x - 1)(x^2 + 2x - 1)), O_189 663 of 671"
      " paired with 8 unpaired (four quadratics), O_135 10 unpaired; the unpaired factors of O_135 and O_189 equal those of Q_6 x O_5 and"
      " Q_6 x O_7: %s" % ok["E2"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("the card reproduces (at k = 3; all k >= 3 is the card's argument)" if good else "the card does not reproduce as stated"))
sys.exit(0 if good else 1)
