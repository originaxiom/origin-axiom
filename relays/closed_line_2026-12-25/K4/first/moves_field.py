"""K4, first computation, item 3 of card M101: the moves' own action on the five as the field along the run.
Exact, in the field Q(e(1/120)) (python-flint, cyc120.py); no data. Writes moves_field_out.txt beside itself.

The five is the space of functions on Z/5. The add L acts by the Weil representation (the diagonal matrix
e(3 c x^2 / 5), the character of x^2 / 2), the swap P by a matrix V with
V W(L) V^-1 = W(R), V V = 1 and determinant one (B2056, section 1): V = -F on the even functions and +-i F on the odd
ones, F the Fourier transform with the character x y -> e(2 c x y / 5). The four variants (the character c = 1 or 2,
the factor +i or -i on the odd functions) are all run.
On an odd run the field is g = W(run), the product of the letters' matrices in the order of the run's lift U.

Run:  python3 moves_field.py
"""
import pathlib
import sys
from collections import Counter, deque
from fractions import Fraction as Q
from itertools import product

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from cyc120 import (ZERO, ONE, I, SQRT2, SQRT5, z, const, red, inv, key, mmul, mscale, madd, meye, mdagger, mtrace, mkey,
                    mdet, morder, eigenphases)
from k4core import HALF, QUARTER, PAIRS, closes, twice_hand, sign_string, fmt

OUT = []


def say(s=''):
    OUT.append(s.rstrip())


# ---- the common point and the moves' lifts ----------------------------------------------------------------------
qi = [[I, ZERO], [ZERO, red(-I)]]
qj = [[ZERO, ONE], [const(-1), ZERO]]
qk = mmul(qi, qj)
RT2 = inv(SQRT2)
uL = mscale(RT2, madd(meye(2), mscale(const(-1), qi)))        # (1 - i) / sqrt 2
uP = mscale(RT2, madd(qi, qj))                                # (i + j) / sqrt 2


def conj_by(u, x):
    return mmul(mmul(u, x), mdagger(u))                       # u x u^-1 for a unit quaternion


assert mkey(mmul(qi, qi)) == mkey(mscale(const(-1), meye(2))) and mkey(mmul(qi, qj)) == mkey(mscale(const(-1), mmul(qj, qi)))
assert mkey(conj_by(uL, qi)) == mkey(qi) and mkey(conj_by(uL, qj)) == mkey(mmul(qj, qi))
assert mkey(conj_by(uP, qi)) == mkey(qj) and mkey(conj_by(uP, qj)) == mkey(qi)

# words of the free group: 1 = a, -1 = a^-1, 2 = b, -2 = b^-1
SUBST = {'L': {1: (1,), -1: (-1,), 2: (2, 1), -2: (-1, -2)}, 'P': {1: (2,), -1: (-2,), 2: (1,), -2: (-1,)}}
LETTER = {1: qi, -1: mdagger(qi), 2: qj, -2: mdagger(qj)}


