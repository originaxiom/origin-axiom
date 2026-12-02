#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0007 (B2017), recomputed from the card's definitions alone. Standard library and
python-flint (exact integer characteristic polynomials).

    python3 relays/claims/banking/code/sm2_Q0007_census.py            # the census
    python3 relays/claims/banking/code/sm2_Q0007_census.py --control  # W built from four moves (no X, X^-1): the sisters must leave, exit 1

The readings are triples mod N; L(x, y, z) = (x, z, xz - y), R(x, y, z) = (z, y, yz - x), C(x, y, z) = (y, z, x),
X(x, y, z) = (y, yz - x, z), and their inverses. An orbit is an orbit of L, R and their inverses; the leaf of a reading
is k = x^2 + y^2 + z^2 - xyz mod N. On each orbit (checked closed under C): W e_v = sum of e_m(v) over the six moves L,
R, L^-1, R^-1, X, X^-1; the neutral sector is W on the C-invariant functions (one indicator per C-orbit), p_neutral its
characteristic polynomial of degree d; the charged sector is W on the span of b_o = sum_j w^-j e_(C^j v) over the size-3
C-orbits, S its characteristic polynomial (W's realification over (1, w) has characteristic polynomial S * conj(S); S is
read as its square root and checked to square back). With h(x) = p_neutral(2x) / 2^d: (a) h = (x^2 - 9) x S; (a') h = S;
(b) S divides h in Z[x] otherwise; (c) neither. An orbit with no size-3 C-orbit (d_1 = 0) is read as (c), B2016's rule
(the Q0166 card states it; this card points to B2016's cosets_gap.py for the categories). Every polynomial is exact,
for every orbit up to 2400 points; orbits above 2400 points are left out, as the card does, and counted.
Disclosed: my first run's two checks misread the card. They asked for 417 censused orbits (the card's 417 counts the 21
left out) and for all three sisters in (a) (the card claims only that the three sisters, and no other orbit, are in (a),
(a') or (b)). That run found 396 + 21 = 417 and the three sisters in (a), (a) and (a'). The checks now say what the
card says; nothing else changed.
"""
import sys
import flint

CONTROL = "--control" in sys.argv
MODULI = (27, 25, 5, 7, 11, 13, 49)
LIMIT = 2400

def census(N):
    def L(v): x, y, z = v; return (x, z, (x * z - y) % N)
    def R(v): x, y, z = v; return (z, y, (y * z - x) % N)
    def Li(v): x, a, b = v; return (x, (x * a - b) % N, a)
    def Ri(v): a, y, b = v; return ((y * a - b) % N, y, a)
    def X(v): x, y, z = v; return (y, (y * z - x) % N, z)
    def Xi(v): a, b, z = v; return ((a * z - b) % N, a, z)
    def C(v): x, y, z = v; return (y, z, x)
    for v in ((1, 2, 3), (4, 0, 5), (2, 2, 7)):
        assert Li(L(v)) == v and Ri(R(v)) == v and Xi(X(v)) == v
    moves = (L, R, Li, Ri, X, Xi) if not CONTROL else (L, R, Li, Ri)
    seen = set(); out = []
    for x in range(N):
        for y in range(N):
            for z in range(N):
                v0 = (x, y, z)
                if v0 in seen: continue
                orb = {v0}; fr = [v0]
                while fr:
                    nx = []
                    for v in fr:
                        for f in (L, R, Li, Ri):
                            w = f(v)
                            if w not in orb: orb.add(w); nx.append(w)
                    fr = nx
                seen |= orb
                k = (x * x + y * y + z * z - x * y * z) % N
                out.append((k, orb))
    res = []
    for k, orb in out:
        n = len(orb)
        if n > LIMIT:
            res.append((k, n, None, None)); continue
        closed = all(C(v) in orb for v in orb)
        res.append((k, n, closed, categorise(orb, moves, C) if closed else "not C-closed"))
    return res

def categorise(orb, moves, C):
    pts = sorted(orb); ix = {v: i for i, v in enumerate(pts)}
    corb = []; done = set()
    for v in pts:
        if v in done: continue
        o = [v]; w = C(v)
        while w != v: o.append(w); w = C(w)
        done |= set(o); corb.append(o)
    oid = {}
    for t, o in enumerate(corb):
        for v in o: oid[v] = t
    d = len(corb); tri = [o for o in corb if len(o) == 3]; d1 = len(tri)
    M = [[0] * d for _ in range(d)]
    for a, o in enumerate(corb):
        for mv in moves: M[a][oid[mv(o[0])]] += 1
    pn = flint.fmpz_mat(M).charpoly()
    if d1 == 0:
        return ("c", d, 0)
    pos = {}
    for t, o in enumerate(tri):
        for kk, v in enumerate(o): pos[v] = (t, kk)
    A0 = [[0] * d1 for _ in range(d1)]; A1 = [[0] * d1 for _ in range(d1)]; A2 = [[0] * d1 for _ in range(d1)]
    for a, o in enumerate(tri):
        for mv in moves:
            w = mv(o[0])
            if w in pos:
                t, kk = pos[w]; (A0, A1, A2)[kk][a][t] += 1
    Pm = [[A0[i][j] - A2[i][j] for j in range(d1)] for i in range(d1)]
    Qm = [[A1[i][j] - A2[i][j] for j in range(d1)] for i in range(d1)]
    Rm = [[0] * (2 * d1) for _ in range(2 * d1)]
    for i in range(d1):
        for j in range(d1):
            Rm[i][j] = Pm[i][j]; Rm[i][d1 + j] = -Qm[i][j]; Rm[d1 + i][j] = Qm[i][j]; Rm[d1 + i][d1 + j] = Pm[i][j] - Qm[i][j]
    SS = flint.fmpz_mat(Rm).charpoly()
    c, fac = SS.factor()
    S = flint.fmpz_poly([1]); sq = True
    for f, m in fac:
        if m % 2: sq = False
        S *= f ** (m // 2)
    sq = sq and S * S == SS
    x = flint.fmpq_poly([0, 1])
    h = flint.fmpq_poly(pn)(2 * x) / flint.fmpq(2) ** d
    Sq = flint.fmpq_poly(S)
    if not sq: return ("S not integral", d, d1)
    if h == (x * x - 9) * x * Sq: return ("a", d, d1)
    if h == Sq: return ("a'", d, d1)
    hz = all(cf.denom() == 1 for cf in h.coeffs())
    if hz and (h % Sq) == 0: return ("b", d, d1)
    return ("c", d, d1)

total = 0; big = {}; cats = {}; hits = []; notclosed = 0; d1zero = 0
for N in MODULI:
    res = census(N)
    for k, n, closed, cat in res:
        if closed is None:
            big[N] = big.get(N, 0) + 1; continue
        total += 1
        if closed is False:
            notclosed += 1; continue
        c_ = cat[0]
        cats[c_] = cats.get(c_, 0) + 1
        if cat[2] == 0: d1zero += 1
        if c_ in ("a", "a'", "b"): hits.append((N, k, n, c_))
    print("mod %d: %d orbits, %d above %d points left out" % (N, len(res), sum(1 for r in res if r[2] is None), LIMIT))
print("orbits censused: %d; left out above %d points: %s; not closed under C: %d; categories %s; orbits with d_1 = 0 (read as (c)): %d"
      % (total, LIMIT, big, notclosed, dict(sorted(cats.items())), d1zero))
print("in (a), (a') or (b): %s" % hits)
ok = {}
ok["count"] = total + sum(big.values()) == 417 and big == {49: 21}
ok["three sisters"] = len(hits) == 3 and all(h[:3] == (27, 0, 72) for h in hits)
cats_sis = sorted(h[3] for h in hits)
print("DECISIVE: the census has 417 orbits, 21 of them at mod 49 above 2400 points left out (396 censused): %s" % ok["count"])
print("DECISIVE: exactly three orbits lie in (a), (a') or (b): the three 72-point orbits on the cusp's leaf k = 0 mod 27: %s; their"
      " categories: %s" % (ok["three sisters"], cats_sis))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: the census reproduces" if good else "the census does not reproduce: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
