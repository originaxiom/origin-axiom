"""CH-V3b post hoc 1: decide in characteristic 0 the layers the modular tests left open. Committed before it runs.

Why. The run and its reading (chv3b_read_out.txt) left many large layers "not decided": the closure passed its cap and
every word's order was beyond 9 million at three primes. Over F_p that cannot be settled. In characteristic 0 it can:
if a word W has finite projective order, W^k is a scalar, so all eigenvalues of W have one modulus. A word whose
eigenvalue moduli differ has infinite order, and its group is infinite.

WHAT IS DONE. Over the complex numbers (double precision), this seat's own code, independent of the F_p core:
- the Chekhov-Fock representation at the first ray point of each node (w = e(1/6) at (0,0,0), e(1/12) at (2,2,2)),
  with A = e(1/2N), every puncture weight, and the quantum trace of x, y, z as in the core; the skein relations checked;
- the weight is chosen so that the radical (the unique proper submodule) has the wanted dimension d:
  H^2 = e((N-d)/N) at (0,0,0), H^2 = -e(2(N-d)/N) at (2,2,2) (A126's rule); d = N is the irreducible weight;
- the radical found by spinning the eigenvectors of a generic element (X + 0.37 Y + 0.61 Z) and keeping those whose
  cyclic submodule has dimension d; its invariance residual is printed;
- on it, the intertwiners of S, tau, T (smallest singular vectors of the linear system; the gap is printed);
- for the five words of A126's post hoc 2: the ratio of the largest to the smallest eigenvalue modulus. A ratio above
  1 + 1e-6 is read as infinite order; the printed ratios show the margin.
- Every layer the reading left open is done, plus a control: layers whose groups the run found finite (they must give
  ratio 1 on every word) and layers it found infinite by differing word orders.

EXPECTATION, WRITTEN BEFORE THIS RUN
PC1. Every open layer has a word with a ratio well above 1 (infinite); the finite controls give ratio 1 to rounding.
"""
import cmath
import sys

import numpy as np

OPEN = [  # (N, node, d) left open by chv3b_read_out.txt
    (7, '000', 7), (9, '000', 7), (9, '000', 8), (9, '000', 9), (9, '222', 3),
    (11, '000', 11), (11, '000', 7), (11, '000', 9), (11, '222', 4),
    (13, '000', 8), (13, '000', 9), (13, '000', 10), (13, '000', 11), (13, '000', 12), (13, '000', 13), (13, '222', 5),
    (15, '000', 8), (15, '000', 9), (15, '000', 10), (15, '000', 12), (15, '000', 13), (15, '000', 14),
    (15, '000', 15),
    (17, '000', 7), (17, '000', 8), (17, '000', 9), (17, '000', 10), (17, '000', 11), (17, '000', 12),
    (17, '000', 13), (17, '000', 14), (17, '000', 15), (17, '000', 16), (17, '000', 17),
    (17, '222', 4), (17, '222', 6), (17, '222', 7)]
CONTROL_FINITE = [(5, '000', 3), (7, '000', 3), (13, '000', 3), (7, '222', 4), (13, '222', 7), (11, '000', 2)]
CONTROL_INFINITE = [(5, '000', 4), (7, '000', 5), (13, '000', 5)]


def e(x):
    return cmath.exp(2j * cmath.pi * x)


