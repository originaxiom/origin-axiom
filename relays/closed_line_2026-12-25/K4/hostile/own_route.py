"""K4, the hostile reader's own computation, written before the two folders were opened. Exact; no data.
What it computes, each by a route chosen without knowledge of the two computations it is later compared with:
 1. the lifts of the moves as integer quaternions, the order of the product, the turn of the cube and the axes on which the still state closes, from U itself and not from b;
 2. the fields that go over, by trying every phase on a grid three times finer than 1/2n against the condition of two_closings.py, weight by weight;
 3. the lists at the least axes, the hands by B2053's rule and again by the count at the two special points (B2064, section 3);
 4. the anomaly, cubic and linear, as polynomials on the four commuting charges, and all 3^15 choices of fifteen hands;
 5. larger axes: how many classes, and which are balanced;
 6. the moves' own action on the five, built in the field of 60th roots of one and tested as a representation, on all 120 odd matrices modulo 5 and on the runs of up to 10 adds;
 7. a sign of type 3 + 2 on the fibre.
Prints exact integers and fractions only. Writes own_route_out.txt beside itself."""
import itertools, pathlib, sys
from fractions import Fraction as Q
from math import comb, gcd
import numpy as np
import mpmath as mp
from flint import fmpq_poly, fmpq

HERE = pathlib.Path(__file__).resolve().parent
LINES = []
LOUD = __name__ == '__main__'                     # after_reading.py imports this file for its functions and tables
def say(s=''):
    LINES.append(s)
    if LOUD: print(s)
BAD = []
def must(ok, what):
    if not ok: BAD.append(what)
    return ok

half = Q(1, 2)
def sg(x): x = x % 1; return 0 if x in (0, half) else (1 if x < half else -1)
def S(t, b): return sg(t + b) + sg(t - b)
def closes(t, b, n): return all((n * (2*t + 2*b*s)) % 1 == half for s in (1, -1))      # two_closings.py, word for word
def hand(w, b): return Q(-S(Q(1, 4) + w, b), 2)                                              # net hand -S/2 at the phase 1/4 + w
TURNS = [('none', Q(0), 1), ('a quarter', Q(1, 8), 2), ('a third', Q(1, 6), 3)]
def fr(x): return str(Q(x) % 1)

# ---------------------------------------------------------------- 1. quaternions, the order of the product, the turn, the axes
def qmul(p, q):
    a, b, c, d = p; e, f, g, h = q
    return (a*e - b*f - c*g - d*h, a*f + b*e + c*h - d*g, a*g - b*h + c*e + d*f, a*h + b*g - c*f + d*e)
ONE, QI, QJ = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0)
WL, WP = (1, -1, 0, 0), (0, 1, 1, 0)                 # 1 - i and i + j, each of norm 2: the lifts of L and P up to the factor sqrt 2
def red(w):
    o = []
    for x in w:
        if o and o[-1] == -x: o.pop()
        else: o.append(x)
    return tuple(o)
def inv(w): return tuple(-x for x in reversed(w))
SUB = {'L': {1: (1,), 2: (2, 1)}, 'P': {1: (2,), 2: (1,)}}
def subst(c, w):
    o = []
    for x in w: o.extend(SUB[c][x] if x > 0 else inv(SUB[c][-x]))
    return red(o)
def psi(run):
    x, y = (1,), (2,)
    for c in run: x, y = subst(c, x), subst(c, y)
    return x, y
def rho(w):
    q = ONE
    for x in w:
        g = QI if abs(x) == 1 else QJ
        if x < 0: g = (g[0], -g[1], -g[2], -g[3])
        q = qmul(q, g)
    return q
def lift(run, last_leftmost=True):
    W = ONE
    for c in run: W = qmul(WL if c == 'L' else WP, W) if last_leftmost else qmul(W, WL if c == 'L' else WP)
    return W
def qpow(W, m):
    R = ONE
    for _ in range(m): R = qmul(R, W)
    return R
def runs(max_size):
    for size in range(1, max_size + 1):
        for bits in itertools.product('LF', repeat=size):
            if bits.count('F') % 2: yield ''.join(bits), ''.join('LP' if c == 'F' else 'L' for c in bits)
def turn(run):
    W = lift(run); k = len(run); v = Q(4 * W[0] * W[0], 2**k)
    return {4: 'none', 2: 'a quarter', 1: 'a third', 0: 'a half'}[v]
