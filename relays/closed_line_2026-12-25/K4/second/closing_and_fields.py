"""K4, second computation, items 1, 2 and the first half of 4: which fields of SU(5) along a run go over a closing along
T T with an axis of order n, the hands of the sixteen states there, and which fields leave the fifteen charged hands
equal.  Exact (integers and fractions only); no data.

The condition (derived in condition_before_reading.txt before the record's script was opened; it is the record's):
a state on which T acts by the phases theta + b and theta - b goes over the closing exactly if
        n (2 theta + 2 b) = 1/2  and  n (2 theta - 2 b) = 1/2   modulo 1.
For the weight w of a piece of sign M (the one, the five-bar, the ten):  theta = M/4 + phi_w, with phi_w = 0 for the one,
-phi_i for the five-bar, phi_i + phi_j for the ten, where g = diag(e(phi_1), ..., e(phi_5)), phi_1 + ... + phi_5 integral.
The net hand of a state is -S(theta)/2,  S(theta) = sgn sin 2 pi (theta + b) + sgn sin 2 pi (theta - b)   (B2053).

The search.  (A) no pruning: every multiset of five phases in (1/120) Z with integral sum, tested state by state.
(B) on a grid 240 n times finer than a turn (every real solution of the five-bar's condition lies in (1/24n) Z, since b
is 0, 1/8 or 1/6): first the single phases that the five-bar allows, then every multiset of five of them.
"""
import itertools
import pathlib
import sys
from fractions import Fraction as Q
from math import comb, gcd

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
half = Q(1, 2)
TURNS = [('none', Q(0)), ('a quarter', Q(1, 8)), ('a third', Q(1, 6)), ('a half', Q(1, 4))]
LEAST = {Q(0): 1, Q(1, 8): 2, Q(1, 6): 3}
PAIRS = [(i, j) for i in range(5) for j in range(i + 1, 5)]


def sg(x):
    x = x % 1
    return 0 if x in (0, half) else (1 if x < half else -1)


def closes(theta, b, n):
    return all((n * (2 * theta + 2 * s * b)) % 1 == half for s in (1, -1))


def hand(theta, b):
    assert sg(theta + b) != 0 and sg(theta - b) != 0, 'a state on a wall'
    return -(sg(theta + b) + sg(theta - b)) // 2


def sym(h):
    return {1: '+', -1: '-', 0: '0'}[h]


def group_left(phases):
    mult = sorted((list(phases).count(p) for p in set(phases)), reverse=True)
    dim = sum(m * m for m in mult) - 1
    name = 'SU(5)' if mult == [5] else 'S(' + ' x '.join('U(%d)' % m for m in mult) + ')'
    return name, dim, tuple(mult)


def order_of(phases):
    n = 1
    for p in phases:
        n = n * p.denominator // gcd(n, p.denominator)
    return n


# ------------------------------------------------------------------------------------------------ anomalies, exactly
WEIGHTS = [tuple(-int(k == i) for k in range(5)) for i in range(5)] + [tuple(int(k in pr) for k in range(5)) for pr in PAIRS]
MONO3 = list(itertools.combinations_with_replacement(range(4), 3))


def linear_form(w):                       # w(q) on q5 = -(q1 + q2 + q3 + q4): four integer coefficients
    return [w[i] - w[4] for i in range(4)]


def cube_coefficients(c):                 # the coefficients of (c1 q1 + ... + c4 q4)^3 on the 20 monomials
    out = []
    for mono in MONO3:
        mult = {1: 1, 2: 3, 3: 6}[len(set(mono))]
        out.append(mult * c[mono[0]] * c[mono[1]] * c[mono[2]])
    return out


CUBES = [cube_coefficients(linear_form(w)) for w in WEIGHTS]
LINS = [linear_form(w) for w in WEIGHTS]


