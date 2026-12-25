"""K4, first computation: the definitions every script of this folder uses. Exact (fractions and integers); no data.

Conventions, as B2064's script two_closings.py has them:
  sg(x)      = the sign of sin 2 pi x, with 0 at x = 0 and x = 1/2 modulo 1
  S(t, b)    = sg(t + b) + sg(t - b)            (B2053; the net hand of a state with phase t is -S/2)
  closes(t, b, n): n (2 t + 2 b s) = 1/2 modulo 1 for s = +1 and s = -1
                 (the holonomy of T T done n times is -1 on a state whose holonomy round T is e(t) U, U with the angles +-b)

The setting of card M101: a field of SU(5) along the run is a holonomy g round T, with eigenvalue phases
theta_1 .. theta_5 (fractions modulo 1 whose sum is an integer). The matter is the exterior algebra of the five:
  the one       one state,     weight 0
  the five-bar  five states,   weights -theta_i
  the ten       ten states,    weights theta_i + theta_j (i < j)
and each state has the phase 1/4 + (its weight) round T. The conjugate states have the phase 3/4 - (the weight), the
same condition and the opposite hand, so they are the same matter and are not listed.
"""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import comb, gcd

HALF = Q(1, 2)
QUARTER = Q(1, 4)
PAIRS = list(combinations(range(5), 2))                     # the ten's states, in this order
TURNS = [('none', Q(0), 1), ('a quarter', Q(1, 8), 2), ('a third', Q(1, 6), 3)]   # name, b, least axis (B2064, theorem 1)
HALF_TURN = ('a half', Q(1, 4), None)


def sg(x):
    x = x % 1
    return 0 if x in (0, HALF) else (1 if x < HALF else -1)


def S(t, b):
    return sg(t + b) + sg(t - b)


def closes(t, b, n):
    return all((n * (2 * t + 2 * b * s)) % 1 == HALF for s in (1, -1))


def weights(theta):
    """the weights of g on the five-bar (5) and on the ten (10), as fractions modulo 1"""
    return [(-x) % 1 for x in theta], [(theta[i] + theta[j]) % 1 for i, j in PAIRS]


def goes_over(theta, b, n, with_the_one=True):
    fb, ten = weights(theta)
    ws = ([Q(0)] if with_the_one else []) + fb + ten
    return all(closes(QUARTER + w, b, n) for w in ws)


def twice_hand(w, b):
    """-S(1/4 + w, b): twice the net hand of a state of weight w (an even number unless the state is on a wall)"""
    return -S(QUARTER + w, b)


def hands(theta, b):
    """net hands of the five-bar's five states, the ten's ten states and the one; raises if a state is on a wall"""
    fb, ten = weights(theta)
    out = []
    for w in fb + ten + [Q(0)]:
        h2 = twice_hand(w, b)
        if h2 % 2:
            raise ValueError('a state on a wall')
        out.append(h2 // 2)
    return out[:5], out[5:15], out[15]


def classes(N):
    """the conjugacy classes of g in SU(5) with g^N = 1: sorted 5-tuples of numerators k (phases k/N) whose sum is 0 modulo N"""
    out = []
    for k in combinations_with_replacement(range(N), 4):
        last = (-sum(k)) % N
        if last >= k[3]:
            out.append(k + (last,))
    return out


def number_of_classes(N):
    """multisets of five N-th roots of one with product one, counted by characters"""
    return (comb(N + 4, 5) + (4 * N // 5 if N % 5 == 0 else 0)) // N


def phases(k, N):
    return tuple(Q(x, N) for x in k)


def order(theta):
    m = 1
    for x in theta:
        m = m * x.denominator // gcd(m, x.denominator)
    return m


GROUP_NAME = {(5,): 'SU(5)', (4, 1): 'S(U(4)xU(1))', (3, 2): 'S(U(3)xU(2))', (3, 1, 1): 'S(U(3)xU(1)xU(1))',
              (2, 2, 1): 'S(U(2)xU(2)xU(1))', (2, 1, 1, 1): 'S(U(2)xU(1)xU(1)xU(1))', (1, 1, 1, 1, 1): 'S(U(1)^5)'}


def group(theta):
    """the subgroup of SU(5) that commutes with g: its type (multiplicities of the eigenvalues), name and dimension"""
    mult = tuple(sorted((list(theta).count(x) for x in set(theta)), reverse=True))
    return mult, GROUP_NAME[mult], sum(m * m for m in mult) - 1


# ---- anomalies: the four commuting charges q1..q4 (q5 = -(q1 + .. + q4)) are left by every g -------------------
CHARGE = [tuple(-int(k == i) for k in range(5)) for i in range(5)] + [tuple(int(k in p) for k in range(5)) for p in PAIRS]
CHARGE4 = [tuple(v[a] - v[4] for a in range(4)) for v in CHARGE]            # each state's charge as a form in q1..q4
MONOMIALS = list(combinations_with_replacement(range(4), 3))                # the 20 cubic monomials


def cubic_anomaly(h15):
    """the coefficients (up to the multinomial factor) of  sum_s h_s (charge_s(q))^3  on the 20 cubic monomials"""
    return [sum(h * v[a] * v[b] * v[c] for h, v in zip(h15, CHARGE4)) for a, b, c in MONOMIALS]


def mixed_anomaly(h15):
    """the coefficients of  sum_s h_s charge_s(q)  (the anomaly with gravity)"""
    return [sum(h * v[a] for h, v in zip(h15, CHARGE4)) for a in range(4)]


def left_kernel(rows):
    """exact: the rank of an integer matrix and a basis of the vectors h with sum_s h_s rows[s] = 0"""
    n, m = len(rows), len(rows[0])
    M = [[Q(x) for x in r] + [Q(int(i == j)) for j in range(n)] for i, r in enumerate(rows)]
    r = 0
    for c in range(m):
        p = next((i for i in range(r, n) if M[i][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(n):
            if i != r and M[i][c]:
                f = M[i][c] / M[r][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r, [row[m:] for row in M[r:]]


def sign_string(hs):
    return ''.join({-1: '-', 0: '0', 1: '+'}[h] for h in hs)


def fmt(theta):
    return ' '.join(str(x) for x in theta)
