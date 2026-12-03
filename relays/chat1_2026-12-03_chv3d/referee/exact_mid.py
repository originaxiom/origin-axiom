"""Referee's own exact check of (2,2,2)'s middle split at prime-power N (own gauge, own prime, own methods).

Gauge: Z1 = a S^-1, Z2 = b C (Fourier-conjugate of the seat's Z1 = a C, Z2 = b S). Prime p = 1 mod 12N, p < 2^24,
chosen NOT = 1 mod 240N (so it differs from the seat's). First ray point w = e(1/12); weight H^2 = -e((N-1)/N).
Submodule from eigenvectors of a random algebra element (F_p roots only), invariance checked explicitly.
Irreducibility by Burnside (algebra dimension d^2 => absolutely irreducible). Intertwiners by the MeatAxe isomorphism
construction (1-dim eigenspace of a random element), checked on X, Y, Z. Pieces from the commutant of S, tau, T
(kron kernel), eigenspaces of a random commutant element, each checked invariant and absolutely irreducible.
"""
import random
import sys
import time

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import fp  # noqa: E402


def build(N):
    M = 12 * N
    p = fp.pick_prime(M, 1 << 23, avoid_mod=240 * N)
    assert p < (1 << 24)
    g = fp.prim_root(p)
    z = pow(g, (p - 1) // M, p)          # e(1/12N)

    def e(k):                            # e(k / 12N)
        return pow(z, k % M, p)
    inv = lambda x: pow(int(x) % p, p - 2, p)  # noqa: E731
    A = e(6)                             # e(1/2N)
    lam = inv(A * A % p)
    mu = inv(A)
    a = b = e(1)                         # a^N = e(1/12) = w
    I = np.eye(N, dtype=np.int64)
    C = np.diag([pow(lam, k, p) for k in range(N)]).astype(np.int64)
    Ci = np.diag([pow(lam, (N - k) % N, p) for k in range(N)]).astype(np.int64)
    S = np.zeros((N, N), dtype=np.int64)
    for k in range(N):
        S[(k + 1) % N, k] = 1
    Si = S.T.copy()
    Z1, Z1i = (a * Si) % p, (inv(a) * S) % p
    Z2, Z2i = (b * C) % p, (inv(b) * Ci) % p
    assert not np.count_nonzero((fp.mul(p, Z1, Z2) - lam * fp.mul(p, Z2, Z1)) % p)
    P12 = fp.mul(p, Z1, Z2)
    PN = I.copy()
    for _ in range(N):
        PN = fp.mul(p, PN, P12)
    sN = int(PN[0, 0])
    assert not np.count_nonzero((PN - sN * I) % p)
    w = e(N)
    cN = w * sN % p                      # Z3^N = c^N / (Z1 Z2)^N = w
    target = (p - e(12 * (N - 1))) % p   # H^2 = -e((N-1)/N)
    cands = [c for c in (e(3 + 12 * j) * 1 for j in range(N))]  # c = e(3/12N) * lam-powers: c^N = e(3N/12N)
    cands = [c for c in cands if pow(c, N, p) == cN]
    assert len(cands) == N, len(cands)
    chosen = [c for c in cands if (c * inv(mu)) ** 2 % p == target]
    assert len(chosen) == 1
    c = chosen[0]
    P12i = fp.mul(p, Z2i, Z1i)
    Z3 = (c * P12i) % p
    Z3i = (inv(c) * P12) % p
    Z = [(Z1, Z1i), (Z2, Z2i), (Z3, Z3i)]

    def tr(i, j):
        P, Pi = Z[i]
        Q, Qi = Z[j]
        return (inv(mu) * fp.mul(p, P, Q) + inv(mu) * fp.mul(p, Pi, Qi) + mu * fp.mul(p, P, Qi)) % p
    X, Y, Zc = tr(0, 1), tr(1, 2), tr(2, 0)
    Ai = inv(A)
    k = (A * A - Ai * Ai) % p
    for P_, Q_, R_ in ((X, Y, Zc), (Y, Zc, X), (Zc, X, Y)):
        assert not np.count_nonzero((A * fp.mul(p, P_, Q_) - Ai * fp.mul(p, Q_, P_) - k * R_) % p), 'skein relation'
    return p, A, [X, Y, Zc]


def act(p, A, g, X, Y, Z):
    Ai = pow(A, p - 2, p)
    if g == 'tau':
        return [Y, Z, X]
    if g == 'S':
        return [Y, X, (A * fp.mul(p, X, Y) - A * A % p * Z) % p]
    if g == 'T':
        return [X, Z, (Ai * fp.mul(p, X, Z) - Ai * Ai % p * Y) % p]


def rand_elt(p, gens, rng, n=7, L=3):
    d = len(gens[0])
    out = np.zeros((d, d), dtype=np.int64)
    recipe = []
    for _ in range(n):
        word = [rng.randrange(len(gens)) for _ in range(rng.randint(1, L))]
        coef = rng.randrange(1, p)
        recipe.append((coef, word))
    return recipe


def eval_recipe(p, gens, recipe):
    d = len(gens[0])
    out = np.zeros((d, d), dtype=np.int64)
    for coef, word in recipe:
        W = np.eye(d, dtype=np.int64)
        for i in word:
            W = fp.mul(p, gens[i], W)
        out = (out + coef * W) % p
    return out


def roots_of(p, M):
    fs = fp.factor(p, fp.charpoly(p, M))
    return [(-f[1]) % p for f, e in fs if len(f) == 2], fs


def find_sub(p, gens, rng, want):
    N = len(gens[0])
    subs = {}
    for _ in range(4):
        b = eval_recipe(p, gens, rand_elt(p, gens, rng))
        rts, fs = roots_of(p, b)
        for f, e_ in fs:
            if e_ != 1:
                continue
            fb = np.zeros((N, N), dtype=np.int64)
            for coef in f:                       # Horner
                fb = (fp.mul(p, fb, b) + coef * np.eye(N, dtype=np.int64)) % p
            ker = fp.kernel(p, fb)
            E = fp.spin(p, gens, [ker[0]])
            if len(E) < N:
                subs[len(E)] = E
    return subs


def restrict_and_quotient(p, gens, E):
    N = len(gens[0])
    Ub = E.R.T.copy()                    # columns: basis of U
    for G in gens:                       # explicit invariance check
        assert fp.rank(p, np.hstack([Ub, fp.mul(p, G, Ub)]).T) == Ub.shape[1], 'not invariant'
    sub = [fp.solve(p, Ub, fp.mul(p, G, Ub)) for G in gens]
    # complement by standard vectors
    E2 = fp.Echelon(p, N)
    for r in E.R:
        E2.add(r)
    ext = []
    for i in range(N):
        v = np.zeros(N, dtype=np.int64)
        v[i] = 1
        if E2.add(v):
            ext.append(v)
    Bm = np.hstack([Ub, np.array(ext, dtype=np.int64).T])
    k = Ub.shape[1]
    quo = [fp.solve(p, Bm, fp.mul(p, G, Bm))[k:, k:] % p for G in gens]
    return sub, quo


def iso(p, sig, img, rng):
    """L with L sig(a) = img(a) L, by a 1-dim eigenspace of a random element (MeatAxe isomorphism)."""
    d = len(sig[0])
    for _ in range(20):
        rec = rand_elt(p, sig, rng)
        b, b2 = eval_recipe(p, sig, rec), eval_recipe(p, img, rec)
        rts, fs = roots_of(p, b)
        for r in rts:
            k1 = fp.kernel(p, (b - r * np.eye(d, dtype=np.int64)) % p)
            if len(k1) != 1:
                continue
            k2 = fp.kernel(p, (b2 - r * np.eye(d, dtype=np.int64)) % p)
            if len(k2) != 1:
                return None, 'image eigenspace dim %d' % len(k2)
            v, v2 = k1[0], k2[0]
            # breadth-first basis sig(w) v, with the same words on v2
            E = fp.Echelon(p, d)
            E.add(v)
            vs, v2s = [v], [v2]
            frontier = [(v, v2)]
            while frontier and len(vs) < d:
                new = []
                for x, x2 in frontier:
                    for G, G2 in zip(sig, img):
                        y = (G @ x) % p
                        if E.add(y):
                            y2 = (G2 @ x2) % p
                            vs.append(y)
                            v2s.append(y2)
                            new.append((y, y2))
                frontier = new
            if len(vs) < d:
                return None, 'not cyclic'
            Bv = np.array(vs, dtype=np.int64).T
            B2 = np.array(v2s, dtype=np.int64).T
            # L Bv = B2  ->  Bv^T L^T = B2^T
            L = fp.solve(p, Bv.T.copy(), B2.T.copy()).T % p
            ok = all(not np.count_nonzero((fp.mul(p, L, s) - fp.mul(p, L2_, L)) % p) for s, L2_ in zip(sig, img))
            inv_ok = fp.rank(p, L) == d
            return (L if ok and inv_ok else None), ('checked' if ok and inv_ok else 'check failed')
    return None, 'no simple root'


def commutant(p, mats):
    d = len(mats[0])
    I = np.eye(d, dtype=np.int64)
    blocks = [(np.kron(G.T, I) - np.kron(I, G)) % p for G in mats]
    ker = fp.kernel(p, np.vstack(blocks))
    return [v.reshape(d, d, order='F') for v in ker]


def pieces(p, Ls, rng):
    mats = [Ls['S'], Ls['tau'], Ls['T']]
    d = len(mats[0])
    com = commutant(p, mats)
    k = len(com)
    if k == 1:
        return k, [(d, fp.algebra_dim(p, mats) == d * d, fp.proj_order(p, Ls['T']))]
    for _ in range(10):
        E = np.zeros((d, d), dtype=np.int64)
        for Cm in com:
            E = (E + rng.randrange(1, p) * Cm) % p
        rts, fs = roots_of(p, E)
        if sum(e for f, e in fs) != d or any(len(f) != 2 for f, e in fs) or len(rts) != k:
            continue
        out = []
        tot = 0
        for r in rts:
            ker = fp.kernel(p, (E - r * np.eye(d, dtype=np.int64)) % p)
            Bk = np.array(ker, dtype=np.int64).T
            tot += Bk.shape[1]
            for G in mats:
                assert fp.rank(p, np.hstack([Bk, fp.mul(p, G, Bk)]).T) == Bk.shape[1]
            res = [fp.solve(p, Bk, fp.mul(p, G, Bk)) for G in mats]
            s = Bk.shape[1]
            absirr = fp.algebra_dim(p, res) == s * s
            out.append((s, absirr, fp.proj_order(p, res[2]) if s > 1 else 1))
        assert tot == d
        return k, sorted(out)
    return k, None


def main(Ns):
    rng = random.Random(20261203)
    for N in Ns:
        t0 = time.time()
        p, A, gens = build(N)
        subs = find_sub(p, gens, rng, (N + 1) // 2)
        print('N=%d p=%d (p-1 = %d mod 240N): proper spins found of sizes %s' % (
            N, p, (p - 1) % (240 * N), sorted(subs)), flush=True)
        dims = sorted(subs)
        assert dims == [(N + 1) // 2], dims
        sub, quo = restrict_and_quotient(p, gens, subs[dims[0]])
        for name, sig in (('sub (radical)', sub), ('quotient (top)', quo)):
            d = len(sig[0])
            ad = fp.algebra_dim(p, sig)
            Ls = {}
            notes = []
            for g in ('S', 'tau', 'T'):
                L, note = iso(p, sig, act(p, A, g, *sig), rng)
                notes.append(note)
                Ls[g] = L
            if any(L is None for L in Ls.values()):
                print('   %s d=%d: algebra %d (d^2 = %d); intertwiners %s' % (name, d, ad, d * d, notes))
                continue
            To = fp.proj_order(p, Ls['T'])
            k, pcs = pieces(p, Ls, rng)
            print('   %s d=%d: skein algebra dim %d (d^2 = %d, absolutely irreducible %s); intertwiners %s; '
                  'T order %s; commutant of S,tau,T dim %d; pieces (size, absolutely irreducible, T order) %s'
                  % (name, d, ad, d * d, ad == d * d, notes, To, k, pcs), flush=True)
        print('   time %.0f s' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main([int(x) for x in sys.argv[1:]])
