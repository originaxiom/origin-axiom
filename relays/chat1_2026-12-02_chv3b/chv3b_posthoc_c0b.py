"""CH-V3b post hoc 2: redo, with validity checks, the characteristic-0 layers post hoc 1 could not do. Committed first.

Why. Post hoc 1 (chv3b_posthoc_c0.py, run at 0878a4491) printed a verdict without checking that the layer was found.
On 16 layers the subspace it kept was not invariant (residual about 1) and no intertwiner existed (smallest singular
value 0.1 to 0.9): those rows are invalid, whatever their verdict says. They are all radicals of dimension 9 or more at
N >= 13 (and two at (2,2,2), N = 17). Six valid layers gave equal moduli on all five words and stay open.

WHAT IS DONE
- A layer of dimension d is taken in whichever form is valid: as the radical of the weight whose radical has dimension
  d (post hoc 1's way), or else as the top layer V / U of the weight whose radical U has dimension N - d. A126's post
  hoc 1 found the two isomorphic (same boundary value, same dimension).
- A row counts only if the invariance residual is below 1e-8 and each of S, tau, T has one intertwiner (smallest
  singular value below 1e-8, the next above 1e-4); otherwise it is reported invalid.
- Words: the five of A126's post hoc 2, and 60 random words of length 6 to 12 in S, tau, tau^2 (seed 1132). A word
  whose largest-to-smallest eigenvalue modulus ratio exceeds 1 + 1e-6 has infinite order.
- Layers: the 16 invalid rows and the 6 open ones of post hoc 1; and, as controls, the three layers found infinite by
  differing word orders (N = 5 d = 4, N = 7 d = 5, N = 13 d = 5) and two finite ones (N = 7 d = 3, N = 13 (2,2,2)
  d = 7).

EXPECTATION, WRITTEN BEFORE THIS RUN
PC2. Every layer is found validly in one form or the other; on every layer a random word has ratio above 1, except the
     finite controls.
"""
import random
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import chv3b_posthoc_c0 as C0  # noqa: E402

REDO = [(13, '000', 10), (13, '000', 12), (15, '000', 9), (15, '000', 10), (15, '000', 12), (15, '000', 13),
        (15, '000', 14), (17, '000', 10), (17, '000', 11), (17, '000', 12), (17, '000', 13), (17, '000', 14),
        (17, '000', 15), (17, '000', 16), (17, '222', 6), (17, '222', 7)]
STILL_OPEN = [(11, '000', 7), (13, '000', 8), (15, '000', 8), (17, '000', 7), (17, '000', 8), (17, '000', 9)]
CONTROLS = [(5, '000', 4), (7, '000', 5), (13, '000', 5), (7, '000', 3), (13, '222', 7)]


def h2_for_radical(N, node, r):
    """the weight whose radical has dimension r (A126's rule)."""
    return C0.e((N - r) / N) if node == '000' else -C0.e(2 * (N - r) / N)


def layer(N, node, d):
    tries = []
    # form 1: radical of dimension d
    A, X, Y, Z, rel, wd = C0.rep(N, node, h2_for_radical(N, node, d))
    Q, res = C0.radical([X, Y, Z], d)
    if Q is not None:
        tries.append(('radical', A, [Q.conj().T @ G @ Q for G in (X, Y, Z)], res, rel))
    # form 2: top layer V / U, U the radical of dimension N - d
    if d < N:
        A, X, Y, Z, rel, wd = C0.rep(N, node, h2_for_radical(N, node, N - d))
        U, res = C0.radical([X, Y, Z], N - d)
        if U is not None:
            full, _ = np.linalg.qr(np.hstack([U, np.random.default_rng(0).normal(size=(N, d))]))
            Qc = full[:, N - d:]
            tries.append(('top', A, [Qc.conj().T @ G @ Qc for G in (X, Y, Z)], res, rel))
    for form, A, sig, res, rel in tries:
        if res is None or res > 1e-8:
            continue
        Ls, ok, gaps = {}, True, {}
        for g in ('S', 'tau', 'T'):
            L, gap = C0.intertwiner(sig, C0.act(A, g, *sig))
            gaps[g] = gap
            if not (gap[0] < 1e-8 and gap[1] > 1e-4):
                ok = False
            Ls[g] = L
        if ok:
            return form, res, rel, gaps, Ls
    return None


def random_words(Ls, rng, n=60):
    S, t = Ls['S'], Ls['tau']
    t2 = t @ t
    letters = {'S': S, 't': t, 'tt': t2}
    out = []
    for _ in range(n):
        length = rng.randint(6, 12)
        w, last = [], None
        for _ in range(length):
            if last == 'S':
                c = rng.choice(['t', 'tt'])
            elif last in ('t', 'tt'):
                c = 'S'
            else:
                c = rng.choice(['S', 't', 'tt'])
            w.append(c)
            last = c
        M = np.eye(len(S), dtype=complex)
        for c in w:
            M = M @ letters[c]
        out.append((' '.join(w), M))
    return out


def ratio(W):
    m = np.abs(np.linalg.eigvals(W))
    return float(m.max() / m.min())


def main():
    rng = random.Random(1132)
    print('post hoc 2 (characteristic 0, validated)')
    for label, lst in (('REDO (invalid in post hoc 1)', REDO), ('STILL OPEN after post hoc 1', STILL_OPEN),
                       ('CONTROLS (infinite by word orders: 3; finite: 2)', CONTROLS)):
        print(label)
        for N, node, d in lst:
            got = layer(N, node, d)
            if got is None:
                print('   N=%d %s d=%d: INVALID in both forms' % (N, node, d))
                continue
            form, res, rel, gaps, Ls = got
            fixed = {nm: ratio(W) for nm, W in C0.words(Ls).items()}
            rnd = [(nm, ratio(W)) for nm, W in random_words(Ls, rng)]
            n_hyp = sum(1 for _, r in rnd if r > 1 + 1e-6) + sum(1 for r in fixed.values() if r > 1 + 1e-6)
            best = max(list(fixed.values()) + [r for _, r in rnd])
            print('   N=%d %s d=%d: form %s, invariance %.1e, relations %.1e, intertwiner gaps %s; words with ratio > 1:'
                  ' %d of 65, largest ratio %.4g -> %s' % (
                      N, node, d, form, res, rel,
                      {g: '(%.0e, %.1e)' % v for g, v in gaps.items()}, n_hyp, best,
                      'infinite' if n_hyp else 'all 65 words have equal moduli'))
            sys.stdout.flush()


if __name__ == '__main__':
    main()
