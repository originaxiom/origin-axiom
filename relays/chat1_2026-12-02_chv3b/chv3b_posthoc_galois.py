"""CH-V3b post hoc 6: the same layers at the Galois-conjugate embeddings. Written and committed before it runs.

Why. The referee of A127 found that the line post hoc 3 saw at d = (N + 3)/2 belongs to one complex embedding,
A = e(1/2N) with w = e(1/6) or e(1/12): at other embeddings the elliptic and hyperbolic layers fall elsewhere. A
field automorphism keeps finiteness (W^k is a scalar exactly when its conjugate is), but not definiteness or the size
of eigenvalue moduli. So this does two things in this seat's own code: it describes how the pattern moves, and it
decides the ten layers A127 left open (a word hyperbolic at any embedding has infinite order, at every embedding).

WHAT IS DONE. Over the complex numbers, with post hocs 1 to 3's functions:
- the conjugation sigma_u, u prime to 12N, sends A = e(1/2N) to e(u/2N), the ray point w = e(1/6) (or e(1/12)) to
  e(u/6) (or e(u/12)), a = b = w^(1/N) to e(u/6N) (or e(u/12N)), and the weight H^2 to its u-th power; the layer of
  dimension d is then taken as the radical (or, failing that, the top layer of the complementary weight), validated
  as in post hoc 2;
- for each layer and each u in 1 <= u < 2N prime to 12N (one u per value of A): the largest eigenvalue-modulus ratio
  over post hoc 2's 65 words (seed 1136), the signature of the kept Hermitian form where it is unique, and a
  certificate for a hyperbolic word W: with |det W| = 1, (|tr W^6| / d)^(1/6) > 1 forces a modulus above 1;
- layers: every layer d = 2 to N at (0,0,0) for N = 5, 7, 9, 11 (the pattern), and the open ones: (0,0,0) N = 11
  d = 7; N = 13 d = 8; N = 15 d = 8, 9; N = 17 d = 7 to 10; (2,2,2) N = 17 d = 6, 7.

EXPECTATIONS, WRITTEN BEFORE THIS RUN
PG1. d = 2 and 3 are elliptic at every embedding; the other layers are hyperbolic at some embedding.
PG2. Every open layer has a hyperbolic word at some embedding (so its group is infinite), as the referee reported.
"""
import cmath
import math
import random
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import chv3b_posthoc_c0 as C0  # noqa: E402
import chv3b_posthoc_c0b as C0B  # noqa: E402
import chv3b_posthoc_form as PF  # noqa: E402


def e(x):
    return cmath.exp(2j * cmath.pi * x)


