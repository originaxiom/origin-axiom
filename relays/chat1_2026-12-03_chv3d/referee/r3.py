"""Referee: R3's boundary rows the seat could not find (u = 1), own method: the radical of weight d as the image of a
homomorphism V_(N-d) -> V_d (kernel of the stacked relations), rank read from the singular values of that map."""
import sys, math
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import cplx


def radical_by_hom(N, v, d):
    Rd = cplx.rep(N, v, d)
    Rc = cplx.rep(N, v, N - d)
    I = np.eye(N)
    Mx = np.vstack([np.kron(Gc.T, I) - np.kron(I, Gd) for Gc, Gd in
                    zip((Rc['X'], Rc['Y'], Rc['Z']), (Rd['X'], Rd['Y'], Rd['Z']))])
    u, s, vh = np.linalg.svd(Mx)
    phi = vh[-1].conj().reshape(N, N, order='F')
    sp = np.linalg.svd(phi, compute_uv=False)
    U, sv, _ = np.linalg.svd(phi)
    Q = U[:, :d]
    inv = max(np.linalg.norm(G @ Q - Q @ (Q.conj().T @ G @ Q)) for G in (Rd['X'], Rd['Y'], Rd['Z']))
    return Rd, Q, (s[-1] / s[0], s[-2] / s[0]), sp / sp[0], inv


for N, ds in ((19, (10, 11, 12)), (21, (11, 12, 13, 14)), (23, (12, 13, 14, 15))):
    for d in ds:
        for u in (1, 2 * N - 1):
            v = cplx.lift(N, u)
            Rd, Q, hs, sp, inv = radical_by_hom(N, v, d)
            sig = [Q.conj().T @ G @ Q for G in (Rd['X'], Rd['Y'], Rd['Z'])]
            Ls, info = cplx.intertwiners(Rd, sig, Q)
            ws = cplx.words(Ls, 6)
            mr = max(cplx.ratio(W) for _, W in ws)
            print('N=%d d=%d u=%d: hom kernel (smallest, next) %.1e %.1e; map singular values at d-1, d, d+1: %.1e %.1e '
                  '%.1e; invariance %.1e; S/T gaps %.1e %.1e; largest ratio - 1 = %.2e; R3 predicts %s' % (
                      N, d, u, hs[0], hs[1], sp[d - 2], sp[d - 1], sp[d] if d < N else 0, inv, info['S'][1],
                      info['T'][1], mr - 1, 'compact' if d <= (N + 3) / 2 else 'not compact'), flush=True)