def reduce_word(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def psi_of(run_LP):
    x, y = (1,), (2,)
    for c in run_LP:
        x = reduce_word(sum((SUBST[c][t] for t in x), ()))
        y = reduce_word(sum((SUBST[c][t] for t in y), ()))
    return x, y


def rho(word):
    M = meye(2)
    for t in word:
        M = mmul(M, LETTER[t])
    return M


def expand(run_LF):
    return ''.join('LP' if c == 'F' else 'L' for c in run_LF)


def lift(run_LP, last_letter_leftmost=True):
    U = meye(2)
    for c in run_LP:
        u = uL if c == 'L' else uP
        U = mmul(u, U) if last_letter_leftmost else mmul(U, u)
    return U


def necklaces(n):
    """cyclic words of length n in L and F with an odd number of F, one from each class of rotations"""
    seen, out = set(), []
    for w in product('LF', repeat=n):
        if w.count('F') % 2 == 0:
            continue
        c = max(w[i:] + w[:i] for i in range(n))
        if c not in seen:
            seen.add(c)
            out.append(''.join(c))
    return out


RUNS = [w for n in range(1, 9) for w in necklaces(n)]

TURN_OF_TRACE = {key(const(2)): Q(0), key(SQRT2): Q(1, 8), key(ONE): Q(1, 6), key(ZERO): Q(1, 4),
                 key(const(-1)): Q(1, 3), key(red(-SQRT2)): Q(3, 8), key(const(-2)): Q(1, 2)}
TURN_NAME = {Q(0): 'none', Q(1, 8): 'a quarter', Q(1, 6): 'a third', Q(1, 4): 'a half'}
LEAST = {Q(0): 1, Q(1, 8): 2, Q(1, 6): 3, Q(1, 4): None}


def turn(U):
    b = TURN_OF_TRACE[key(mtrace(U))]
    return b, min(b, HALF - b)


say('K4 first computation. The moves\' own action on the five as the field along an odd run.')
say()
say('1. THE LIFTS AND THE ORDER OF THE PRODUCT')
say('   u_L = (1 - i)/sqrt 2 and u_P = (i + j)/sqrt 2 carry the common point a -> i, b -> j as the moves do:')
say('   u_L i u_L^-1 = i, u_L j u_L^-1 = j i; u_P i u_P^-1 = j, u_P j u_P^-1 = i  (computed).')
good = {True: 0, False: 0}
for w in RUNS:
    x, y = psi_of(expand(w))
    for order_flag in (True, False):
        U = lift(expand(w), order_flag)
        if mkey(conj_by(U, qi)) == mkey(rho(x)) and mkey(conj_by(U, qj)) == mkey(rho(y)):
            good[order_flag] += 1
say('   odd runs of up to 8 adds, up to rotation: %d (by size: %s)' % (len(RUNS), [len(necklaces(n)) for n in range(1, 9)]))
say('   U rho(x) U^-1 = rho(psi(x)) for x = a, b holds on %d of them with U = u(last letter) .. u(first letter),' % good[True])
say('   and on %d of them with the opposite order. The first order is used.' % good[False])
assert good[True] == len(RUNS)
Utick = lift('LP')
say('   the tick: psi(a) = %s, psi(b) = %s (1 = a, 2 = b); trace of U = %s' % (psi_of('LP')[0], psi_of('LP')[1], mtrace(Utick)))
say()


# ---- the Weil representation ------------------------------------------------------------------------------------
def weil(c, beta_sign):
    psi = lambda t: z(24 * ((c * t) % 5))                     # e(c t / 5)
    WL = [[psi(3 * x * x) if x == y else ZERO for y in range(5)] for x in range(5)]      # the character of x^2 / 2, with 1/2 = 3 modulo 5
    r5 = inv(SQRT5)
    F = [[red(r5 * psi(2 * x * y)) for y in range(5)] for x in range(5)]
    Pi = [[ONE if (x + y) % 5 == 0 else ZERO for y in range(5)] for x in range(5)]       # f(x) -> f(-x): the count's own sign
    assert mkey(mmul(F, F)) == mkey(Pi)
    Pe = mscale(const(1, 2), madd(meye(5), Pi))
    Po = mscale(const(1, 2), madd(meye(5), mscale(const(-1), Pi)))
    alpha = red(const(-1) * mdet(F))                          # determinant one fixes the factor on the even functions
    beta = red(const(beta_sign) * I)
    WP = madd(mscale(alpha, mmul(F, Pe)), mscale(beta, mmul(F, Po)))
    return WL, WP, Pi, Pe, Po, alpha


AL = ((1, 1), (0, 1))
AP = ((0, 1), (1, 0))


def m2(A, B, p):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % p for j in range(2)) for i in range(2))


def close_under(gens, e):
    """the group generated: a list of elements, an index by key, and the table of left multiplication by each generator"""
    elems, index = [e], {mkey(e): 0}
    todo = deque([0])
    table = [[] for _ in gens]
    rows = {}
    while todo:
        i = todo.popleft()
        row = []
        for g in gens:
            n = mmul(g, elems[i])
            kk = mkey(n)
            if kk not in index:
                index[kk] = len(elems)
                elems.append(n)
                todo.append(index[kk])
            row.append(index[kk])
        rows[i] = row
    for i in range(len(elems)):
        for t, r in zip(table, rows[i]):
            t.append(r)
    return elems, index, table


