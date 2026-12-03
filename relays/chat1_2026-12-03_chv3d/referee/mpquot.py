"""Referee: the layer d = N - 2 at (0,0,0) (the quotient by the 2-dim radical of the complementary weight) at 60 digits.
The 2-dim radical: eigenvectors of a generic element (mpmath eig) whose span is invariant (residual printed)."""
import sys, random, itertools
import mpmath as mp
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit('/', 1)[0])
DPS = int(sys.argv[1]) if len(sys.argv) > 1 else 60
sys.argv = sys.argv[:1] + [str(DPS)]
import mpcheck as M  # noqa: E402
import cplx  # noqa: E402
mp.mp.dps = DPS


def run(N, u, extra):
    v = cplx.lift(N, u)
    R = M.build(N, v, 2)
    X, Y, Z = R['X'], R['Y'], R['Z']
    Gm = X + mp.mpf('0.29') * Y - mp.mpf('0.53') * Z
    ev, er = mp.eig(Gm)
    best = None
    for i, j in itertools.combinations(range(N), 2):
        U = mp.matrix(N, 2)
        for k in range(N):
            U[k, 0], U[k, 1] = er[k, i], er[k, j]
        Qu, _ = mp.qr(U)
        Qu = Qu[:, :2] if Qu.cols > 2 else Qu
        res = max(mp.mnorm(G * Qu - Qu * (Qu.H * G * Qu), 1) for G in (X, Y, Z))
        if best is None or res < best[0]:
            best = (res, Qu, (i, j))
    res, Qu, ij = best
    # orthonormal complement by Gram-Schmidt
    basis = [Qu[:, 0], Qu[:, 1]]
    for k in range(N):
        e_ = mp.matrix(N, 1)
        e_[k] = 1
        for b in basis:
            e_ = e_ - b * (b.H * e_)[0]
        nrm = mp.norm(e_)
        if nrm > mp.mpf('1e-3'):
            basis.append(e_ / nrm)
        if len(basis) == N:
            break
    Q = mp.matrix(N, N - 2)
    for c in range(N - 2):
        for k in range(N):
            Q[k, c] = basis[c + 2][k]
    sig = [Q.H * G * Q for G in (X, Y, Z)]
    Lt = Q.H * R['Lt'] * Q
    tres = max(mp.mnorm(Lt * s - t * Lt, 1) for s, t in zip(sig, M.act(R['A'], 'tau', *sig)))
    Ls = {'tau': Lt}
    info = {'radical': 'eigenvector pair %s, invariance residual %s' % (ij, mp.nstr(res, 3)),
            'tau': 'compressed closed form, relation residual %s' % mp.nstr(tres, 3)}
    for g in ('S', 'T'):
        L, hist, sv = M.refine(sig, M.act(R['A'], g, *sig))
        Ls[g] = L
        info[g] = 'refined, log10 residual %s; double gap %.1e' % ([round(h, 1) for h in hist], sv[1])
    g = {'S': M.unit(Ls['S']), 't': M.unit(Ls['tau']), 'T': M.unit(Ls['T'])}
    out = []
    for w in ['T', 'S', 't', 'St', 'StStt', 'StStStt', 'StStSttStt'] + extra:
        W = mp.eye(N - 2)
        for ch in w:
            W = W * g[ch]
        mods = [abs(x) for x in mp.eig(W, left=False, right=False)]
        out.append((w, max(mods) / min(mods) - 1))
    return v, info, out


rng = random.Random(77)
extra = ['STSTT', 'StSST', 'TTSTS', 'SSTtT'] + [''.join(rng.choice('StT') for _ in range(rng.randint(6, 10)))
                                                for _ in range(8)]
print('mp.dps = %d' % DPS)
for N, u in [(23, 11), (23, 35), (23, 1)]:
    v, info, out = run(N, u, extra)
    print('N=%d d=%d u=%d (lift %d)' % (N, N - 2, u, v))
    for k, x in info.items():
        print('   %s: %s' % (k, x))
    print('   largest (ratio - 1) over %d words: %s' % (len(out), mp.nstr(max(x for _, x in out), 5)), flush=True)
