"""CH-V3 post hoc 3: is the Dehn twist semisimple on each simple layer? Written and committed before it runs.

Why. Post hoc 2 (run at 14815fd3c) found T's projective order beyond 9 million at three primes on several layers at
(2,2,2), and at the whole representation where it stays irreducible. A matrix of finite order in characteristic 0 is
semisimple. So if T is not semisimple, its order is infinite; if it is semisimple, the large orders need another
reading.

WHAT IS DONE. Same layers as post hoc 2 (first ray point; three primes). For T (and S tau): the characteristic
polynomial chi (Faddeev-LeVerrier, valid for p > d), its square-free part s = chi / gcd(chi, chi'), and whether
s(T) = 0 (T semisimple over the algebraic closure of F_p). Non-semisimple at three primes is read as non-semisimple in
characteristic 0 (semisimplicity can fail modulo only finitely many primes).

EXPECTATION, WRITTEN BEFORE THIS RUN
PE8. T is semisimple wherever its order was finite (all of (0,0,0)), and not semisimple exactly where its order was
     beyond 9 million (layers at (2,2,2)); S tau the same as T.
"""
import random
import sys
import time

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import chv3_core as K  # noqa: E402
import chv3_listen as LS  # noqa: E402
import chv3_posthoc_layers as PL  # noqa: E402


def charpoly(F, Mx):
    """coefficients c_0..c_d of det(x I - Mx), highest first, mod p (Faddeev-LeVerrier)."""
    p, d = F.p, len(Mx)
    I = K.eye(d)
    coeffs = [1]
    Mk = I.copy()
    for k in range(1, d + 1):
        AM = K.mmul(F, Mx, Mk)
        ck = (-int(np.trace(AM)) % p) * F.inv(k) % p
        coeffs.append(ck)
        Mk = (AM + ck * I) % p
    return coeffs


def pmod(F, a, b):
    p = F.p
    a = [x % p for x in a]
    while len(a) >= len(b) and any(a):
        if a[0] == 0:
            a = a[1:]
            continue
        f = a[0] * F.inv(b[0]) % p
        for i in range(len(b)):
            a[i] = (a[i] - f * b[i]) % p
        a = a[1:]
    while a and a[0] == 0:
        a = a[1:]
    return a


def pgcd(F, a, b):
    while b and any(b):
        a, b = b, pmod(F, a, b)
    return a


def pdiv(F, a, b):
    p = F.p
    a = [x % p for x in a]
    q = []
    while len(a) >= len(b):
        f = a[0] * F.inv(b[0]) % p
        q.append(f)
        for i in range(len(b)):
            a[i] = (a[i] - f * b[i]) % p
        a = a[1:]
    return q


def evalpoly(F, c, Mx):
    d = len(Mx)
    out = np.zeros((d, d), dtype=np.int64)
    for ci in c:
        out = (K.mmul(F, out, Mx) + ci * K.eye(d)) % F.p
    return out


def semisimple(F, Mx):
    chi = charpoly(F, Mx)
    d = len(chi) - 1
    der = [(chi[i] * (d - i)) % F.p for i in range(d)]
    g = pgcd(F, chi, der)
    s = pdiv(F, chi, g) if len(g) > 1 else chi
    return not np.count_nonzero(evalpoly(F, s, Mx)), len(s) - 1


def run(N, skip, nodes):
    F = K.Field(N, skip=skip)
    rng = random.Random(7)
    out = {}
    for P in nodes:
        lab, w = LS.fibre(F, P, rng)[0]
        for R in LS.reps_over(F, 1, w, 'frobenius'):
            m = PL.wclass(PL.lam_power(F, R, R.H * R.H % F.p))
            for d, sig, simple, where in PL.layer_reps(F, R):
                if not simple or d < 2 or (P, d, m) in out:
                    continue
                Ls = {}
                for g in ('S', 'tau', 'T'):
                    sp = K.intertwiners(F, list(sig), list(K.act(F, R.A, g, *sig)))
                    if len(sp) == 1:
                        Ls[g] = sp[0]
                if len(Ls) < 3:
                    out[(P, d, m)] = None
                    continue
                out[(P, d, m)] = {'T': semisimple(F, Ls['T']), 'S tau': semisimple(F, K.mmul(F, Ls['S'], Ls['tau']))}
    return F.p, out


def main():
    t0 = time.time()
    plan = [(3, ('000', '222')), (5, ('000', '222')), (7, ('000', '222')), (9, ('000', '222')),
            (4, ('222',)), (6, ('222',)), (8, ('222',))]
    print('SUMMARY ((P, d, weight class): T semisimple at the three primes; square-free part degree; same for S tau)')
    for N, nodes in plan:
        trip = [run(N, s, nodes) for s in (0, 1, 2)]
        print('N=%d primes %s' % (N, [p for p, _ in trip]))
        for key in sorted(trip[0][1], key=str):
            rows = [o[1].get(key) for o in trip]
            if any(r is None for r in rows):
                print('   %s: no intertwiner' % (key,))
                continue
            print('   %s: T %s; S tau %s' % (key, [r['T'] for r in rows], [r['S tau'] for r in rows]))
    print('time %.0f s' % (time.time() - t0))


if __name__ == '__main__':
    main()