Uel, Uidx, Utab = close_under([uL, uP], meye(2))
assert len(Uel) == 48
Uturn = [turn(U) for U in Uel]
UNIT = {(1, 0): qj, (0, 1): qi, (1, 1): qk}      # the unit that turns the common point into the one with the sign of that parity


def hands_of(theta, b):
    """twice the hand of each of the sixteen states (five-bar, ten, one) for the phases theta and the lift's own angle b"""
    ws = [(-x) % 1 for x in theta] + [(theta[i] + theta[j]) % 1 for i, j in PAIRS] + [Q(0)]
    return [twice_hand(w, b) for w in ws]


def hand_text(h2):
    return ''.join('w' if h % 2 else {-1: '-', 0: '0', 1: '+'}[h // 2] for h in h2)


say('2. THE ACTION ON THE FIVE')
VARIANTS = [(1, 1), (1, -1), (2, 1), (2, -1)]
tables = {}
runrows = {}
for c, bs in VARIANTS:
    WL, WP, Pi, Pe, Po, alpha = weil(c, bs)
    WR = mmul(mmul(WP, WL), WP)
    WRi = mdagger(WR)
    lhs = mmul(mmul(WL, WRi), WL)
    rhs = mmul(mmul(WRi, WL), WRi)
    checks = [mkey(mmul(WP, WP)) == mkey(meye(5)), key(mdet(WP)) == key(ONE), key(mdet(WL)) == key(ONE),
              mkey(mmul(WP, mdagger(WP))) == mkey(meye(5)), mkey(lhs) == mkey(rhs), mkey(mmul(lhs, lhs)) == mkey(Pi),
              morder(WL) == 5, mkey(mmul(WP, Pi)) == mkey(mmul(Pi, WP))]
    Wel, Widx, Wtab = close_under([WL, WP], meye(5))
    # pairs (U, W) with the matrix modulo 5 and modulo 2, by the tables
    start = (0, 0)
    info = {start: (((1, 0), (0, 1)), ((1, 0), (0, 1)))}
    todo = deque([start])
    function = True
    while todo:
        iu, iw = todo.popleft()
        A5, A2 = info[(iu, iw)]
        for g, (a, _) in enumerate(((AL, None), (AP, None))):
            n = (Utab[g][iu], Wtab[g][iw])
            v = (m2(a, A5, 5), m2(a, A2, 2))
            if n not in info:
                info[n] = v
                todo.append(n)
            elif info[n] != v:
                function = False
    byA = {}
    for (iu, iw), (A5, A2) in info.items():
        byA.setdefault(A5, set()).add(iw)
    odd = [(p, v) for p, v in info.items() if (v[0][0][0] * v[0][1][1] - v[0][0][1] * v[0][1][0]) % 5 == 4]
    say('   character e(%d x y / 5), factor %si on the odd functions (factor on the even ones: %s):' % (c, '+' if bs > 0 else '-', alpha))
    say('     V V = 1, det V = 1, det W(L) = 1, V unitary, L R^-1 L = R^-1 L R^-1, its square is the count\'s own sign, W(L)^5 = 1,')
    say('     V commutes with the count\'s own sign: %s' % all(checks))
    say('     the group the two matrices generate has %d elements; pairs (lift, action): %d, with an odd number of swaps: %d' % (len(Wel), len(info), len(odd)))
    say('     the matrix modulo 5 and modulo 2 is a function of the pair: %s; the action is a function of the matrix modulo 5 and back: %s' % (
        function, len(byA) == 240 and all(len(v) == 1 for v in byA.values())))
    assert all(checks) and function and len(Wel) == 240 and len(info) == 11520 and len(odd) == 5760
    # the phases of each odd action, on the three (even functions) and on the two (odd functions)
    ph = {}
    for iw in {p[1] for p, _ in odd}:
        m, th = eigenphases(Wel[iw])
        _, th3 = eigenphases(Wel[iw], Pe)
        _, th2 = eigenphases(Wel[iw], Po)
        assert len(th3) == 3 and len(th2) == 2 and sorted(th3 + th2) == sorted(th) and sum(th) % 1 == 0
        ph[iw] = (m, th3, th2)
    structure = all(HALF in th3 and sum(th3) % 1 == HALF and sum(th2) % 1 == HALF for m, th3, th2 in ph.values())
    types = Counter((m, fmt(th3), fmt(th2)) for m, th3, th2 in ph.values())
    scalar = {iw for (iu, iw), (A5, A2) in odd if A5 in (((2, 0), (0, 2)), ((3, 0), (0, 3)))}
    order4 = {iw for iw, v in ph.items() if v[0] == 4}
    say('     on every odd action: 1/2 is a phase on the three, the other two add to 0, and the two phases on the two add to 1/2: %s' % structure)
    assert structure and len(ph) == 120
    say('     the 120 odd actions by order and phases (on the three ; on the two): ' + ', '.join(
        '%d: %s ; %s (%d)' % (m, a, b_, n_) for (m, a, b_), n_ in sorted(types.items())))
    say('     the actions of order 4 are those of the matrices 2 and 3 times the identity: %s' % (scalar == order4))
    stat = Counter()
    kept_stat = Counter()
    centre_stat = Counter()
    never_balanced = True
    opposite = 0
    with_hand = 0
    for (iu, iw), (A5, A2) in odd:
        b, bb = Uturn[iu]
        m, th3, th2 = ph[iw]
        theta = th3 + th2
        n0 = LEAST[bb]
        tr = (A5[0][0] + A5[1][1]) % 5
        kept = [chi for chi in UNIT if tuple((chi[0] * A2[0][j] + chi[1] * A2[1][j]) % 2 for j in range(2)) == chi]
        signs = ''.join(sorted('+' if mkey(conj_by(Uel[iu], UNIT[chi])) == mkey(UNIT[chi]) else '-' for chi in kept))
        kept_stat[(TURN_NAME[bb], len(kept), signs)] += 1
        if n0 is None:
            stat[(TURN_NAME[bb], m, 'no hand', '')] += 1
            continue
        with_hand += 1
        mult = next((mm for mm in range(1, 16, 2) if (2 * n0 * mm) % m == 0), None)
        if mult is not None:
            n = n0 * mult
            assert all(closes(QUARTER + w, b, n) for w in [(-x) % 1 for x in theta] + [(theta[i] + theta[j]) % 1 for i, j in PAIRS] + [Q(0)])
        h2 = hands_of(theta, b)
        if len(set(h2[:15])) == 1:
            never_balanced = False
        # the five-bar's state of weight 1/2 and the ten's state of weight 0
        assert HALF in [(-x) % 1 for x in theta] and Q(0) in [(theta[i] + theta[j]) % 1 for i, j in PAIRS]
        if twice_hand(HALF, b) == -twice_hand(Q(0), b) != 0:
            opposite += 1
        stat[(TURN_NAME[bb], m, 'at axis %d' % (n0 * mult) if mult else 'at no axis', 'trace of the matrix mod 5: %s' % tr)] += 1
        # beside the card: g times an element e(kappa/5) of the centre
        for kappa in range(1, 5):
            shifted = tuple((x + Q(kappa, 5)) % 1 for x in theta)
            hs = set(hands_of(shifted, b)[:15])
            if len(hs) == 1:
                centre_stat[(TURN_NAME[bb], 'all fifteen 0' if hs == {0} else 'all fifteen of one hand', m, fmt(sorted(shifted)))] += 1
    tables[(c, bs)] = (stat, kept_stat, never_balanced, opposite, with_hand, centre_stat)
    # the runs
    rr = []
    for w in RUNS:
        iu, iw = 0, 0
        A5 = ((1, 0), (0, 1))
        for ch in expand(w):
            g = 0 if ch == 'L' else 1
            iu, iw = Utab[g][iu], Wtab[g][iw]
            A5 = m2(AL if ch == 'L' else AP, A5, 5)
        assert mkey(Uel[iu]) == mkey(lift(expand(w)))
        b, bb = Uturn[iu]
        m, th3, th2 = ph[iw]
        n0 = LEAST[bb]
        mult = None if n0 is None else next((mm for mm in range(1, 16, 2) if (2 * n0 * mm) % m == 0), None)
        h2 = hands_of(th3 + th2, b)
        rr.append((w, TURN_NAME[bb], n0, (A5[0][0] + A5[1][1]) % 5, m, th3, th2, None if mult is None else n0 * mult, hand_text(h2)))
    runrows[(c, bs)] = rr
say()

ref = tables[VARIANTS[0]]
say('3. EVERY ODD RUN AT ONCE: THE 5760 PAIRS (THE LIFT U, THE ACTION g) WITH AN ODD NUMBER OF SWAPS')
say('   the same table for the four variants: %s' % all(tables[v][0] == ref[0] and tables[v][1] == ref[1] for v in VARIANTS))
say('   turn of the cube | order of g | g goes over (g^(2n) = 1, n an odd multiple of the least axis) | pairs')
for k in sorted(ref[0], key=lambda t: (['none', 'a quarter', 'a third', 'a half'].index(t[0]), t[1], t[3])):
    say('   %-9s | %2d | %-11s | %-28s | %4d' % (k[0], k[1], k[2], k[3], ref[0][k]))
tot = Counter()
for k, v in ref[0].items():
    tot[(k[0], k[2])] += v
say('   by turn: ' + '; '.join('%s, %s: %d' % (a, b, tot[(a, b)]) for a, b in sorted(tot, key=lambda t: (['none', 'a quarter', 'a third', 'a half'].index(t[0]), t[1]))))
say('   the fifteen hands are all equal on some pair, in some variant: %s' % (not all(tables[v][2] for v in VARIANTS)))
say('   pairs with a hand: %d; on %d of them the five-bar\'s state of weight 1/2 and the ten\'s state of weight 0 have' % (ref[4], ref[3]))
say('   opposite hands, neither 0. So the moves\' own field is balanced on no odd run.')
say()
say('   parities of the counts that the run keeps, and whether U commutes (+) or anticommutes (-) with the parity\'s unit:')
for k in sorted(ref[1], key=lambda t: (['none', 'a quarter', 'a third', 'a half'].index(t[0]), t[1], t[2])):
    say('   turn %-9s keeps %d %-4s  pairs %4d' % (k[0], k[1], k[2], ref[1][k]))
say()

say('   beside the card: were the add allowed a factor from SU(5)\'s centre (its own relation then holds only up to the centre),')
say('   g would be multiplied by e(kappa/5), kappa = 1 .. 4. Pairs (with kappa) on which all fifteen hands are then equal:')
cs = ref[5]
for k in sorted(cs):
    say('   turn %-9s %-24s order of g %2d, phases after the factor %-24s pairs %d' % (k[0], k[1], k[2], k[3], cs[k]))
say('   the same in the four variants: %s; with a hand: %d' % (all(tables[v][5] == cs for v in VARIANTS), sum(v for k, v in cs.items() if k[1] != 'all fifteen 0')))
say()
say('4. THE ODD RUNS OF UP TO 8 ADDS (character 1, factor +i)')
say('   run in L and F (F = L P), read from the left; the same in L and P | turn | least axis | trace of the run\'s matrix mod 5 | order of g |')
say('   phases on the three ; on the two | g goes over at axis |')
say('   hands of five-bar, ten, one at the phase 1/4 + weight with the run\'s own lift (w: on a wall)')
for w, tname, n0, tr, m, th3, th2, ax, ht in runrows[VARIANTS[0]]:
    say('   %-8s %-30s | %-9s | %-4s | %d | %2d | %-14s ; %-11s | %-4s | %s %s %s' % (
        w, ' '.join(expand(w)), tname, n0 if n0 else '-', tr, m, fmt(th3), fmt(th2), ax if ax else 'none', ht[:5], ht[5:15], ht[15]))
same = all([(r[0], r[1], r[2], r[3], r[4], r[7]) for r in runrows[v]] == [(r[0], r[1], r[2], r[3], r[4], r[7]) for r in runrows[VARIANTS[0]]] for v in VARIANTS)
say('   the columns run, turn, least axis, trace, order and axis are the same in the four variants: %s' % same)
rr = runrows[VARIANTS[0]]
have = [r for r in rr if r[2]]
say('   of %d runs, %d have a hand; the moves\' field goes over at the least axis on %d of them, at a larger axis on %d, at none on %d'
    % (len(rr), len(have), sum(1 for r in have if r[7] == r[2]), sum(1 for r in have if r[7] and r[7] != r[2]), sum(1 for r in have if not r[7])))

(HERE / 'moves_field_out.txt').write_text('\n'.join(OUT) + '\n')
print('\n'.join(OUT))
