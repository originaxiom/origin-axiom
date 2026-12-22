#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0213, the primitive {L, R} necklace weave. Standard library (exact integers and Fractions); numpy only
for the clique eigenvalues, compared with a margin.

    python3 relays/claims/banking/code/sm2_Q0213_weave.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0213_weave.py --control  # the tree's anchor LLL shortened to L: vertices collide, exit 1

  * Enumeration to trace 128: words starting with L and ending with R grown letter by letter (every letter raises an entry and the
    trace never falls); necklaces by least rotation. Matrices: the words' rotations counted (with powers) against the divisor count
    of a + d = t, bc = ad - 1 with all entries >= 1.
  * The tree: w_s = LLLR (R s_1)...(R s_k) R, m_s = w_s R. All depths: after the anchor every L-run has length 1, so LLL occurs once
    cyclically; the word is then primitive and read off from its necklace; |w_s| = 5 + 2k is odd, |m_s| even. Checked to depth 5 and,
    beyond the card, to depth 10. Edges are single insertions, so the edges of the tree are weave edges. The flow is conserved at every
    vertex; the energy is sum (2^-k + 2^-(k+1)) = 3 (partial sums 3 - 3/2^K, exact).
  * Cliques C_t, m >= 2, t <= 128, with exact infinite-graph degrees: (d/b)(I - Q) = e/b exactly; the Rayleigh quotient of D^(1/2) 1
    is 1 - b/V exactly; H = D^(-1/2)(J - I)D^(-1/2) has inertia (1, m - 1), Perron root in [1 - phi, 1), the rest in [-1/(m - 1), 0).
  * Trace 6: the external degrees of LLLLR, LLRR, LRRRR.
  * Lumpability: exact partition refinement from the trace partition, each exit above T kept by its own trace, on the full weave and on
    the insertion/deletion graph; compared with the {reversal, L <-> R} orbits at T = 32, 64, 128.
