#!/usr/bin/env python3
"""Post hoc, information only: written after q0123_check.py's decisive run (its outputs at the next commit), whose P2
(sampled ranks 6, 6, 6 at k = 6, 7, 8 against the card's 7, 7, 7) and P5 (the new-mode ceilings 5.67208641029 at mod
243 and 5.91904400495 at mod 81, not equal) failed. It decides nothing and changes no verdict. It imports
q0123_check.py (run without -I, from the repository root):

    python3 relays/chat1_2026-11-30_peer_q0123/q0123_posthoc.py            # parts A, C
    python3 relays/chat1_2026-11-30_peer_q0123/q0123_posthoc.py --order6   # part B (Schreier-Sims on 52 488 points)

A. Is the sampled rank short of K_k's? For k = 6, 7 (and 8 with fewer samples): many more samples, words of 10 to 300
   letters, and the sampled group closed under conjugation by C and S (K_k is normal, so the closure is still inside
   K_k); its GF(3)-rank after closure, and whether every element stays a fibre translation.
B. |G_6| exactly, by Schreier-Sims (sympy): 24 * 3^13 if K_6 has rank 6, 24 * 3^14 if it has rank 7.
C. The freeze in its other plain reading: the largest W_6 eigenvalue below 6 on all of O_k (k = 3, 4, 5), and whether
   the new modes at mod 243 stay below the mod-81 ceiling, so that the ceiling does not rise from mod 81 to mod 243.
"""
import os
import random
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import q0123_check as Q  # noqa: E402


def conj_closure(lv, lo, Ks, basis):
    """add c K c^-1 for c in C, S until the span stops growing; Ks: list of kernel permutations."""
    proj = lo.index(lv.x % lo.M, lv.y % lo.M, lv.z % lo.M)
    rep = np.full(lo.n, -1, dtype=np.int64)
    rep[proj[::-1]] = np.arange(lv.n)[::-1]
    c, s = lv.perm(Q.C_), lv.perm(Q.S_)
    cinv = np.empty_like(c)
    cinv[c] = np.arange(lv.n)
    step = 3 ** (lv.k - 1)
    queue = list(Ks)
    transl = True
    while queue:
        K = queue.pop()
        for g, ginv in ((c, cinv), (s, s)):
            J = Q.compose(ginv, K, g)                 # g K g^-1: g^-1 first
            d = np.stack([((a - b) % lv.M) // step % 3 for a, b in
                          ((lv.x[J], lv.x), (lv.y[J], lv.y), (lv.z[J], lv.z))], axis=1)
            if not np.array_equal(proj[J], proj):
                transl = False
                continue
            if not np.array_equal(d, d[rep[proj]]):
                transl = False
            if Q.gf3_add(basis, d[rep].reshape(-1).astype(np.int8)):
                queue.append(J)
    return transl


def part_a():
    rng = random.Random(777)
    for k, nsamp in ((6, 400), (7, 400), (8, 120)):
        t = time.time()
        lv, lo = Q.Level(k), Q.Level(k - 1)
        proj = lo.index(lv.x % lo.M, lv.y % lo.M, lv.z % lo.M)
        rep = np.full(lo.n, -1, dtype=np.int64)
        rep[proj[::-1]] = np.arange(lv.n)[::-1]
        gp = {g: lv.perm(f) for g, f in Q.GENS.items()}
        basis, Ks, transl, step = [], [], True, 3 ** (k - 1)
        hist = []
        for i in range(nsamp):
            word = [rng.choice(("C", "Ci", "S")) for _ in range(rng.randint(10, 300))]
            P = Q.compose(*[gp[g] for g in word])
            Qp = np.empty(lo.n, dtype=np.int64)
            Qp[proj] = proj[P]
            n = Q.cycle_lcm(Qp)
            K = Q.ppow(P, n)
            d = np.stack([((a - b) % lv.M) // step % 3 for a, b in
                          ((lv.x[K], lv.x), (lv.y[K], lv.y), (lv.z[K], lv.z))], axis=1)
            if not np.array_equal(d, d[rep[proj]]):
                transl = False
            if Q.gf3_add(basis, d[rep].reshape(-1).astype(np.int8)):
                Ks.append(K)
                hist.append(i + 1)
        r0 = len(basis)
        tc = conj_closure(lv, lo, Ks, basis)
        print("  A. k = %d: %d samples, rank %d (grew at samples %s), after closure under C and S %d; translations %s, %s;"
              " %.1f s" % (k, nsamp, r0, hist, len(basis), transl, tc, time.time() - t), flush=True)


def part_b():
    from sympy.combinatorics import Permutation, PermutationGroup
    t = time.time()
    lv = Q.Level(6)
    G = PermutationGroup([Permutation(list(map(int, lv.perm(Q.C_)))), Permutation(list(map(int, lv.perm(Q.S_))))])
    o = G.order()
    e3 = 0
    m = o // 24
    while m % 3 == 0:
        m //= 3
        e3 += 1
    print("  B. |G_6| = %d = 24 * 3^%d * %d (Schreier-Sims, %.0f s)" % (o, e3, m, time.time() - t), flush=True)


def part_c():
    from scipy.sparse.linalg import eigsh
    lv3, lv4, lv5 = Q.Level(3), Q.Level(4), Q.Level(5)
    tops = {}
    for name, lv in (("mod 27", lv3), ("mod 81", lv4), ("mod 243", lv5)):
        W = Q.W6(lv).astype(float)
        vals = sorted(eigsh(W, k=6, which="LA", return_eigenvectors=False, tol=1e-13), reverse=True)
        below = [v for v in vals if v < 6 - 1e-9]
        tops[name] = below[0]
        print("  C. %s: the top eigenvalues of W_6 %s; the largest below 6: %.11f"
              % (name, [round(v, 11) for v in vals], below[0]), flush=True)
    n243 = Q.new_top(lv5, lv4)
    print("  C. new modes at mod 243 top at %.11f; the mod-81 ceiling %.11f; the ceiling at mod 243 %.11f; the ceiling "
          "does not rise from mod 81 to mod 243: %s" % (n243, tops["mod 81"], tops["mod 243"],
                                                       abs(tops["mod 243"] - tops["mod 81"]) < 1e-9 and
                                                       n243 < tops["mod 81"]), flush=True)


if __name__ == "__main__":
    if "--order6" in sys.argv:
        part_b()
    else:
        part_c()
        part_a()
