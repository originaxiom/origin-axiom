#!/usr/bin/env python3
"""M75: first ways round with space-time for coefficients, on the turned-over space N itself (not on its double M and a turn). numpy, snappy. python3 ways.py
dim H1(N; E) = (inner ways that T keeps) + 1 if the end's way is kept; dim H1(N; E x det) = (inner ways that T turns) + 1 if the end's way is turned. Together 1 + all inner ways. The rule: p = kept - turned (inner), a = +-1, p + a = -(p + 1)."""
import sys, warnings, itertools, numpy as np; warnings.filterwarnings("ignore"); import snappy
from multiprocessing import Pool
from mpmath import mp; mp.dps = 60
def mul(A, B): return [[sum(x * y for x, y in zip(r, c)) for c in zip(*B)] for r in A]
def rank(M):                                                # elimination with the greatest pivot, all in sixty digits: the rank, the last pivot taken and the greatest number left (rows brought to size one)
    M = [[x / max(max(map(abs, r)), mp.mpf(1)) for x in r] for r in M]; r = 0; last = mp.mpf(1)
    while r < min(len(M), len(M[0])):
        v, i, j = max((abs(M[i][j]), i, j) for i in range(r, len(M)) for j in range(r, len(M[0])))
        if v < mp.mpf(10) ** -25: return r, last, v
        last = min(last, v); M[r], M[i] = M[i], M[r]
        for q in M: q[r], q[j] = q[j], q[r]
        for i in range(r + 1, len(M)): f = M[i][r] / M[r][r]; M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r, last, mp.mpf(0)
def h1(G, gens, rho, inv):                                  # Fox calculus: cocycles are the kernel of the relators' derivative, less the coboundaries
    d = len(rho[gens[0]]); one = [[mp.mpf(i == j) for j in range(d)] for i in range(d)]; rows = []
    for r in G.relators():
        P = one; D = {g: [[mp.mpf(0)] * d for _ in range(d)] for g in gens}
        for c in r:
            g = c.lower()
            if c == g: D[g] = [[x + y for x, y in zip(p, q)] for p, q in zip(D[g], P)]; P = mul(P, rho[g])
            else: P = mul(P, inv[g]); D[g] = [[x - y for x, y in zip(p, q)] for p, q in zip(D[g], P)]
        assert max(abs(P[i][j] - one[i][j]) for i in range(d) for j in range(d)) < mp.mpf(10) ** -20, "off"
        rows += [sum((D[g][i] for g in gens), []) for i in range(d)]
    k, last, left = rank(rows); f = rank([[x - (i == j) for j, x in enumerate(r)] for g in gens for i, r in enumerate(rho[g])])[0]; return len(gens) * d - k - f, (float(last), float(left))
def job(name):
    try:
        N = snappy.ManifoldHP(name)
        if N.is_orientable() or N.volume() < .9 or not N.solution_type().startswith("all tetrahedra pos"): return name, None
        G = N.fundamental_group(); gens = G.generators(); J = [-1, 1, 1, 1]; E = {g: [[mp.mpf(str(x).replace(" ", "")) for x in row] for row in G.O31(g)] for g in gens}; inv = {g: [[J[i] * J[j] * m[j][i] for j in range(4)] for i in range(4)] for g, m in E.items()}; det = {g: float(mp.sign(mp.det(mp.matrix(m)))) for g, m in E.items()}; sc = lambda f, m: [[int(f) * x for x in r] for r in m]; out = []; worst = (1, 0)
        for sg in itertools.product((1., -1.), repeat=len(gens)):
            chi = dict(zip(gens, sg))
            if any(np.prod([chi[c.lower()] for c in r]) < 0 for r in G.relators()): continue
            plain = all(v > 0 for v in chi.values()); isdet = chi == det
            if isdet: continue
            k, g1 = h1(G, gens, {g: sc(chi[g], E[g]) for g in gens}, {g: sc(chi[g], inv[g]) for g in gens}); t, g2 = h1(G, gens, {g: sc(chi[g] * det[g], E[g]) for g in gens}, {g: sc(chi[g] * det[g], inv[g]) for g in gens}); one = lambda f: h1(G, gens, {g: [[mp.mpf(f(g))]] for g in gens}, {g: [[mp.mpf(f(g))]] for g in gens})[0]
            worst = (min(worst[0], g1[0], g2[0]), max(worst[1], g1[1], g2[1])); out.append((plain, k, t, one(lambda g: chi[g]), one(lambda g: chi[g] * det[g])))
        return name, float(N.volume()), out, worst
    except AssertionError as e: return name, "the relators do not close: %s" % e
if __name__ == "__main__":
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 9; names = []
    for n in range(1, top + 1):
        for w in itertools.product("RL", repeat=n):
            w = "".join(w)
            if w == min(w[i:] + w[:i] for i in range(n)): names += ["b-+" + w, "b--" + w]
    with Pool(4) as p: res = p.map(job, names, chunksize=4)
    bad = [r for r in res if isinstance(r[1], str)]; ok = [r for r in res if len(r) == 4]; from collections import Counter
    print("%d names, %d turned-over spaces with an open end counted, %d other, %d failed; %d volumes; smallest number taken for a number %.0e, largest taken for nought %.0e" % (len(names), len(ok), len(res) - len(ok) - len(bad), len(bad), len({round(r[1], 6) for r in ok}), min(r[3][0] for r in ok), max(r[3][1] for r in ok)))
    print("no sign, with a direction: (kept, turned) :", dict(Counter((int(o[1]), int(o[2])) for r in ok for o in r[2] if o[0]))); print("no sign, forms: (kept, turned) :", dict(Counter((int(o[3]), int(o[4])) for r in ok for o in r[2] if o[0])))
    print("a sign on the records, with a direction: (kept, turned), the pair put in order:", dict(Counter(tuple(sorted(map(int, o[1:3]))) for r in ok for o in r[2] if not o[0])), "; forms:", dict(Counter(tuple(sorted(map(int, o[3:5]))) for r in ok for o in r[2] if not o[0])))
    print("spaces with an inner way:", [(r[0], round(r[1], 4), [o[:3] for o in r[2]]) for r in ok if any(o[1] + o[2] != 1 for o in r[2])][:12]); print("failed:", bad[:3])
