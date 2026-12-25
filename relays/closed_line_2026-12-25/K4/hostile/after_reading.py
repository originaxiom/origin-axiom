"""K4, the hostile reader: the checks made after the two folders were opened. Exact; no data.
It imports own_route.py (written before the folders were opened) for its definitions and tables, and settles the points
on which the two results differ or on which a number is given by one of them only. Sections:
 A. the runs up to rotation: 42 of up to 8 adds, 390 of up to 12; where the moves' own field goes over; the order of the lift
 B. numbers one page gives and the other does not (mixed anomaly, m = 15, axis 45, the ten turned, the sign at larger axes, the groups left)
 C. the whole holonomy as a matrix, from the lifts of real runs, with no b and no function closes
 D. the anomaly of the group left, on elements that do not commute
 E. the record's own count (B2056: L on 524, Q on 2124, the singlets on none) from this reader's matrices
 F. a flat field on the tick's closed space whose holonomies on the fibre are signs of type 3 + 2
Prints exact integers and fractions only. Writes after_reading_out.txt beside itself."""
import itertools, pathlib, sys
from collections import Counter
from fractions import Fraction as Q

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import own_route as o

LINES = []; BAD = []
def say(s=''):
    LINES.append(s); print(s)
def must(ok, what):
    if not ok: BAD.append(what)
    return ok
must(not o.BAD, 'own_route')
TURNS = o.TURNS; hand = o.hand

# ---------------------------------------------------------------- A. the runs up to rotation
def necklaces(n, pick):
    out = set()
    for w in itertools.product('LF', repeat=n):
        if w.count('F') % 2: out.add(pick(''.join(w[i:] + w[:i]) for i in range(n)))
    return sorted(out)
def expand(w): return ''.join('LP' if c == 'F' else 'L' for c in w)
N0 = {'none': 1, 'a quarter': 2, 'a third': 3}
def where(w):
    r = expand(w); tn = o.turn(r)
    if tn == 'a half': return 'no hand'
    need = o.NEED[o.kind_of(o.run_matrix(r))]; n0 = N0[tn]
    if n0 % need == 0: return 'least axis'
    return 'a larger axis only' if any((m * n0) % need == 0 for m in range(1, 61, 2)) else 'no axis'
say('A. THE RUNS UP TO ROTATION (words in L and F with an odd number of F)')
for pick, who in ((max, 'the greatest rotation (the first computation writes its runs so)'), (min, 'the least rotation (the second computation writes its runs so)')):
    sizes = [len(necklaces(n, pick)) for n in range(1, 13)]
    say('   representative: %s; by size 1 .. 12: %s; up to 8 adds: %d; up to 12 adds: %d' % (who, sizes, sum(sizes[:8]), sum(sizes)))
    for top in (8, 12):
        runs = [w for n in range(1, top + 1) for w in necklaces(n, pick)]
        st = Counter(where(w) for w in runs); other = 0
        for w in runs:
            r = expand(w); x, y = o.psi(r); W = o.lift(r, False)
            other += all(o.qmul(W, o.rho((g,))) == o.qmul(o.rho(im), W) for g, im in ((1, x), (2, y)))
        say('   up to %2d adds: %3d runs; with a hand %3d; the moves\' own field goes over at the least axis on %2d, at a larger axis only on %2d, at none on %2d;'
            ' the lift with the first letter leftmost carries the common point on %d' % (top, len(runs), len(runs) - st['no hand'], st['least axis'], st['a larger axis only'], st['no axis'], other))
        if top == 8: must((len(runs), len(runs) - st['no hand'], st['least axis'], st['a larger axis only'], st['no axis']) == (42, 28, 7, 10, 11), 'runs to 8')
        if top == 12: must((len(runs), len(runs) - st['no hand'], st['least axis'], st['a larger axis only'], st['no axis']) == (390, 233, 59, 94, 80), 'runs to 12')
larger = Counter(o.turn(expand(w)) for n in range(1, 13) for w in necklaces(n, min) if where(w) == 'a larger axis only')
say('   the runs on which it goes over at a larger axis only, by turn: %s' % dict(larger))
must(set(larger) == {'a quarter'}, 'larger axis only on quarter turns')

# ---------------------------------------------------------------- B. numbers given by one page only
say('')
say('B. NUMBERS THAT ONE OF THE TWO PAGES GIVES AND THE OTHER DOES NOT')
mix = []
for tn, b, n0 in TURNS:
    N = 2 * n0; c = 0
    for ks in o.classes(N):
        hs = o.np.array([int(hand(w, b)) for _, w in o.weights([Q(k, N) for k in ks])], dtype=o.np.int64)
        c += not (hs @ o.A1).any()
    mix.append(c)
