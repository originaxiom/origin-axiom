"""CH-V3c post hoc 1: the embeddings the survey missed. Written and committed before it runs.

Why. Part F of chv3c_listen.py (and A127's post hoc 6) took u < 2N prime to 12N. That takes one u per value of
A = e(u/2N) only when 3 divides N. When it does not, the values A = e(u/2N) with 3 | u were left out (for N = 7, u = 3
and 9; a third of the embeddings). Those A are reached by the lift u' = u + 2Nj (j = 1 or 2) that is prime to 12N, which
carries the ray point and the weight consistently (A depends on u mod 2N only).

WHAT IS DONE. The same test as part F (65 words, seed 1138; the form signature where unique) at the missed embeddings:
(0,0,0) for N = 5, 7, 11, 13, 17, every d = 2 to N; (2,2,2) for N = 5, 7, 11, 13, every d.
The structural readings cannot change (finite groups are compact at every embedding, a Jordan T at none); this
completes the lists.

EXPECTATION, WRITTEN BEFORE THIS RUN
PU1. d = 2 and 3 at (0,0,0), and the middle split at (2,2,2), compact at the missed embeddings too; layers above the
     middle split at (2,2,2) not; the rest mixed.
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
import chv3b_posthoc_form as PF  # noqa: E402
import chv3b_posthoc_galois as G  # noqa: E402


def missed(N):
    out = []
    for u in range(1, 2 * N):
        if math.gcd(u, 2 * N) != 1 or u % 3:
            continue
        for j in (1, 2):
            v = u + 2 * N * j
            if math.gcd(v, 12 * N) == 1:
                out.append((u, v))
                break
    return out


def one(N, node, d, v, rng):
    Ls = G.layer_u(N, node, d, v)
    if Ls is None:
        return None
    ws = list(C0.words(Ls).values()) + [W for _, W in C0B.random_words(Ls, rng)]
    r = max(C0B.ratio(W) for W in ws)
    forms, _ = PF.invariant_forms([PF.unit_det(Ls['S']), PF.unit_det(Ls['tau'])])
    sig = None
    if len(forms) == 1:
        ev = np.linalg.eigvalsh(forms[0])
        sc = np.abs(ev).max()
        sig = (int((ev > 1e-8 * sc).sum()), int((ev < -1e-8 * sc).sum()))
    return r, sig if len(forms) == 1 else '%d forms' % len(forms)


def main():
    rng = random.Random(1138)
    print('post hoc 1: the missed embeddings A = e(u/2N), 3 | u (lift v used)')
    for node, Ns in (('000', (5, 7, 11, 13, 17)), ('222', (5, 7, 11, 13))):
        for N in Ns:
            us = missed(N)
            for d in range(2, N + 1):
                rows = [(u, one(N, node, d, v, rng)) for u, v in us]
                comp = [u for u, x in rows if x is not None and x[0] <= 1 + 1e-6]
                notc = [u for u, x in rows if x is not None and x[0] > 1 + 1e-6]
                nf = [u for u, x in rows if x is None]
                print('   %s N=%d d=%d: compact at %s; not at %s; not found at %s; forms %s' % (
                    node, N, d, comp, notc, nf, [x[1] for u, x in rows if x is not None]))
                sys.stdout.flush()


if __name__ == '__main__':
    main()
