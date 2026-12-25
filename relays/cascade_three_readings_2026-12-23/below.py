#!/usr/bin/env python3
"""PLAN_4.md: the survivor for a tick weaker than g0 = 0.206562. numpy, scipy. python3 below.py"""
import itertools, numpy as np
from multiprocessing import Pool
from pair import job, member, pair, group, H
from pair_bound import bound
g0 = (np.sqrt(24 - 6 * np.sqrt(3)) - np.sqrt(6)) / 6; G = (0.01, 0.02, 0.05, 0.1, 0.15, 0.2); tr = np.trace
WORDS = ("L", "T", "LL", "LT", "LLT", "LTT", "LLL", "LLTT", "LTLTT")
def traces(L, T):
    out = []
    for w in WORDS:
        M = np.eye(len(L), dtype=complex)
        for c in w: M = M @ (L if c == "L" else T)
        out.append(complex(np.round(tr(M), 4)) + 0)
    return tuple(out)
def commutant(gs):
    n = len(gs[0]); I = np.eye(n); A = np.vstack([np.kron(I, g) - np.kron(g.T, I) for g in gs]); return int((np.linalg.svd(A, compute_uv=False) < 1e-5).sum())
if __name__ == "__main__":
    jobs = [(1, g, (n,), s, 41 + n) for g in G for n, s in ((1, 1), (2, 8), (3, 5), (4, 2))]
    with Pool(4) as p: bs = p.starmap(bound, [(1, g) for g in G]); res = p.map(job, jobs, chunksize=1)
    for g, bd in zip(G, bs):
        rs = [r for r in res if r[1] == g]; by = {n: v for r in rs for n, v in r[2].items()}; m = max(by.values()); allb = [x for r in rs for x in r[3]]; lo = min(n for n in by if by[n] > m - 1e-6)
        print("g = %.2f: the pair %.6f; by member dimension %s; bound for every dimension %.6f, gap %.1e; first reached at %d" % (g, 2 * np.cos(np.pi / 12) + 2 * g, {n: round(float(v), 6) for n, v in by.items()}, bd, bd - m, lo))
        kinds = {}
        for x in allb:
            if x[1] == lo and x[0] > m - 1e-6:
                L, P, T = pair(*member(x[2], x[3], x[4]), 1); kinds.setdefault(tuple(round(abs(z), 2) for z in traces(L, T)), (x[2], x[3], L, T, x))
        for k, (ns, q, L, T, x) in kinds.items():
            l, r = member(ns, q, x[4]); e = np.linalg.eigvalsh(H(l, r, 1, g)); print("   U's multiplicities %s, S's %d+: |traces| %s; commutant %d; group %d%s; angles of L's eigenvalues on a member %s; spectrum of H %s" % (ns, q, k, commutant([L, T, L.conj().T, T.conj().T]), (z := group([L, T])), " (capped)" if z >= 4000 else "", np.round(np.sort(np.degrees(np.angle(np.linalg.eigvals(l)))), 3).tolist(), np.round(e, 5).tolist()))