"""
import sys, itertools
from collections import Counter, defaultdict
from fractions import Fraction as Fr
import numpy as np

CONTROL = "--control" in sys.argv
ok = {}; TMAX = 128
def canon(w): return min(w[i:] + w[:i] for i in range(len(w)))
def mat(w):
    a, b, c, d = 1, 0, 0, 1
    for x in w:
        if x == "L": b += a; d += c
        else: a += b; c += d
    return a, b, c, d
def trace(w): m = mat(w); return m[0] + m[3]
def primitive(w): return (w + w).find(w, 1) == len(w)
def mixed(w): return "L" in w and "R" in w
# ---------------------------------------------------------------- enumeration
neck = {}; nmat = 0
stack = [("L", (1, 1, 0, 1))]
while stack:
    w, (a, b, c, d) = stack.pop()
    for x in "LR":
        m = (a, a + b, c, c + d) if x == "L" else (a + b, b, c + d, d)
        if m[0] + m[3] > TMAX or (x == "L" and "R" not in w and len(w) >= TMAX): continue
        v = w + x; stack.append((v, m))
        if x == "R": neck.setdefault(canon(v), m[0] + m[3])
for w in neck:                                             # distinct rotations of w = distinct matrices of its class
    nmat += next(i for i in range(1, len(w) + 1) if (w + w)[i:i + len(w)] == w)
V = {w: t for w, t in neck.items() if primitive(w)}
ndiv = 0
for t in range(2, TMAX + 1):
    for a in range(1, t):
        n = a * (t - a) - 1
        if n >= 1: ndiv += sum(1 for k in range(1, n + 1) if n % k == 0)
ok["enumeration"] = len(V) == 1883 and nmat == ndiv == 45212
print("necklaces %d; positive matrices by words %d, by divisors %d" % (len(V), nmat, ndiv))
# ---------------------------------------------------------------- neighbours
def ext(w):
    out = set()
    for i in range(len(w)):
        for x in "LR": out.add(w[:i] + x + w[i:])
        out.add(w[:i] + w[i + 1:])
    return {canon(v) for v in out if mixed(v) and primitive(v)} - {w}
EXT = {w: ext(w) for w in V}
TR = dict(V)
for w in V:
    for v in EXT[w]:
        if v not in TR: TR[v] = trace(v)
ok["edges"] = all(TR[v] != TR[w] and ((TR[v] > TR[w]) == (len(v) > len(w))) for w in V for v in EXT[w]) and all(len(EXT[w]) <= 3 * len(w) for w in V) \
    and all(TR[w] >= len(w) + 1 for w in V)
# ---------------------------------------------------------------- the tree
A = "L" if CONTROL else "LLL"
def wv(s): return A + "R" + "".join("R" + x for x in s) + "R"
def tree(depth):
    verts, edges, flow_ok, inserts = [], 0, True, True
    def one_insert(u, v): return len(v) == len(u) + 1 and any(v[:i] + v[i + 1:] == u for i in range(len(v)))
    for k in range(depth + 1):
        for s in itertools.product("LR", repeat=k):
            s = "".join(s); w = wv(s); m = w + "R"; verts += [w, m]; edges += 1; inserts &= one_insert(w, m)
            f = Fr(1, 2 ** k); out = [Fr(1, 2 ** (k + 1))] * 2; flow_ok &= sum(out) == f
            if k < depth:
                for x in "LR": inserts &= one_insert(m, wv(s + x)); edges += 1
    cs = [canon(v) for v in verts]
    return len(verts), edges, len(set(cs)) == len(cs) and all(primitive(v) for v in verts) and inserts and flow_ok
t5, t10 = tree(5), tree(10)
anchor = all((v + v[:2]).count("LLL") == 1 for k in range(9) for s in itertools.product("LR", repeat=k) for v in (wv(s), wv(s) + "R"))
part = [sum(2 ** k * Fr(1, 4 ** k) + 2 ** (k + 1) * Fr(1, 4 ** (k + 1)) for k in range(K)) for K in range(1, 40)]
ok["tree"] = t5 == (126, 125, True) and t10[2] and anchor and all(p == 3 - Fr(3, 2 ** K) for K, p in zip(range(1, 40), part))
tree_sizes = (tree(4)[:2], t5[:2])
# the card's 94 vertices and 93 edges "through depth 5": generations 0..4 whole, and the 32 words w_s of generation 5 with their entering edges
ok["card tree count"] = (tree_sizes[0][0] + 2 ** 5, tree_sizes[0][1] + 2 ** 5) == (94, 93)
print("tree: (vertices, edges) for generations 0..4 and 0..5 %s, distinct and joined by insertions %s; to generation 10 %s; LLL once cyclically %s; energy partial sums 3 - 3/2^K"
      % (tree_sizes, t5[2], t10[2], anchor))
# ---------------------------------------------------------------- cliques
C = defaultdict(list)
for w, t in sorted(V.items()): C[t].append(w)
cl = True; big = 0
for t, ws in C.items():
    m = len(ws)
    if m < 2: continue
    big += 1
    e = [len(EXT[w]) for w in ws]; d = [x + m - 1 for x in e]; b = sum(e); vol = sum(d); phi = Fr(b, vol)
    u = [Fr(x, b) for x in d]; tot = sum(u[i] / d[i] for i in range(m))
    cl &= all(u[j] - (tot - u[j] / d[j]) == Fr(e[j], b) for j in range(m)) and Fr(m * (m - 1), vol) == 1 - phi and min(e) > 0
    s = np.array(d, dtype=float) ** -0.5
    ev = np.linalg.eigvalsh(np.outer(s, s) * (np.ones((m, m)) - np.eye(m)))
    cl &= bool(ev[-1] >= float(1 - phi) - 1e-12 and ev[-1] < 1 - 1e-9 and ev[-2] < -1e-9 and ev[0] >= -1 / (m - 1) - 1e-12)
ok["cliques"] = cl
c6 = {w: len(EXT[w]) for w in C[6]}
stay = {w: Fr(len(C[6]) - 1, len(C[6]) - 1 + n) for w, n in c6.items()}
ok["trace 6"] = set(c6) == {canon("LLLLR"), canon("LLRR"), canon("LRRRR")} and stay[canon("LLLLR")] == Fr(1, 3) and stay[canon("LLRR")] == Fr(1, 4) and c6[canon("LLLLR")] == 4 and c6[canon("LLRR")] == 6
print("cliques with m >= 2 to trace 128: %d, all identities and bounds %s; trace 6: external degrees %s, stay %s" % (big, cl, c6, {k: str(v) for k, v in stay.items()}))
# ---------------------------------------------------------------- lumpability
sw = str.maketrans("LR", "RL")
def orbit(w): return min(canon(w), canon(w[::-1]), canon(w.translate(sw)), canon(w[::-1].translate(sw)))
def refine(T, full):
    W = [w for w in V if V[w] <= T]; block = {w: ("t", V[w]) for w in W}; hist = [len(set(block.values()))]
    size = Counter(V[w] for w in W)
    while True:
        sig = {}
        for w in W:
            deg = len(EXT[w]) + (size[V[w]] - 1 if full else 0); cnt = Counter()
            for v in EXT[w]: cnt[block[v] if TR[v] <= T else ("out", TR[v])] += 1
            if full:
                for v in C[V[w]]:
                    if v != w: cnt[block[v]] += 1
            sig[w] = (block[w], frozenset((k, Fr(n, deg)) for k, n in cnt.items()))
        ids = {}; new = {w: ids.setdefault(sig[w], ("b", len(ids))) for w in W}
        hist.append(len(ids))
        if len(ids) == len(set(block.values())): return W, new, hist
        block = new
lum = True; counts = []
for T in (32, 64, 128):
    for full in (True, False):
        W, bl, hist = refine(T, full)
        orb = {w: orbit(w) for w in W}
        same = len(set(bl.values())) == len(set(orb.values())) == len({(bl[w], orb[w]) for w in W})
        lum &= same; counts.append((T, "full" if full else "extension-only", hist, len(set(orb.values())), same))
        print("T = %d, %s: block counts by refinement step %s; orbits %d; partitions equal %s" % counts[-1])
ok["lumping"] = lum and [c[3] for c in counts[::2]] == [80, 245, 755]
print("DECISIVE: enumeration 1883 necklaces and 45212 matrices two ways: %s; the tree embeds, with a conserved unit flow of energy 3, so the weave and its insertion/deletion subgraph are transient: %s"
      % (ok["enumeration"], ok["tree"] and ok["edges"]))
print("DECISIVE: every clique with m >= 2 has occupation d/b, Perron root in [1 - phi, 1) and m - 1 modes in [-1/(m-1), 0): %s; at trace 6 the stay probabilities are 1/3 and 1/4: %s" % (ok["cliques"], ok["trace 6"]))
print("DECISIVE: the coarsest lumpable trace-respecting partition equals the {reversal, L <-> R} orbits, 80, 245, 755 at T = 32, 64, 128, on both graphs: %s" % ok["lumping"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
