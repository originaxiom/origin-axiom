"""K4, first computation: the decisive script. It recomputes, with its own code, every line the result rests on, prints
each on a line starting "DECISIVE:", compares it with the value written below, and exits 0 only if all agree.
Exact: fractions and integers; the moves' action on the five in the field Q(e(1/120)) (python-flint) and a second
time in the integers modulo 241 (standard library). No data.

Run:  python3 decisive.py        (writes decisive_out.txt beside itself)
The control (control.py) calls run() with one planted error and expects the comparison to fail.
"""
import pathlib
import sys
from collections import Counter, deque
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement as cwr
from math import comb

HERE = pathlib.Path(__file__).resolve().parent
H = Q(1, 2)
PAIRS = list(combinations(range(5), 2))
TURNS = [('none', Q(0)), ('a quarter', Q(1, 8)), ('a third', Q(1, 6)), ('a half', Q(1, 4))]

# What the control may change. DISC: the value that the holonomy of T T done n times must have, as a phase
# (1/2, that is -1: B2064 section 2). SWAP_FACTOR: the power of i that the swap takes on the odd functions (B2056).
PLANT = {'DISC': H, 'SWAP_FACTOR': 1}


# ---- B2064's two functions ------------------------------------------------------------------------------------
def sg(x):
    x %= 1
    return 0 if x in (0, H) else (1 if x < H else -1)


def S(t, b):
    return sg(t + b) + sg(t - b)


def closes(t, b, n):
    return all((n * (2 * t + 2 * b * s)) % 1 == PLANT['DISC'] for s in (1, -1))


# ---- fields ----------------------------------------------------------------------------------------------------
def classes(N):
    """g in SU(5) with g^N = 1 up to conjugation: sorted numerators k (phases k/N), sum 0 modulo N"""
    return [k + ((-sum(k)) % N,) for k in cwr(range(N), 4) if (-sum(k)) % N >= k[3]]


def weights(k, N):
    return [Q(-x, N) % 1 for x in k] + [Q(k[i] + k[j], N) % 1 for i, j in PAIRS] + [Q(0)]      # five-bar, ten, one


def goes_over(k, N, b, n):
    return all(closes(Q(1, 4) + w, b, n) for w in weights(k, N))


def twice_hands(k, N, b):
    return [-S(Q(1, 4) + w, b) for w in weights(k, N)]


CH4 = [tuple(v[a] - v[4] for a in range(4)) for v in
       [tuple(-int(t == i) for t in range(5)) for i in range(5)] + [tuple(int(t in p) for t in range(5)) for p in PAIRS]]
MON = list(cwr(range(4), 3))


def cubic(h):
    return [sum(x * v[a] * v[b] * v[c] for x, v in zip(h, CH4)) for a, b, c in MON]


def mixed(h):
    return [sum(x * v[a] for x, v in zip(h, CH4)) for a in range(4)]


def rank_and_kernel(rows):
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