say('   classes at the least axes whose hands have no mixed (linear) anomaly: %s   (the first page: 2, 5, 10)' % mix)
must(mix == [2, 5, 10], 'mixed')
tally = Counter(o.commutant(ks)[0] for ks in o.classes(6))
say('   the 42 classes with g^6 = 1 by the group left: %s' % sorted(tally.items(), key=lambda t: -t[1]))
must(sorted(tally.values()) == [1, 1, 5, 5, 10, 10, 10], 'groups left')
r15 = {tn: o.balanced_at(b, 15 * n0) for tn, b, n0 in TURNS}
say('   m = 15 (axes 15, 30, 45): classes with all fifteen hands -1: %s; all fifteen 0: %s   (the first page: 152 for each turn; 122 on a third turn at the axis 45)' % (
    [len(r15[tn][-1]) for tn, _, _ in TURNS], [len(r15[tn][0]) for tn, _, _ in TURNS]))
must([len(r15[tn][-1]) for tn, _, _ in TURNS] == [152] * 3 and [len(r15[tn][0]) for tn, _, _ in TURNS] == [0, 0, 122], 'm = 15')
def turned(b, n):
    """classes with g^(2n) = 1 on which the five-bar has one hand and the ten the other, neither 0"""
    N = 2 * n; tot = 0
    for h5 in (-1, 1):
        single = [k for k in range(N) if hand(-Q(k, N), b) == h5]
        ok = {(i, j) for i in single for j in single if hand(Q(i + j, N), b) == -h5}
        def grow(pref, lo):
            if len(pref) == 5: return int(sum(pref) % N == 0)
            return sum(grow(pref + [k], k) for k in single if k >= lo and all((p, k) in ok for p in pref))
        tot += grow([], 0)
    return tot
tt = {tn: [turned(b, m * n0) for m in range(1, 14, 2)] for tn, b, n0 in TURNS}
say('   the ten\'s sign turned against the five-bar\'s, m = 1 .. 13: classes with fifteen equal hands, not 0: %s   (the second page: 0, 0, 4, 2, 6, 8, 14 on unturned runs, 0 elsewhere)' % tt)
must(tt == {'none': [0, 0, 4, 2, 6, 8, 14], 'a quarter': [0] * 7, 'a third': [0] * 7}, 'turned')
def with_sign(m):
    """integers on the 3 and on the 2, sum 0, each and each sum of two smaller than m/2 in size: the balanced fields that commute with the sign"""
    r = (m - 1) // 2; c = 0
    for x in itertools.combinations_with_replacement(range(-r, r + 1), 3):
        for y in itertools.combinations_with_replacement(range(-r, r + 1), 2):
            k = x + y
            c += sum(k) == 0 and all(2 * abs(k[i] + k[j]) < m for i in range(5) for j in range(i + 1, 5))
    return c
ws = [with_sign(m) for m in range(1, 14, 2)]
plain = []
for tn, b, n0 in TURNS[:2]:
    for m in (1, 3):
        N = 2 * n0 * m
        plain.append(sum(1 for x, y in o.classes32(N) if {hand(w, b) for _, w in o.weights([Q(k, N) for k in x + y])} == {Q(-1)}))
say('   with the sign on the fibre, m = 1 .. 13: balanced fields with a hand, from the integers: %s; from the classes at m = 1, 3 (no turn, a quarter): %s   (the second page: 1, 5, 24, 68, 167, 331, 620)' % (ws, plain))
must(ws == [1, 5, 24, 68, 167, 331, 620] and plain == [1, 5, 1, 5], 'with sign')
first32 = next(m for m in range(1, 20, 2) if any(sorted(Counter(ks).values()) == [2, 3] for ks in o.balanced_at(Q(0), m)[-1]))
say('   the least m at which a balanced field with a hand leaves S(U(3) x U(2)): %d   (both pages: 13)' % first32)
must(first32 == 13, 'first32')
free = {tn: [(len(o.balanced_at(b, m * n0)[-1]), len(o.balanced_at(b, m * n0)[0])) for m in (1, 3, 5, 7, 9, 11, 13)] for tn, b, n0 in TURNS}
say('   fields free of anomalies at m = 1 .. 13 times the least axis, (with a hand, with none): third turns %s' % free['a third'])
say('   so on a third turn the fields free of anomalies number %s, not %s, from m = 5 on' % ([a + z for a, z in free['a third']], [a for a, z in free['a third']]))

