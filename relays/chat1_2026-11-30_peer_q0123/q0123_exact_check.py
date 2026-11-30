#!/usr/bin/env python3
"""Post hoc, information only: a direct check of q0123_exact.py's shortcut, written after it gave rank K_6 = 7 and
after two samplers (q0123_collide.py and q0123_collide2.py) fell short of that at k = 6 (5, both): they lean on random
walks that, by these controls, do not reach K_6 uniformly. It decides nothing in the note's sealed condition. Run
without -I, from the repository root:

    python3 relays/chat1_2026-11-30_peer_q0123/q0123_exact_check.py

For 300 non-tree edges of G_5's pair-orbit tree (fixed seed), the Schreier element s = t_v^-1 g t_u is applied on all
of O_6 as a word (t_u's letters, g, then t_v's inverse letters in reverse), with no Jacobian shortcut. Printed: whether
each s is trivial mod 243, whether it moves every fibre by one vector, whether that vector equals the shortcut's d, and
the GF(3)-rank of the 300 direct vectors.
"""
import os
import random
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import q0123_check as Q  # noqa: E402
from q0123_exact import RHO  # noqa: E402


def main():
    t0 = time.time()
    k = 6
    hi, lo = Q.Level(k), Q.Level(k - 1)
    Plo = {g: lo.perm(f) for g, f in (("C", Q.C_), ("S", Q.S_))}
    Phi = {g: hi.perm(f) for g, f in (("C", Q.C_), ("S", Q.S_), ("Ci", Q.Ci_))}
    a0 = int(lo.index(np.array([3]), np.array([3]), np.array([3]))[0])
    b0 = int(lo.index(np.array([3]), np.array([3]), np.array([6]))[0])
    proj = lo.index(hi.x % lo.M, hi.y % lo.M, hi.z % lo.M)
    rep = np.full(lo.n, -1, dtype=np.int64)
    rep[proj[::-1]] = np.arange(hi.n)[::-1]
    index = {(a0, b0): 0}
    order = [(a0, b0)]
    parent, via = [-1], [None]
    R = [np.eye(3, dtype=np.int64)]
    edges = []
    i = 0
    while i < len(order):
        a, b = order[i]
        for g in ("C", "S"):
            st = (int(Plo[g][a]), int(Plo[g][b]))
            if st not in index:
                index[st] = len(order)
                order.append(st)
                parent.append(i)
                via.append(g)
                R.append((RHO[g] @ R[i]) % 3)
            else:
                edges.append((i, g, index[st]))
        i += 1

    def word(u):
        w = []
        while u > 0:
            w.append(via[u])
            u = parent[u]
        return w[::-1]                                  # letters in acting order
    inv = {"C": "Ci", "S": "S"}
    rng = random.Random(4242)
    sample = rng.sample(edges, 300)
    basis, agree, transl, triv = [], 0, True, True
    step = 3 ** (k - 1)
    for (u, g, v) in sample:
        letters = word(u) + [g] + [inv[x] for x in word(v)[::-1]]
        P = Q.compose(*[Phi[x] for x in letters])
        if not np.array_equal(proj[P], proj):
            triv = False
            continue
        d = np.stack([((a - b) % hi.M) // step % 3 for a, b in ((hi.x[P], hi.x), (hi.y[P], hi.y), (hi.z[P], hi.z))],
                     axis=1)
        if not np.array_equal(d, d[rep[proj]]):
            transl = False
        # the shortcut, as in q0123_exact.py
        tu = Q.compose(*[Phi[x] for x in word(u)]) if word(u) else np.arange(hi.n)
        tv = Q.compose(*[Phi[x] for x in word(v)]) if word(v) else np.arange(hi.n)
        img, tvr = Phi[g][tu[rep]], tv[rep]
        e = np.stack([((hi.x[img] - hi.x[tvr]) % hi.M) // step % 3, ((hi.y[img] - hi.y[tvr]) % hi.M) // step % 3,
                      ((hi.z[img] - hi.z[tvr]) % hi.M) // step % 3], axis=1)
        dshort = (e @ R[v]) % 3
        agree += int(np.array_equal(dshort, d[rep]))
        Q.gf3_add(basis, d[rep].reshape(-1).astype(np.int8))
    print("  k = 6: 300 Schreier elements applied directly on O_6: all trivial mod 243 %s, all fibre translations %s, "
          "the shortcut's vector agrees on %d of 300, GF(3)-rank of the direct vectors %d; %.1f s"
          % (triv, transl, agree, len(basis), time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