def anomalies(hands15):
    """the cubic anomaly sum_w h_w w(q)^3 and the mixed one sum_w h_w w(q), as coefficient lists"""
    a3 = [sum(h * c[m] for h, c in zip(hands15, CUBES)) for m in range(len(MONO3))]
    a1 = [sum(h * c[m] for h, c in zip(hands15, LINS)) for m in range(4)]
    return a3, a1


def anomalies_by_values(hands15):
    """the same two polynomials by their values on the integer points {0, 1, 2, 3}^4 (a second way)"""
    z3 = z1 = True
    for q in itertools.product(range(4), repeat=4):
        v = [sum(c * x for c, x in zip(lf, q)) for lf in LINS]
        if sum(h * x ** 3 for h, x in zip(hands15, v)):
            z3 = False
        if sum(h * x for h, x in zip(hands15, v)):
            z1 = False
    return z3, z1


# ------------------------------------------------------------------------------------------------ the search
def allowed_single(b, n, N, M=1):
    """the phases k/N for which the five-bar's state of weight phase -k/N goes over (both signs of b)"""
    return [k for k in range(N) if closes(Q(M, 4) - Q(k, N), b, n)]


def classes(b, n, N, allowed, with_one=True):
    """every multiset of five allowed phases with integral sum on which the ten and the one go over as well
    (with_one=False: the neutral state is left out of the test)"""
    out = []
    idx = sorted(allowed)
    aset = set(idx)
    for combo in itertools.combinations_with_replacement(idx, 4):
        k5 = (-sum(combo)) % N
        if k5 < combo[3] or k5 not in aset:
            continue
        ks = combo + (k5,)
        ok = closes(Q(1, 4), b, n) or not with_one
        for i, j in PAIRS:
            ok = ok and closes(Q(1, 4) + Q(ks[i] + ks[j], N), b, n)
        if ok:
            out.append(tuple(Q(k, N) for k in ks))
    return out


def hands_of(phases, b):
    fb = [hand(Q(1, 4) - p, b) for p in phases]
    ten = [hand(Q(1, 4) + phases[i] + phases[j], b) for i, j in PAIRS]
    one = hand(Q(1, 4), b)
    return fb, ten, one


def brute_120(b, n, tuples4):
    """(A): all multisets of five phases in (1/120) Z with integral sum; every one of the sixteen states tested"""
    N = 120
    k5 = (-tuples4.sum(axis=1)) % N
    keep = k5 >= tuples4[:, 3]
    ks = np.concatenate([tuples4[keep], k5[keep][:, None]], axis=1).astype(np.int64)
    B = int(b * N)
    quarter = N // 4

    def goes(phi):                        # phi: the weight's phase in units of 1/N
        ok = np.ones(len(phi), dtype=bool)
        for s in (1, -1):
            ok &= ((2 * n * (quarter + phi + s * B)) % N) == N // 2
        return ok
    ok = goes(np.zeros(len(ks), dtype=np.int64))
    for i in range(5):
        ok &= goes(-ks[:, i])
    for i, j in PAIRS:
        ok &= goes(ks[:, i] + ks[:, j])
    return int(len(ks)), ks[ok]