# ---------------------------------------------------------------- C. the whole holonomy as a matrix
say('')
say('C. THE WHOLE HOLONOMY OF T T DONE n TIMES, AS A MATRIX. On a state of weight w it is e(2 n w) (i U)^(2n); U is the product of')
say('   the integer quaternions 1 - i and i + j along the run, over a power of sqrt 2. No b is read off and the function closes is not used.')
GRID = 24; CL24 = o.classes(GRID)
def scalar_of(run, n):
    W = o.lift(run); k = len(run); P = o.qpow(W, 2 * n)
    if P[1:] != (0, 0, 0): return None
    c = Q((-1) ** n * P[0], 2 ** (k * n)); assert c in (1, -1)
    return int(c)
def go_over(c, n):
    """classes on the grid 1/24 on whose sixteen states c e(2 n w) = -1"""
    if c is None: return set()
    want = Q(0) if c == -1 else Q(1, 2)
    res = set()
    for ks in CL24:
        ph = [Q(k, GRID) for k in ks]
        if all((2 * n * w) % 1 == want for w in [Q(0)] + [w for _, w in o.weights(ph)]): res.add(ks)
    return res
cache = {}; rows = Counter(); okC = True
words6 = [(name, r) for name, r in o.RUNS10 if len(name) <= 6]
for name, r in words6:
    tn = o.turn(r)
    for n in ((N0[tn], 3 * N0[tn], 2 * N0[tn]) if tn != 'a half' else (1, 2, 3)):
        c = scalar_of(r, n)
        if (c, n) not in cache: cache[(c, n)] = go_over(c, n)
        got = cache[(c, n)]
        want = {ks for ks in CL24 if all((2 * n * k) % GRID == 0 for k in ks)} if (tn != 'a half' and n % N0[tn] == 0 and (n // N0[tn]) % 2) else set()
        okC &= got == want; rows[(tn, 'n = %d x least' % (n // N0[tn]) if tn != 'a half' else 'n = 1, 2, 3', len(got))] += 1
must(okC, 'matrix route')
say('   all %d odd words of up to 6 adds, every class of g with phases in multiples of 1/24 (%d classes), all sixteen states:' % (len(words6), len(CL24)))
for (tn, what, cnt), c in sorted(rows.items()):
    say('   turn %-9s %-16s: %3d words; classes that go over: %d' % (tn, what, c, cnt))
say('   in every case they are the classes with g^(2n) = 1 when n is an odd multiple of the least axis, and none otherwise: %s' % okC)

# ---------------------------------------------------------------- D. the anomaly of the group left, on elements that do not commute
say('')
say('D. THE ANOMALY OF THE GROUP LEFT, ON ELEMENTS THAT DO NOT COMMUTE. X is an integer matrix of trace 0 that commutes with g (blocks by the')
say('   phases of g). On the five-bar it acts by minus its transpose, on the ten by X on each factor. The cubic anomaly is the sum over states of')
say('   hand x (diagonal entry of the cube of that action), the mixed one the same with the first power.')
PAIRS = [(i, j) for i in range(5) for j in range(i + 1, 5)]
def mmul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
class Lcg:
    def __init__(self, seed): self.s = seed
    def next(self, lo, hi):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % 2**64
        return lo + (self.s >> 33) % (hi - lo + 1)
def block_matrix(ks, rng, diagonal=False):
    X = [[0] * 5 for _ in range(5)]
    for i in range(5):
        for j in range(5):
            if ks[i] == ks[j] and (i == j or not diagonal): X[i][j] = rng.next(-9, 9)
    X[4][4] -= sum(X[i][i] for i in range(5))
    return X
def anomalies_at(X, h5, h10):
    F = [[-X[j][i] for j in range(5)] for i in range(5)]                         # on the five-bar
    T = [[(X[a][c] if b == d else 0) + (X[b][d] if a == c else 0) - (X[a][d] if b == c else 0) - (X[b][c] if a == d else 0) for (c, d) in PAIRS] for (a, b) in PAIRS]
    F3 = mmul(mmul(F, F), F); T3 = mmul(mmul(T, T), T)
    cub = sum(h5[i] * F3[i][i] for i in range(5)) + sum(h10[p] * T3[p][p] for p in range(10))
    lin = sum(h5[i] * F[i][i] for i in range(5)) + sum(h10[p] * T[p][p] for p in range(10))
    return cub, lin
rng = Lcg(20261225); tested = 0; nonab = 0; zero_form = 0; zero_everywhere = 0; nonzero_somewhere = 0
for tn, b, n0 in TURNS:
    for n in (n0, 3 * n0):
        N = 2 * n
        for ks in o.classes(N):
            hs = [int(hand(w, b)) for _, w in o.weights([Q(k, N) for k in ks])]
            cartan = not (o.np.array(hs, dtype=o.np.int64) @ o.A3).any()
            vals = [anomalies_at(block_matrix(ks, rng), hs[:5], hs[5:])[0] for _ in range(6)] + [anomalies_at(block_matrix(ks, rng, True), hs[:5], hs[5:])[0] for _ in range(2)]
            tested += 1; nonab += len(set(ks)) < 5; zero_form += cartan
            zero_everywhere += cartan and not any(vals); nonzero_somewhere += (not cartan) and any(vals)
must(zero_everywhere == zero_form and nonzero_somewhere == tested - zero_form, 'non-commuting')
say('   every class at the least axis and at three times it, for the three turns: %d classes, %d of them with a group left that is not a torus.' % (tested, nonab))
say('   Each at six matrices X with entries off the diagonal and two diagonal ones (entries from -9 to 9, a fixed sequence).')
say('   where the cubic form on the four commuting charges vanishes (%d classes): the anomaly is 0 at all eight X on %d' % (zero_form, zero_everywhere))
say('   where it does not vanish (%d classes): the anomaly is not 0 at one X at least on %d' % (tested - zero_form, nonzero_somewhere))
say('   (a first version of this check took three X with entries from -3 to 3; on three classes a form that is not 0 vanished at all three by accident,')
say('   for example 6 q1 q2 (q3 + q4) at phases 0 0 1/4 1/4 1/2. That was this reader\'s test, not the pages\'.)')
X = block_matrix((0, 0, 0, 1, 1), Lcg(11)); hs = [int(hand(w, Q(0))) for _, w in o.weights([Q(0), Q(0), Q(0), Q(1, 2), Q(1, 2)])]
c1, l1 = anomalies_at(X, hs[:5], hs[5:]); c0, l0 = anomalies_at(X, [-1] * 5, [-1] * 10)
say('   g = diag(1, 1, 1, -1, -1), at one X in the algebra of S(U(3) x U(2)) with entries off the diagonal: cubic %s, mixed %s; with the still field\'s hands at the same X: cubic %d, mixed %d' % (
    'not 0' if c1 else '0', 'not 0' if l1 else '0', c0, l0))
must(c1 != 0 and l1 == 0 and c0 == 0 and l0 == 0, 'the sign along T')

# ---------------------------------------------------------------- E. the record's own count from these matrices
say('')
say('E. THE RECORD\'S OWN COUNT (B2056, section 3: no quarter, determinant one on both factors) FROM THIS READER\'S MATRICES')
def split_phases(g):
    """eigenvalue phases of g on the even functions and on the odd ones: (1/60) sum_j e(-jk/60) tr(projector g^j)"""
    out = []
    for proj in (o.EV, o.OD):
        trs = []; P = o.I5
        for j in range(60): trs.append(o.trace(o.mm(proj, P))); P = o.mm(P, g)
        ph = []
        for k in range(60):
            mlt = sum(((o.z(-j * k) * trs[j]) % o.PHI for j in range(60)), o.ZERO) % o.PHI
            c = mlt.coeffs(); v = (c[0] if c else o.fmpq(0)) / 60; assert all(x == 0 for x in c[1:]) and v.q == 1
            ph += [Q(k, 60)] * int(v.p)
        out.append(ph)
    return out
BMULT = {Q(0): 1, Q(1, 2): 1, Q(1, 8): 6, Q(3, 8): 6, Q(1, 6): 8, Q(1, 3): 8, Q(1, 4): 18}       # the 48 lifts by the angle of U
def S(t, b): return o.sg(t + b) + o.sg(t - b)
for eps in (1, -1):
    cnt = Counter(); minus_rot = True
    for A, g in o.res6[eps][1].items():
        if o.det2(A) != 4: continue
        p3, p2 = split_phases(g); d3, d2 = sum(p3) % 1, sum(p2) % 1
        minus_rot &= len(p3) == 3 and len(p2) == 2 and Q(1, 2) in p3 and d3 == Q(1, 2) and d2 == Q(1, 2)
        pieces = {'nu': [Q(0)], 'e': [d2], 'u': [p3[i] + p3[j] for i in range(3) for j in range(i + 1, 3)], 'd': [p3[i] + p3[j] + d2 for i in range(3) for j in range(i + 1, 3)],
                  'Q': [x + y for x in p3 for y in p2], 'L': [d3 + y for y in p2]}
        for b, mult in BMULT.items():
            for nm, phs in pieces.items():
                if sum(S(x, b) for x in phs): cnt[nm] += mult
    say('   sign %si on the odd functions: over the 48 x 120 = 5760 odd pairs a net hand for L on %d, Q on %d, nu, e, u, d on %d, %d, %d, %d   (the record: 524, 2124, 0, 0, 0, 0)' % (
        '+' if eps == 1 else '-', cnt['L'], cnt['Q'], cnt['nu'], cnt['e'], cnt['u'], cnt['d']))
    say('   on every odd element: three phases on the even functions with 1/2 among them and sum 1/2, two on the odd ones with sum 1/2: %s' % minus_rot)
    must((cnt['L'], cnt['Q'], cnt['nu'], cnt['e'], cnt['u'], cnt['d']) == (524, 2124, 0, 0, 0, 0) and minus_rot, 'record count %d' % eps)
both = True
for (eps, kind), lst in o.CLASSES.items():
    for A, og2, og, ph in lst:
        for tn, b, n0 in TURNS:
            hs = [hand(w, b) for _, w in o.weights(list(ph))]
            both &= len(set(hs)) > 1 and len(set([-h for h in hs[:5]] + hs[5:])) > 1
say('   the moves\' own field with the quarter: fifteen equal hands, with either sign of the ten, on some odd element, some turn with a hand: %s' % (not both))
must(both, 'never balanced either sign')

# ---------------------------------------------------------------- F. signs of type 3 + 2 on the fibre of the tick
say('')
say('F. A FLAT FIELD ON THE TICK\'S CLOSED SPACE WHOSE HOLONOMIES ON THE FIBRE ARE SIGNS OF TYPE 3 + 2 (not looked at by either computation)')
def dg(v): return [[v[i] if i == j else 0 for j in range(5)] for i in range(5)]
sa, sb = dg([-1, -1, 1, 1, 1]), dg([1, -1, -1, 1, 1]); sab = mmul(sa, sb)
g = [[0, 0, 1, 0, 0], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1]]         # a turn of the first three axes of the five
gi = [list(r) for r in zip(*g)]
def conj(A): return mmul(mmul(g, A), gi)
g6 = g
for _ in range(5): g6 = mmul(g6, g)
rel = conj(sa) == sb and conj(sb) == sab and g6 == dg([1] * 5) and mmul(g, gi) == dg([1] * 5)
types = [sorted(Counter(M[i][i] for i in range(5)).items()) for M in (sa, sb, sab)]
say('   a -> diag(-1,-1,1,1,1), b -> diag(1,-1,-1,1,1), T -> the cyclic turn of the first three axes: T a T^-1 = b and T b T^-1 = a b hold, T^6 = 1, det T = 1: %s' % rel)
say('   the holonomies along a, b and a b have the eigenvalues %s: each is a sign of type 3 + 2' % types)
must(rel and all(t == [(-1, 2), (1, 3)] for t in types), 'tick example')
# what commutes with all three: the 5 x 5 matrices Y with Y s = s Y for the two signs and Y g = g Y, as linear equations in the 25 entries
eqs = []
for M in (sa, sb, g):
    for i in range(5):
        for j in range(5):
            row = [0] * 25
            for k in range(5):
                row[5 * i + k] += M[k][j]          # (Y M)_ij
                row[5 * k + j] -= M[i][k]          # (M Y)_ij
            eqs.append(row)
dim_algebra = 25 - o.rank_Q(eqs)
say('   the matrices that commute with all three holonomies form an algebra of dimension %d, so the group left has dimension %d: S(U(1) x U(2)),' % (dim_algebra, dim_algebra - 1))
say('   not S(U(3) x U(2)) (dimension 12). So this field does not bring the Standard Model\'s group either; it shows only that such fields were not looked at.')
must(dim_algebra == 5, 'commutant of the tick example')
say('   so "no parity is kept by a third turn" rules out one sign along one kept parity, as the card words it, and not every flat field with such signs on the fibre.')
say('   The hands of the states under this field are not given by the rule at 1/4 + weight (a and b no longer act by one sign on a weight); they were not computed here.')

say('')
say('ALL CHECKS OF THIS SCRIPT HELD' if not BAD else 'FAILED: ' + '; '.join(BAD))
(HERE / 'after_reading_out.txt').write_text('\n'.join(LINES) + '\n')
sys.exit(1 if BAD else 0)
