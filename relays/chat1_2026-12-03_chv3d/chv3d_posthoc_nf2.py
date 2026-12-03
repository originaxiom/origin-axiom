"""CH-V3d post hoc 2: the borderline rows of post hoc 1, printed to full precision. Committed before it runs.

Why. Post hoc 1 (run at 3b370e484) crashed after printing most rows: at N = 23, d = 7 the radical search returned an
empty layer. Before that, it printed "largest word ratio 1 -> not compact" at N = 21, d = 21 (u = 11, 31) and at
N = 23, d = 21 (u = 11, 35). Those ratios round to 1 but exceed 1 + 1e-6. Post hoc 1 also could not find N = 23,
d = 23 at u = 11, 35: tau's second singular value was 8.6e-7 relative, just below its threshold of 1e-6. This prints
the ratios to ten digits, with each layer's three relative singular values. The tau threshold is lowered to 1e-7 for
these rows only, and that is stated. The question: is the excess over 1 at rounding level, given these singular values,
or well above it?

EXPECTATION, WRITTEN BEFORE THIS RUN
PN2. At the named pairs, the excess over 1 is at the level of tau's conditioning (about 1e-5 or below). Elsewhere,
     ratios are far above 1.
"""
import math
import random
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = __file__.rsplit('/', 1)[0]
sys.path.insert(0, HERE)
import chv3d_posthoc_nf as P1  # noqa: E402

ROWS = [(21, 21, 11), (21, 21, 31), (23, 21, 11), (23, 21, 35), (23, 23, 11), (23, 23, 35),
        (21, 21, 1), (23, 23, 1), (21, 20, 5), (23, 22, 17)]


def main():
    rng = random.Random(1162)
    print('post hoc 2: ratios to ten digits (relative thresholds; tau next / largest > 1e-7)')
    for N, d, u in ROWS:
        v = P1.lift(N, u)
        A, X, Y, Z, wd = P1.G.rep_u(N, '000', v, P1.G.h2(N, '000', d, v))
        if d == N:
            sig = [X, Y, Z]
        else:
            A2, X2, Y2, Z2, wd2 = P1.G.rep_u(N, '000', v, P1.G.h2(N, '000', N - d, v))
            U, res = P1.C0.radical([X2, Y2, Z2], N - d)
            full, _ = np.linalg.qr(np.hstack([U, np.random.default_rng(0).normal(size=(N, d))]))
            Qc = full[:, N - d:]
            sig = [Qc.conj().T @ Gm @ Qc for Gm in (X2, Y2, Z2)]
            A = A2
        Ls, info = {}, {}
        for g in ('S', 'tau', 'T'):
            a, b, c, L = P1.svals(sig, P1.C0.act(A, g, *sig))
            info[g] = '(%.1e, %.1e)' % (a / c, b / c)
            Ls[g] = L
        ws = list(P1.C0.words(Ls).values()) + [W for _, W in P1.C0B.random_words(Ls, rng)]
        rs = sorted(P1.C0B.ratio(W) for W in ws)
        print('   N=%d d=%d u=%d: relative singular values %s; ratios: largest %.10f, median %.10f' % (
            N, d, u, info, rs[-1], rs[len(rs) // 2]))
        sys.stdout.flush()


if __name__ == '__main__':
    main()
