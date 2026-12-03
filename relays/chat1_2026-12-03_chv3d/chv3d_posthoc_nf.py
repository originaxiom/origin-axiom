"""CH-V3d post hoc 1: the complex rows the run could not find validly. Written and committed before it runs.

Why. The run (chv3d_listen.py at c237ec366) reported "not found" on some complex layers. Among them is the whole
irreducible layer d = N at N = 19, 21, 23, at exactly the two embeddings P2 named for it. post hoc 2's validity test
asks for absolute singular values: the smallest below 1e-8 and the next above 1e-4. On a large layer at an unfavourable
embedding the matrices are large, and absolute thresholds may reject a good intertwiner. This redoes those rows with
the thresholds made relative to the largest singular value. It prints all three numbers, so the reader can judge the
gap.

WHAT IS DONE. For each not-found row: the invariance residual of the layer, then for S, tau, T the smallest, next and
largest singular values of the intertwiner system. A row is accepted when, for all three, smallest / largest < 1e-12
and next / largest > 1e-6. If it is accepted, the 65-word compactness test is run as before (seed 1161).

EXPECTATION, WRITTEN BEFORE THIS RUN
PN1. The rows are found with relative thresholds. d = N is compact at exactly the named pair: {9, 29} at N = 19,
     {11, 31} at 21, {11, 35} at 23. The other rows agree with R1 to R3.
"""
import math
import random
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE + '/../chat1_2026-12-02_chv3b')
import chv3b_posthoc_c0 as C0  # noqa: E402
import chv3b_posthoc_c0b as C0B  # noqa: E402
import chv3b_posthoc_galois as G  # noqa: E402

ROWS = [(19, 19, 9), (19, 19, 29), (21, 21, 11), (21, 21, 31), (23, 23, 11), (23, 23, 35), (23, 21, 11), (23, 21, 35),
        (19, 9, 1), (19, 9, 37), (19, 10, 1), (19, 10, 37), (21, 8, 1), (21, 8, 41), (21, 9, 1), (21, 9, 41),
        (21, 10, 1), (21, 10, 41), (21, 11, 1), (21, 11, 41), (23, 7, 1), (23, 8, 1), (23, 8, 45), (23, 9, 1),
        (23, 9, 45), (23, 10, 1), (23, 10, 45), (23, 11, 1)]


def lift(N, u):
    for j in (0, 1, 2):
        v = u + 2 * N * j
        if math.gcd(v, 12 * N) == 1:
            return v


def svals(sig, img):
    d = len(sig[0])
    I = np.eye(d)
    M = np.vstack([np.kron(Gm.T, I) - np.kron(I, Gp) for Gm, Gp in zip(sig, img)])
    u, s, vh = np.linalg.svd(M)
    return s[-1], s[-2], s[0], vh[-1].conj().reshape(d, d, order='F')


def layer_rel(N, d, v):
    tries = []
    A, X, Y, Z, wd = G.rep_u(N, '000', v, G.h2(N, '000', d, v))
    Q, res = C0.radical([X, Y, Z], d)
    if Q is not None:
        tries.append(('radical', A, [Q.conj().T @ Gm @ Q for Gm in (X, Y, Z)], res))
    if d < N:
        A2, X2, Y2, Z2, wd2 = G.rep_u(N, '000', v, G.h2(N, '000', N - d, v))
        U, res2 = C0.radical([X2, Y2, Z2], N - d)
        if U is not None:
            full, _ = np.linalg.qr(np.hstack([U, np.random.default_rng(0).normal(size=(N, d))]))
            Qc = full[:, N - d:]
            tries.append(('top', A2, [Qc.conj().T @ Gm @ Qc for Gm in (X2, Y2, Z2)], res2))
    report = []
    for form, A_, sig, res in tries:
        scale = max(np.abs(Gm).max() for Gm in sig)
        if res is None or res > 1e-8 * max(1.0, scale):
            report.append((form, 'invariance %.1e (scale %.1e)' % (res if res is not None else float('nan'), scale)))
            continue
        Ls, ok, info = {}, True, {}
        for g in ('S', 'tau', 'T'):
            a, b, c, L = svals(sig, C0.act(A_, g, *sig))
            info[g] = (a / c, b / c)
            if not (a / c < 1e-12 and b / c > 1e-6):
                ok = False
            Ls[g] = L
        report.append((form, 'invariance %.1e; relative singular values %s' % (
            res, {g: '(%.1e, %.1e)' % v_ for g, v_ in info.items()})))
        if ok:
            return Ls, report
    return None, report


def main():
    rng = random.Random(1161)
    print('post hoc 1: the not-found rows with relative thresholds')
    for N, d, u in ROWS:
        v = lift(N, u)
        Ls, rep = layer_rel(N, d, v)
        if Ls is None:
            print('   N=%d d=%d u=%d: still not found; %s' % (N, d, u, rep))
            continue
        ws = list(C0.words(Ls).values()) + [W for _, W in C0B.random_words(Ls, rng)]
        r = max(C0B.ratio(W) for W in ws)
        print('   N=%d d=%d u=%d: found (%s); largest word ratio %.4g -> %s' % (
            N, d, u, rep[-1], r, 'compact' if r <= 1 + 1e-6 else 'not compact'))
        sys.stdout.flush()


if __name__ == '__main__':
    main()
