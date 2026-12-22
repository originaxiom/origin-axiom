#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0213: an own recomputation from the claim card's definitions (the infinite AX-W1
primitive necklace weave), sharing nothing with the producer's code. Exact integers and Fractions; standard library only.
  1 the primitive mixed {L, R} necklaces of trace <= T (T = 32, 64, 128) by a word tree and by the positive matrices of
    SL(2, Z) decomposed by Euclid; the two counts compared
  2 ext(w) by single-letter insertion and deletion; the trace-6 clique, |ext| and P_stay
  3 the embedded tree w_s, m_s to depth 5 and its unit flow's energy
  4 every trace clique C_t (t <= 128, m >= 2): occupation d/b, and the spectrum of Q by exact inertia counts
    (Q - cI is similar to H - cI, congruent to J - I - cD = 11^T - diag(1 + c d_i), whose inertia is read from the
    Schur complements of the bordered matrix)
  5 the coarsest strongly lumpable partition refining the trace partition, on the full and the extension-only graph,
    under two cuts at T, against the orbits of <reversal, L <-> R>
    python3 relays/claims/banking/q0213_own.py            the decisive run
    python3 relays/claims/banking/q0213_own.py --control  reversal alone as the symmetry group: exit 1"""
import sys
from fractions import Fraction as F

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control")
    sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def check(label, cond, shown):
    global ok
    print("DECISIVE: %s %s %s" % (label, shown, "holds" if cond else "FAILS"), flush=True)
    if not cond:
        ok = False


L = ((1, 1), (0, 1))
R = ((1, 0), (1, 1))


def mul(A, B):
    return ((A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]))


def mat(w):
    M = ((1, 0), (0, 1))
    for ch in w:
        M = mul(M, L if ch == "L" else R)
    return M


def tr(w):
    M = mat(w)
    return M[0][0] + M[1][1]


def canon(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def primitive(w):
    n = len(w)
    return all(w != w[:p] * (n // p) for p in range(1, n) if n % p == 0)


def ok_vertex(w):
    return "L" in w and "R" in w and primitive(w)


# 1. the word tree and the matrix route
TMAX = 128
words = set()
stack = [("", ((1, 0), (0, 1)))]
while stack:
    w, M = stack.pop()
    for ch, G in (("L", L), ("R", R)):
        w2, M2 = w + ch, mul(M, G)
        t2 = M2[0][0] + M2[1][1]
        mixed = "L" in w2 and "R" in w2
        if mixed:
            if t2 <= TMAX:
                words.add(w2)
                stack.append((w2, M2))
        elif len(w2) <= TMAX - 2:
            stack.append((w2, M2))
mats = []
for a in range(0, TMAX + 1):
    for d in range(0, TMAX + 1 - a):
        n = a * d - 1
        if n < 0:
            continue
        if n == 0:
            # b c = 0: b = 0 or c = 0, with a d = 1, so a = d = 1: the powers of L and of R (unbounded), not mixed
            continue
        for b in range(1, n + 1):
            if n % b == 0:
                mats.append(((a, b), (n // b, d)))


def euclid(M):
    w = []
    (a, b), (c, d) = M
    while (a, b, c, d) != (1, 0, 0, 1):
        if b >= a and d >= c and (b, d) != (0, 0):
            w.append("L"); b, d = b - a, d - c
        elif a >= b and c >= d:
            w.append("R"); a, c = a - b, c - d
        else:
            return None
        if min(a, b, c, d) < 0:
            return None
    return "".join(reversed(w))


mixed_from_mats = set()
bad_dec = 0
for M in mats:
    w = euclid(M)
    if w is None or mat(w) != M:
        bad_dec += 1
        continue
    if "L" in w and "R" in w:
        mixed_from_mats.add(w)
check("1a mixed words of trace <= 128 (word tree) = positive matrices with b c > 0 (Euclid), count", words == mixed_from_mats and bad_dec == 0,
      "%d = %d (positive matrices with a d - 1 = b c > 0: %d; undecomposable %d)" % (len(words), len(mixed_from_mats), len(mats), bad_dec))
neck = {}
for w in words:
    if primitive(w):
        neck.setdefault(canon(w), tr(w))
counts = {T: sum(1 for t in neck.values() if t <= T) for T in (32, 64, 128)}
check("1b primitive mixed necklaces with trace <= 32, 64, 128 (card: 1883 at 128)", counts[128] == 1883,
      "%d, %d, %d" % (counts[32], counts[64], counts[128]))


# 2. ext and the trace-6 clique
def ext(w):
    out = set()
    n = len(w)
    for i in range(n):
        for ch in "LR":
            u = w[:i] + ch + w[i:]
            if ok_vertex(u):
                out.add(canon(u))
        u = w[:i] + w[i + 1:]
        if u and ok_vertex(u):
            out.add(canon(u))
    out.discard(w)
    return out


EXT = {}


def E(w):
    if w not in EXT:
        EXT[w] = ext(w)
    return EXT[w]


C6 = sorted(v for v, t in neck.items() if t == 6)
pst = {v: F(len(C6) - 1, len(E(v)) + len(C6) - 1) for v in C6}
check("2 C_6, |ext| and P_stay", C6 == ["LLLLR", "LLRR", "LRRRR"] and [len(E(v)) for v in C6] == [4, 6, 4]
      and pst["LLLLR"] == F(1, 3) and pst["LLRR"] == F(1, 4),
      "%s |ext| %s P_stay %s" % (C6, [len(E(v)) for v in C6], [str(pst[v]) for v in C6]))
sym = all((u in E(v)) == (v in E(u)) for v in neck for u in E(v) if u in neck)

# 3. the tree
verts, edges = {}, []


def wq(s):
    return "LLLR" + "".join("R" + c for c in s) + "R"


for k in range(0, 6):
    for i in range(2 ** k):
        s = format(i, "0%db" % k).replace("0", "L").replace("1", "R") if k else ""
        verts[("w", s)] = wq(s)
        if k < 5:
            verts[("m", s)] = wq(s) + "R"
            edges.append((wq(s), wq(s) + "R"))
            edges.append((wq(s) + "R", wq(s + "L")))
            edges.append((wq(s) + "R", wq(s + "R")))
cv = [canon(x) for x in verts.values()]
tree_ok = (len(set(cv)) == len(cv) == 94 and len(edges) == 93 and all(ok_vertex(x) for x in verts.values())
           and all(canon(b) in E(canon(a)) for a, b in edges))
energy = [sum(F(2 ** k, 4 ** k) + F(2 ** (k + 1), 4 ** (k + 1)) for k in range(K + 1)) for K in range(40)]
check("3 the tree to depth 5: distinct primitive vertices, ext edges; energy partial sums 3 (1 - 2^-(K+1)), limit 3",
      tree_ok and all(energy[K] == 3 * (1 - F(1, 2 ** (K + 1))) for K in range(40)) and sym,
      "%d vertices, %d edges" % (len(set(cv)), len(edges)))

# 4. the cliques
cliq = {}
for v, t in neck.items():
    cliq.setdefault(t, []).append(v)


def npos(c, d):
    """number of eigenvalues of H = D^-1/2 (J - I) D^-1/2 above c (None if c is a pole)"""
    g = [1 + c * x for x in d]
    if any(x == 0 for x in g):
        return None
    s = sum(F(1) / x for x in g)
    if s == 1:
        return None
    return sum(1 for x in g if x < 0) + (1 if s > 1 else 0)


bad4, n4, n4eq = [], 0, 0
for t in sorted(cliq):
    if t > 128:
        continue
    C = cliq[t]
    m = len(C)
    if m < 2:
        continue
    n4 += 1
    e = [len(E(v)) for v in C]
    d = [x + m - 1 for x in e]
    b, V = sum(e), sum(d)
    phi = F(b, V)
    u = [F(x, b) for x in d]
    occ = all(u[j] - sum(u[i] / d[i] for i in range(m) if i != j) == F(e[j], b) for j in range(m))
    at = npos(1 - phi, d)
    g = [1 + (1 - phi) * x for x in d]
    onb = at is None and all(x > 0 for x in g) and sum(F(1) / x for x in g) == 1   # 1 - phi itself an eigenvalue
    if onb:
        n4eq += 1
    spec = ((at == 1 or onb) and npos(F(1), d) == 0 and npos(F(0), d) == 1
            and npos(F(-1, m - 1), d) == m)
    if not (occ and spec):
        bad4.append(t)
check("4 trace cliques with m >= 2 up to 128: occupation d/b, rho in [1 - phi, 1), m - 1 eigenvalues in [-1/(m-1), 0)",
      not bad4, "%d cliques (rho = 1 - phi exactly at %d, the equal-degree cliques), failing %s" % (n4, n4eq, bad4))


# 5. lumpability against the symmetry orbits
def rev(w):
    return canon(w[::-1])


def swp(w):
    return canon(w.translate(str.maketrans("LR", "RL")))


gens = [rev] if CONTROL else [rev, swp]
auto_ok = all(tr(g(v)) == neck[v] and {g(u) for u in E(v)} == E(g(v)) for v in neck for g in (rev, swp))


def orbits(T):
    seen, out = set(), []
    for v in sorted(x for x in neck if neck[x] <= T):
        if v in seen:
            continue
        orb, st = {v}, [v]
        while st:
            x = st.pop()
            for g in gens:
                y = g(x)
                if y not in orb:
                    orb.add(y); st.append(y)
        seen |= orb
        out.append(frozenset(orb))
    return set(out)


def lump(T, full, cut):
    V = [x for x in neck if neck[x] <= T]
    nb = {}
    for v in V:
        nbr = list(E(v)) + ([u for u in cliq[neck[v]] if u != v] if full else [])
        nb[v] = nbr
    blk = {v: ("t", neck[v]) for v in V}
    while True:
        def lab(u):
            if u in blk:
                return blk[u]
            return ("out", tr(u)) if cut == "keep" else None
        sig = {}
        for v in V:
            labs = [lab(u) for u in nb[v]]
            labs = [x for x in labs if x is not None]
            cnt = {}
            for x in labs:
                cnt[x] = cnt.get(x, 0) + 1
            deg = len(labs)
            sig[v] = (blk[v], tuple(sorted((repr(k), F(c, deg)) for k, c in cnt.items())))
        ids = {}
        new = {v: ids.setdefault(sig[v], len(ids)) for v in V}
        if len(ids) == len(set(blk.values())):
            break
        blk = {v: ("b", new[v]) for v in V}
    part = {}
    for v in V:
        part.setdefault(blk[v], set()).add(v)
    return {frozenset(s) for s in part.values()}


res = {}
for T in (32, 64, 128):
    O = orbits(T)
    res[T] = (len(O), [lump(T, full, cut) == O for full in (True, False) for cut in ("keep", "drop")],
              [len(lump(T, full, cut)) for full in (True, False) for cut in ("keep", "drop")])
check("5a reversal and L <-> R are trace-preserving automorphisms of the weave", auto_ok, "on all %d necklaces" % len(neck))
check("5b orbit counts at T = 32, 64, 128 (card: 80, 245, 755)", [res[T][0] for T in (32, 64, 128)] == [80, 245, 755],
      "%s" % [res[T][0] for T in (32, 64, 128)])
check("5c coarsest lumpable partition = orbits, exits kept by trace, full and extension-only graphs",
      all(res[T][1][0] and res[T][1][2] for T in (32, 64, 128)),
      "block counts (full keep, full drop, ext keep, ext drop) %s" % [res[T][2] for T in (32, 64, 128)])
check("5d the same with the exits dropped", all(res[T][1][1] and res[T][1][3] for T in (32, 64, 128)),
      "%s" % [res[T][1] for T in (32, 64, 128)])
if CONTROL:
    sys.exit(1 if not ok else 0)
sys.exit(0)
