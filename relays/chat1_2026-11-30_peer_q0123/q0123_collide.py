#!/usr/bin/env python3
"""Post hoc, information only: the GF(3)-rank of K_k for k = 6, 7, 8 from near-uniform kernel samples, written after
q0123_exact.py found the exact rank of K_6 to be 7 (the card's), where q0123_check.py's sampler of g^n(g) had stopped at
6. So that sampler misses a direction; this one samples differently. It decides nothing in the note's sealed
condition. It imports q0123_check.py (run without -I, from the repository root):

    python3 relays/chat1_2026-11-30_peer_q0123/q0123_collide.py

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

WLEN = 100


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


def run(k, nwords, rng):
    t0 = time.time()
    hi, lo = Q.Level(k), Q.Level(k - 1)
    pts = [(3, 3, 3), (3, 3, 6), (int(lo.x[7]), int(lo.y[7]), int(lo.z[7])), (int(lo.x[11]), int(lo.y[11]), int(lo.z[11]))]
    mult = rng.integers(1, 2 ** 62, size=12, dtype=np.int64).astype(np.uint64)
    batch = 200000
    letters_all, hashes = [], []
    for b0 in range(0, nwords, batch):
        B = min(batch, nwords - b0)
        L = rng.integers(0, 3, size=(B, WLEN), dtype=np.uint8)
        img = apply_words(L, pts, lo.M).astype(np.uint64)
        h = (img * mult).sum(axis=1)
        letters_all.append(L)
        hashes.append(h)
    letters = np.concatenate(letters_all)
    hashes = np.concatenate(hashes)
    order = np.argsort(hashes, kind="stable")
    hs = hashes[order]
    dup = np.nonzero(hs[1:] == hs[:-1])[0]
    pairs = [(int(order[i]), int(order[i + 1])) for i in dup]
    found = len(pairs)
    pairs = pairs[:60]                                         # at most 60 used
    gp = {0: hi.perm(Q.C_), 1: hi.perm(Q.Ci_), 2: hi.perm(Q.S_)}
    inv = {0: 1, 1: 0, 2: 2}
    proj = lo.index(hi.x % lo.M, hi.y % lo.M, hi.z % lo.M)
    rep = np.full(lo.n, -1, dtype=np.int64)
    rep[proj[::-1]] = np.arange(hi.n)[::-1]
    step = 3 ** (k - 1)
    basis, Ks, bad, transl = [], [], 0, True
    for i, j in pairs:
        wi, wj = letters[i], letters[j]
        P = Q.compose(*([gp[int(a)] for a in wj] + [gp[inv[int(a)]] for a in wi[::-1]]))   # w_j, then w_i^-1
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
    rng = np.random.default_rng(20261130)
    r6 = run(6, 30000, rng)
    print("  control: k = 6 gives %d (exact 7): %s" % (r6, r6 == 7), flush=True)
    run(7, 120000, rng)
    run(8, 2800000, rng)


if __name__ == "__main__":
    main()