def part_fields():
    L = []
    least = {}
    for name, b in TURNS:
        least[name] = next((n for n in range(1, 13) if closes(Q(1, 4), b, n)), None)
    L.append('the least axis on which the state at the quarter closes (to 12): ' + ', '.join('%s: %s' % (n, least[n] or 'none') for n, _ in TURNS))
    # 1. the search
    for name, b in TURNS:
        found, all_roots = [], True
        for n in range(1, 7):
            c = 0
            for k in classes(4 * n):
                if goes_over(k, 4 * n, b, n):
                    c += 1
                    all_roots = all_roots and all(x % 2 == 0 for x in k)
            found.append(c)
        want = [len(classes(2 * n)) if least[name] and n % least[name] == 0 and (n // least[name]) % 2 else 0 for n in range(1, 7)]
        L.append('turn %s, axes 1..6: classes of g with phases in multiples of 1/(4n) that go over: %s; each has g^(2n) = 1: %s; '
                 'the number of classes with g^(2n) = 1 on odd multiples of the least axis and 0 elsewhere: %s' % (name, found, all_roots, want))
    L.append('classes with g^N = 1, N = 2, 4, 6, 10, 30: %s; the formula (C(N+4,5) + [5|N] 4N/5)/N: %s' % (
        [len(classes(N)) for N in (2, 4, 6, 10, 30)], [(comb(N + 4, 5) + (4 * N // 5 if N % 5 == 0 else 0)) // N for N in (2, 4, 6, 10, 30)]))
    # 2. the least axis
    for name, b in TURNS[:3]:
        n = least[name]
        N = 2 * n
        cl = classes(N)
        walls = equal = cub0 = both0 = 0
        who = []
        for k in cl:
            h2 = twice_hands(k, N, b)
            walls += any(x % 2 for x in h2)
            h = [x // 2 for x in h2[:15]]
            eq = len(set(h)) == 1
            equal += eq
            c0 = not any(cubic(h))
            cub0 += c0
            both0 += c0 and not any(mixed(h))
            if eq:
                who.append((tuple(str(Q(x, N)) for x in k), h[0], h2[15] // 2))
        L.append('turn %s, axis %d: %d classes go over; a state on a wall in %d; all fifteen hands equal in %d; cubic anomaly 0 in %d; '
                 'cubic and mixed 0 in %d; the equal ones (phases, the fifteen\'s hand, the one\'s hand): %s' % (name, n, len(cl), walls, equal, cub0, both0, who))
    # 3. the statement on the fifteen hands
    r, ker = rank_and_kernel([[v[a] * v[b] * v[c] for a, b, c in MON] for v in CH4])
    L.append('the fifteen cubes of the charges: rank %d; hands with no cubic anomaly: multiples of %s; mixed anomaly of equal hands: %s' % (
        r, [int(x / ker[0][0]) for x in ker[0]], mixed([1] * 15)))
    # 4. larger axes
    counts = []
    first32 = None
    for m in range(1, 16, 2):
        r_ = (m - 1) // 2
        lat = [k for k in cwr(range(-r_, r_ + 1), 5) if sum(k) == 0 and all(2 * abs(k[i] + k[j]) < m for i, j in PAIRS)]
        counts.append(len(lat))
        if first32 is None and any(sorted(Counter(k).values()) == [2, 3] for k in lat):
            first32 = (m, [k for k in lat if sorted(Counter(k).values()) == [2, 3]])
    L.append('integers k1..k5 of sum 0 with |ki| < m/2 and |ki + kj| < m/2, m = 1, 3, .., 15: %s; the least m with one of type 3 + 2: %s' % (counts, first32))
    for name, b in TURNS[:3]:
        n0 = least[name]
        by_class = []
        for m in (1, 3, 5):
            N = 2 * n0 * m
            neg = zero = pos = 0
            for k in classes(N):
                hs = set(twice_hands(k, N, b)[:15])
                neg += hs == {-2}
                zero += hs == {0}
                pos += hs == {2}
            by_class.append((n0 * m, neg, zero, pos))
        L.append('turn %s: (axis, classes with all fifteen hands -1, all 0, all +1): %s' % (name, by_class))
    def silent(N, b):
        zone = [k for k in range(N) if S(Q(1, 4) + Q(k, N), b) == 0 and sg(Q(1, 4) + Q(k, N) + b) != 0]
        zs = set(zone)
        sil = [k + ((-sum(k)) % N,) for k in cwr(zone, 4) if (-sum(k)) % N >= k[3] and (-sum(k)) % N in zs]
        return [k for k in sil if all((k[i] + k[j]) % N in zs for i, j in PAIRS)]

    L.append('turn a quarter: classes with g^N = 1 and all fifteen hands 0, summed over N = 1 .. 60: %d' % sum(len(silent(N, Q(1, 8))) for N in range(1, 61)))
    third = [(n, len(silent(2 * n, Q(1, 6))), sum(1 for k in silent(2 * n, Q(1, 6)) if len(set(k)) == 1)) for n in (3, 9, 15, 21)]
    L.append('turn a third: (axis, classes with all fifteen hands 0, of them in the centre of SU(5)): %s' % third)
    cen = []
    for name, b in TURNS[:3]:
        n = 5 * least[name]
        N = 2 * n
        row = []
        for kk in range(1, 5):
            k = (kk * N // 5,) * 5
            h2 = twice_hands(k, N, b)
            row.append((goes_over(k, N, b, n), goes_over(k, N, b, least[name]), h2[0] // 2, h2[5] // 2))
        cen.append((name, n, row))
    L.append('the centre e(k/5), k = 1..4: (turn, axis, [(goes over there, goes over at the least axis, hand of the five-bar, hand of the ten)]): %s' % cen)
    # 5. the sign on the fibre
    for name, b in TURNS[:2]:
        N = 2 * least[name]
        tot = eq = 0
        s_line = None
        for a in cwr(range(N), 3):
            for c in cwr(range(N), 2):
                if (sum(a) + sum(c)) % N:
                    continue
                tot += 1
                k = a + c
                h = [x // 2 for x in twice_hands(k, N, b)]
                eq += len(set(h[:15])) == 1
                if a == (0, 0, 0) and c == (N // 2, N // 2):
                    # five-bar: d d d L L; ten pairs: u u Q Q u Q Q Q Q e
                    s_line = 'd %s L %s u %s Q %s e %s' % (h[0:3], h[3:5], [h[5], h[6], h[9]], [h[7], h[8], h[10], h[11], h[12], h[13]], [h[14]])
        L.append('a sign of type 3 + 2 on the fibre, turn %s, axis %d: %d classes under S(U(3)xU(2)), all fifteen equal in %d; g = the sign itself: %s' % (
            name, least[name], tot, eq, s_line))
    # 6. beside the card: opposite signs on the ten and the five-bar
    res = []
    for name, b in TURNS[:3]:
        for m in (1, 3, 5):
            N = 2 * least[name] * m
            found = []
            for k in classes(N):
                h2 = twice_hands(k, N, b)
                h = [-x for x in h2[:5]] + h2[5:15]
                if len(set(h)) == 1 and h[0]:
                    found.append(tuple(str(Q(x, N)) for x in k))
            res.append((name, least[name] * m, len(found), found if len(found) <= 4 else '...'))
    L.append('beside the card, the five-bar with the opposite sign: (turn, axis, classes with all fifteen equal and not 0): %s' % res)
    return L


# ---- the moves' own action on the five, twice --------------------------------------------------------------------
def weil_tables(F):
    """F: a dictionary of field operations. Returns the pair statistics over all odd runs."""
    mul, add, c_, z, inv, key = F['mul'], F['add'], F['const'], F['z'], F['inv'], F['key']
    zero, one = c_(0), c_(1)

    def mm(A, B):
        return [[F['sum']([mul(A[i][k], B[k][j]) for k in range(len(B))]) for j in range(len(B[0]))] for i in range(len(A))]

    def ms(c, A):
        return [[mul(c, x) for x in r] for r in A]

    def ma(A, B):
        return [[add(x, y) for x, y in zip(r, s)] for r, s in zip(A, B)]

    def eye(n):
        return [[one if i == j else zero for j in range(n)] for i in range(n)]

    def mk(A):
        return tuple(key(x) for r in A for x in r)

    def tr(A):
        return F['sum']([A[i][i] for i in range(len(A))])

    i_ = z(30)
    rt2 = inv(add(z(15), z(105)))
    r5 = inv(F['sum']([z(24), z(96), mul(c_(-1), z(48)), mul(c_(-1), z(72))]))
    qi = [[i_, zero], [zero, mul(c_(-1), i_)]]
    qj = [[zero, one], [c_(-1), zero]]
    uL = ms(rt2, ma(eye(2), ms(c_(-1), qi)))
    uP = ms(rt2, ma(qi, qj))
    psi = lambda t: z(24 * (t % 5))
    WL = [[psi(3 * x * x) if x == y else zero for y in range(5)] for x in range(5)]
    Fo = [[mul(r5, psi(2 * x * y)) for y in range(5)] for x in range(5)]
    Pi = [[one if (x + y) % 5 == 0 else zero for y in range(5)] for x in range(5)]
    Pe = ms(inv(c_(2)), ma(eye(5), Pi))
    Po = ms(inv(c_(2)), ma(eye(5), ms(c_(-1), Pi)))
    beta = one
    for _ in range(PLANT['SWAP_FACTOR']):
        beta = mul(beta, i_)
    WP = ma(ms(c_(-1), mm(Fo, Pe)), ms(beta, mm(Fo, Po)))
    WR = mm(mm(WP, WL), WP)
    # WR^-1 = WP WL^-1 WP, WL^-1 = WL^4
    WL4 = mm(mm(WL, WL), mm(WL, WL))
    WRi = mm(mm(WP, WL4), WP)
    lhs = mm(mm(WL, WRi), WL)
    relations = (mk(mm(WP, WP)) == mk(eye(5)) and mk(lhs) == mk(mm(mm(WRi, WL), WRi)) and mk(mm(lhs, lhs)) == mk(Pi)
                 and mk(mm(WL4, WL)) == mk(eye(5)) and mk(mm(WR, WRi)) == mk(eye(5)))
    lifts = (mk(mm(mm(uL, qi), F['dag'](uL))) == mk(qi) and mk(mm(mm(uL, qj), F['dag'](uL))) == mk(mm(qj, qi))
             and mk(mm(mm(uP, qi), F['dag'](uP))) == mk(qj) and mk(mm(mm(uP, qj), F['dag'](uP))) == mk(qi))

    def close(gens, e):
        el, ix, rows = [e], {mk(e): 0}, []
        i = 0
        while i < len(el):
            row = []
            for g in gens:
                n = mm(g, el[i])
                kk = mk(n)
                if kk not in ix:
                    ix[kk] = len(el)
                    el.append(n)
                row.append(ix[kk])
            rows.append(row)
            i += 1
        return el, rows

    Uel, Urow = close([uL, uP], eye(2))
    Wel, Wrow = close([WL, WP], eye(5))
    turn_of = {key(c_(2)): Q(0), key(inv(rt2)): Q(1, 8), key(one): Q(1, 6), key(zero): Q(1, 4), key(c_(-1)): Q(1, 3),
               key(mul(c_(-1), inv(rt2))): Q(3, 8), key(c_(-2)): H}
    assert len(turn_of) == 7
    # pairs, with the parity of the number of swaps
    info = {(0, 0): 0}
    todo = deque([(0, 0)])
    well = True
    while todo:
        iu, iw = todo.popleft()
        for g in (0, 1):
            n = (Urow[iu][g], Wrow[iw][g])
            v = (info[(iu, iw)] + g) % 2
            if n not in info:
                info[n] = v
                todo.append(n)
            elif info[n] != v:
                well = False
    odd = [p for p, v in info.items() if v]

    def phases(A):
        E = mk(eye(5))
        pw, m = [eye(5)], 1
        P = A
        while mk(P) != E:
            pw.append(P)
            P = mm(P, A)
            m += 1
        assert 120 % m == 0
        out = []
        for k in range(m):
            s = mul(inv(c_(m)), F['sum']([mul(tr(pw[j]), z(-j * k * (120 // m))) for j in range(m)]))
            mult = F['int'](s)
            out += [Q(k, m)] * mult
        assert len(out) == 5
        return m, out

    ph = {iw: phases(Wel[iw]) for iw in {p[1] for p in odd}}
    stat = Counter()
    balanced = with_hand = 0
    agree = True
    for iu, iw in odd:
        b = turn_of[key(tr(Uel[iu]))]
        bb = min(b, H - b)
        n0 = {Q(0): 1, Q(1, 8): 2, Q(1, 6): 3, Q(1, 4): None}[bb]
        m, th = ph[iw]
        if n0 is None:
            stat[('a half', 'no hand')] += 1
            continue
        with_hand += 1
        N = 120
        k = tuple(int(x * N) for x in th)
        mult = next((t for t in range(1, 16, 2) if (2 * n0 * t) % m == 0), None)
        # the axis found from the order of g against the condition itself, weight by weight
        if mult:
            agree = agree and goes_over(k, N, b, n0 * mult) and not any(goes_over(k, N, b, n0 * t) for t in range(1, mult, 2))
        else:
            agree = agree and not any(goes_over(k, N, b, n0 * t) for t in range(1, 16, 2))
        h2 = twice_hands(k, N, b)
        balanced += len(set(h2[:15])) == 1
        stat[({Q(0): 'none', Q(1, 8): 'a quarter', Q(1, 6): 'a third'}[bb], 'order %d, %s' % (m, 'axis %d' % (n0 * mult) if mult else 'no axis'))] += 1

    def run(word):
        iu = iw = 0
        for ch in word:
            for g in ((0, 1) if ch == 'F' else (0,)):
                iu, iw = Urow[iu][g], Wrow[iw][g]
        b = turn_of[key(tr(Uel[iu]))]
        m, th = ph[iw]
        return str(min(b, H - b)), m, ' '.join(str(x) for x in th)

    def over_at_least(word):
        t, m, _ = run(word)
        n0 = {'0': 1, '1/8': 2, '1/6': 3}.get(t)
        return n0 is not None and (2 * n0) % m == 0

    small = []
    for n in range(1, 7):
        seen = set()
        for bits in range(2 ** n):
            w = ''.join('F' if bits >> t & 1 else 'L' for t in range(n))
            c = max(w[t:] + w[:t] for t in range(n))
            if w.count('F') % 2 and c not in seen:
                seen.add(c)
                if over_at_least(c):
                    small.append(c)
    return dict(relations=relations, lifts=lifts, group=len(Wel), lifts_group=len(Uel), pairs=len(info), odd=len(odd), well=well,
                stat=sorted(stat.items()), balanced=balanced, with_hand=with_hand, agree=agree,
                runs=[(w, run(w)) for w in ('F', 'FFF', 'LF', 'LLF', 'LLLLF')], small=small)


def field_cyclotomic():
    from flint import fmpq, fmpq_poly, fmpz_poly
    PHI = fmpq_poly(fmpz_poly.cyclotomic(120))
    X = fmpq_poly([0, 1])
    ZP = [fmpq_poly([1])]
    for _ in range(119):
        ZP.append((ZP[-1] * X) % PHI)

    def inv(p):
        g, s, _t = p.xgcd(PHI)
        return (s * fmpq_poly([1 / g[0]])) % PHI

    def conj(p):
        r = fmpq_poly([0])
        for k, c in enumerate(p.coeffs()):
            if c:
                r = r + fmpq_poly([c]) * ZP[(-k) % 120]
        return r % PHI

    def to_int(p):
        if p.degree() < 0:
            return 0
        assert p.degree() == 0 and p[0].q == 1
        return int(p[0].p)

    return dict(mul=lambda a, b: (a * b) % PHI, add=lambda a, b: a + b, const=lambda a: fmpq_poly([fmpq(a)]),
                z=lambda k: ZP[k % 120], inv=inv, key=str, sum=lambda xs: sum(xs, fmpq_poly([0])) % PHI,
                dag=lambda A: [[conj(A[j][i]) for j in range(len(A))] for i in range(len(A[0]))], int=to_int)


def field_mod241():
    p = 241
    # an element of order 120: the square of a primitive root
    g = next(x for x in range(2, p) if all(pow(x, (p - 1) // q, p) != 1 for q in (2, 3, 5)))
    zeta = pow(g, 2, p)
    assert pow(zeta, 120, p) == 1 and all(pow(zeta, 120 // q, p) != 1 for q in (2, 3, 5))

    def to_int(x):
        assert 0 <= x <= 5
        return x

    # complex conjugation is zeta -> zeta^-1; on the unit quaternions and the unitary matrices used here the
    # inverse is the conjugate transpose, so "dag" is taken as the inverse of a 2 x 2 matrix of determinant one
    def dag(A):
        assert len(A) == 2 and (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % p == 1
        return [[A[1][1], (-A[0][1]) % p], [(-A[1][0]) % p, A[0][0]]]

    return dict(mul=lambda a, b: a * b % p, add=lambda a, b: (a + b) % p, const=lambda a: a % p, z=lambda k: pow(zeta, k % 120, p),
                inv=lambda a: pow(a, p - 2, p), key=lambda a: a, sum=lambda xs: sum(xs) % p, dag=dag, int=to_int)


def part_moves():
    L = []
    A = weil_tables(field_cyclotomic())
    B = weil_tables(field_mod241())
    L.append('the moves on the five, in Q(e(1/120)): the lifts carry the common point: %s; the swap squares to 1 and the adds\' relations hold: %s; '
             'the group has %d elements, the lifts %d; pairs %d, odd %d, the parity of the swaps is a function of the pair: %s' % (
                 A['lifts'], A['relations'], A['group'], A['lifts_group'], A['pairs'], A['odd'], A['well']))
    L.append('odd pairs by turn, order of g and the least axis on which g goes over: %s' % A['stat'])
    L.append('odd pairs with a hand: %d; with all fifteen hands equal: %d; the axis read from the order of g is the axis '
             'the condition gives, weight by weight: %s' % (A['with_hand'], A['balanced'], A['agree']))
    L.append('runs in L and F = L P (turn b, order of g, phases): %s' % A['runs'])
    L.append('odd runs of up to 6 adds on which the moves\' field goes over at the run\'s least axis: %s' % A['small'])
    L.append('the same five lines computed in the integers modulo 241 agree: %s' % (
        all(A[k] == B[k] for k in ('lifts', 'relations', 'group', 'lifts_group', 'pairs', 'odd', 'well', 'stat', 'balanced', 'with_hand', 'agree', 'runs', 'small'))))
    return L


# The values this script must reproduce (written after the first run; a change in any of them is a failure).
EXPECTED = [
    'the least axis on which the state at the quarter closes (to 12): none: 1, a quarter: 2, a third: 3, a half: none',
    'turn none, axes 1..6: classes of g with phases in multiples of 1/(4n) that go over: [3, 0, 42, 0, 201, 0]; each has g^(2n) = 1: True; the number of classes with g^(2n) = 1 on odd multiples of the least axis and 0 elsewhere: [3, 0, 42, 0, 201, 0]',
    'turn a quarter, axes 1..6: classes of g with phases in multiples of 1/(4n) that go over: [0, 14, 0, 0, 0, 364]; each has g^(2n) = 1: True; the number of classes with g^(2n) = 1 on odd multiples of the least axis and 0 elsewhere: [0, 14, 0, 0, 0, 364]',
    'turn a third, axes 1..6: classes of g with phases in multiples of 1/(4n) that go over: [0, 0, 42, 0, 0, 0]; each has g^(2n) = 1: True; the number of classes with g^(2n) = 1 on odd multiples of the least axis and 0 elsewhere: [0, 0, 42, 0, 0, 0]',
    'turn a half, axes 1..6: classes of g with phases in multiples of 1/(4n) that go over: [0, 0, 0, 0, 0, 0]; each has g^(2n) = 1: True; the number of classes with g^(2n) = 1 on odd multiples of the least axis and 0 elsewhere: [0, 0, 0, 0, 0, 0]',
    'classes with g^N = 1, N = 2, 4, 6, 10, 30: [3, 14, 42, 201, 9276]; the formula (C(N+4,5) + [5|N] 4N/5)/N: [3, 14, 42, 201, 9276]',
    "turn none, axis 1: 3 classes go over; a state on a wall in 0; all fifteen hands equal in 1; cubic anomaly 0 in 1; cubic and mixed 0 in 1; the equal ones (phases, the fifteen's hand, the one's hand): [(('0', '0', '0', '0', '0'), -1, -1)]",
    "turn a quarter, axis 2: 14 classes go over; a state on a wall in 0; all fifteen hands equal in 1; cubic anomaly 0 in 1; cubic and mixed 0 in 1; the equal ones (phases, the fifteen's hand, the one's hand): [(('0', '0', '0', '0', '0'), -1, -1)]",
    "turn a third, axis 3: 42 classes go over; a state on a wall in 0; all fifteen hands equal in 1; cubic anomaly 0 in 1; cubic and mixed 0 in 1; the equal ones (phases, the fifteen's hand, the one's hand): [(('0', '0', '0', '0', '0'), -1, -1)]",
    'the fifteen cubes of the charges: rank 14; hands with no cubic anomaly: multiples of [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]; mixed anomaly of equal hands: [0, 0, 0, 0]',
    'integers k1..k5 of sum 0 with |ki| < m/2 and |ki + kj| < m/2, m = 1, 3, .., 15: [1, 2, 6, 14, 31, 54, 98, 152]; the least m with one of type 3 + 2: (13, [(-3, -3, 2, 2, 2), (-2, -2, -2, 3, 3)])',
    'turn none: (axis, classes with all fifteen hands -1, all 0, all +1): [(1, 1, 0, 0), (3, 2, 0, 0), (5, 6, 0, 0)]',
    'turn a quarter: (axis, classes with all fifteen hands -1, all 0, all +1): [(2, 1, 0, 0), (6, 2, 0, 0), (10, 6, 0, 0)]',
    'turn a third: (axis, classes with all fifteen hands -1, all 0, all +1): [(3, 1, 0, 0), (9, 2, 0, 0), (15, 6, 12, 0)]',
    'turn a quarter: classes with g^N = 1 and all fifteen hands 0, summed over N = 1 .. 60: 0',
    'turn a third: (axis, classes with all fifteen hands 0, of them in the centre of SU(5)): [(3, 0, 0), (9, 0, 0), (15, 12, 4), (21, 10, 0)]',
    "the centre e(k/5), k = 1..4: (turn, axis, [(goes over there, goes over at the least axis, hand of the five-bar, hand of the ten)]): [('none', 5, [(True, False, -1, 1), (True, False, 1, -1), (True, False, 1, -1), (True, False, -1, 1)]), ('a quarter', 10, [(True, False, 0, 1), (True, False, 1, 0), (True, False, 1, 0), (True, False, 0, 1)]), ('a third', 15, [(True, False, 0, 0), (True, False, 0, 0), (True, False, 0, 0), (True, False, 0, 0)])]",
    'a sign of type 3 + 2 on the fibre, turn none, axis 1: 6 classes under S(U(3)xU(2)), all fifteen equal in 1; g = the sign itself: d [-1, -1, -1] L [1, 1] u [-1, -1, -1] Q [1, 1, 1, 1, 1, 1] e [-1]',
    'a sign of type 3 + 2 on the fibre, turn a quarter, axis 2: 50 classes under S(U(3)xU(2)), all fifteen equal in 1; g = the sign itself: d [-1, -1, -1] L [1, 1] u [-1, -1, -1] Q [1, 1, 1, 1, 1, 1] e [-1]',
    "beside the card, the five-bar with the opposite sign: (turn, axis, classes with all fifteen equal and not 0): [('none', 1, 0, []), ('none', 3, 0, []), ('none', 5, 4, [('1/5', '1/5', '1/5', '1/5', '1/5'), ('2/5', '2/5', '2/5', '2/5', '2/5'), ('3/5', '3/5', '3/5', '3/5', '3/5'), ('4/5', '4/5', '4/5', '4/5', '4/5')]), ('a quarter', 2, 0, []), ('a quarter', 6, 0, []), ('a quarter', 10, 0, []), ('a third', 3, 0, []), ('a third', 9, 0, []), ('a third', 15, 0, [])]",
    "the moves on the five, in Q(e(1/120)): the lifts carry the common point: True; the swap squares to 1 and the adds' relations hold: True; the group has 240 elements, the lifts 48; pairs 11520, odd 5760, the parity of the swaps is a function of the pair: True",
    "odd pairs by turn, order of g and the least axis on which g goes over: [(('a half', 'no hand'), 2160), (('a quarter', 'order 12, axis 6'), 480), (('a quarter', 'order 2, axis 2'), 360), (('a quarter', 'order 20, axis 10'), 576), (('a quarter', 'order 4, axis 2'), 24), (('a third', 'order 12, no axis'), 640), (('a third', 'order 2, axis 3'), 480), (('a third', 'order 20, no axis'), 768), (('a third', 'order 4, no axis'), 32), (('none', 'order 12, no axis'), 80), (('none', 'order 2, axis 1'), 60), (('none', 'order 20, no axis'), 96), (('none', 'order 4, no axis'), 4)]",
    'odd pairs with a hand: 3600; with all fifteen hands equal: 0; the axis read from the order of g is the axis the condition gives, weight by weight: True',
    "runs in L and F = L P (turn b, order of g, phases): [('F', ('1/6', 20, '1/20 3/10 9/20 1/2 7/10')), ('FFF', ('0', 20, '1/10 3/20 7/20 1/2 9/10')), ('LF', ('1/8', 12, '1/6 1/2 7/12 5/6 11/12')), ('LLF', ('1/6', 12, '1/12 1/6 5/12 1/2 5/6')), ('LLLLF', ('1/6', 2, '0 0 0 1/2 1/2'))]",
    "odd runs of up to 6 adds on which the moves' field goes over at the run's least axis: ['LLLLF', 'LLLFFF', 'LFLFLF']",
    'the same five lines computed in the integers modulo 241 agree: True',
]


def run():
    return part_fields() + part_moves()


def main(write=True):
    try:
        lines = run()
    except (AssertionError, ZeroDivisionError, StopIteration, KeyError, IndexError, ValueError, TypeError) as e:
        print('DECISIVE: the computation stopped on a failed check (%s)' % type(e).__name__)
        return 1
    out = ['DECISIVE: ' + s for s in lines]
    print('\n'.join(out))
    bad = [i for i, (a, b) in enumerate(zip(lines, EXPECTED)) if a != b] if EXPECTED and len(EXPECTED) == len(lines) else ['count']
    if bad:
        print('NOT AS WRITTEN: lines %s differ from the values in this file' % bad)
        return 1
    if write:
        (HERE / 'decisive_out.txt').write_text('\n'.join(out) + '\nall %d lines as written in decisive.py\n' % len(lines))
    print('all %d lines as written in decisive.py' % len(lines))
    return 0


if __name__ == '__main__':
    sys.exit(main())