def rep_u(N, node, u, H2target):
    A = e(u / (2 * N))
    lam, mu = A ** -2, A ** -1
    if node == '000':
        w, a = e(u / 6), e(u / (6 * N))
    else:
        w, a = e(u / 12), e(u / (12 * N))
    b = a
    C = np.diag([lam ** k for k in range(N)])
    S = np.roll(np.eye(N), 1, axis=0)
    Z1, Z2 = a * C, b * S
    sN = lam ** (N * (N + 1) // 2)
    cN = w * (a * b) ** N * sN
    c0 = cN ** (1 / N)
    best = min((abs((c0 * lam ** j / mu) ** 2 - H2target), j) for j in range(N))
    c = c0 * lam ** best[1]
    Z3 = c * np.linalg.inv(Z1 @ Z2)
    inv = np.linalg.inv

    def tr(P, Q):
        return (P @ Q) / mu + inv(P) @ inv(Q) / mu + mu * P @ inv(Q)
    X, Y, Z = tr(Z1, Z2), tr(Z2, Z3), tr(Z3, Z1)
    return A, X, Y, Z, best[0]


def h2(N, node, r, u):
    base = C0.e((N - r) / N) if node == '000' else -C0.e(2 * (N - r) / N)
    return base ** u


def layer_u(N, node, d, u):
    A, X, Y, Z, wd = rep_u(N, node, u, h2(N, node, d, u))
    tries = []
    Q, res = C0.radical([X, Y, Z], d)
    if Q is not None:
        tries.append((A, [Q.conj().T @ G @ Q for G in (X, Y, Z)], res))
    if d < N:
        A2, X2, Y2, Z2, wd2 = rep_u(N, node, u, h2(N, node, N - d, u))
        U, res2 = C0.radical([X2, Y2, Z2], N - d)
        if U is not None:
            full, _ = np.linalg.qr(np.hstack([U, np.random.default_rng(0).normal(size=(N, d))]))
            Qc = full[:, N - d:]
            tries.append((A2, [Qc.conj().T @ G @ Qc for G in (X2, Y2, Z2)], res2))
    for A_, sig, res in tries:
        if res is None or res > 1e-8:
            continue
        Ls, ok = {}, True
        for g in ('S', 'tau', 'T'):
            L, gap = C0.intertwiner(sig, C0.act(A_, g, *sig))
            if not (gap[0] < 1e-8 and gap[1] > 1e-4):
                ok = False
            Ls[g] = L
        if ok:
            return Ls
    return None


def certificate(W):
    d = len(W)
    W = W / abs(np.linalg.det(W)) ** (1 / d)
    return (abs(np.trace(np.linalg.matrix_power(W, 6))) / d) ** (1 / 6)


def study(N, node, d, rng):
    out = []
    for u in range(1, 2 * N):
        if math.gcd(u, 12 * N) != 1:
            continue
        Ls = layer_u(N, node, d, u)
        if Ls is None:
            out.append((u, None, None, None))
            continue
        ws = list(C0.words(Ls).values()) + [W for _, W in C0B.random_words(Ls, rng)]
        ratios = [C0B.ratio(W) for W in ws]
        k = int(np.argmax(ratios))
        cert = certificate(ws[k])
        S, t = PF.unit_det(Ls['S']), PF.unit_det(Ls['tau'])
        forms, _ = PF.invariant_forms([S, t])
        sig = None
        if len(forms) == 1:
            ev = np.linalg.eigvalsh(forms[0])
            sc = np.abs(ev).max()
            sig = (int((ev > 1e-8 * sc).sum()), int((ev < -1e-8 * sc).sum()))
        out.append((u, max(ratios), cert, sig if len(forms) == 1 else '%d forms' % len(forms)))
    return out


def main():
    rng = random.Random(1136)
    print('post hoc 6: the layers at the Galois-conjugate embeddings A = e(u/2N)')
    print('(u, largest word ratio, trace certificate of that word, form signature)')
    print('THE PATTERN at (0,0,0)')
    for N in (5, 7, 9, 11):
        for d in range(2, N + 1):
            rows = study(N, '000', d, rng)
            hyp = [u for u, r, c, s in rows if r is not None and r > 1 + 1e-6]
            ell = [u for u, r, c, s in rows if r is not None and r <= 1 + 1e-6]
            bad = [u for u, r, c, s in rows if r is None]
            print('   N=%d d=%d: elliptic at u = %s; hyperbolic at u = %s; not found at u = %s; %s' % (
                N, d, ell, hyp, bad, [(u, round(r, 3), round(c, 3), s) for u, r, c, s in rows if r is not None]))
            sys.stdout.flush()
    print('THE OPEN LAYERS')
    for N, node, d in [(11, '000', 7), (13, '000', 8), (15, '000', 8), (15, '000', 9), (17, '000', 7),
                       (17, '000', 8), (17, '000', 9), (17, '000', 10), (17, '222', 6), (17, '222', 7)]:
        rows = study(N, node, d, rng)
        dec = [(u, round(r, 3), round(c, 3)) for u, r, c, s in rows if r is not None and c > 1 + 1e-6]
        print('   N=%d %s d=%d: certified hyperbolic at %s -> %s; all rows %s' % (
            N, node, d, dec, 'infinite' if dec else 'still open',
            [(u, None if r is None else round(r, 3), None if c is None else round(c, 3), s) for u, r, c, s in rows]))
        sys.stdout.flush()


if __name__ == '__main__':
    main()