RUNS10 = list(runs(10))
order_ok = {True: 0, False: 0}
for name, r in RUNS10[:600]:
    x, y = psi(r)
    for flag in (True, False):
        W = lift(r, flag)
        order_ok[flag] += all(qmul(W, rho((g,))) == qmul(rho(im), W) for g, im in ((1, x), (2, y)))
must(order_ok[True] == 600, 'lift order')
say('1. THE LIFTS. L lifts to 1 - i and P to i + j (each over sqrt 2). U rho(x) = rho(psi(x)) U for x = a, b on the first 600 odd runs:')
say('   with the last letter leftmost: %d of 600; with the first letter leftmost: %d of 600.' % (order_ok[True], order_ok[False]))
x, y = psi('LP'); must((x, y) == ((2,), (1, 2)), 'tick')
say('   the tick: psi(a) = b, psi(b) = a b: %s' % ((x, y) == ((2,), (1, 2))))
axes = {}
for name, r in RUNS10:
    W = lift(r); k = len(r); tn = turn(r)
    good = tuple(n for n in range(1, 31) if qpow(W, 2*n) == ((-1)**(n + 1) * 2**(k*n), 0, 0, 0))        # (i U)^(2n) = -1
    axes.setdefault(tn, set()).add(good)
say('   odd runs of up to 10 adds: %d words. The axes n <= 30 with (i U)^(2n) = -1, computed from U itself, by the turn of the cube:' % len(RUNS10))
for tn in ('none', 'a quarter', 'a third', 'a half'):
    v = axes.get(tn, set()); must(len(v) == 1, 'axes ' + tn); a = sorted(v)[0]
    say('   %-9s: %d words, one answer for all of them: %s' % (tn, sum(turn(r) == tn for _, r in RUNS10), (list(a[:5]) + ['...']) if a else 'none'))
    exp = {'none': 1, 'a quarter': 2, 'a third': 3}.get(tn)
    must(a == (tuple(n for n in range(1, 31) if n % exp == 0 and (n // exp) % 2) if exp else ()), 'axes formula ' + tn)
say('   so: the odd multiples of 1, 2, 3; and none on a half turn. The same as closes(1/4, b, n) of two_closings.py: %s' % all(
    [n for n in range(1, 31) if closes(Q(1, 4), b, n)] == [n for n in range(1, 31) if n % n0 == 0 and (n // n0) % 2] for _, b, n0 in TURNS))

# ---------------------------------------------------------------- 2. which fields go over: a grid three times finer than 1/2n
def weights(ph):
    return [('5bar', -p) for p in ph] + [('10', ph[i] + ph[j]) for i in range(5) for j in range(i + 1, 5)]
def grid_closing(b, n, with_one=True, fine=3):
    D = 2 * n * fine * 4
    single = [k for k in range(D) if closes(Q(1, 4) - Q(k, D), b, n)]                       # the five-bar asks this of each phase alone
    found = set()
    for ks in itertools.combinations_with_replacement(single, 5):
        if sum(ks) % D: continue
        ph = [Q(k, D) for k in ks]
        if all(closes(Q(1, 4) + w, b, n) for _, w in weights(ph)) and (not with_one or closes(Q(1, 4), b, n)): found.add(tuple(sorted(p % 1 for p in ph)))
    return found
def classes(N):
    return [ks for ks in itertools.combinations_with_replacement(range(N), 5) if sum(ks) % N == 0]
def burnside(N): return sum(comb(N // d + 5 // d - 1, 5 // d) * sum(1 for k in range(1, d + 1) if gcd(k, d) == 1) for d in (1, 5) if N % d == 0) // N
say('')
say('2. WHICH FIELDS GO OVER. Phases of g on a grid of step 1/(24 n); every weight of the one, the five-bar and the ten tried with closes(1/4 + weight, b, n).')
for tn, b, n0 in TURNS:
    for n in (n0, 3*n0):
        got = grid_closing(b, n); want = {tuple(sorted(Q(k, 2*n) for k in ks)) for ks in classes(2*n)}
        must(got == want, 'grid %s %d' % (tn, n))
        say('   turn %-9s axis %d: %4d classes go over; they are exactly the g with g^(2n) = 1: %s; count by the orbit formula: %d' % (tn, n, len(got), got == want, burnside(2*n)))
    for n in sorted({n0 + 1, 2*n0, 4*n0}):
        got = grid_closing(b, n, with_one=False); must(not got, 'empty %s %d' % (tn, n))
        say('   turn %-9s axis %d (the still state does not close): fields under which the fifteen charged states alone would close: %d' % (tn, n, len(got)))
got = grid_closing(Q(1, 4), 1, with_one=False) | grid_closing(Q(1, 4), 2, with_one=False) | grid_closing(Q(1, 4), 3, with_one=False); must(not got, 'half')
say('   a half turn, axes 1, 2, 3: %d' % len(got))
say('   the conjugates (weights negated, the quarter 3/4) ask the same: %s' % all(closes(Q(3, 4) - w, b, n) == closes(Q(1, 4) + w, b, n) for _, b, n0 in TURNS for n in (n0, 3*n0) for w in [Q(k, 24*n) for k in range(24*n)]))

# ---------------------------------------------------------------- 3. the lists, the hands twice
mp.mp.dps = 40
def special_points(t, b, n):
    """B2064 section 3: (2/n) sum over odd m < 2n of tr(M^m) / |det(1 - dT^m)|, M = e(t) sigma e(-sigma/4n) x diag(e(b), e(-b)); equals S/2 when the state closes."""
    e = lambda x: mp.e ** (2j * mp.pi * mp.mpf(x.numerator) / x.denominator)
    spin = [e(t) * e(Q(-1, 4*n)), -e(t) * e(Q(1, 4*n))]; eig = [s * u for s in spin for u in (e(b), e(-b))]
    tot = 0
    for m in range(1, 2*n, 2):
        a = m * mp.pi / n; tot += sum(v**m for v in eig) / abs((2 - 2*mp.cos(a)) * 2)
    val = 2 * tot / n; r = int(mp.nint(val.real)); assert abs(val - r) < mp.mpf(10)**-25, (t, b, n)
    return Q(r)
def order(ks, N): return N // gcd(N, gcd(*ks)) if any(ks) else 1
def commutant(ks):
    m = sorted((ks.count(k) for k in set(ks)), reverse=True)
    return 'S(' + ' x '.join('U(%d)' % k for k in m) + ')' if len(m) > 1 else 'SU(5)', sum(k*k for k in m) - 1
say('')
say('3. THE LISTS AT THE LEAST AXES. A class is five phases of g; hands are those of the five-bar (-phi_i, in the order given) and of the ten (phi_i + phi_j, i < j, in dictionary order); the neutral state has -1 for every g.')
BAL = {}
for tn, b, n0 in TURNS:
    N = 2 * n0; cl = classes(N); by_order = {}; twice = 0; total = 0
    say('   --- turn %s, b = %s, axis %d: %d classes with g^%d = 1' % (tn, b, n0, len(cl), N))
    for ks in cl:
        ph = [Q(k, N) for k in ks]; hs = [hand(w, b) for _, w in weights(ph)]
        for (_, w), h in zip(weights(ph), hs):
            total += 1; twice += special_points(Q(1, 4) + w, b, n0) == -h                 # the special points give S/2; the hand is -S/2
        by_order.setdefault(order(ks, N), []).append(ks); equal = len(set(hs)) == 1
        if equal: BAL.setdefault(tn, []).append((ks, hs[0]))
        gname, dim = commutant(ks)
        say('   %-28s order %d  %-26s dim %2d  5bar %s  10 %s%s' % (' '.join(fr(p) for p in ph), order(ks, N), gname, dim, ''.join('+0-'[1 - int(h)] for h in hs[:5]), ''.join('+0-'[1 - int(h)] for h in hs[5:]), '   ALL FIFTEEN EQUAL' if equal else ''))
    must(twice == total, 'special points ' + tn)
    say('   classes by order: %s. Hands by the count at the two special points equal to -S/2 on %d of %d states. Neutral state: %s.' % ({o: len(v) for o, v in sorted(by_order.items())}, twice, total, hand(Q(0), b)))
    say('   all fifteen charged hands equal: %s' % [(' '.join(fr(Q(k, N)) for k in ks), str(h)) for ks, h in BAL.get(tn, [])])
    must([ks for ks, h in BAL.get(tn, [])] == [(0, 0, 0, 0, 0)], 'balanced ' + tn)
say('   up to conjugation and inversion (g with its inverse) the counts would be: %s' % {N: len({min(ks, tuple(sorted((-k) % N for k in ks))) for ks in classes(N)}) for N in (2, 4, 6)})

# ---------------------------------------------------------------- 4. the anomaly
W15 = [tuple(-int(k == i) for k in range(5)) for i in range(5)] + [tuple(int(k in c) for k in range(5)) for c in itertools.combinations(range(5), 2)]
def lin(w): return [w[i] - w[4] for i in range(4)]                                           # w on q1..q4, q5 = -(q1 + .. + q4)
MONO3 = list(itertools.combinations_with_replacement(range(4), 3))
def cubic_row(w):
    v = lin(w); row = []
    for mono in MONO3:
        c = 0
        for perm in set(itertools.permutations(mono)): c += v[perm[0]] * v[perm[1]] * v[perm[2]]
        row.append(c)
    return row
A3 = np.array([cubic_row(w) for w in W15], dtype=np.int64); A1 = np.array([lin(w) for w in W15], dtype=np.int64)
def rank_Q(M):
    M = [[Q(int(x)) for x in r] for r in M]; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c]: f = M[i][c] / M[r][c]; M[i] = [x - f*y for x, y in zip(M[i], M[r])]
        r += 1
    return r
r3 = rank_Q(A3.T.tolist()); must(r3 == 14, 'rank')
say('')
say('4. THE ANOMALY. Fifteen weights; the cubic form sum of hand x (weight . q)^3 on q1 + .. + q5 = 0 has %d coefficients, the linear form 4.' % len(MONO3))
say('   rank of the cubic conditions on fifteen real hands: %d of 15, so one line of solutions; all hands 1 solves them: %s; and then the linear form is 0 too: %s' % (r3, not (np.ones(15, dtype=np.int64) @ A3).any(), not (np.ones(15, dtype=np.int64) @ A1).any()))
zero3 = zero_both = zero1 = 0; found = []
pw = 3 ** np.arange(15, dtype=np.int64)
for start in range(0, 3**15, 3**13):
    idx = np.arange(start, min(start + 3**13, 3**15), dtype=np.int64)
    H = ((idx[:, None] // pw[None, :]) % 3 - 1).astype(np.int64)
    z3 = ~(H @ A3).any(axis=1); z1 = ~(H @ A1).any(axis=1)
    zero3 += int(z3.sum()); zero1 += int(z1.sum()); zero_both += int((z3 & z1).sum())
    for row in H[z3]: found.append(tuple(int(v) for v in row))
must(zero3 == 3 and sorted(found) == [tuple([v]*15) for v in (-1, 0, 1)], 'exhaustive')
say('   all 3^15 = %d choices of fifteen hands in {-1, 0, +1}: the cubic form vanishes for %d, the linear form for %d, both for %d.' % (3**15, zero3, zero1, zero_both))
say('   the %d with no cubic anomaly are: all -1, all 0, all +1: %s' % (zero3, sorted(found) == [tuple([v]*15) for v in (-1, 0, 1)]))
for tn, b, n0 in TURNS:
    N = 2 * n0; free = []
    for ks in classes(N):
        ph = [Q(k, N) for k in ks]; hs = np.array([int(hand(w, b)) for _, w in weights(ph)], dtype=np.int64)
        if not (hs @ A3).any(): free.append((ks, not (hs @ A1).any()))
    must(free == [((0, 0, 0, 0, 0), True)], 'anomaly list ' + tn)
    say('   turn %-9s axis %d: classes whose hands have no cubic anomaly: %d of %d, namely %s (linear form 0 there: %s)' % (tn, n0, len(free), len(classes(N)), [' '.join(fr(Q(k, N)) for k in ks) for ks, _ in free], [x for _, x in free]))

# ---------------------------------------------------------------- 5. larger axes
def balanced_at(b, n):
    """classes with g^(2n) = 1 whose fifteen charged hands are all equal, by the value of the hand; found with pruning on single phases and pairs"""
    N = 2 * n; res = {}
    for target in (-1, 0, 1):
        single = [k for k in range(N) if hand(-Q(k, N), b) == target]
        pair_ok = {(i, j) for i in single for j in single if hand(Q(i + j, N), b) == target}
        def grow(pref, lo):
            if len(pref) == 5:
                if sum(pref) % N == 0: yield tuple(pref)
                return
            for k in single:
                if k < lo: continue
                if all((p, k) in pair_ok for p in pref): yield from grow(pref + [k], k)
        res[target] = list(grow([], 0))
    return res
say('')
say('5. LARGER AXES (odd multiples m of the least). Classes with g^(2n) = 1; among them those with all fifteen charged hands equal.')
for tn, b, n0 in TURNS:
    for m in (1, 3, 5, 7, 9, 11, 13):
        n = m * n0; N = 2 * n; res = balanced_at(b, n)
        if m <= 3:                                                           # the pruned search against the plain one
            plain = {t: [ks for ks in classes(N) if {hand(w, b) for _, w in weights([Q(k, N) for k in ks])} == {Q(t)}] for t in (-1, 0, 1)}
            must(all(sorted(plain[t]) == sorted(res[t]) for t in (-1, 0, 1)), 'pruned %s %d' % (tn, n))
        say('   turn %-9s axis %3d: %8d classes; all fifteen -1: %3d (the still field among them); all fifteen +1: %d; all fifteen 0: %3d' % (tn, n, burnside(N), len(res[-1]), len(res[1]), len(res[0])))
        if m in (3, 5):
            for ks in res[-1]:
                if any(ks): say('       all -1, not the still field: %-30s group %s' % (' '.join(fr(Q(k, N)) for k in ks), commutant(ks)[0]))
        if m == 3 and res[0]:
            for ks in res[0][:6]: say('       all 0: %-30s group %s' % (' '.join(fr(Q(k, N)) for k in ks), commutant(ks)[0]))
say('   the centre of SU(5), phases k/5 five times: goes over only if 5 divides n. Hands of the five-bar and of the ten there:')
for tn, b, n0 in TURNS:
    say('   turn %-9s axis %2d: %s' % (tn, 5*n0, {('%d/5' % k): (str(hand(-Q(k, 5), b)), str(hand(Q(2*k, 5), b))) for k in range(1, 5)}))

# ---------------------------------------------------------------- 6. the moves' own action on the five, in the field of 60th roots of one
PHI = fmpq_poly([1, 0, 1, 0, 0, 0, -1, 0, -1, 0, -1, 0, 0, 0, 1, 0, 1])                    # the 60th cyclotomic polynomial
def z(k): return fmpq_poly([0]*(k % 60) + [1]) % PHI
ZERO, UNIT = fmpq_poly([0]), fmpq_poly([1])
def mm(A, B): return [[sum((A[i][k] * B[k][j] for k in range(5)), ZERO) % PHI for j in range(5)] for i in range(5)]
def key(A): return tuple(tuple(tuple(str(c) for c in A[i][j].coeffs()) for j in range(5)) for i in range(5))
I5 = [[UNIT if i == j else ZERO for j in range(5)] for i in range(5)]
def mpow(A, m):
    R = I5
    for _ in range(m): R = mm(R, A)
    return R
def trace(A): return sum((A[i][i] for i in range(5)), ZERO) % PHI
def det(A):
    tot = ZERO
    for perm in itertools.permutations(range(5)):
        sgn = 1
        for i in range(5):
            for j in range(i + 1, 5): sgn *= -1 if perm[i] > perm[j] else 1
        term = fmpq_poly([sgn])
        for i in range(5): term = (term * A[i][perm[i]]) % PHI
        tot += term
    return tot % PHI
z5 = lambda k: z(12 * k); im = z(15)
rt5 = (z5(1) - z5(2) - z5(3) + z5(4)) % PHI; must(((rt5 * rt5) % PHI) == fmpq_poly([5]), 'sqrt5')
def scal(c, A): return [[(c * A[i][j]) % PHI for j in range(5)] for i in range(5)]
def m2(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % 5 for j in range(2)) for i in range(2))
TM, SM = ((1, 1), (0, 1)), ((0, 4), (1, 0))                                                   # T = [[1,1],[0,1]], S = [[0,-1],[1,0]] modulo 5
rep = None
for c in (1, 2, 3, 4):
    for sign in (1, -1):
        for gam in (1, -1):
            t = [[z5(c * x * x) if x == y else ZERO for y in range(5)] for x in range(5)]
            s = scal(fmpq_poly([fmpq(gam, 5)]) * rt5, [[z5(sign * x * y) for y in range(5)] for x in range(5)])
            st = mm(s, t)
            if key(mpow(s, 4)) == key(I5) and key(mpow(st, 3)) == key(mm(s, s)) and rep is None: rep = (c, sign, gam, t, s)
must(rep is not None, 'weil relations')
c0, sign0, gam0, tW, sW = rep
# the whole group: pairs (matrix modulo 5, 5 x 5 matrix), grown from the generators; a representation if no matrix modulo 5 ever gets two images
table = {((1, 0), (0, 1)): I5}; frontier = [((1, 0), (0, 1))]; clash = 0
while frontier:
    nxt = []
    for A in frontier:
        for G, g in ((TM, tW), (SM, sW)):
            B = m2(G, A); img = mm(g, table[A])
            if B in table: clash += key(table[B]) != key(img)
            else: table[B] = img; nxt.append(B)
    frontier = nxt
must(len(table) == 120 and clash == 0, 'weil group')
say('')
say('6. THE MOVES\' OWN ACTION ON THE FIVE. Functions on Z/5; T = [[1,1],[0,1]] acts by e(%d x^2 / 5), S = [[0,-1],[1,0]] by (%s/sqrt 5) e(%sx y / 5).' % (c0, '+1' if gam0 == 1 else '-1', '' if sign0 == 1 else '-'))
say('   S^4 = 1 and (S T)^3 = S^2 hold exactly; the group they generate has %d elements, one 5 x 5 matrix to each matrix modulo 5 (clashes: %d): a representation of SL(2, 5).' % (len(table), clash))
MINUS = table[((4, 0), (0, 4))]
must(all(key(mm(MINUS, table[A])) == key(mm(table[A], MINUS)) for A in list(table)[:30]) and key(mm(MINUS, MINUS)) == key(I5), 'minus one')
say('   -1 acts by f(x) -> f(-x): %s; trace %s: +1 on three even functions, -1 on two odd ones.' % (all(MINUS[x][y] == (UNIT if (x + y) % 5 == 0 else ZERO) for x in range(5) for y in range(5)), trace(MINUS)))
EV = scal(fmpq_poly([fmpq(1, 2)]), [[I5[i][j] + MINUS[i][j] for j in range(5)] for i in range(5)]); OD = scal(fmpq_poly([fmpq(1, 2)]), [[I5[i][j] - MINUS[i][j] for j in range(5)] for i in range(5)])
AL, AP = ((1, 1), (0, 1)), ((0, 1), (1, 0)); twoP = ((0, 2), (2, 0)); AR = m2(AP, m2(AL, AP))
def swap_matrix(eps):
    r = table[twoP]; return [[(-(mm(EV, r)[i][j]) + eps * im * mm(OD, r)[i][j]) % PHI for j in range(5)] for i in range(5)]
VL = table[AL]; res6 = {}
for eps in (1, -1):
    VP = swap_matrix(eps)
    okP = key(mm(VP, VP)) == key(I5) and det(VP) == UNIT and key(mm(VP, mm(VL, VP))) == key(table[AR]) and det(VL) == UNIT
    must(okP, 'swap %d' % eps)
    # the group of both: matrices of determinant +-1 modulo 5
    full = {((1, 0), (0, 1)): I5}; frontier = [((1, 0), (0, 1))]; clash2 = 0
    while frontier:
        nxt = []
        for A in frontier:
            for G, g in ((AL, VL), (AP, VP)):
                B = m2(G, A); img = mm(g, full[A])
                if B in full: clash2 += key(full[B]) != key(img)
                else: full[B] = img; nxt.append(B)
        frontier = nxt
    must(len(full) == 240 and clash2 == 0, 'full group %d' % eps)
    res6[eps] = (VP, full, okP, clash2)
say('   the swap: V = -rho(2P) on the even functions and +-i rho(2P) on the odd ones. For both signs: V V = 1, det V = 1, det rho(L) = 1, V rho(L) V = rho(P L P): %s.' % all(v[2] for v in res6.values()))
say('   with the adds it gives one matrix to each of the %d matrices of determinant +-1 modulo 5 (clashes: %d): the moves are carried exactly on the five, in SU(5).' % (len(res6[1][1]), res6[1][3] + res6[-1][3]))
def eigenphases(g):
    """multiplicity of e(k/60) in a matrix whose 60th power is 1: (1/60) sum over j of e(-jk/60) tr(g^j)"""
    trs = []; P = I5
    for j in range(60): trs.append(trace(P)); P = mm(P, g)
    assert key(P) == key(I5)
    out = []
    for k in range(60):
        mlt = sum(((z(-j * k) * trs[j]) % PHI for j in range(60)), ZERO) % PHI
        c = mlt.coeffs(); assert all(x == 0 for x in c[1:]); v = (c[0] if c else fmpq(0)) / 60; assert v.q == 1
        out += [Q(k, 60)] * int(v.p)
    assert len(out) == 5
    return tuple(out)
def mat_order(g, cap=120):
    P = g
    for k in range(1, cap + 1):
        if key(P) == key(I5): return k
        P = mm(P, g)
    return None
def tr2(A): return (A[0][0] + A[1][1]) % 5
def det2(A): return (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % 5
CLASSES = {}
for eps in (1, -1):
    full = res6[eps][1]
    for A, g in full.items():
        if det2(A) != 4: continue
        A2 = m2(A, A); og2 = mat_order(mm(g, g)); must(key(mm(g, g)) == key(table[A2]), 'g g = rho(M M)')
        scalar = A[0][1] == 0 and A[1][0] == 0 and A[0][0] == A[1][1]
        kind = ('trace 0' if tr2(A) == 0 else 'scalar +-2' if scalar else 'trace +-1, not scalar' if tr2(A) in (1, 4) else 'trace +-2')
        ph = eigenphases(g)
        CLASSES.setdefault((eps, kind), []).append((A, og2, mat_order(g), ph))
say('   for each of the 120 matrices M of determinant -1 modulo 5: g g = rho(M M) exactly, so g^(2n) = 1 exactly if M^(2n) = 1 modulo 5.')
say('   kind of M modulo 5      | how many | order of g g | order of g | eigenvalue phases of g met (sign +i on the odd functions) | (sign -i)')
for kind in ('trace 0', 'scalar +-2', 'trace +-1, not scalar', 'trace +-2'):
    a, b_ = CLASSES[(1, kind)], CLASSES[(-1, kind)]
    say('   %-22s | %8d | %-12s | %-10s | %s | %s' % (kind, len(a), sorted({x[1] for x in a}), sorted({x[2] for x in a}), sorted({' '.join(map(str, x[3])) for x in a}), sorted({' '.join(map(str, x[3])) for x in b_})))
must([len(CLASSES[(1, k)]) for k in ('trace 0', 'scalar +-2', 'trace +-1, not scalar', 'trace +-2')] == [30, 2, 48, 40], 'class sizes')
# balanced? every g, every turn that has a hand
never = True; opp = True
for eps in (1, -1):
    for kind in ('trace 0', 'scalar +-2', 'trace +-1, not scalar', 'trace +-2'):
        for A, og2, og, ph in CLASSES[(eps, kind)]:
            for tn, b, n0 in TURNS:
                hs = [hand(w, b) for _, w in weights(list(ph))]
                never &= len(set(hs)) > 1; opp &= (Q(-1) in hs[5:] and Q(1) in hs[:5])
must(never and opp, 'never balanced')
say('   balanced (all fifteen charged hands equal) for some M, some sign, some turn that has a hand: %s. In every case a state of the ten has -1 and one of the five-bar has +1: %s.' % (not never, opp))
# on the runs
def run_matrix(r):
    M = ((1, 0), (0, 1))
    for c in r: M = m2(AL if c == 'L' else AP, M)
    return M
def kind_of(A):
    scalar = A[0][1] == 0 and A[1][0] == 0 and A[0][0] == A[1][1]
    return 'trace 0' if tr2(A) == 0 else 'scalar +-2' if scalar else 'trace +-1, not scalar' if tr2(A) in (1, 4) else 'trace +-2'
NEED = {'trace 0': 1, 'scalar +-2': 2, 'trace +-1, not scalar': 10, 'trace +-2': 6}              # the order of M M: g^(2n) = 1 exactly if it divides n
# the product of the 5 x 5 matrices along a run against the table, on the runs of up to 6 adds, both signs
agree = tot = 0
for name, r in RUNS10:
    if len(name) > 6: continue
    for eps in (1, -1):
        g = I5
        for c in r: g = mm(VL if c == 'L' else res6[eps][0], g)
        tot += 1; agree += key(g) == key(res6[eps][1][run_matrix(r)])
must(agree == tot, 'runs against table')
say('   the product of the 5 x 5 matrices along each odd run of up to 6 adds equals the table\'s entry for the run\'s matrix modulo 5: %d of %d (both signs).' % (agree, tot))
say('   odd runs of up to 10 adds, by the turn of the cube and the kind of the run\'s matrix modulo 5 (words, not cyclic classes):')
tab = {}
for name, r in RUNS10:
    tab.setdefault((turn(r), kind_of(run_matrix(r))), []).append(name)
for tn, b, n0 in TURNS:
    for kind in ('trace 0', 'scalar +-2', 'trace +-1, not scalar', 'trace +-2'):
        v = tab.get((tn, kind), []); goes = NEED[kind] == 1 or n0 % NEED[kind] == 0
        larger = [m * n0 for m in (3, 5, 7, 9, 11, 13, 15) if (m * n0) % NEED[kind] == 0][:1]
        say('   turn %-9s %-22s: %4d words; shortest: %-12s; goes over at the least axis %d: %-5s; least larger axis at which it does: %s' % (tn, kind, len(v), min(v, key=lambda s: (len(s), s)) if v else '-', n0, goes, larger[0] if larger else ('every' if goes else 'none')))
for nm in ('F', 'LF', 'FFF', 'LLLLF'):
    r = ''.join('LP' if c == 'F' else 'L' for c in nm); A = run_matrix(r)
    say('   the run %-6s: turn %-9s matrix modulo 5 %s, %s; order of g: %d; phases of g (sign +i): %s' % (nm, turn(r), A, kind_of(A), mat_order(res6[1][1][A]), ' '.join(map(str, eigenphases(res6[1][1][A])))))

# ---------------------------------------------------------------- 7. a sign of type 3 + 2 on the fibre
def chi(w, c): return sum(c[abs(x) - 1] for x in w) % 2
UNITQ = {(1, 0): (0, 0, 1, 0), (0, 1): (0, 1, 0, 0), (1, 1): (0, 0, 0, 1)}                   # the unit that turns the sign of a, of b, of both
kept = {}; commute = True; anti_on_half = 0
for name, r in RUNS10:
    x, y = psi(r); W = lift(r); ks = []
    for c in ((1, 0), (0, 1), (1, 1)):
        if chi(x, c) == c[0] and chi(y, c) == c[1]:
            ks.append(c); same = qmul(W, UNITQ[c]) == qmul(UNITQ[c], W)
            if turn(r) == 'a half': anti_on_half += not same
            else: commute &= same
    kept.setdefault(turn(r), set()).add(len(ks))
must(commute and kept.get('none') == {3} and kept.get('a quarter') == {1} and kept.get('a third') == {0}, 'parities kept')
say('')
say('7. A SIGN OF TYPE 3 + 2 ON THE FIBRE. Parities of the counts kept by an odd run of up to 10 adds, by its turn: %s.' % {k: sorted(v) for k, v in sorted(kept.items())})
say('   on a run that has a hand, the lift commutes with the unit that carries each kept parity: %s. So the states that feel the sign have the same U, the same b, the same rule.' % commute)
say('   (on a half turn, where there is no hand, the lift anticommutes with the unit in %d cases: U goes to -U, and the trace stays 0.)' % anti_on_half)
def classes32(N):
    return [(x, y) for x in itertools.combinations_with_replacement(range(N), 3) for y in itertools.combinations_with_replacement(range(N), 2) if (sum(x) + sum(y)) % N == 0]
for tn, b, n0 in TURNS[:2]:
    for n in (n0, 3 * n0):
        N = 2 * n; cl = classes32(N); eq = []
        for x, y in cl:
            ph = [Q(k, N) for k in x + y]; hs = {hand(w, b) for _, w in weights(ph)}
            if len(hs) == 1: eq.append((x, y, hs.pop()))
        say('   turn %-9s axis %d: g with g^(2n) = 1 that commute with the sign, up to conjugation in S(U(3) x U(2)): %4d; all fifteen equal: %s' % (tn, n, len(cl), [(' '.join(fr(Q(k, N)) for k in x) + ' | ' + ' '.join(fr(Q(k, N)) for k in y), str(h)) for x, y, h in eq]))
say('   turn a third   : no parity is kept, so no such sign can sit on the fibre (the tick among them).')

say('')
say('ALL CHECKS OF THIS SCRIPT HELD' if not BAD else 'FAILED: ' + '; '.join(BAD))
if LOUD:
    (HERE / 'own_route_out.txt').write_text('\n'.join(LINES) + '\n')
    sys.exit(1 if BAD else 0)
