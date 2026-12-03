"""Referee's high-precision check of the whole layer d = N at (0,0,0) (and controls), own gauge.

Everything is rebuilt in mpmath at DPS digits. tau's intertwiner is the closed form (exact up to rounding at DPS);
S's and T's are refined from the double-precision kernel by mixed-precision iterative refinement (residual in mpmath,
correction from the double pseudo-inverse, one entry fixed to 1), until the relation residual is below 10^-(DPS-10).
Compactness by the eigenvalue moduli of unit-determinant words, computed in mpmath.
"""
import cmath
import math
import random
import sys

import mpmath as mp
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import cplx  # noqa: E402

DPS = int(sys.argv[1]) if len(sys.argv) > 1 else 60
mp.mp.dps = DPS


def E(x):
    return mp.expjpi(2 * x)


def tonp(M):
    return np.array([[complex(M[i, j]) for j in range(M.cols)] for i in range(M.rows)])


def build(N, v, r):
    A = E(mp.mpf(v) / (2 * N))
    lam, mu = A ** -2, A ** -1
    a = b = E(mp.mpf(v) / (6 * N))
    Z1 = mp.matrix(N, N)
    Z1i = mp.matrix(N, N)
    Z2 = mp.matrix(N, N)
    Z2i = mp.matrix(N, N)
    for k in range(N):
        Z1[(k - 1) % N, k] = a          # a S^-1 : e_k -> a e_(k-1)
        Z1i[(k + 1) % N, k] = 1 / a
        Z2[k, k] = b * lam ** k
        Z2i[k, k] = 1 / (b * lam ** k)
    P = Z1 * Z2
    Pi = Z2i * Z1i
    # (Z1 Z2)^N is the scalar (ab)^N (N odd)
    sN = (a * b) ** N
    cN = E(mp.mpf(v) / 6) * sN
    target = E(mp.mpf(v) * (N - r) / N)
    c0 = mp.root(cN, N)
    best = None
    for j in range(N):
        c = c0 * E(mp.mpf(j) / N)
        dist = abs((c * A) ** 2 - target)
        if best is None or dist < best[0]:
            best = (dist, c)
    c = best[1]
    Z3 = c * Pi
    Z3i = P / c

    def tr(Pm, Pmi, Qm, Qmi):
        return (Pm * Qm) / mu + (Pmi * Qmi) / mu + mu * (Pm * Qmi)
    X = tr(Z1, Z1i, Z2, Z2i)
    Y = tr(Z2, Z2i, Z3, Z3i)
    Z = tr(Z3, Z3i, Z1, Z1i)
    k = A ** 2 - A ** -2
    rel = max(mp.mnorm(A * P_ * Q_ - Q_ * P_ / A - k * R_, 1) for P_, Q_, R_ in ((X, Y, Z), (Y, Z, X), (Z, X, Y)))
    kappa = c / (a * b * b)
    Lt = mp.matrix(N, N)
    for j in range(N):
        for kk in range(N):
            Lt[j, kk] = kappa ** j * lam ** (-(j * (j + 1) // 2) - j * kk) / mp.sqrt(N)
    chk = max(mp.mnorm(Lt * Z1 - Z2 * Lt, 1), mp.mnorm(Lt * Z2 - Z3 * Lt, 1))
    return dict(A=A, X=X, Y=Y, Z=Z, rel=rel, Lt=Lt, Ltchk=chk, wdist=best[0])


def act(A, g, X, Y, Z):
    if g == 'tau':
        return Y, Z, X
    if g == 'S':
        return Y, X, A * X * Y - A ** 2 * Z
    if g == 'T':
        return X, Z, X * Z / A - Y / A ** 2


def refine(sig, img, iters=12):
    d = sig[0].rows
    sd = [tonp(G) for G in sig]
    imd = [tonp(G) for G in img]
    I = np.eye(d)
    M = np.vstack([np.kron(G.T, I) - np.kron(I, Gp) for G, Gp in zip(sd, imd)])
    u, s, vh = np.linalg.svd(M)
    L0 = vh[-1].conj().reshape(d, d, order='F')
    i0 = int(np.argmax(np.abs(L0.flatten(order='F'))))
    L0 = L0 / L0.flatten(order='F')[i0]
    keep = [i for i in range(d * d) if i != i0]
    Pinv = np.linalg.pinv(M[:, keep])
    L = mp.matrix(d, d)
    for i in range(d):
        for j in range(d):
            L[i, j] = mp.mpc(L0[i, j])
    hist = []
    for _ in range(iters):
        R = [L * G - Gp * L for G, Gp in zip(sig, img)]
        rn = max(mp.mnorm(Rm, 1) for Rm in R)
        hist.append(float(mp.log10(rn + mp.mpf(10) ** (-2 * DPS))))
        if rn < mp.mpf(10) ** (-(DPS - 8)):
            break
        rvec = np.concatenate([tonp(Rm).flatten(order='F') for Rm in R])
        delta = Pinv @ rvec
        full = np.zeros(d * d, dtype=complex)
        full[keep] = delta
        Dm = full.reshape(d, d, order='F')
        for i in range(d):
            for j in range(d):
                L[i, j] -= mp.mpc(Dm[i, j])
    return L, hist, (s[-1] / s[0], s[-2] / s[0])


def unit(M):
    d = M.rows
    return M / abs(mp.det(M)) ** (mp.mpf(1) / d)


def run(N, u, words_extra):
    v = cplx.lift(N, u)
    R = build(N, v, N)
    sig = [R['X'], R['Y'], R['Z']]
    Ls = {'tau': R['Lt']}
    info = {'tau': 'closed form, check %s' % mp.nstr(R['Ltchk'], 3)}
    for g in ('S', 'T'):
        L, hist, sv = refine(sig, act(R['A'], g, *sig))
        Ls[g] = L
        info[g] = 'refined, log10 residual %s; double gap %.1e' % ([round(h, 1) for h in hist], sv[1])
    tres = max(mp.mnorm(Ls['tau'] * s - t * Ls['tau'], 1) for s, t in zip(sig, act(R['A'], 'tau', *sig)))
    info['tau'] += '; relation residual %s' % mp.nstr(tres, 3)
    g = {'S': unit(Ls['S']), 't': unit(Ls['tau']), 'T': unit(Ls['T'])}
    base = ['T', 'S', 't', 'St', 'StStt', 'StStStt', 'StStSttStt']
    out = []
    for w in base + words_extra:
        W = mp.eye(N)
        for ch in w:
            W = W * g[ch]
        ev = mp.eig(W, left=False, right=False)
        mods = [abs(x) for x in ev]
        out.append((w, max(mods) / min(mods) - 1))
    return dict(N=N, u=u, v=v, rel=R['rel'], wdist=R['wdist'], info=info, words=out)


if __name__ == '__main__':
    rows = [(19, 9), (21, 11), (21, 31), (23, 11), (23, 35), (21, 1)]
    rng = random.Random(77)
    extra = ['STSTT', 'StSST', 'TTSTS', 'SSTtT'] + [''.join(rng.choice('StT') for _ in range(rng.randint(6, 10)))
                                                    for _ in range(8)]
    print('mp.dps = %d; words: %s' % (DPS, ['T', 'S', 't', 'St', 'StStt', 'StStStt', 'StStSttStt'] + extra))
    for N, u in rows:
        r = run(N, u, extra)
        print('N=%d d=%d u=%d (lift %d): skein relations %s, weight match %s' % (
            N, N, u, r['v'], mp.nstr(r['rel'], 3), mp.nstr(r['wdist'], 3)))
        for k_, v_ in r['info'].items():
            print('   %s: %s' % (k_, v_))
        worst = max(x for _, x in r['words'])
        print('   largest (ratio - 1) over %d words: %s; per word: %s' % (
            len(r['words']), mp.nstr(worst, 5), [(w, mp.nstr(x, 3)) for w, x in r['words']]), flush=True)