def count_formula(m):
    """multisets of five elements of Z/m with sum 0 (a standard count; from memory, tested here against the search)"""
    return (comb(m + 4, 5) + (4 * (m // 5) if m % 5 == 0 else 0)) // m


def main():
    out = []
    say = out.append
    say('K4 second computation: the fields of SU(5) along a run that go over a closing along T T. Exact.')
    say('')
    say('1. THE STILL FIELD (g = 1): axes n up to 60 on which each piece goes over, for either sign M of the piece')
    for name, b in TURNS:
        for M in (1, -1):
            ax = [n for n in range(1, 61) if closes(Q(M, 4), b, n)]
            say('   the cube turned by %-9s, phase %s: %s' % (name, Q(M, 4) % 1, (str(ax[:4])[1:-1] + ', ... (%d up to 60)' % len(ax)) if ax else 'none'))
            if b in LEAST:
                assert ax == list(range(LEAST[b], 61, 2 * LEAST[b]))
            else:
                assert ax == []
    say('   (the record\'s two_closings_out.txt has the same lists: 1, 3, 5, 7; 2, 6, 10, 14; 3, 9, 15, 21; none)')
    say('')

    say('2. THE SINGLE PHASES THE FIVE-BAR ALLOWS, on the grid of 240 n points, for n = 1 to 12')
    say('   turn | n | grid | allowed phases | are they the 2n-th roots | the one goes over | classes of g that go over (all sixteen states) | the same with the one left out')
    found = {}
    for name, b in TURNS:
        for n in range(1, 13):
            N = 240 * n
            A = allowed_single(b, n, N)
            A_minus = allowed_single(b, n, N, M=-1)
            assert A == A_minus, 'the sign of the piece matters'
            roots = [N // (2 * n) * k for k in range(2 * n)]
            neutral = closes(Q(1, 4), b, n)
            cl = classes(b, n, N, A) if A else []
            cl15 = classes(b, n, N, A, with_one=False) if A else []
            found[(b, n)] = cl
            say('   %-9s | %2d | %4d | %3d | %-5s | %-5s | %d | %d'
                % (name, n, N, len(A), A == roots, neutral, len(cl), len(cl15)))
            assert cl15 == cl, 'the fifteen charged states alone allow a field that the sixteen do not'
            admissible = b in LEAST and n % LEAST[b] == 0 and (n // LEAST[b]) % 2 == 1
            if admissible:
                assert A == roots and neutral and len(cl) == count_formula(2 * n)
            else:
                assert len(cl) == 0
    say('   so: a field goes over an axis of order n exactly if n is an odd multiple of the least axis (1, 2, 3 for no turn,')
    say('   a quarter, a third) and every eigenvalue of g is a 2n-th root of one, that is g^(2n) = 1; on a half turn never.')
    say('   On the other axes the five-bar alone allows phases only when 4 n b is whole, and then the ten fails (last column)')
    say('   and so does the one.')
    say('')

    say('3. THE SAME WITHOUT PRUNING: every multiset of five phases in (1/120) Z with integral sum')
    tuples4 = np.array(list(itertools.combinations_with_replacement(range(120), 4)), dtype=np.int16)
    say('   turn | n | multisets tried | go over | the count of g with g^(2n) = 1 | all phases 2n-th roots')
    for name, b in TURNS:
        for n in (1, 2, 3, 4, 5, 6, 10, 12, 15):
            tried, ks = brute_120(b, n, tuples4)
            admissible = b in LEAST and n % LEAST[b] == 0 and (n // LEAST[b]) % 2 == 1
            expect = count_formula(2 * n) if admissible else 0
            roots = bool(len(ks)) and bool(((ks * (2 * n)) % 120 == 0).all())
            say('   %-9s | %2d | %d | %5d | %5d | %s' % (name, n, tried, len(ks), expect, roots if len(ks) else '-'))
            assert len(ks) == expect
            if (b, n) in found:
                mine = sorted(tuple(sorted(Q(int(k), 120) for k in row)) for row in ks)
                assert mine == sorted(tuple(sorted(c)) for c in found[(b, n)]), 'the two searches differ'
    say('   (the two searches give the same classes wherever both were run)')
    say('')

    say('4. THE LEAST AXIS: every class of g, with the hands at phase 1/4 + weight.  Order: the five-bar\'s weights -phi_i as')
    say('   listed; the ten\'s weights phi_i + phi_j for (i, j) = 12 13 14 15 23 24 25 34 35 45; then the one.  - is the hand of')
    say('   the still field, + the other, 0 no net hand.  "cubic", "mixed": is the anomaly polynomial of the fifteen hands zero.')
    whole = {}
    for name, b in TURNS[:3]:
        n = LEAST[b]
        cl = sorted(found[(b, n)], key=lambda c: (order_of(c), c))
        say('   --- the cube turned by %s, b = %s, axis n = %d: %d classes (g^%d = 1) ---' % (name, b, n, len(cl), 2 * n))
        say('   phases of g | order | group left, dimension | five-bar | ten | one | cubic | mixed | fifteen equal | equal with the ten turned')
        n_eq = n_zero = n_turned = 0
        inv_pairs = set()
        for c in cl:
            fb, ten, one = hands_of(c, b)
            a3, a1 = anomalies(fb + ten)
            z3, z1 = not any(a3), not any(a1)
            assert (z3, z1) == anomalies_by_values(fb + ten)
            eq = len(set(fb + ten)) == 1
            turned = len(set(fb + [-h for h in ten])) == 1
            assert eq == (z3 and z1) and (not z3 or z1), 'the anomaly and the equality of hands disagree'
            n_eq += eq
            n_zero += eq and fb[0] == 0
            n_turned += turned and not eq
            gname, dim, mult = group_left(c)
            inv_pairs.add(min(tuple(sorted(c)), tuple(sorted((-p) % 1 for p in c))))
            say('   %-24s | %2d | %-28s %2d | %s | %s | %s | %-5s | %-5s | %-5s | %s'
                % (' '.join(str(p) for p in c), order_of(c), gname, dim, ''.join(sym(h) for h in fb),
                   ''.join(sym(h) for h in ten), sym(one), z3, z1, eq, turned))
            if eq:
                whole[b] = c
        say('   classes with the fifteen charged hands equal: %d (of them with no hand at all: %d); with the cubic anomaly zero: the same;'
            ' equal only with the ten\'s sign turned: %d;  classes up to g -> g^-1: %d' % (n_eq, n_zero, n_turned, len(inv_pairs)))
        assert n_eq == 1 and whole[b] == (Q(0),) * 5 and n_turned == 0
    say('   so on the least axis the still field is the one field that goes over and leaves the charged hands free of anomalies;')
    say('   there SU(5) is whole and all sixteen states have one hand.')
    say('')

    say('5. LARGER AXES: n = m times the least axis, m odd.  All classes, by a search over the 2n-th roots (numpy, exact integers).')
    say('   turn | m | n | classes | fifteen equal, with a hand | fifteen equal, no hand | equal only with the ten turned | groups left by the fields with fifteen equal hands')
    first_sm = {}
    per_m = {}
    for name, b in TURNS[:3]:
        for m in range(1, 14, 2):
            n = LEAST[b] * m
            N = 2 * n
            # the hand of a weight of phase k/N, as a table
            h = np.array([hand(Q(1, 4) + Q(k, N), b) for k in range(N)], dtype=np.int8)
            t4 = np.array(list(itertools.combinations_with_replacement(range(N), 4)), dtype=np.int64)
            k5 = (-t4.sum(axis=1)) % N
            keep = k5 >= t4[:, 3]
            ks = np.concatenate([t4[keep], k5[keep][:, None]], axis=1)
            assert len(ks) == count_formula(N)
            H5 = h[(-ks) % N]
            H10 = np.stack([h[(ks[:, i] + ks[:, j]) % N] for i, j in PAIRS], axis=1)
            eq5 = (H5 == H5[:, :1]).all(axis=1)
            eq10 = (H10 == H10[:, :1]).all(axis=1)
            same = eq5 & eq10 & (H5[:, 0] == H10[:, 0])
            turned = eq5 & eq10 & (H5[:, 0] == -H10[:, 0]) & (H5[:, 0] != 0)
            with_hand = same & (H5[:, 0] != 0)
            no_hand = same & (H5[:, 0] == 0)
            groups = {}
            for row in ks[with_hand]:
                g = group_left([Q(int(k), N) for k in row])
                groups[g[2]] = groups.get(g[2], 0) + 1
            if (3, 2) in groups and b not in first_sm:
                first_sm[b] = (m, [tuple(str(Q(int(x), N)) for x in row) for row in ks[with_hand]
                                   if group_left([Q(int(x), N) for x in row])[2] == (3, 2)])
            # the same number a third way: whole vectors k with sum 0, |k_i| <= r and |k_i + k_j| <= r, r = (m - 1) / 2
            r = (m - 1) // 2
            lattice = sum(1 for k in itertools.combinations_with_replacement(range(-r, r + 1), 5)
                          if sum(k) == 0 and all(abs(k[i] + k[j]) <= r for i, j in PAIRS))
            assert lattice == int(with_hand.sum()), 'the count of whole vectors differs'
            per_m.setdefault(m, set()).add((int(with_hand.sum()), tuple(sorted(groups.items()))))
            say('   %-9s | %2d | %2d | %6d | %4d | %3d | %3d | %s'
                % (name, m, n, len(ks), int(with_hand.sum()), int(no_hand.sum()), int(turned.sum()),
                   ', '.join('%s: %d' % ('+'.join(map(str, k)), v) for k, v in sorted(groups.items(), reverse=True))))
            if m == 3:
                for row in ks[with_hand]:
                    ph = [Q(int(k), N) for k in row]
                    ph = sorted(p if p <= half else p - 1 for p in ph)
                    say('        m = 3, fifteen equal: phases %s, group left %s' % (' '.join(str(p) for p in ph), group_left(ph)[0]))
            if m == 3:
                # the anomaly polynomials of every class at m = 3, one by one
                n_free = 0
                for row, f5, f10 in zip(ks, H5, H10):
                    hh = [int(x) for x in f5] + [int(x) for x in f10]
                    a3, a1 = anomalies(hh)
                    free = not any(a3) and not any(a1)
                    assert free == (len(set(hh)) == 1)
                    n_free += free
                say('        m = 3: classes whose cubic and mixed anomaly polynomials are both zero: %d of %d' % (n_free, len(ks)))
    say('   the number of fields with fifteen equal hands, and the groups they leave, are the same for the three turns at each m: %s'
        % all(len(v) == 1 for v in per_m.values()))
    say('   (each such field is g = e(k / 2n) with whole k_1, ..., k_5 of sum 0, |k_i| <= (m - 1)/2 and |k_i + k_j| <= (m - 1)/2;')
    say('    counting those vectors up to order gives the same numbers 1, 2, 6, 14, 31, 54, 98: tested for every line above)')
    assert all(len(v) == 1 for v in per_m.values())
    for name, b in TURNS[:3]:
        m, rows = first_sm[b]
        say('   the least m at which a field with fifteen equal hands leaves S(U(3) x U(2)), the cube turned by %s: m = %d, axis %d, phases %s'
            % (name, m, m * LEAST[b], '; '.join(' '.join(r) for r in rows)))
        assert m == 13
    say('')

    say('6. THE CENTRE of SU(5), g = e(k/5): the least axis on which it goes over, and the hands there')
    for name, b in TURNS[:3]:
        n = next(n for n in range(LEAST[b], 400, 2 * LEAST[b]) if (2 * n) % 5 == 0)
        for k in (1, 2):
            c = (Q(k, 5),) * 5
            assert all(closes(Q(1, 4) - p, b, n) for p in c) and not any(closes(Q(1, 4) - p, b, LEAST[b]) for p in c)
            fb, ten, one = hands_of(c, b)
            say('   the cube turned by %-9s: e(%d/5) goes over from the axis %2d on; there five-bar %s, ten %s, one %s'
                % (name, k, n, ''.join(sym(x) for x in fb), ''.join(sym(x) for x in ten), sym(one)))
    text = '\n'.join(out) + '\n'
    (HERE / 'closing_and_fields_out.txt').write_text(text)
    sys.stdout.write(text)


if __name__ == '__main__':
    main()