def rep(N, node, H2target):
    A = e(1 / (2 * N))
    lam = A ** -2
    mu = A ** -1
    w = e(1 / 6) if node == '000' else e(1 / 12)
    a = b = w ** (1 / N)
    C = np.diag([lam ** k for k in range(N)])
    S = np.roll(np.eye(N), 1, axis=0)
    Z1, Z2 = a * C, b * S
    sN = lam ** (N * (N + 1) // 2)
    cN = w * (a * b) ** N * sN
    c0 = cN ** (1 / N)
    best = None
    for j in range(N):
        c = c0 * lam ** j
        H2 = (c / mu) ** 2
        dist = abs(H2 - H2target)
        if best is None or dist < best[0]:
            best = (dist, c)
    c = best[1]
    Z3 = c * np.linalg.inv(Z1 @ Z2)
    inv = np.linalg.inv

    def tr(P, Q):
        return (P @ Q) / mu + inv(P) @ inv(Q) / mu + mu * P @ inv(Q)
    X, Y, Z = tr(Z1, Z2), tr(Z2, Z3), tr(Z3, Z1)
    k = A ** 2 - A ** -2
    rel = max(np.abs(A * P @ Q - Q @ P / A - k * R).max() for P, Q, R in ((X, Y, Z), (Y, Z, X), (Z, X, Y)))
    return A, X, Y, Z, rel, best[0]


def act(A, g, X, Y, Z):
    if g == 'tau':
        return Y, Z, X
    if g == 'S':
        return Y, X, A * X @ Y - A ** 2 * Z
    if g == 'T':
        return X, Z, X @ Z / A - Y / A ** 2
    raise ValueError(g)


def cyclic_dim(gens, v, tol=1e-8):
    basis = []
    frontier = [v]
    while frontier:
        new = []
        for u in frontier:
            for Bv in basis:
                u = u - np.vdot(Bv, u) * Bv
            nrm = np.linalg.norm(u)
            if nrm > tol:
                u = u / nrm
                basis.append(u)
                new.extend(G @ u for G in gens)
        frontier = new
        if len(basis) > len(v):
            break
    return len(basis), basis


def radical(gens, d):
    N = len(gens[0])
    if d == N:
        return np.eye(N, dtype=complex), 0.0
    Gm = gens[0] + 0.37 * gens[1] + 0.61 * gens[2]
    vals, vecs = np.linalg.eig(Gm)
    keep = []
    for i in range(N):
        v = vecs[:, i] / np.linalg.norm(vecs[:, i])
        dim, _ = cyclic_dim(gens, v)
        if dim == d:
            keep.append(v)
    if not keep:
        return None, None
    Q, _ = np.linalg.qr(np.array(keep).T)
    Q = Q[:, :d]
    res = max(np.linalg.norm(G @ Q - Q @ (Q.conj().T @ G @ Q)) for G in gens)
    return Q, res


def intertwiner(sig, img):
    d = len(sig[0])
    I = np.eye(d)
    M = np.vstack([np.kron(G.T, I) - np.kron(I, Gp) for G, Gp in zip(sig, img)])
    u, s, vh = np.linalg.svd(M)
    L = vh[-1].conj().reshape(d, d, order='F')
    gap = (s[-1], s[-2] if len(s) > 1 else float('nan'))
    return L, gap


def words(Ls):
    S, t, T = Ls['S'], Ls['tau'], Ls['T']
    t2 = t @ t
    St, St2 = S @ t, S @ t2
    return {'T': T, 'S tau': St, 'S tau S tau^2': St @ St2, 'S tau S tau S tau^2': St @ St @ St2,
            '(S tau)^2 (S tau^2)^2': St @ St @ St2 @ St2}


def run(N, node, d):
    if node == '000':
        H2 = e((N - d) / N)
    else:
        H2 = -e(2 * (N - d) / N)
    A, X, Y, Z, rel, wdist = rep(N, node, H2)
    Q, res = radical([X, Y, Z], d)
    if Q is None:
        return {'N': N, 'node': node, 'd': d, 'error': 'no radical of that dimension'}
    sig = [Q.conj().T @ G @ Q for G in (X, Y, Z)]
    Ls, gaps = {}, {}
    for g in ('S', 'tau', 'T'):
        L, gap = intertwiner(sig, act(A, g, *sig))
        Ls[g], gaps[g] = L, gap
    ratios = {}
    for nm, W in words(Ls).items():
        mod = np.abs(np.linalg.eigvals(W))
        ratios[nm] = float(mod.max() / mod.min())
    return {'N': N, 'node': node, 'd': d, 'rel': float(rel), 'weight_dist': float(wdist), 'invariance': float(res),
            'gaps': {g: (float(a), float(b)) for g, (a, b) in gaps.items()}, 'ratios': ratios}


def main():
    print('post hoc 1 (characteristic 0); ratio = largest / smallest eigenvalue modulus of each word')
    for label, lst in (('CONTROL, finite by the run', CONTROL_FINITE), ('CONTROL, infinite by word orders',
                                                                         CONTROL_INFINITE), ('OPEN', OPEN)):
        print(label)
        for N, node, d in lst:
            r = run(N, node, d)
            if 'error' in r:
                print('   N=%d %s d=%d: %s' % (N, node, d, r['error']))
                continue
            mx = max(r['ratios'].values())
            print('   N=%d %s d=%d: relations %.1e, invariance %.1e, intertwiner singular values (smallest, next) %s;'
                  ' ratios %s -> %s' % (N, node, d, r['rel'], r['invariance'],
                                         {g: '(%.1e, %.1e)' % v for g, v in r['gaps'].items()},
                                         {k: round(v, 6) for k, v in r['ratios'].items()},
                                         'infinite' if mx > 1 + 1e-6 else 'all moduli equal'))
            sys.stdout.flush()


if __name__ == '__main__':
    main()
