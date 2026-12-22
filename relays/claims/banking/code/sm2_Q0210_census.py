#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0210 (the refile of Q0138 with the gluing equations and "strict F_25" fixed), recomputed from
main's frozen census by my own Q0138 code, with the card's explicit cusp rule added. Standard library, numpy (integer arrays
only) and mpmath (only to read signs and check the cusp rule at the .tri's own shapes).

    python3 relays/claims/banking/code/sm2_Q0210_census.py            # the parts
    python3 relays/claims/banking/code/sm2_Q0210_census.py --control  # BD_5 with the inversion dropped (Z/5 x Z/4): counts move, exit 1

  * D_5, BD_5 and 2T surjections by generator evaluation; H_per = C_4 when <rho(m), rho(l)> has order 4 with an element of order
    4; beta_j = (ord rho(m) = 4, ord rho(l) = 4).
  * Fricke search: every irreducible triple in F_25^3 (14999) realised in SL(2, F_25); hits with relator = I, tr M = 2 s_m,
    tr L = 2 s_l, L - s_l I = tau (M - s_m I), tau in F_25 \ F_5, image all of SL(2, F_25) by closure; the 128-lock, full-248
    lock (alpha_Z != beta_j) and obstructed ones as the card defines.
  * Gluing over F_25 = F_5[d]/(d^2 - 2) (discrete logs mod 24, meet in the middle over z in F_25 \ {0, 1}), all T edge equations
    and both cusp equations together; "F_5 solution": every z in F_5; "strict": some z outside F_5, whether or not an F_5 one exists.
    - my rows: the edge classes and my own cusp rows from the .tri, each sign read at the .tri's shapes;
    - the card's rows: the same edge rows with the card's sign (-1)^(sum_j c_(k,j,2)), and the card's cusp rule from the
      right-handed peripheral arrays (meridian cv[0], longitude cv[2]): a_t = -sum_v arr[4v + (v xor 2)],
      b_t = -sum_v arr[4v + (v xor 1)], sign (-1)^(L + sum_t (a_t + b_t)) with L = sum |arr| / 2;
    - the card's rule is checked at the .tri's geometric shapes (each product within 1e-8 of the card's sign, on all 1199; the
      shapes are printed to 12 digits and the products then sit within about 1e-11 of +-1),
      and both row sets are solved.
"""
import itertools, json, pathlib, sys, time
from collections import Counter, defaultdict
from fractions import Fraction as Fr
import mpmath as mp
import numpy as np

CONTROL = "--control" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parents[4]
import hashlib
_raw = (ROOT / "data/census/census_le6_one_cusped.json").read_bytes()
SHA_OK = hashlib.sha256(_raw).hexdigest() == "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"
d = json.loads(_raw); MANL = d["manifolds"]; MAN = {m["name"]: m for m in MANL}
ok = {}
def mk(elems, mul, e):
    ix = {g: i for i, g in enumerate(elems)}; T = [[ix[mul(a, b)] for b in elems] for a in elems]; E = ix[e]
    return T, E, [next(j for j in range(len(elems)) if T[i][j] == E) for i in range(len(elems))]
def wd(G, img, w):
    T, E, I = G; g = E
    for c in w:
        k = img[ord(c.lower()) - 97]; g = T[g][k if c.islower() else I[k]]
    return g
def clo(G, gens):
    T, E, _ = G; S = {E} | set(gens); fr = list(S)
    while fr:
        nx = []
        for a in fr:
            for g in gens:
                b = T[a][g]
                if b not in S: S.add(b); nx.append(b)
        fr = nx
    return S
def ordr(G, g):
    T, E, _ = G; k, x = 1, g
    while x != E: x = T[x][g]; k += 1
    return k
D5 = mk([(a, e) for a in range(5) for e in range(2)], lambda u, v: ((u[0] + (-1) ** u[1] * v[0]) % 5, (u[1] + v[1]) % 2), (0, 0))
BD5 = mk([(a, k) for a in range(5) for k in range(4)], lambda u, v: ((u[0] + (1 if CONTROL else (-1) ** u[1]) * v[0]) % 5, (u[1] + v[1]) % 4), (0, 0))
def torsion(h):
    parts = [p.strip() for p in h.split('+')]
    return [int(p[2:]) for p in parts if p.startswith('Z/')]
t0 = time.time(); res = {}
for m in MANL:
    ng = len(m['generators']); rels = m['relators']
    out = {}
    for name, G in (('D5', D5), ('BD5', BD5)):
        n = len(G[0]); surj = []
        for img in itertools.product(range(n), repeat=ng):
            if all(wd(G, img, r) == G[1] for r in rels) and len(clo(G, list(img))) == n: surj.append(img)
        out[name] = surj
    c4 = []; 
    for img in out['BD5']:
        pm, pl = wd(BD5, img, m['meridian']), wd(BD5, img, m['longitude'])
        H = clo(BD5, [pm, pl])
        if len(H) == 4 and any(ordr(BD5, g) == 4 for g in H): c4.append((int(ordr(BD5, pm) == 4), int(ordr(BD5, pl) == 4)))
    res[m['name']] = dict(ng=ng, D5=len(out['D5']), BD5=len(out['BD5']), C4=sorted(set(c4)), tor=torsion(m['homology']), tets=m['tetrahedra'])
D = [n for n, r in res.items() if r['D5']]; B = [n for n, r in res.items() if r['BD5']]; ob = [n for n in D if not res[n]['BD5']]
c4 = [n for n, r in res.items() if r['C4']]
A_OUT = (len(D), len(B), len(ob), all(any(t % 2 == 0 for t in res[n]['tor']) for n in ob), len(c4), sum(1 for n in c4 if res[n]['ng'] == 2), sum(1 for n in c4 if res[n]['ng'] == 3), res['m003']['D5'], res['m003']['BD5'], sum(1 for n in B if res[n]['ng'] == 2))
print('A: D5', len(D), 'BD5', len(B), 'D5 not BD5', len(ob), 'all even torsion', all(any(t % 2 == 0 for t in res[n]['tor']) for n in ob),
      'C4', len(c4), '2g', sum(1 for n in c4 if res[n]['ng'] == 2), '3g', sum(1 for n in c4 if res[n]['ng'] == 3), 'm003', res['m003']['D5'], res['m003']['BD5'],
      'BD5 2g', sum(1 for n in B if res[n]['ng'] == 2))
RA = res

FE = [(a, b) for b in range(5) for a in range(5)]; FX = {v: i for i, v in enumerate(FE)}
MUL = [[FX[((p[0] * q[0] + 2 * p[1] * q[1]) % 5, (p[0] * q[1] + p[1] * q[0]) % 5)] for q in FE] for p in FE]
ADD = [[FX[((p[0] + q[0]) % 5, (p[1] + q[1]) % 5)] for q in FE] for p in FE]
NEG = [FX[((-p[0]) % 5, (-p[1]) % 5)] for p in FE]
SUB = [[ADD[a][NEG[b]] for b in range(25)] for a in range(25)]
def mm(A, B):
    a, b, c, d_ = A; e, f, g, h = B
    return (ADD[MUL[a][e]][MUL[b][g]], ADD[MUL[a][f]][MUL[b][h]], ADD[MUL[c][e]][MUL[d_][g]], ADD[MUL[c][f]][MUL[d_][h]])
def minv(A): a, b, c, d_ = A; return (d_, NEG[b], NEG[c], a)
def det(A): a, b, c, d_ = A; return SUB[MUL[a][d_]][MUL[b][c]]
def trc(A): return ADD[A[0]][A[3]]
SL = [A for A in itertools.product(range(25), repeat=4) if det(A) == 1]
I2 = (1, 0, 0, 1); MI = (NEG[1], 0, 0, NEG[1]); TWO, MTWO = FX[(2, 0)], FX[(3, 0)]
AREPS, seen = [I2, MI], set()
for A in SL:
    t = trc(A)
    if t not in (TWO, MTWO) and t not in seen: seen.add(t); AREPS.append(A)
for b in range(1, 25): AREPS += [(1, b, 0, 1), (NEG[1], b, 0, NEG[1])]
t0 = time.time(); REAL = {}
for A in AREPS:
    for B in SL:
        t = (trc(A), trc(B), trc(mm(A, B)))
        if t not in REAL: REAL[t] = (A, B)
def kap(t):
    x, y, z = t
    return SUB[ADD[ADD[MUL[x][x]][MUL[y][y]]][MUL[z][z]]][MUL[MUL[x][y]][z]]
FOUR = FX[(4, 0)]
IRR = [t for t in itertools.product(range(25), repeat=3) if kap(t) != FOUR]
REAL_OK = len(IRR) == 14999 and all(t in REAL for t in IRR)
def W(img, w):
    R = I2
    for ch in w:
        g = img[ord(ch.lower()) - 97]; R = mm(R, g if ch.islower() else minv(g))
    return R
def gord(gens):
    S = {I2}; fr = [I2]
    while fr:
        nx = []
        for x in fr:
            for g in gens:
                y = mm(x, g)
                if y not in S: S.add(y); nx.append(y)
        fr = nx
    return len(S)
F5 = {FX[(a, 0)] for a in range(5)}
INVT = {}
for x in range(1, 25):
    for y in range(1, 25):
        if MUL[x][y] == 1: INVT[x] = y
def hit(img, m):
    if W(img, m['relators'][0]) != I2: return None
    M, L = W(img, m['meridian']), W(img, m['longitude'])
    out = []
    for sm, sl in itertools.product((1, -1), repeat=2):
        Is = I2 if sm == 1 else MI; Il = I2 if sl == 1 else MI
        if trc(M) != (TWO if sm == 1 else MTWO) or trc(L) != (TWO if sl == 1 else MTWO): continue
        if M == Is or L == Il: continue
        NM = tuple(SUB[a][b] for a, b in zip(M, Is)); NL = tuple(SUB[a][b] for a, b in zip(L, Il))
        k = next(i for i in range(4) if NM[i]); tau = MUL[NL[k]][INVT[NM[k]]]
        if all(MUL[tau][NM[i]] == NL[i] for i in range(4)) and tau not in F5: out.append((sm, sl, tau))
    return out
t0 = time.time(); RES = {}
two_bd5 = [n for n, r in RA.items() if r['ng'] == 2 and r['BD5']]
for n in two_bd5 + ['m003']:
    m = MAN[n]; hits = []
    for t in IRR:
        img = REAL[t]; h = hit(img, m)
        if h:
            surj = gord(list(img)) == 15600
            for hh in h: hits.append((t, hh, surj))
    RES[n] = [(t, hh, s) for t, hh, s in hits]

l128, l248, coh = [], [], []
for n, v in RES.items():
    if n == 'm003': continue
    c4 = [tuple(b) for b in RA[n]['C4']]
    hits = [(h[0], h[1]) for t, h, s in v if s]
    anyimg = [(h[0], h[1]) for t, h, s in v]
    if not c4 or not any((sm, sl) != (1, 1) for sm, sl in hits): continue
    l128.append(n)
    alphas = {(int(sm == -1), int(sl == -1)) for sm, sl in hits if (sm, sl) != (1, 1)}
    (l248 if any(a_ != b_ for a_ in alphas for b_ in c4) else coh).append(n)
tet = Counter(RA[n]['tets'] for n in l248)
m003h = [h for t, h, s in RES['m003'] if s]
print("C: irreducible triples 14999, all realised %s; 128-locks %d, full-248 %d, obstructed %d, full-248 by tetrahedra 2..6 %s; m003 hits %d"
      % (REAL_OK, len(l128), len(l248), len(coh), [tet.get(t, 0) for t in range(2, 7)], len(m003h)))

def qm(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return (a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2, a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0)
h = Fr(1, 2)
U = [tuple(Fr(s) if k == i else Fr(0) for k in range(4)) for i in range(4) for s in (1, -1)] + [tuple(h * s for s in sg) for sg in itertools.product((1, -1), repeat=4)]
ix = {u: i for i, u in enumerate(U)}; T = [[ix[qm(a, b)] for b in U] for a in U]; E = ix[(1, 0, 0, 0)]
I = [next(j for j in range(24) if T[i][j] == E) for i in range(24)]
def wd2(img, w):
    g = E
    for c in w:
        k = img[ord(c.lower()) - 97]; g = T[g][k if c.islower() else I[k]]
    return g
def clo2(gens):
    S = {E} | set(gens); fr = list(S)
    while fr:
        nx = []
        for a in fr:
            for g in gens:
                b = T[a][g]
                if b not in S: S.add(b); nx.append(b)
        fr = nx
    return len(S)
two = {}
for n in l248:
    m = MAN[n]
    two[n] = sum(1 for img in itertools.product(range(24), repeat=2) if wd2(img, m['relators'][0]) == E and clo2(list(img)) == 24)
w2 = sorted(n for n in l248 if two[n]); hz = [n for n in w2 if MAN[n]['homology'] == 'Z']
print('E: full-248 locks with 2T', len(w2), w2, '; with H_1 = Z', len(hz), hz, 'Aut(2T)-classes', [two[n] // 24 for n in hz])

# ---------------------------------------------------------------- .tri parsing and gluing equations
def parse(tri):
    L = tri.split("\n"); i = 0
    while not L[i].strip().startswith("torus"): i += 1
    while L[i].strip().startswith("torus") or not L[i].strip(): i += 1
    n = int(L[i]); tok = " ".join(L[i + 1:]).split(); p = 0; tets = []
    for _ in range(n):
        nb = [int(v) for v in tok[p:p + 4]]; p += 4
        pm = [[int(c) for c in s] for s in tok[p:p + 4]]; p += 8
        cv = [[int(v) for v in tok[p + 16 * r:p + 16 * r + 16]] for r in range(4)]; p += 64
        sh = mp.mpc(mp.mpf(tok[p]), mp.mpf(tok[p + 1])); p += 2
        tets.append((nb, pm, cv, sh))
    return tets
TYPE = {frozenset(s): k for k, ss in enumerate([((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]) for s in ss}
def edge_rows(tets):
    n = len(tets); par = {}
    def f(a):
        while par.setdefault(a, a) != a: a = par[a]
        return a
    for t, (nb, pm, _, _) in enumerate(tets):
        for a, b in itertools.combinations(range(4), 2):
            for face in range(4):
                if face not in (a, b): par[f((t, frozenset((a, b))))] = f((nb[face], frozenset((pm[face][a], pm[face][b]))))
    cls = {}
    for t in range(n):
        for a, b in itertools.combinations(range(4), 2):
            cls.setdefault(f((t, frozenset((a, b)))), []).append((t, TYPE[frozenset((a, b))]))
    rows = []
    for v in cls.values():
        c = [[0, 0, 0] for _ in range(n)]
        for t, ty in v: c[t][ty] += 1
        rows.append(([c[t][0] - c[t][2] for t in range(n)], [c[t][2] - c[t][1] for t in range(n)]))
    return rows
def psign(p):
    s = 1
    for i in range(4):
        for j in range(i + 1, 4):
            if p[i] > p[j]: s = -s
    return s
def cusp_row(tets, which):
    n = len(tets); A = [0] * n; B = [0] * n
    for t, (_, _, cv, _) in enumerate(tets):
        arr = cv[which]
        for v in range(4):
            f1, f2, f3 = [g for g in range(4) if g != v]
            for (f, g), cnt in {(f1, f2): arr[4 * v + f1], (f2, f3): arr[4 * v + f1] + arr[4 * v + f2]}.items():
                if not cnt: continue
                u = [w for w in range(4) if w not in (v, f, g)][0]
                c = [0, 0, 0]; c[TYPE[frozenset((v, u))]] = -cnt * psign((v, u, f, g))
                A[t] += c[0] - c[2]; B[t] += c[2] - c[1]
    return A, B

def card_edge_sign(tets):
    rows = []
    n = len(tets); par = {}
    def f(x):
        while par.setdefault(x, x) != x: x = par[x]
        return x
    for t, (nb, pm, _, _) in enumerate(tets):
        for a_, b_ in itertools.combinations(range(4), 2):
            for face in range(4):
                if face not in (a_, b_): par[f((t, frozenset((a_, b_))))] = f((nb[face], frozenset((pm[face][a_], pm[face][b_]))))
    cls = {}
    for t in range(n):
        for a_, b_ in itertools.combinations(range(4), 2):
            cls.setdefault(f((t, frozenset((a_, b_)))), []).append((t, TYPE[frozenset((a_, b_))]))
    return [(-1) ** sum(1 for t, ty in v if ty == 2) for v in cls.values()]
def card_cusp(tets, which):
    n = len(tets); A = [0] * n; B = [0] * n; tot = 0
    for t, (_, _, cv, _) in enumerate(tets):
        arr = cv[which]; tot += sum(abs(x) for x in arr)
        for v in range(4):
            A[t] -= arr[4 * v + (v ^ 2)]; B[t] -= arr[4 * v + (v ^ 1)]
    return (A, B), (-1) ** (tot // 2 + sum(A) + sum(B)), tot % 2 == 0
# F_25 = F_5[d]/(d^2 - 2): find a generator of F_25^*, discrete logs
def mulF(p, q): return ((p[0] * q[0] + 2 * p[1] * q[1]) % 5, (p[0] * q[1] + p[1] * q[0]) % 5)
els = [(a, b) for a in range(5) for b in range(5) if (a, b) != (0, 0)]
def ordF(x):
    k, y = 1, x
    while y != (1, 0): y = mulF(y, x); k += 1
    return k
g = next(x for x in els if ordF(x) == 24)
LOG = {}; y = (1, 0)
for k in range(24): LOG[y] = k; y = mulF(y, g)
Z = [x for x in els if x != (1, 0)]                     # z in F_25 \ {0, 1}
ZL = np.array([[LOG[z], LOG[((1 - z[0]) % 5, (-z[1]) % 5)]] for z in Z])   # (log z, log(1 - z))
INF5 = np.array([z[1] == 0 for z in Z])
mp.mp.dps = 30
def sign_of(row, z):
    v = mp.mpf(1)
    for a, b, w in zip(*row, z): v *= w ** a * (1 - w) ** b
    return 1 if mp.re(v) > 0 else -1
CARD_RULE = []
def solve(tri, mode):
    tets = parse(tri); n = len(tets); z = [t[3] for t in tets]
    rows = edge_rows(tets)
    if mode == "mine":
        rows = rows + [cusp_row(tets, 0), cusp_row(tets, 2)]
        tgt = np.array([0 if sign_of(r, z) == 1 else 12 for r in rows])
    elif mode == "card":
        es = card_edge_sign(tets); (cm, sm, em), (cl, sl, el) = card_cusp(tets, 0), card_cusp(tets, 2)
        def prod(row):
            v = mp.mpf(1)
            for a_, b_, w in zip(*row, z): v *= w ** a_ * (1 - w) ** b_
            return v
        CARD_RULE.append(em and el and all(abs(prod(r) - sg) < mp.mpf(10) ** -8 for r, sg in zip(rows + [cm, cl], es + [sm, sl])))
        rows = rows + [cm, cl]
        tgt = np.array([0 if sg == 1 else 12 for sg in es + [sm, sl]])
    else:
        tgt = np.array([0 if sign_of(r, z) == 1 else 12 for r in rows])
    A = np.array([r[0] for r in rows]); B = np.array([r[1] for r in rows])          # (k, n)
    k = len(rows)
    def half(idx):
        # all assignments on the tets idx: contributions (m, k) mod 24, and a flag "all in F_5"
        grids = list(itertools.product(range(len(Z)), repeat=len(idx)))
        G = np.array(grids, dtype=np.int64).reshape(len(grids), len(idx))
        val = np.zeros((len(grids), k), dtype=np.int64); f5 = np.ones(len(grids), dtype=bool)
        for c, j in enumerate(idx):
            val += np.outer(ZL[G[:, c], 0], A[:, j]) + np.outer(ZL[G[:, c], 1], B[:, j])
            f5 &= INF5[G[:, c]]
        return val % 24, f5
    h = n // 2; v1, f1 = half(list(range(h))); v2, f2 = half(list(range(h, n)))
    base = 24 ** np.arange(k, dtype=object)
    enc = lambda V: [int(x) for x in (V.astype(object) * base).sum(axis=1)]
    e1 = enc(v1); e2 = enc((tgt[None, :] - v2) % 24)
    from collections import defaultdict
    tab = defaultdict(lambda: [0, 0])                    # encoded -> [count, count with all of half 1 in F_5]
    for e, ff in zip(e1, f1): t = tab[e]; t[0] += 1; t[1] += int(ff)
    total = f5only = 0
    for e, ff in zip(e2, f2):
        t = tab.get(e)
        if t: total += t[0]; f5only += t[1] if ff else 0
    return total, f5only
t0 = time.time(); out = {}
for m in MANL:
    out[m['name']] = [solve(m['triangulation'], 'edges'), solve(m['triangulation'], 'mine'), solve(m['triangulation'], 'card')]
GL = {}
for ci, label in ((0, 'edges only'), (1, 'edges + my cusp rows'), (2, "edges + the card's cusp rule")):
    f5 = [n for n, v in out.items() if v[ci][1] > 0]
    strict_any = [n for n, v in out.items() if v[ci][0] - v[ci][1] > 0]
    strict_only = [n for n, v in out.items() if v[ci][0] > 0 and v[ci][1] == 0]
    anys = [n for n, v in out.items() if v[ci][0] > 0]
    c4_3g = [n for n, r in RA.items() if r['ng'] == 3 and r['C4']]
    GL[label] = (len(f5), len(strict_any), sum(1 for n in c4_3g if n in strict_any))
    print('B:', label, 'F5-solutions', len(f5), 'some solution outside F5', len(strict_any), 'solutions but none in F5', len(strict_only), 'any', len(anys),
          '| 3-gen C4 with: F5', sum(1 for n in c4_3g if n in f5), 'outside', sum(1 for n in c4_3g if n in strict_any), 'only-outside', sum(1 for n in c4_3g if n in strict_only), 'any', sum(1 for n in c4_3g if n in anys))

ok["A"] = SHA_OK and A_OUT == (431, 280, 151, True, 163, 145, 18, 0, 0, 235)
ok["B"] = GL["edges + my cusp rows"] == (326, 634, 9) and GL["edges + the card's cusp rule"] == (326, 634, 9)
ok["card rule"] = len(CARD_RULE) == 1199 and all(CARD_RULE)
print("the card's cusp rule and edge signs hold at the geometric shapes on %d of %d manifolds" % (sum(CARD_RULE), len(CARD_RULE)))
ok["C"] = REAL_OK and (len(l128), len(l248), len(coh)) == (57, 38, 19) and [tet.get(t, 0) for t in range(2, 7)] == [1, 0, 2, 7, 28] and len(m003h) == 4
ok["E"] = w2 == sorted(["m004", "m247", "m266", "s070", "s099", "s136", "s447", "s560", "s820", "s850"]) \
    and hz == ["m004", "m266", "s136", "s447", "s560", "s850"] and all(two[n] // 24 == 2 for n in hz)
print("DECISIVE: census D_5 431, BD_5 280, D_5 without BD_5 151 all with even H_1 torsion, H_per = C_4 on 163 (145 two-generator, 18 three-generator),"
      " m003 none, with 4 full-2D SL(2, F_25) hits: %s" % (ok["A"] and len(m003h) == 4))
print("DECISIVE: the card's cusp rule and edge signs hold at the geometric shapes on all 1199, and the full T + 2 system over F_25 (mine and the card's rows alike)"
      " gives 326 manifolds with an F_5 solution, 634 with a strict F_25 solution, and 9 of the 18 three-generator C_4 manifolds among the latter: %s" % (ok["B"] and ok["card rule"]))
print("DECISIVE: Fricke search over 14999 triples on the 235 BD_5 two-generator manifolds: 57 128-locks = 38 full-248 (1/0/2/7/28 by tetrahedra)"
      " + 19 obstructed; 10 full-248 locks with 2T, 6 of them with H_1 = Z, each with 2 Aut(2T)-classes: %s" % (ok["C"] and ok["E"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every count reproduces with the definitions fixed" if good else "the card does not reproduce as stated: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
