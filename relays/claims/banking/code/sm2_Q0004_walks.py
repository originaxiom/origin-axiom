#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): an independent recomputation for card Q0004 (the six moves as two commuting walks; the sisters
mod 27; the halving on (3,3,15); fixed points up the tower). python-flint and the standard library. From the card's definitions.

    python3 relays/claims/banking/code/sm2_Q0004_walks.py            # the card's headline
    python3 relays/claims/banking/code/sm2_Q0004_walks.py --control  # W+ = L + X^-1 + R^-1: the commutator must be nonzero

W+ = L + X + R^-1, W- = R + L^-1 + X^-1 as push-forwards; [W+, W-] and C W+ C^-1 - W+ are checked exactly, reading by reading,
as multisets of images. The sector code (neutral exactly over Z, charged q = 1 modulo primes p = 1 mod 3 and the CRT) is
written out here, not loaded.
"""
import itertools, sys
from collections import Counter
import flint

CONTROL = "--control" in sys.argv
def maps(N):
    return {"L": lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), "R": lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
            "X": lambda v: (v[1], (v[1] * v[2] - v[0]) % N, v[2]), "l": lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]),
            "r": lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]), "x": lambda v: ((v[0] * v[2] - v[1]) % N, v[0], v[2]),
            "C": lambda v: (v[1], v[2], v[0]), "c": lambda v: (v[2], v[0], v[1])}      # lower case: the inverse
def orbit(N, s):
    M = maps(N); O = {s}; st = [s]
    while st:
        v = st.pop()
        for k in "LRlr":
            u = M[k](v)
            if u not in O: O.add(u); st.append(u)
    return O
def walks_ok(N, O):
    M = maps(N)
    Wp = ["L", "x" if CONTROL else "X", "r"]; Wm = ["R", "l", "X" if CONTROL else "x"]
    comm = conj = True
    for v in O:
        a = Counter(M[g](M[h](v)) for h in Wm for g in Wp)       # W+ W- e_v
        b = Counter(M[h](M[g](v)) for g in Wp for h in Wm)       # W- W+ e_v
        if a != b: comm = False
        if Counter(M["C"](M[g](M["c"](v))) for g in Wp) != Counter(M[g](v) for g in Wp): conj = False
        if not (comm or conj): break
    return comm, conj
cases = [("orbit of (3,3,3) mod %d" % N, N, orbit(N, (3, 3, 3))) for N in (27, 81, 243)]
seen = set()
for x, y, z in itertools.product(range(7), repeat=3):
    if (x, y, z) == (0, 0, 0) or (x, y, z) in seen: continue
    O = orbit(7, (x, y, z)); seen |= O; cases.append(("leaf %d mod 7" % ((x*x + y*y + z*z - x*y*z) % 7), 7, O))
cusp27 = [v for v in itertools.product(range(27), repeat=3) if (v[0]**2 + v[1]**2 + v[2]**2 - v[0]*v[1]*v[2]) % 27 == 0]
sis, rest = [], set(cusp27)
while rest:
    v = min(rest); O = orbit(27, v); rest -= O; sis.append(O)
for O in sis: cases.append(("cusp's leaf mod 27", 27, O))
bad = [(name, len(O)) for name, N, O in cases if walks_ok(N, O) != (True, True)]
print("DECISIVE: [W+, W-] = 0 and C W+ C^-1 = W+ on %d orbits (mod 27, 81, 243; every orbit mod 7; the cusp's leaf mod 27): "
      "failures %d %s" % (len(cases), len(bad), bad[:3]))
if CONTROL:
    print("RESULT: the control %s" % ("fails, as it must" if bad else "did not fail")); sys.exit(1)
sizes = sorted(len(O) for O in sis)
zero = [O for O in sis if (0, 0, 0) in O]
print("   the cusp's leaf mod 27: %d readings, orbits of sizes %s" % (len(cusp27), sizes))
big = [O for O in sis if len(O) == 72]
print("DECISIVE: the cusp's leaf mod 27 has %d orbits of 72 readings: %s; (3,3,3) and (3,3,15) among them: %s, %s"
      % (len(big), len(big) == 3, any((3, 3, 3) in O for O in big), any((3, 3, 15) in O for O in big)))
# the halving on (3,3,15)
def sectors(N, O):
    M = maps(N); C = M["C"]; six = [M[k] for k in "LRXlrx"]
    O = sorted(O)
    fixed = [v for v in O if C(v) == v]; reps, sn = [], set()
    for v in O:
        if v in sn or C(v) == v: continue
        reps.append(v); sn |= {v, C(v), C(C(v))}
    base = fixed + reps; d = len(base); n = len(reps)
    Mn = [[0] * d for _ in range(d)]
    for a, b0 in enumerate(base):
        memb = [b0] if C(b0) == b0 else [b0, C(b0), C(C(b0))]
        col = Counter(m(u) for u in memb for m in six)
        for b, u in enumerate(base): Mn[b][a] = col.get(u, 0)
    pn = flint.fmpz_mat(Mn).charpoly()
    ent = []
    for v in reps:
        col = {}
        for j, u in enumerate((v, C(v), C(C(v)))):
            for m in six: col.setdefault(m(u), [0, 0, 0])[j] += 1
        ent.append(col)
    primes, Mp, p = [], 1, (1 << 62) - 1
    def isp(m):
        if m % 2 == 0: return False
        dd, s = m - 1, 0
        while dd % 2 == 0: dd //= 2; s += 1
        for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
            x = pow(a, dd, m)
            if x in (1, m - 1): continue
            for _ in range(s - 1):
                x = x * x % m
                if x == m - 1: break
            else: return False
        return True
    while Mp <= 2 * 7 ** n:
        p -= 1
        if p % 3 == 1 and isp(p): primes.append(p); Mp *= p
    res = []
    for q in primes:
        g = 2
        while pow(g, (q - 1) // 3, q) == 1: g += 1
        w = pow(g, (q - 1) // 3, q); wi = [1, pow(w, q - 2, q), pow(w, 2 * (q - 2), q)]
        A = [[0] * n for _ in range(n)]
        for a, col in enumerate(ent):
            for b, v in enumerate(reps):
                e = col.get(v)
                if e: A[b][a] = (e[0] * wi[0] + e[1] * wi[1] + e[2] * wi[2]) % q
        res.append(flint.nmod_mat(A, q).charpoly())
    co = []
    for k in range(n + 1):
        x, Mk = 0, 1
        for q, cpol in zip(primes, res):
            t = ((int(cpol[k]) - x) * pow(Mk, -1, q)) % q; x += Mk * t; Mk *= q
        if x > Mk // 2: x -= Mk
        co.append(x)
    S = flint.fmpz_poly(co)
    X1 = flint.fmpq_poly([0, 1])
    p2 = flint.fmpq_poly([int(c) for c in pn.coeffs()])(2 * X1) / flint.fmpq(2) ** d
    Sq = flint.fmpq_poly([int(c) for c in S.coeffs()])
    g_ = p2.gcd(Sq)
    return len(fixed), S.degree(), g_.degree()
f15, dS, dg = sectors(27, orbit(27, (3, 3, 15)))
f3, dS3, dg3 = sectors(27, orbit(27, (3, 3, 3)))
print("DECISIVE: orbit of (3,3,15) mod 27: C's fixed points %d; charged roots %d, paired %d, unpaired %d" % (f15, dS, dg, dS - dg))
print("   for comparison, the orbit of (3,3,3) mod 27: C's fixed points %d; charged roots %d, paired %d" % (f3, dS3, dg3))
# fixed points up the tower
# freely reduced words only (no letter beside its inverse): an unreduced word such as Ll is the identity, which fixes the
# whole orbit and so grows with it; the card's "elements" are group elements, and the identity is left out
red = lambda w: all({a, b} not in ({"L", "l"}, {"R", "r"}) for a, b in zip(w, w[1:]))
words = [w for w in ("".join(t) for n in (1, 2, 3) for t in itertools.product("LRlr", repeat=n)) if red(w)] + \
        ["LLRR", "LRLR", "LRlr", "LLLRRR", "LRRLLRLR"]
def apply(Mm, w, v):
    for ch in reversed(w): v = Mm[ch](v)
    return v
tower = {}
for k in (3, 4, 5, 6):
    N = 3 ** k; Mm = maps(N); O = orbit(N, (3, 3, 3))
    tower[k] = [sum(1 for v in O if apply(Mm, w, v) == v) for w in words]
k7 = 7; Mm = maps(3 ** k7); O7 = orbit(3 ** k7, (3, 3, 3)); sub = list(range(0, len(words), 7))
tower7 = [sum(1 for v in O7 if apply(Mm, words[i], v) == v) for i in sub]
same = all(tower[k] == tower[3] for k in (4, 5, 6)) and tower7 == [tower[3][i] for i in sub]
print("   orbit sizes mod 3^3..3^7: %s" % ([len(orbit(3 ** k, (3, 3, 3))) for k in (3, 4, 5, 6)] + [len(O7)]))
print("DECISIVE: fixed points on the orbit of (3,3,3) of %d freely reduced words (lengths 1 to 8) unchanged from mod 27 to mod 729, and of %d "
      "of them to mod 2187: %s; the counts: %s" % (len(words), len(sub), same, sorted(set(tower[3]))))
print("NOT COMPUTED: the card's 'sector law' (named in its scope, not stated in its definitions); mod 6561")
ok = not bad and len(big) == 3 and f15 == 0 and dS == dg and same
print("RESULT: the card's headline %s" % ("holds" if ok else "does not come out"))
sys.exit(0 if ok else 1)
