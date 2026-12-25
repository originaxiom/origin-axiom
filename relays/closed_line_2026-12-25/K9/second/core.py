"""Shared exact routines. Whole numbers only, no floats, no primes.

T is stored as a list of exponents e_1..e_N and an order R (even):
t_j = exp(2 pi i e_j / R).  Then z_S = 1 means sum e_j = 0 mod R and
z_S = -1 means sum e_j = R/2 mod R.  So every hand is read off exactly.
"""
import sys
sys.dont_write_bytecode = True
from itertools import combinations_with_replacement
from math import gcd


def hand(e, order):
    e %= order
    if e == 0:
        return 1
    if 2 * e == order:
        return -1
    return 0


# ---------------------------------------------------------------- route 1
# The states themselves.

def states(exps, order):
    """All even subsets with a hand that is not 0, as (mask, hand)."""
    sums, size = [0], [0]
    for e in exps:
        sums += [s + e for s in sums]
        size += [s ^ 1 for s in size]
    h = [hand(e, order) for e in range(order)]
    out = []
    for mask, s in enumerate(sums):
        if size[mask] == 0:
            v = h[s % order]
            if v:
                out.append((mask, v))
    return out


def has_charged(st, n):
    full = (1 << n) - 1
    return any(mask != 0 and mask != full for mask, _ in st)


def lattice(exps, m):
    """Points y >= 0 in N-1 whole numbers with sum m, then x_N = -m.
    A form of degree m in N-1 variables that is zero on all of them is zero
    (see RESULT.md, Lemma 1).  Places with equal t may be permuted, so within a run
    of equal exponents only falling values are kept."""
    n = len(exps)
    pt = [0] * (n - 1)

    def rec(i, left):
        if i == n - 1:
            if left == 0:
                yield tuple(pt) + (-m,)
            return
        top = left
        if i and exps[i] == exps[i - 1]:
            top = min(top, pt[i - 1])
        for v in range(top, -1, -1):
            pt[i] = v
            yield from rec(i + 1, left - v)
        pt[i] = 0
    yield from rec(0, m)


def power_sum(st, x, m):
    w = [0]
    for v in x:
        w += [a + v for a in w]
    return sum(h * w[mask] ** m for mask, h in st)


def form_is_zero(exps, order, m, st=None):
    """Is sum_S hand(S) w_S^m identically 0 on x_1+..+x_N = 0 ?"""
    exps = sorted(exps)
    if st is None:
        st = states(exps, order)
    if m == 0:
        return sum(h for _, h in st) == 0
    if len(exps) == 1:
        return True                 # x_1 = 0, so every charge is 0
    return all(power_sum(st, x, m) == 0 for x in lattice(exps, m))


def degrees(D):
    return list(range(D // 2 + 1, -1, -2))


def stands(exps, order, D):
    exps = sorted(exps)
    st = states(exps, order)
    if not has_charged(st, len(exps)):
        return False
    for m in sorted(degrees(D)):
        if not form_is_zero(exps, order, m, st):
            return False
    return True


# ---------------------------------------------------------------- route 2
# Counting.  T = c times four blocks 1, i, -1, -i with sizes g0..g3.
# E_A = sum of hands over the even states that hold all places of A.
# D = 4 has no anomaly iff all E_i are one number C and
#   2 E_ijk = E_ij + E_ik + E_jk - C  for all distinct i, j, k  (Lemma 2).

def table(groups, maxsize_mod=None):
    """cnt[s][e]: subsets with size s (or s mod maxsize_mod), i-exponent e."""
    n = sum(groups)
    L = maxsize_mod or (n + 1)
    cnt = [[0] * 4 for _ in range(L)]
    cnt[0][0] = 1
    for a, g in enumerate(groups):
        for _ in range(g):
            new = [row[:] for row in cnt]
            for s in range(L):
                row = cnt[s]
                if any(row):
                    t = new[(s + 1) % L]
                    for e in range(4):
                        t[(e + a) % 4] += row[e]
            cnt = new
    return cnt


def block_types(groups):
    out = []
    for r in (1, 2, 3):
        for A in combinations_with_replacement(range(4), r):
            if all(A.count(a) <= groups[a] for a in range(4)):
                out.append(A)
    return out


def block_tables(groups, mod=None):
    res = {}
    for A in block_types(groups):
        g = list(groups)
        for a in A:
            g[a] -= 1
        res[A] = table(g, mod)
    return res


def E_values(tables, gamma, order):
    """c = exp(2 pi i gamma / order), 4 divides order."""
    q4 = order // 4
    out = {}
    for A, cnt in tables.items():
        tot, sh, ex = 0, len(A), sum(A)
        for s, row in enumerate(cnt):
            if (s + sh) % 2:
                continue
            for e in range(4):
                if row[e]:
                    h = hand((s + sh) * gamma + q4 * (e + ex), order)
                    if h:
                        tot += h * row[e]
        out[A] = tot
    return out


def cubic_ok(E):
    """(m = 1 vanishes, m = 3 vanishes) from the E values."""
    ones = [v for A, v in E.items() if len(A) == 1]
    m1 = len(set(ones)) == 1
    if not m1:
        return False, False         # m = 3 zero forces m = 1 zero (Lemma 2)
    C = ones[0]
    for A, v in E.items():
        if len(A) == 3:
            i, j, k = A
            if 2 * v != E[(i, j)] + E[(i, k)] + E[(j, k)] - C:
                return True, False
    return True, True


# ---------------------------------------------------------------- list of N

def odd_part(v):
    while v % 2 == 0:
        v //= 2
    return v


def list_of_N(tmax):
    d = {}
    for t in range(1, tmax + 1):
        d.setdefault(odd_part(t * t + 4), []).append(t)
    return d


def roots_of_minus_one(N):
    return [r for r in range(N) if (r * r + 1) % N == 0]


def cycles(N, r):
    seen, out = [False] * N, []
    for j in range(N):
        if not seen[j]:
            L, i = 0, j
            while not seen[i]:
                seen[i] = True
                i = r * i % N
                L += 1
            out.append(L)
    return out


def blocks_from_P(N, r):
    """Sizes of the blocks 1, i, -1, -i of P, and det P, from its cycles.
    The same sizes are computed again from the traces of P^0..P^3."""
    cyc = cycles(N, r)
    assert all(4 % L == 0 for L in cyc)
    g = [0, 0, 0, 0]
    for L in cyc:
        for j in range(L):
            g[4 // L * j] += 1
    det = 1
    for L in cyc:
        det *= (-1) ** (L - 1)
    tr = [sum(1 for j in range(N) if pow(r, a, N) * j % N == j % N)
          for a in range(4)]
    if N == 1:
        tr = [1, 1, 1, 1]
    re = {0: 1, 1: 0, 2: -1, 3: 0}
    im = {0: 0, 1: -1, 2: 0, 3: 1}     # of i^(-ab)
    for a in range(4):
        assert sum(im[a * b % 4] * tr[b] for b in range(4)) == 0
        assert sum(re[a * b % 4] * tr[b] for b in range(4)) == 4 * g[a]
    return g, det


def all_c(N, det):
    """All N-th roots of det^(-1) as exponents mod 4N."""
    want = 0 if det == 1 else 2 * N
    return [y for y in range(4 * N) if (N * y - want) % (4 * N) == 0]


def zeta_order(gamma, N):
    """c = (sign) * zeta with zeta^N = 1: the order q of zeta.
    c^2 = zeta^2 and q is odd, so q is the order of c^2."""
    e = 2 * gamma % (4 * N)
    return 4 * N // gcd(4 * N, e)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]
