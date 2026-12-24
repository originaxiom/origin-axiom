"""Checks for THE_TABLE_READ.md (SM seat, for M95). Exact, except where a trace is a sum. No value is compared with a measured one. python3 table.py"""
import collections
import itertools
from fractions import Fraction as F
import numpy as np
odd = lambda x: x.denominator == 1 and x.numerator % 2 == 1
goes = lambda th, b, n: odd(4 * n * (th + b)) and odd(4 * n * (th - b)); sF = lambda x: 0 if (2 * x).denominator == 1 else 1 if x % 1 < F(1, 2) else -1; S = lambda th, b: sF(th + b) + sF(th - b)
# 1. closed with the least axis, which phases have a hand?
for b, n, nm in ((F(0), 1, "no turn"), (F(1, 8), 2, "a quarter"), (F(1, 6), 3, "a third")):
    ok = [F(k, 48 * n) for k in range(48 * n) if goes(F(k, 48 * n), b, n)]; print("1. %-9s least axis %d: closes at %s; with a hand at %s | with three times that axis a hand also at %s" % (nm, n, [str(t) for t in ok], [str(t) for t in ok if S(t, b)], [str(F(k, 144 * n)) for k in range(144 * n) if goes(F(k, 144 * n), b, 3 * n) and S(F(k, 144 * n), b) > 0]))
# 2. any doublet of the two records that a run keeps: a hand only if l = -1. At the two special points T-hat and T-hat l-hat; n = 1 (T is x -> -x there, a number on spin); the state: l with angles +-lam, T turns l round
rng = np.random.default_rng(95); worst = 0.0
for _ in range(4000):
    lam = rng.random(); Lz = np.diag(np.exp(2j * np.pi * lam * np.array([1, -1]))); p = np.exp(2j * np.pi * rng.random(2)); Tm = np.array([[0, p[0]], [p[1], 0]]); assert np.allclose(Tm @ Lz @ np.linalg.inv(Tm), np.linalg.inv(Lz)); worst = max(worst, abs(np.trace(Tm)), abs(np.trace(Tm @ -Lz)))
print("2. l not +-1: T has no diagonal, its trace at both points is at most %.1e; l = +1: the two points have opposite signs (spin's l is -1), sum %d; l = -1: equal signs, sum %d (units of a half)" % (worst, 1 + (1) * (-1), 1 + (-1) * (-1)))
grid = np.linspace(-2, 2, 81); X, Y, Z = np.meshgrid(grid, grid, grid); k = X ** 2 + Y ** 2 + Z ** 2 - X * Y * Z - 2; inside = (np.abs(X) <= 2) & (np.abs(Y) <= 2) & (np.abs(Z) <= 2) & (k <= 2 + 1e-12); at = np.argwhere(inside & (k < -2 + 1e-9)); print("   states of two records in SU(2) with trace of l equal to -2, on a grid of traces:", [tuple(float(np.round(grid[i], 3)) for i in (a[1], a[0], a[2])) for a in at])
# 3. what can sit on the fibre when the five's T is off: representations of G = < a, b | psi(a) = a, psi(b) = b >
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup
from sympy.combinatorics.coset_table import CosetTable
Fr, a, b = free_group("a, b"); inv = lambda w: tuple(-g for g in reversed(w))
def red(w):
    out = []
    for g in w:
        if out and out[-1] == -g: out.pop()
        else: out.append(g)
    return tuple(out)
def sub(w, im): return red([h for g in w for h in (im[g] if g > 0 else inv(im[-g]))])
LL, PP = {1: (1,), 2: (2, 1)}, {1: (2,), 2: (1,)}
def auto(run):
    im = {1: (1,), 2: (2,)}
    for c in run: m = LL if c == "L" else PP; im = {g: sub(m[g], im) for g in (1, 2)}
    return im
word = lambda w: __import__("functools").reduce(lambda x, y: x * y, [{1: a, 2: b, -1: a ** -1, -2: b ** -1}[g] for g in w], Fr.identity)
CosetTable.coset_table_max_limit = 3000
q = {1: (1, 0), 2: (0, 1)}; q8 = {1: np.array([[0, 1], [-1, 0]]), 2: np.array([[0, 1j], [1j, 0]])}
def turn(im):
    def val(w):
        r = np.eye(2, dtype=complex)
        for g in w: r = r @ (q8[g] if g > 0 else np.linalg.inv(q8[-g]))
        return r
    P = [q8[1], q8[2], q8[1] @ q8[2]]; J = [val(im[1]), val(im[2]), val(im[1]) @ val(im[2])]; R = np.array([[np.trace(np.linalg.inv(P[i]) @ J[k_]).real / 2 for k_ in range(3)] for i in range(3)]); return next(m for m in range(1, 5) if np.allclose(np.linalg.matrix_power(R, m), np.eye(3)))
for run in ("LP", "LLP", "LPLPLP", "LLLP", "LPLPLLP", "LLLLP"):
    im = auto(run); G = FpGroup(Fr, [word(im[1]) * a ** -1, word(im[2]) * b ** -1]); ab = np.array([[sum(1 if g == s else -1 if g == -s else 0 for g in im[t]) for t in (1, 2)] for s in (1, 2)])
    try: o = G.order()
    except Exception as e: o = "more than the search holds (%s)" % type(e).__name__
    par = [c for c in ((0, 1), (1, 0), (1, 1)) if all((sum(c[abs(g) - 1] for g in im[t]) - c[t - 1]) % 2 == 0 for t in (1, 2))]
    print("3. %-8s turn of order %d; group with T off: order %s, abelian part %d; parities kept: %d" % (run, turn(im), o, abs(round(np.linalg.det(ab - np.eye(2)))), len(par)))
ty = collections.Counter()
for m in itertools.product(range(6), repeat=4):
    if sum(m) == 5 and len({x % 2 for x in m[1:]}) == 1: ty[(m[0],) + tuple(sorted(m[1:], reverse=True))] += 1
print("   one parity: the five splits as", [(5 - 2 * i, 2 * i) for i in range(3)], "| all three parities (three ticks), pieces of the five on 1 and on the three parities, by type:", dict(ty))
# 4. which fields T of SU(5) close and leave the hands balanced: with the least axis, and with three times that axis
TENS = list(itertools.combinations(range(5), 2)); I, K = np.array(TENS).T
def fields(b, n):
    den = 4 * n; step = 2                                                                            # y must be a multiple of 1/2n: 4n(1/4 + y +- b) odd for y and for y = 0 asks 4n y even
    al = np.array([x for x in itertools.combinations_with_replacement(range(0, den, step), 5) if sum(x) % den == 0]); y = np.concatenate([al[:, I] + al[:, K], -al], 1) % den; bb = int(4 * n * b); assert bb == 4 * n * b and goes(F(1, 4), b, n)
    tab = np.array([S(F(1, 4) + F(v, den), b) // 2 for v in range(den)]); h = tab[y]; eq = (h == h[:, :1]).all(1); return len(al), int((eq & (h[:, 0] != 0)).sum()), int((h == 0).all(1).sum()), [tuple(str(F(int(v), den)) for v in r) for r in al[eq & (h[:, 0] != 0)][:4]]
for b, n, nm in ((F(0), 1, "no turn"), (F(1, 8), 2, "a quarter"), (F(1, 6), 3, "a third")):
    for m in (1, 3):
        t, w, e, ex = fields(b, n * m); print("4. %-9s axis %d: classes of fields that close %d; whole %d; empty %d; whole ones: %s" % (nm, n * m, t, w, e, ex))
