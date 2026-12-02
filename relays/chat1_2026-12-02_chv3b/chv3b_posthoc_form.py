"""CH-V3b post hoc 3: the invariant Hermitian form on each simple layer, and its signature. Committed before it runs.

Why. Post hoc 2 (run at 3f17fbfd9) split the infinite layers at (0,0,0) in two: on some, every one of 65 words has
eigenvalues of one modulus (as in a group that keeps a definite form); on the others most words do not (hyperbolic
elements). The split looked like d <= (N + 3)/2 against d > (N + 3)/2. That is read off a few layers; this asks the
object directly, on every layer.

WHAT IS DONE. Over the complex numbers, this seat's code (post hocs 1 and 2's functions):
- every simple layer of dimension d = 2 to N at both nodes, odd N = 3 to 17, first ray point, in whichever form is
  valid (post hoc 2's checks);
- S and tau scaled to |det| = 1 (fixing them up to a phase, which does not change a Hermitian form);
- the real-linear space of Hermitian H with S^* H S = H and tau^* H tau = H: its dimension (singular values below
  1e-9 of the largest), and when it is one-dimensional, the signature of H (eigenvalues above / below zero);
- beside it, the largest eigenvalue-modulus ratio over post hoc 2's 65 words (seed 1133).

EXPECTATION, WRITTEN BEFORE THIS RUN
PC3. Every simple layer keeps exactly one Hermitian form up to scale. It is definite exactly where all words have equal
     moduli (all finite groups, and the infinite layers at (0,0,0) with d <= (N + 3)/2), and indefinite where words are
     hyperbolic. At (2,2,2): definite on the middle split; on the layers where T has a Jordan block, indefinite.
     Low confidence on everything but the finite groups.
"""
import random
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import chv3b_posthoc_c0 as C0  # noqa: E402
import chv3b_posthoc_c0b as C0B  # noqa: E402


def herm_basis(d):
    out = []
    for i in range(d):
        E = np.zeros((d, d), dtype=complex)
        E[i, i] = 1
        out.append(E)
    for i in range(d):
        for j in range(i + 1, d):
            E = np.zeros((d, d), dtype=complex)
            E[i, j] = E[j, i] = 1
            out.append(E)
            F = np.zeros((d, d), dtype=complex)
            F[i, j], F[j, i] = 1j, -1j
            out.append(F)
    return out


def invariant_forms(gs):
    d = len(gs[0])
    basis = herm_basis(d)
    cols = []
    for E in basis:
        parts = []
        for g in gs:
            R = g.conj().T @ E @ g - E
            parts.append(R.real.flatten())
            parts.append(R.imag.flatten())
        cols.append(np.concatenate(parts))
    M = np.array(cols).T
    u, s, vh = np.linalg.svd(M)
    tol = 1e-9 * s[0]
    null = [vh[k] for k in range(len(s)) if s[k] < tol] + [vh[k] for k in range(len(s), vh.shape[0])]
    forms = [sum(c * E for c, E in zip(v, basis)) for v in null]
    return forms, s


def unit_det(M):
    d = len(M)
    return M / abs(np.linalg.det(M)) ** (1 / d)


def main():
    rng = random.Random(1133)
    print('post hoc 3: invariant Hermitian forms on the simple layers (odd N, first ray point)')
    for N in range(3, 18, 2):
        print('N=%d' % N)
        for node in ('000', '222'):
            for d in range(2, N + 1):
                got = C0B.layer(N, node, d)
                if got is None:
                    print('   %s d=%d: layer not found validly' % (node, d))
                    continue
                form, res, rel, gaps, Ls = got
                S, t = unit_det(Ls['S']), unit_det(Ls['tau'])
                forms, s = invariant_forms([S, t])
                sig = None
                if len(forms) == 1:
                    ev = np.linalg.eigvalsh(forms[0])
                    scale = np.abs(ev).max()
                    sig = (int((ev > 1e-8 * scale).sum()), int((ev < -1e-8 * scale).sum()),
                           int((np.abs(ev) <= 1e-8 * scale).sum()))
                ratios = [C0B.ratio(W) for W in C0.words(Ls).values()] + \
                         [C0B.ratio(W) for _, W in C0B.random_words(Ls, rng)]
                print('   %s d=%d (%s): forms %d; signature (+, -, 0) %s; largest word ratio %.4g'
                      % (node, d, form, len(forms), sig, max(ratios)))
                sys.stdout.flush()


if __name__ == '__main__':
    main()
