#!/usr/bin/env python3
"""Post hoc, information only: version 2 of q0123_collide.py, whose control failed (k = 6 gave rank 5 against the exact
7, and k = 7 gave 87 051 collisions among 120 000 words, all trivial): words of 100 letters in C, C^-1, S reduce to
few syllables, so their endpoints concentrate. Here the words have 1 200 letters, are reduced in Z_3 * Z_2 (C C^-1 and
S S cancel, C C = C^-1) before they are applied on O_k, and are regenerated from per-batch seeds, not stored. Nothing
else changes. It decides nothing in the note's sealed condition. Run without -I, from the repository root:

    python3 relays/chat1_2026-11-30_peer_q0123/q0123_collide2.py

THE METHOD. N random words of 100 letters in C, C^-1, S (fixed seed) are read in G_(k-1) through their images of four
points of O_(k-1) (omega, (3,3,6) and two more); two words with the same images are, if those four points form a base,
the same element of G_(k-1), so w_i^-1 w_j lies in K_k. Each such element is read on O_k and checked trivial mod
3^(k-1) (any that is not is counted and dropped: the four points were then no base). For random words of independent
uniform endpoints, w_i^-1 w_j given the collision is uniform on K_k, unlike g^n(g). The rank of the samples, after
closure under conjugation by C and S, is a lower bound on rank K_k; with uniform samples, missing a dimension after t
samples beyond the rank has probability about 3^-(t - rank). k = 6 is the control (exact rank 7, q0123_exact.py).
"""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import q0123_check as Q  # noqa: E402
import q0123_posthoc as PH  # noqa: E402

WLEN = 1200


def apply_words(letters, pts, M):
    """letters: (B, WLEN) uint8 in {0: C, 1: C^-1, 2: S}; pts: list of 3-tuples; returns (B, 3 * len(pts)) int64."""
    B = letters.shape[0]
    X = [np.full(B, p[0], dtype=np.int64) for p in pts]
    Y = [np.full(B, p[1], dtype=np.int64) for p in pts]
    Z = [np.full(B, p[2], dtype=np.int64) for p in pts]
    for t in range(WLEN):
        L = letters[:, t]
        mC, mCi, mS = L == 0, L == 1, L == 2
        for i in range(len(pts)):
            x, y, z = X[i], Y[i], Z[i]
            nx, ny, nz = x.copy(), y.copy(), z.copy()
            nx[mC], ny[mC], nz[mC] = y[mC], z[mC], x[mC]
            nx[mCi], ny[mCi], nz[mCi] = z[mCi], x[mCi], y[mCi]
            nx[mS], ny[mS], nz[mS] = y[mS], x[mS], (x[mS] * y[mS] - z[mS]) % M
            X[i], Y[i], Z[i] = nx, ny, nz
    return np.stack([c for i in range(len(pts)) for c in (X[i], Y[i], Z[i])], axis=1)


def reduce_word(w):
    """reduce a word in 0 (C), 1 (C^-1), 2 (S) in Z_3 * Z_2."""
    out = []
    for a in w:
        a = int(a)
        if out and a == 2 and out[-1] == 2:
            out.pop()
        elif out and a != 2 and out[-1] != 2:
            e = ((1 if out[-1] == 0 else 2) + (1 if a == 0 else 2)) % 3
            out.pop()
            if e:
                out.append(0 if e == 1 else 1)
        else:
            out.append(a)
    return out


def run(k, nwords, seed):
    t0 = time.time()
    rng = np.random.default_rng(seed)
    hi, lo = Q.Level(k), Q.Level(k - 1)
    pts = [(3, 3, 3), (3, 3, 6), (int(lo.x[7]), int(lo.y[7]), int(lo.z[7])), (int(lo.x[11]), int(lo.y[11]), int(lo.z[11]))]
    mult = rng.integers(1, 2 ** 62, size=12, dtype=np.int64).astype(np.uint64)
    batch = 100000
    hashes = []
    nb = (nwords + batch - 1) // batch

    def batch_letters(b):
        B = min(batch, nwords - b * batch)
        return np.random.default_rng([seed, k, b]).integers(0, 3, size=(B, WLEN), dtype=np.uint8)
    for b in range(nb):
        img = apply_words(batch_letters(b), pts, lo.M).astype(np.uint64)
        hashes.append((img * mult).sum(axis=1))
    hashes = np.concatenate(hashes)
    cache = {}

    def word(i):
        b = i // batch
        if b not in cache:
            cache.clear()
            cache[b] = batch_letters(b)
        return cache[b][i - b * batch]
    order = np.argsort(hashes, kind="stable")
    hs = hashes[order]
    dup = np.nonzero(hs[1:] == hs[:-1])[0]
    pairs = [(int(order[i]), int(order[i + 1])) for i in dup]
    found = len(pairs)
    pairs = sorted(pairs[:40], key=lambda p: p[0] // batch)    # at most 40 used
    gp = {0: hi.perm(Q.C_), 1: hi.perm(Q.Ci_), 2: hi.perm(Q.S_)}
    inv = {0: 1, 1: 0, 2: 2}
    proj = lo.index(hi.x % lo.M, hi.y % lo.M, hi.z % lo.M)
    rep = np.full(lo.n, -1, dtype=np.int64)
    rep[proj[::-1]] = np.arange(hi.n)[::-1]
    step = 3 ** (k - 1)
    basis, Ks, bad, transl = [], [], 0, True
    for i, j in pairs:
        wi, wj = reduce_word(word(i)), reduce_word(word(j))
        if wi == wj:
            continue
        P = Q.compose(*([gp[a] for a in wj] + [gp[inv[a]] for a in wi[::-1]]))   # w_j, then w_i^-1
        if not np.array_equal(proj[P], proj):
            bad += 1
            continue
        d = np.stack([((a - b) % hi.M) // step % 3 for a, b in ((hi.x[P], hi.x), (hi.y[P], hi.y), (hi.z[P], hi.z))],
                     axis=1)
        if not np.array_equal(d, d[rep[proj]]):
            transl = False
        if Q.gf3_add(basis, d[rep].reshape(-1).astype(np.int8)):
            Ks.append(P)
    r0 = len(basis)
    tc = PH.conj_closure(hi, lo, Ks, basis)
    print("  k = %d: %d words, %d collisions (%d used), %d not in K_k (dropped), rank %d from the samples, %d after "
          "closure under C and S; translations %s, %s; %.1f s" % (k, nwords, found, len(pairs), bad, r0, len(basis),
                                                                  transl, tc, time.time() - t0), flush=True)
    return len(basis)


def main():
    r6 = run(6, 4000, 1)
    print("  control: k = 6 gives %d (exact 7): %s" % (r6, r6 == 7), flush=True)
    run(7, 90000, 2)
    run(8, 3200000, 3)


if __name__ == "__main__":
    main()
