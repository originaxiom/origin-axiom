"""K4, first computation, items 1, 2, 4 of card M101: which fields of SU(5) along an odd run go over the closing along
T T with an axis of order n, the hands they give the sixteen states, and which leave the charged fifteen free of
anomalies. Exact (fractions and integers), standard library only; no data. Writes closing_fields_out.txt beside itself.

Run:  python3 closing_fields.py
"""
import pathlib
import sys
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement as cwr
from math import comb

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from k4core import (HALF, QUARTER, PAIRS, TURNS, HALF_TURN, S, closes, weights, goes_over, twice_hand, hands, classes,
                    number_of_classes, phases, order, group, cubic_anomaly, mixed_anomaly, left_kernel, CHARGE4,
                    MONOMIALS, GROUP_NAME, sign_string, fmt)

OUT = []


def say(s=''):
    OUT.append(s.rstrip())


def hand_table(N, b):
    """the hand of the weight k/N for k = 0 .. N-1 (None on a wall)"""
    t = []
    for k in range(N):
        h2 = twice_hand(Q(k, N), b)
        t.append(None if h2 % 2 else h2 // 2)
    return t


def fifteen(k, N, T):
    return [T[(-x) % N] for x in k] + [T[(k[i] + k[j]) % N] for i, j in PAIRS]


# ---------------------------------------------------------------------------------------------------------------
say('K4 first computation. Fields of SU(5) along an odd run, and the closing along T T with an axis of order n.')
say('Phases are fractions of a full turn. A state of weight w has the phase 1/4 + w round T (the quarter, B2063).')
say('Condition used for every state (B2064, script two_closings.py): n (2 (1/4 + w) + 2 b s) = 1/2 modulo 1 for s = +1, -1.')
say()
say('1. WHICH FIELDS GO OVER')
say('   Searched without assuming the answer: all classes of g whose phases are multiples of 1/(4n), and for n up to 3')
say('   of 1/(10n) as well. "expected" is the number of classes with g^(2n) = 1 when n is an odd multiple of the least')
say('   axis, and 0 otherwise.')
ok1 = True
for name, b, n0 in TURNS + [HALF_TURN]:
    for n in range(1, 11):
        grids = [4 * n] + ([10 * n] if n <= 3 else [])
        allowed = n0 is not None and n % n0 == 0 and (n // n0) % 2 == 1
        expected = number_of_classes(2 * n) if allowed else 0
        found = []
        for D in grids:
            sixteen = fifteen_only = 0
            good = True
            for k in classes(D):
                th = phases(k, D)
                a = goes_over(th, b, n)
                c = goes_over(th, b, n, with_the_one=False)
                sixteen += a
                fifteen_only += c
                if a and any((2 * n * x) % 1 for x in th):
                    good = False
            found.append((D, sixteen, fifteen_only, good))
            ok1 = ok1 and sixteen == expected and fifteen_only == expected and good
        say('   turn %-9s axis %2d: expected %5d; found %s' % (name, n, expected, '; '.join(
            'grid 1/%d: %d (the fifteen charged alone: %d)' % (D, s16, s15) for D, s16, s15, _ in found)))
say('   every class found has g^(2n) = 1, and the counts agree with the expectation in every line: %s' % ok1)
say('   So: the field cannot mend an axis on which the state alone does not close, and on such an axis g goes over')
say('   exactly if g^(2n) = 1, that is, if all five phases are multiples of 1/(2n).')
say()
say('   The number of classes with g^N = 1 (multisets of five N-th roots of one with product one):')
say('   formula (C(N+4, 5) + [5 divides N] 4N/5) / N against enumeration, N = 1 .. 44: %s' % all(
    number_of_classes(N) == len(classes(N)) for N in range(1, 45)))
say('   axis n : classes with g^(2n) = 1')
say('   ' + ', '.join('%d : %d' % (n, number_of_classes(2 * n)) for n in range(1, 16)))
say()

# ---------------------------------------------------------------------------------------------------------------
say('2. THE LEAST AXIS: THE LISTS')
say('   Columns: the five phases; the order of g; the subgroup of SU(5) that commutes with g and its dimension;')
say('   the hands of the five-bar (states in the order of the phases), of the ten (pairs 12 13 14 15 23 24 25 34 35 45)')
say('   and of the one, by B2053\'s rule -S/2 at the phase 1/4 + weight (- is the hand of the still field\'s states);')
say('   whether sum hand x charge^3 vanishes for the four commuting charges (cubic), and sum hand x charge (mixed).')
summary2 = []
for name, b, n0 in TURNS:
    N = 2 * n0
    rows = []
    for k in classes(N):
        th = phases(k, N)
        fb, ten, one = hands(th, b)
        h15 = fb + ten
        cub = not any(cubic_anomaly(h15))
        mix = not any(mixed_anomaly(h15))
        rows.append((order(th), th, group(th), fb, ten, one, cub, mix, len(set(h15)) == 1))
    rows.sort(key=lambda r: (r[0], r[1]))
    inv_classes = {min(k, tuple(sorted((-x) % N for x in k))) for k in classes(N)}
    say()
    say('   The cube turned by %s (b = %s), axis %d: %d classes (%d up to g and its inverse)' % (name, b, n0, len(rows), len(inv_classes)))
    for o, th, (mult, gname, dim), fb, ten, one, cub, mix, eq in rows:
        say('   %-22s order %d  %-24s dim %2d  five-bar %s  ten %s  one %s  cubic %-5s mixed %-5s%s' % (
            fmt(th), o, gname, dim, sign_string(fb), sign_string(ten), sign_string([one]),
            '0' if cub else 'not 0', '0' if mix else 'not 0', '   ALL FIFTEEN EQUAL' if eq else ''))
    n_eq = sum(r[8] for r in rows)
    n_cub = sum(r[6] for r in rows)
    n_both = sum(r[6] and r[7] for r in rows)
    n_mix = sum(r[7] for r in rows)
    assert all((r[8] == r[6]) for r in rows)
    summary2.append((name, n0, len(rows), n_eq, n_cub, n_mix, n_both))
say()
for name, n0, total, n_eq, n_cub, n_mix, n_both in summary2:
    say('   turn %-9s axis %d: %2d classes; all fifteen hands equal on %d; cubic anomaly 0 on %d; mixed 0 on %d; both on %d' % (
        name, n0, total, n_eq, n_cub, n_mix, n_both))
say('   In each list the one class free of anomalies is g = 1, the still field: SU(5) whole, all sixteen states of one hand.')
say('   No state of any class is on a wall (every hand above is -1, 0 or +1).')
say()

# ---------------------------------------------------------------------------------------------------------------
say('3. THE STATEMENT "FREE OF ANOMALIES ONLY IF ALL FIFTEEN HANDS ARE EQUAL", COMPUTED AGAIN')
rows = [[v[a] * v[b] * v[c] for a, b, c in MONOMIALS] for v in CHARGE4]
rank, ker = left_kernel(rows)
say('   the fifteen cubes charge^3 as forms in the four commuting charges, on the 20 cubic monomials: rank %d of 15' % rank)
say('   hands with sum hand x charge^3 = 0: multiples of %s' % [str(x / ker[0][0]) for x in ker[0]])
say('   for equal hands sum hand x charge = %s (the anomaly with gravity vanishes too)' % mixed_anomaly([1] * 15))
say('   The four charges commute with every g, and a cubic form that is invariant under the group commuting with g')
say('   vanishes if it vanishes on them. So for every g: free of anomalies exactly if the fifteen hands are equal')
say('   (all -1, all +1, or all 0, "silent").')
say()

# ---------------------------------------------------------------------------------------------------------------
say('4. A LARGER AXIS: m TIMES THE LEAST, m ODD')


def balanced_by_classes(N, b):
    T = hand_table(N, b)
    assert None not in T
    neg = zero = pos = 0
    neg_list = []
    for k in classes(N):
        hs = set(fifteen(k, N, T))
        if hs == {-1}:
            neg += 1
            neg_list.append(k)
        elif hs == {0}:
            zero += 1
        elif hs == {1}:
            pos += 1
    return neg, zero, pos, neg_list


def balanced_by_lattice(m):
    """integers k_1 <= .. <= k_5 with sum 0, |k_i| < m/2 and |k_i + k_j| < m/2 (the phases are k_i / (2n), n = m x least axis)"""
    r = (m - 1) // 2
    return [k for k in cwr(range(-r, r + 1), 5) if sum(k) == 0 and all(2 * abs(k[i] + k[j]) < m for i, j in PAIRS)]


def silent(N, b):
    T = hand_table(N, b)
    zone = [k for k in range(N) if T[k] == 0]
    zs = set(zone)
    out = []
    for k in cwr(zone, 4):
        last = (-sum(k)) % N
        if last < k[3] or last not in zs:
            continue
        k5 = k + (last,)
        if all((k5[i] + k5[j]) % N in zs for i, j in PAIRS):
            out.append(k5)
    return out


say('   For the three turns 2 n (1/4 - b) = m/2, so a state of weight k/(2n) has the still field\'s hand exactly if')
say('   |k| < m/2 (k taken between -n and n). All fifteen have it exactly if the phases are k_i/(2n) with integers')
say('   k_i of sum 0, |k_i| < m/2 and |k_i + k_j| < m/2: the same list of integers for the three turns.')
say('   Counted two ways: from the classes with g^(2n) = 1 (where feasible) and from the integers.')
B = {}
for m in range(1, 16, 2):
    lat = balanced_by_lattice(m)
    B[m] = lat
    types = Counter(tuple(sorted(Counter(k).values(), reverse=True)) for k in lat)
    line = []
    for name, b, n0 in TURNS:
        N = 2 * n0 * m
        if N <= 44:
            neg, zero, pos, neg_list = balanced_by_classes(N, b)
            assert neg == len(lat) and pos == 0
            want = sorted(tuple(sorted(x % N for x in k)) for k in lat)
            assert sorted(neg_list) == want
            line.append('%s axis %d: %d of %d' % (name, n0 * m, neg, number_of_classes(N)))
        else:
            line.append('%s axis %d: (integers only) of %d' % (name, n0 * m, number_of_classes(N)))
    say('   m = %2d: %3d with all fifteen hands equal and not 0;  %s' % (m, len(lat), ';  '.join(line)))
    say('           by the group that commutes with g: %s' % ', '.join('%s %d' % (GROUP_NAME[t], c) for t, c in sorted(types.items(), reverse=True)))
say('   all fifteen equal to the hand opposite to the still field\'s: 0 classes in every enumeration above.')
say('   m = 3, the fields beside the still one: integers %s, that is g = diag(e(1/2n), e(-1/2n), 1, 1, 1),' % [k for k in B[3] if any(k)])
say('           with n = 3, 6, 9 for no turn, a quarter, a third; the group left is S(U(3)xU(1)xU(1)).')
first32 = next(m for m in range(1, 16, 2) if any(tuple(sorted(Counter(k).values(), reverse=True)) == (3, 2) for k in B[m]))
say('   the least m with a field beside the still one that leaves S(U(3)xU(2)): m = %d, integers %s' % (
    first32, [k for k in B[first32] if tuple(sorted(Counter(k).values(), reverse=True)) == (3, 2)]))
say('           (the direction of hypercharge; B2063 has |phi| < 1/24 for it on an unturned run with the end open)')
say()
say('   Silent fields (all fifteen hands 0; the one keeps its hand):')
say('   turn none     : none at any axis (a weight that is a multiple of 1/(2n), n odd, is never at distance 1/4 from 0 and 1/2,')
say('                   and the hand is 0 only there)')
for name, b, n0 in TURNS[1:]:
    res = []
    for m in range(1, 16, 2):
        N = 2 * n0 * m
        s = silent(N, b)
        res.append((n0 * m, len(s), s))
    say('   turn %-9s: ' % name + ', '.join('axis %d: %d' % (n, c) for n, c, _ in res))
    for n, c, s in res:
        if c:
            say('                   the first, at axis %d:' % n)
            for k in s:
                th = phases(k, 2 * n)
                say('                     %-28s order %2d  %s' % (fmt(th), order(th), group(th)[1]))
            break
say('   (enumerated to m = 15 only; for the quarter turn RESULT.md gives an argument by intervals that there is none at any axis)')
say('   quarter turn, any g with g^N = 1, N = 1 .. 64, whether or not it goes over: classes with all fifteen hands 0: %d' % sum(
    len(silent(N, Q(1, 8))) for N in range(1, 65)))
say()
say('   The centre of SU(5), g = e(k/5) times the identity: it goes over when 5 divides n, first at 5 times the least axis.')
for name, b, n0 in TURNS:
    N = 10 * n0
    T = hand_table(N, b)
    cells = []
    for kk in range(1, 5):
        k = (kk * N // 5,) * 5
        assert goes_over(phases(k, N), b, 5 * n0) and not goes_over(phases(k, N), b, n0)
        h = fifteen(k, N, T)
        cells.append('e(%d/5): five-bar %s ten %s' % (kk, sign_string(h[:1]), sign_string(h[5:6])))
    say('   turn %-9s axis %2d: %s' % (name, 5 * n0, ';  '.join(cells)))
say('   So the centre is nowhere balanced with a hand; on third turns, from the axis 15 on, it is silent.')
say()

# ---------------------------------------------------------------------------------------------------------------
say('5. A SIGN OF TYPE 3 + 2 ON THE FIBRE')
say('   The sign s = diag(1, 1, 1, -1, -1) is the holonomy along a parity of the counts that the run keeps (unturned runs')
say('   keep three, quarter turns one, third turns none: moves_field_out.txt). g must commute with s, so g lies in')
say('   S(U(3)xU(2)), and classes are taken under that group: three phases on the three and two on the two.')
say('   The group that commutes with g and with s is written S(factors on the three | factors on the two).')
say('   The closing does not see the fibre: the condition is g^(2n) = 1 as before. The hands follow the same rule, since')
say('   the run\'s lift commutes with the parity\'s unit (moves_field_out.txt).')
say('   States: d (five-bar, on the three), L (five-bar, on the two), u (ten, three x three), Q (ten, three x two),')
say('   e (ten, two x two), n (the one).')


def split_classes(N):
    out = []
    for a in cwr(range(N), 3):
        for c in cwr(range(N), 2):
            if (sum(a) + sum(c)) % N == 0:
                out.append((a, c))
    return out


for name, b, n0 in TURNS[:2]:
    N = 2 * n0
    T = hand_table(N, b)
    cl = split_classes(N)
    assert len(cl) == comb(N + 2, 3) * comb(N + 1, 2) // N
    rows = []
    for a, c in cl:
        d = [T[(-x) % N] for x in a]
        L = [T[(-x) % N] for x in c]
        u = [T[(a[i] + a[j]) % N] for i, j in ((0, 1), (0, 2), (1, 2))]
        Qs = [T[(x + y) % N] for x in a for y in c]
        e = [T[(c[0] + c[1]) % N]]
        one = [T[0]]
        h = d + L + u + Qs + e
        ma = tuple(sorted(Counter(a).values(), reverse=True))
        mc = tuple(sorted(Counter(c).values(), reverse=True))
        gname = 'S(' + 'x'.join('U(%d)' % x for x in ma) + ' | ' + 'x'.join('U(%d)' % x for x in mc) + ')'
        o = order(phases(a + c, N))
        rows.append((o, a, c, gname, d, L, u, Qs, e, one, len(set(h)) == 1))
    rows.sort(key=lambda r: (r[0], r[1], r[2]))
    say()
    say('   The cube turned by %s, axis %d: %d classes; all fifteen hands equal on %d' % (name, n0, len(rows), sum(r[10] for r in rows)))
    for o, a, c, gname, d, L, u, Qs, e, one, eq in rows:
        say('   three %-12s two %-8s order %d  %-30s d %s  L %s  u %s  Q %s  e %s  n %s%s' % (
            fmt(phases(a, N)), fmt(phases(c, N)), o, gname, sign_string(d), sign_string(L), sign_string(u), sign_string(Qs),
            sign_string(e), sign_string(one), '   ALL FIFTEEN EQUAL' if eq else ''))
say()
say('   With the sign the one class free of anomalies is again g = 1; the group left is S(U(3)xU(2)), all sixteen of one hand.')
say('   g = s (the sign continued round T with the other value) goes over as well and gives Q and L the other hand.')
say()

# ---------------------------------------------------------------------------------------------------------------
say('6. BESIDE THE CARD\'S SETTING: THE TEN AND THE FIVE-BAR WITH OPPOSITE SIGNS')
say('   B2063, section 3: the sign M of the five-bar and of the ten are tied by the anomalies when the field is still.')
say('   Here the five-bar is given the phase 3/4 + weight in place of 1/4 + weight (the same closing condition).')
for name, b, n0 in TURNS:
    res = []
    for m in (1, 3, 5, 7):
        N = 2 * n0 * m
        if N > 44:
            continue
        T = hand_table(N, b)
        found = []
        for k in classes(N):
            hs = [-T[(-x) % N] for x in k] + [T[(k[i] + k[j]) % N] for i, j in PAIRS]
            if len(set(hs)) == 1:
                found.append((k, hs[0]))
        res.append((n0 * m, N, found))
    say('   turn %-9s: ' % name + ', '.join('axis %d: %d' % (n, len(f)) for n, N, f in res))
    for n, N, f in res:
        for k, h in f:
            if h != 0:
                say('                   axis %d: %-24s %-14s all fifteen %s' % (n, fmt(phases(k, N)), group(phases(k, N))[1], sign_string([h])))
say('   (the classes counted on third turns from axis 15 are the silent ones of section 4)')
say('   So with opposite signs nothing is free of anomalies at a least axis, and on unturned runs with an axis of order 5')
say('   the four elements of SU(5)\'s centre other than 1 are.')

(HERE / 'closing_fields_out.txt').write_text('\n'.join(OUT) + '\n')
print('\n'.join(OUT))
