"""K4 (what can stand on a closed run, P-909), second computation: the decisive script.  Exact; no data.
Standard library only.  It recomputes every line the result rests on and prints each on a line "DECISIVE: ...".
It exits 0 exactly if every line is the one written in EXPECTED below.  control.py plants one error and exits 1.

Conventions (the task's): F2 = <a, b>; L: a -> a, b -> b a; P: a <-> b; the tick F = L P; a run is a cyclic word in L, F
with an odd number of F; psi is built by substitution, first letter first.  The common point: a -> i, b -> j.
The doublet carries the moves exactly: L by u_L = (1 - i)/sqrt2, P by i u_P with u_P = (i + j)/sqrt2 (the quarter).
Round an odd run it is X = e(t) U with t = 1/4 or 3/4 and U of trace 2 cos 2 pi b, b = 0, 1/8, 1/6, 1/4 (the cube turned
by nothing, a quarter, a third, a half).  A field g = diag(e(phi_1..5)) of SU(5) lies along the run.

THE CLOSING (derived in condition_before_reading.txt; the same as B2064's theorem 1 and its script two_closings.py):
a state on which T has the phases theta + b and theta - b goes over the closing along T T with an axis of order n if
        n (2 theta + 2 b) = 1/2   and   n (2 theta - 2 b) = 1/2    modulo 1                      (the "edge" value 1/2)
with theta = 1/4 + phi_w:  phi_w = 0 (the one), -phi_i (the five-bar), phi_i + phi_j (the ten).
THE HAND (B2053; kept by the closing, B2064 theorem 2): -S(theta)/2, S = sgn sin 2 pi (theta + b) + sgn sin 2 pi (theta - b).

The moves' own field on the five (B2056): functions on Z/5, L by D = diag(e(c x^2/5)), P by V = eta F on the even and
beta F on the odd functions, F(x, y) = e(c x y/5)/sqrt5, eta = +-1 with det V = 1, beta = +-i.  Here these matrices are
taken modulo the prime 241 (which has 120th roots of one), with e(1/120) sent to a fixed root w.  From memory, not read
here: a matrix of finite order that is 1 modulo an unramified prime above an odd p is 1, so orders, equalities
and multiplicities of eigenvalues of these finite groups are the same modulo 241 as over the complex numbers.  The long
script moves_on_the_five.py does the same in the ring Z[x]/Phi_60 without any reduction.
"""
import itertools
import pathlib
import sys
from fractions import Fraction as Q
from math import comb, gcd

HERE = pathlib.Path(__file__).resolve().parent
half = Q(1, 2)
TURNS = [('none', Q(0)), ('a quarter', Q(1, 8)), ('a third', Q(1, 6)), ('a half', Q(1, 4))]
LEAST = {Q(0): 1, Q(1, 8): 2, Q(1, 6): 3}
PAIRS = [(i, j) for i in range(5) for j in range(i + 1, 5)]


# ------------------------------------------------------------------------------------------------ closing and hand
def sg(x):
    x = x % 1
    return 0 if x in (0, half) else (1 if x < half else -1)


def closes(theta, b, n, edge):
    return all((n * (2 * theta + 2 * s * b)) % 1 == edge for s in (1, -1))


def hand(theta, b):
    """-S/2, or 'w' on a wall, where the rule does not speak"""
    if sg(theta + b) == 0 or sg(theta - b) == 0:
        return 'w'
    return -(sg(theta + b) + sg(theta - b)) // 2


def all_equal(hands):
    return 'w' not in hands and len(set(hands)) == 1


def sixteen_close(phases, b, n, edge):
    """do the one, the five-bar and the ten all go over, for g with these phases"""
    q = Q(1, 4)
    return (closes(q, b, n, edge) and all(closes(q - p, b, n, edge) for p in phases)
            and all(closes(q + phases[i] + phases[j], b, n, edge) for i, j in PAIRS))


def fifteen(phases, b, t=Q(1, 4)):
    return [hand(t - p, b) for p in phases] + [hand(t + phases[i] + phases[j], b) for i, j in PAIRS]


def classes(b, n, edge):
    """every class of g that goes over the axis n: the five-bar's single phases on the grid of 240 n points first,
    then every multiset of five of them with integral sum, tested on the ten and the one"""
    N = 240 * n
    table = [closes(Q(1, 4) + Q(k, N), b, n, edge) for k in range(N)]          # by the weight's phase k/N
    allowed = [k for k in range(N) if table[(-k) % N]]
    aset = set(allowed)
    out = []
    if not table[0]:
        return allowed, out
    for combo in itertools.combinations_with_replacement(allowed, 4):
        k5 = (-sum(combo)) % N
        if k5 < combo[3] or k5 not in aset:
            continue
        ks = combo + (k5,)
        if all(table[(ks[i] + ks[j]) % N] for i, j in PAIRS):
            out.append(tuple(Q(k, N) for k in ks))
    return allowed, out


def count_formula(m):
    return (comb(m + 4, 5) + (4 * (m // 5) if m % 5 == 0 else 0)) // m


def multiplicities(phases):
    return tuple(sorted((list(phases).count(p) for p in set(phases)), reverse=True))


# ------------------------------------------------------------------------------------------------ anomalies
WEIGHTS = [tuple(-int(k == i) for k in range(5)) for i in range(5)] + [tuple(int(k in pr) for k in range(5)) for pr in PAIRS]
MONO3 = list(itertools.combinations_with_replacement(range(4), 3))
LINS = [[w[i] - w[4] for i in range(4)] for w in WEIGHTS]
CUBES = [[{1: 1, 2: 3, 3: 6}[len(set(m))] * c[m[0]] * c[m[1]] * c[m[2]] for m in MONO3] for c in LINS]


def cubic_zero(h):
    return not any(sum(x * c[m] for x, c in zip(h, CUBES)) for m in range(len(MONO3)))


def mixed_zero(h):
    return not any(sum(x * c[m] for x, c in zip(h, LINS)) for m in range(4))


def rank_and_kernel(rows):
    M = [[Q(x) for x in r] for r in rows]
    ncol, piv, r = len(M[0]), [], 0
    for c in range(ncol):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        M[r] = [x / M[r][c] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    kernel = []
    for f in [c for c in range(ncol) if c not in piv]:
        v = [Q(0)] * ncol
        v[f] = Q(1)
        for i, c in enumerate(piv):
            v[c] = -M[i][f]
        kernel.append([int(x) if x.denominator == 1 else str(x) for x in v])
    return r, kernel


# ------------------------------------------------------------------------------------------------ modulo 241
P = 241


def primitive_root():
    for g in range(2, P):
        if all(pow(g, (P - 1) // q, P) != 1 for q in (2, 3, 5)):
            return g


W120 = pow(primitive_root(), 2, P)                 # a root of one of exact order 120, the image of e(1/120)
assert pow(W120, 120, P) == 1 and all(pow(W120, 120 // q, P) != 1 for q in (2, 3, 5))


def E(num, den):
    assert 120 % den == 0
    return pow(W120, (120 // den) * (num % den), P)


def inv(x):
    return pow(x, P - 2, P)


II = E(1, 4)
SQRT2 = (E(1, 8) + E(7, 8)) % P
SQRT5 = (E(1, 5) - E(2, 5) - E(3, 5) + E(4, 5)) % P
assert II * II % P == P - 1 and SQRT2 * SQRT2 % P == 2 and SQRT5 * SQRT5 % P == 5


def mmul(A, B):
    n = len(A)
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(n)) % P for j in range(n)) for i in range(n))


def mscale(c, A):
    return tuple(tuple(c * x % P for x in row) for row in A)


def madd(A, B, sign=1):
    return tuple(tuple((x + sign * y) % P for x, y in zip(ra, rb)) for ra, rb in zip(A, B))


def ident(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def rank(A):
    M = [list(r) for r in A]
    r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        iv = inv(M[r][c])
        M[r] = [x * iv % P for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(x - f * y) % P for x, y in zip(M[i], M[r])]
        r += 1
    return r


def order(A):
    n, B, one = 1, A, ident(len(A))
    while B != one:
        B = mmul(B, A)
        n += 1
        assert n <= 240
    return n


def phases_of(A, extra=None):
    """the eigenvalue phases of a matrix of finite order dividing 120, with multiplicities; with extra, only on the
    kernel of extra (used for the even and the odd functions)"""
    N = order(A)
    assert 120 % N == 0
    d = len(A)
    out = []
    for k in range(N):
        rows = madd(A, mscale(E(k, N), ident(d)), -1)
        if extra is not None:
            rows = rows + extra
        out += [Q(k, N)] * (d - rank(rows))
    return N, tuple(out)


# the doublet as 2 x 2 matrices: i = diag(I, -I), j = [[0, 1], [-1, 0]]
QI = ((II, 0), (0, P - II))
QJ = ((0, 1), (P - 1, 0))
QK = mmul(QI, QJ)
ONE2 = ident(2)
U_L = mscale(inv(SQRT2), madd(ONE2, QI, -1))
U_P = mscale(inv(SQRT2), madd(QI, QJ))


def minv2(A):
    det = (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % P
    iv = inv(det)
    return ((A[1][1] * iv % P, -A[0][1] * iv % P), (-A[1][0] * iv % P, A[0][0] * iv % P))


def conj2(u, q):
    return mmul(mmul(u, q), minv2(u))


assert conj2(U_L, QI) == QI and conj2(U_L, QJ) == mmul(QJ, QI) and conj2(U_P, QI) == QJ and conj2(U_P, QJ) == QI


def turn_of(X):
    """X = e(t) U: (t, b) with b in [0, 1/4]"""
    N, ph = phases_of(X)
    p1, p2 = ph
    t0, b0 = ((p1 + p2) / 2) % 1, abs(p1 - p2) / 2
    for t, b in ((t0, b0), ((t0 + half) % 1, half - b0)):
        if 0 <= b <= Q(1, 4):
            return t, b


def weil(c, beta_sign):
    D = tuple(tuple(E(c * x * x, 5) if x == y else 0 for y in range(5)) for x in range(5))
    F = tuple(tuple(E(c * x * y, 5) * inv(SQRT5) % P for y in range(5)) for x in range(5))
    PAR = tuple(tuple(int((x + y) % 5 == 0) for y in range(5)) for x in range(5))
    one = ident(5)
    even = mscale(inv(2), madd(one, PAR))
    odd = mscale(inv(2), madd(one, PAR, -1))
    for eta in (1, P - 1):
        V = mmul(madd(mscale(eta, even), mscale(beta_sign * II % P, odd)), F)
        if mmul(V, V) == one and phases_of(V)[1].count(half) % 2 == 0:
            return D, V, PAR
    return None


def necklaces(n):
    out = set()
    for w in itertools.product('LF', repeat=n):
        if w.count('F') % 2:
            out.add(min(w[i:] + w[:i] for i in range(n)))
    return sorted(''.join(w) for w in out)


def psi_words(run):
    x, y = 'a', 'b'
    for letter in run:
        for c in (('L',) if letter == 'L' else ('L', 'P')):
            sub = {'a': 'a', 'b': 'ba'} if c == 'L' else {'a': 'b', 'b': 'a'}
            x = ''.join(sub[ch] for ch in x)
            y = ''.join(sub[ch] for ch in y)
    return x, y


def rho_word(word):
    A = ONE2
    for ch in word:
        A = mmul(A, QI if ch == 'a' else QJ)
    return A


def axes_that_close(phases, b, edge, upto=40):
    return [n for n in range(1, upto + 1) if sixteen_close(phases, b, n, edge)]


# ------------------------------------------------------------------------------------------------ the computation
def compute(edge=half):
    R = []

    def put(label, value):
        R.append((label, value))

    # 1. the still field
    for name, b in TURNS:
        ax = [n for n in range(1, 61) if sixteen_close((Q(0),) * 5, b, n, edge)]
        put('still field, the cube turned by %s: axes up to 60 that close' % name,
            'none' if not ax else '%s, ... (%d of them); odd multiples of the first: %s'
            % (', '.join(map(str, ax[:4])), len(ax), ax == list(range(ax[0], 61, 2 * ax[0]))))

    # 2. all fields, axes 1 to 12
    found = {}
    for name, b in TURNS:
        counts, roots_ok = [], True
        for n in range(1, 13):
            allowed, cl = classes(b, n, edge)
            found[(b, n)] = cl
            counts.append(len(cl))
            if cl:
                roots_ok &= allowed == [120 * k for k in range(2 * n)] and len(cl) == count_formula(2 * n)
        put('fields that go over, the cube turned by %s: classes at axes 1 to 12' % name,
            '%s; where there are any, the allowed phases are exactly the 2n-th roots and the count is that of g^(2n) = 1: %s'
            % (counts, roots_ok))

    # 3. the least axis: hands and anomalies
    for name, b in TURNS[:3]:
        n = LEAST[b]
        cl = found[(b, n)]
        eq = [c for c in cl if all_equal(fifteen(c, b))]
        turned = [c for c in cl if all_equal([h if i < 5 or h == 'w' else -h for i, h in enumerate(fifteen(c, b))])]
        free = [c for c in cl if 'w' not in fifteen(c, b) and cubic_zero(fifteen(c, b)) and mixed_zero(fifteen(c, b))]
        walls = sum('w' in fifteen(c, b) for c in cl)
        put('least axis %d, the cube turned by %s' % (n, name),
            '%d classes; fifteen hands equal on %d; cubic and mixed anomaly both zero on %d; those are the still field: %s; '
            'its sixteen hands: %s; equal with the ten turned: %d; states on a wall: %d'
            % (len(cl), len(eq), len(free), eq == free == [(Q(0),) * 5],
               ''.join({1: '+', -1: '-', 0: '0', 'w': 'w'}[h] for h in fifteen((Q(0),) * 5, b) + [hand(Q(1, 4), b)]),
               len(turned), walls))
    s32 = (Q(0), Q(0), Q(0), half, half)
    put('the sign of type 3 + 2 along the run (g = diag(1, 1, 1, -1, -1)), on the three least axes',
        '; '.join('%s: goes over %s, hands %s, cubic anomaly zero %s' % (
            name, sixteen_close(s32, b, LEAST[b], edge),
            ''.join({1: '+', -1: '-', 0: '0', 'w': 'w'}[h] for h in fifteen(s32, b)), cubic_zero(fifteen(s32, b)))
            for name, b in TURNS[:3]))

    # 4. the statement on the fifteen hands
    r3, k3 = rank_and_kernel([[CUBES[w][m] for w in range(15)] for m in range(len(MONO3))])
    put('cubic anomaly as a map of the fifteen hands', 'rank %d; kernel %s; the mixed anomaly vanishes on it: %s'
        % (r3, k3, mixed_zero([1] * 15)))

    # 5. larger axes: every class with fifteen equal hands, by a search over the phases of one hand
    for name, b in TURNS[:3]:
        with_hand, no_hand, turned_only, first_sm = [], [], [], None
        for m in range(1, 14, 2):
            n = LEAST[b] * m
            N = 2 * n
            h = [hand(Q(1, 4) + Q(k, N), b) for k in range(N)]
            cnt = {('same', -1): 0, ('same', 1): 0, ('same', 0): 0, ('turned', -1): 0, ('turned', 1): 0}
            for h0 in (-1, 0, 1):
                A = [k for k in range(N) if h[(-k) % N] == h0]
                aset = set(A)
                for combo in itertools.combinations_with_replacement(A, 4):
                    k5 = (-sum(combo)) % N
                    if k5 < combo[3] or k5 not in aset:
                        continue
                    ks = combo + (k5,)
                    ten = {h[(ks[i] + ks[j]) % N] for i, j in PAIRS}
                    if ten == {h0}:
                        cnt[('same', h0)] += 1
                        if h0 != 0 and multiplicities(ks) == (3, 2) and first_sm is None:
                            first_sm = (m, n)
                    elif h0 != 0 and ten == {-h0}:
                        cnt[('turned', h0)] += 1
            with_hand.append(cnt[('same', -1)] + cnt[('same', 1)])
            no_hand.append(cnt[('same', 0)])
            turned_only.append(cnt[('turned', -1)] + cnt[('turned', 1)])
        put('axes m times the least one, m = 1, 3, ..., 13, the cube turned by %s' % name,
            'fields with fifteen equal hands and a hand: %s; with no charged hand at all: %s; equal only with the ten turned: %s; '
            'S(U(3) x U(2)) is first left by such a field at m = %s, axis %s'
            % (with_hand, no_hand, turned_only, first_sm[0] if first_sm else None, first_sm[1] if first_sm else None))

    # 6. the moves' own field on the five
    runs = [r for n in range(1, 13) for r in necklaces(n)]
    X_L, X_F = U_L, mmul(mscale(II, U_P), U_L)
    lift_ok = 0
    for r in runs:
        U = ONE2
        for letter in r:
            U = mmul(U_L, U) if letter == 'L' else mmul(U_P, mmul(U_L, U))
        pa, pb = psi_words(r)
        lift_ok += conj2(U, QI) == rho_word(pa) and conj2(U, QJ) == rho_word(pb)
    put('the lift of a run, last letter leftmost: U rho(x) U^-1 = rho(psi(x)) on', '%d of %d odd runs of up to 12 adds' % (lift_ok, len(runs)))
    xs, xlist, nx = {ONE2: 0}, [ONE2], {'L': {}, 'F': {}}
    todo = [0]
    while todo:
        i = todo.pop()
        for g, G in (('L', X_L), ('F', X_F)):
            Y = mmul(G, xlist[i])
            if Y not in xs:
                xs[Y] = len(xlist)
                xlist.append(Y)
                todo.append(xs[Y])
            nx[g][i] = xs[Y]
    xturn = [turn_of(X) for X in xlist]
    variants = []
    for c in (1, 2):
        for beta_sign in (1, -1):
            D, V, PAR = weil(c, beta_sign)
            one = ident(5)
            Rm = mmul(V, mmul(D, V))
            D4 = mmul(mmul(D, D), mmul(D, D))
            R4 = mmul(V, mmul(D4, V))
            relations = (mmul(D4, D) == one and mmul(mmul(D, R4), D) == mmul(mmul(R4, D), R4)
                         and mmul(mmul(mmul(D, R4), D), mmul(mmul(D, R4), D)) == PAR and mmul(PAR, D) == mmul(D, PAR)
                         and mmul(PAR, V) == mmul(V, PAR) and Rm == mmul(V, mmul(D, V)))
            even_rows, odd_rows = madd(PAR, one, -1), madd(PAR, one)
            ws, wlist, wpar, nw = {one: 0}, [one], [0], {'L': {}, 'F': {}}
            todo = [0]
            WF = mmul(V, D)
            parity_ok = True
            while todo:
                i = todo.pop()
                for g, G in (('L', D), ('F', WF)):
                    Y = mmul(G, wlist[i])
                    p = (wpar[i] + (g == 'F')) % 2
                    if Y not in ws:
                        ws[Y] = len(wlist)
                        wlist.append(Y)
                        wpar.append(p)
                        todo.append(ws[Y])
                    else:
                        parity_ok &= wpar[ws[Y]] == p
                    nw[g][i] = ws[Y]
            wdata = [phases_of(W) for W in wlist]
            w3 = [phases_of(W, even_rows)[1] for W in wlist]
            w2 = [phases_of(W, odd_rows)[1] for W in wlist]
            det_ok = all(sum(ph).denominator == 1 and len(a) == 3 and len(b2) == 2 for (N, ph), a, b2 in zip(wdata, w3, w2))
            odd_orders = {}
            for i in range(len(wlist)):
                if wpar[i]:
                    odd_orders[wdata[i][0]] = odd_orders.get(wdata[i][0], 0) + 1
            seen, todo = {(0, 0): 0}, [(0, 0)]
            while todo:
                xi, wi = todo.pop()
                for g in 'LF':
                    y = (nx[g][xi], nw[g][wi])
                    if y not in seen:
                        seen[y] = (seen[(xi, wi)] + (g == 'F')) % 2
                        todo.append(y)
            odd = [y for y, p in seen.items() if p]
            # the record's count (B2056): no quarter on the doublet, the pieces by the 3 and the 2
            cnt = dict.fromkeys(('L', 'Q', 'nu', 'e', 'u', 'd'), 0)
            for xi, wi in odd:
                t, b = xturn[xi]
                bu = b if t == Q(1, 4) else half - b          # X = i U: U itself has the angle b or 1/2 - b
                p3, p2 = w3[wi], w2[wi]
                d3, d2 = sum(p3) % 1, sum(p2) % 1
                pcs = {'nu': [Q(0)], 'e': [d2], 'u': [p3[i] + p3[j] for i in range(3) for j in range(i + 1, 3)],
                       'd': [p3[i] + p3[j] + d2 for i in range(3) for j in range(i + 1, 3)],
                       'Q': [x + y for x in p3 for y in p2], 'L': [d3 + y for y in p2]}
                for nm, phs in pcs.items():
                    if sum(sg(x + bu) + sg(x - bu) for x in phs):
                        cnt[nm] += 1
            # the question
            over_least, with_hand, classes_seen, balanced = {}, {}, set(), 0
            cache = {}
            for xi, wi in odd:
                t, b = xturn[xi]
                if b == Q(1, 4):
                    continue
                ph = wdata[wi][1]
                with_hand[str(b)] = with_hand.get(str(b), 0) + 1
                key = (b, ph)
                if key not in cache:
                    f = fifteen(ph, b)
                    cache[key] = (sixteen_close(ph, b, LEAST[b], edge), axes_that_close(ph, b, edge),
                                  all_equal(f) or all_equal([h if i < 5 or h == 'w' else -h for i, h in enumerate(f)]))
                over_least[str(b)] = over_least.get(str(b), 0) + cache[key][0]
                classes_seen.add(key)
            balanced = sum(v[2] for v in cache.values())
            first_axes = {}
            for (b, ph), v in cache.items():
                first_axes.setdefault((str(b), wdata_order(ph)), set()).add(v[1][0] if v[1] else 'none')

            def of_run(r):
                xi = wi = 0
                for letter in r:
                    xi, wi = nx[letter][xi], nw[letter][wi]
                t, b = xturn[xi]
                ph = wdata[wi][1]
                ax = [] if b == Q(1, 4) else axes_that_close(ph, b, edge)
                return 'b = %s, order %d, first axes %s' % (b, wdata[wi][0], ax[:2] if ax else 'none')
            run_stats = {'a hand': 0, 'least axis': 0, 'a larger axis only': 0, 'no axis': 0}
            for r in runs:
                xi = wi = 0
                for letter in r:
                    xi, wi = nx[letter][xi], nw[letter][wi]
                t, b = xturn[xi]
                if b == Q(1, 4):
                    continue
                run_stats['a hand'] += 1
                v = cache[(b, wdata[wi][1])]
                run_stats['least axis' if v[0] else ('a larger axis only' if v[1] else 'no axis')] += 1
            variants.append((
                'relations hold %s, swap parity a function of the matrix %s, determinants one %s' % (relations, parity_ok, det_ok),
                'doublet %d, five %d, pairs %d, odd pairs %d' % (len(xlist), len(wlist), len(seen), len(odd)),
                'orders of W on the odd elements %s' % sorted(odd_orders.items()),
                'the record\'s count without the quarter: L %d, Q %d, nu e u d %d %d %d %d'
                % (cnt['L'], cnt['Q'], cnt['nu'], cnt['e'], cnt['u'], cnt['d']),
                'odd pairs with a hand %s; W goes over the least axis on %s'
                % (sorted(with_hand.items()), sorted(over_least.items())),
                'first axis by (turn, order of W): %s' % sorted((k, sorted(map(str, v))) for k, v in first_axes.items()),
                'classes (turn, W) with the fifteen hands equal, either sign of the ten: %d of %d' % (balanced, len(classes_seen)),
                'the tick F: %s; F F F: %s; L F (add, add, swap): %s; F L L L L: %s' % (of_run('F'), of_run('FFF'), of_run('LF'), of_run('FLLLL')),
                'the 390 runs: %s' % sorted(run_stats.items())))
    put('the moves\' own field, the four variants (c = 1, 2; beta = +i, -i) give the same lines', str(len(set(variants)) == 1))
    for line in variants[0]:
        put('the moves\' own field', line)

    # 7. the sign on the fibre
    kept_tab, commute = {}, [0, 0]
    for r in runs:
        U = ONE2
        for letter in r:
            U = mmul(U_L, U) if letter == 'L' else mmul(U_P, mmul(U_L, U))
        tr = (U[0][0] + U[1][1]) % P
        turn = {2: 'none', P - 2: 'none', SQRT2: 'a quarter', P - SQRT2: 'a quarter', 1: 'a third', P - 1: 'a third', 0: 'a half'}[tr]
        pa, pb = psi_words(r)
        kept = 0
        for (ea, eb), cu in (((1, 0), QJ), ((0, 1), QI), ((1, 1), QK)):
            if ((ea * pa.count('a') + eb * pa.count('b')) % 2, (ea * pb.count('a') + eb * pb.count('b')) % 2) == (ea, eb):
                kept += 1
                if turn != 'a half':
                    commute[1] += 1
                    commute[0] += conj2(cu, U) == U
        kept_tab.setdefault(turn, set()).add(kept)
    put('parities of the counts a run keeps (390 runs)', 'none: %s; a quarter: %s; a third: %s; the kept parity\'s unit commutes with U on %d of %d'
        % (sorted(kept_tab['none']), sorted(kept_tab['a quarter']), sorted(kept_tab['a third']), commute[0], commute[1]))
    for name, b in TURNS[:2]:
        n = LEAST[b]
        N = 2 * n
        total = eq = still = 0
        for t3 in itertools.combinations_with_replacement(range(N), 3):
            for t2 in itertools.combinations_with_replacement(range(N), 2):
                if (sum(t3) + sum(t2)) % N:
                    continue
                ph = tuple(Q(k, N) for k in t3 + t2)
                if not sixteen_close(ph, b, n, edge):
                    continue
                total += 1
                if all_equal(fifteen(ph, b)):
                    eq += 1
                    still += not any(ph)
        put('sign of type 3 + 2 on the fibre, least axis %d, the cube turned by %s' % (n, name),
            '%d classes of fields that commute with it and go over; fifteen hands equal on %d; that one is the still field: %s'
            % (total, eq, eq == still == 1))
    return R


def wdata_order(phases):
    n = 1
    for p in phases:
        n = n * p.denominator // gcd(n, p.denominator)
    return n


EXPECTED = [
    ('still field, the cube turned by none: axes up to 60 that close', '1, 3, 5, 7, ... (30 of them); odd multiples of the first: True'),
    ('still field, the cube turned by a quarter: axes up to 60 that close', '2, 6, 10, 14, ... (15 of them); odd multiples of the first: True'),
    ('still field, the cube turned by a third: axes up to 60 that close', '3, 9, 15, 21, ... (10 of them); odd multiples of the first: True'),
    ('still field, the cube turned by a half: axes up to 60 that close', 'none'),
    ('fields that go over, the cube turned by none: classes at axes 1 to 12',
     '[3, 0, 42, 0, 201, 0, 612, 0, 1463, 0, 2990, 0]; where there are any, the allowed phases are exactly the 2n-th roots and the count is that of g^(2n) = 1: True'),
    ('fields that go over, the cube turned by a quarter: classes at axes 1 to 12',
     '[0, 14, 0, 0, 0, 364, 0, 0, 0, 2126, 0, 0]; where there are any, the allowed phases are exactly the 2n-th roots and the count is that of g^(2n) = 1: True'),
    ('fields that go over, the cube turned by a third: classes at axes 1 to 12',
     '[0, 0, 42, 0, 0, 0, 0, 0, 1463, 0, 0, 0]; where there are any, the allowed phases are exactly the 2n-th roots and the count is that of g^(2n) = 1: True'),
    ('fields that go over, the cube turned by a half: classes at axes 1 to 12',
     '[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]; where there are any, the allowed phases are exactly the 2n-th roots and the count is that of g^(2n) = 1: True'),
    ('least axis 1, the cube turned by none',
     '3 classes; fifteen hands equal on 1; cubic and mixed anomaly both zero on 1; those are the still field: True; its sixteen hands: ----------------; equal with the ten turned: 0; states on a wall: 0'),
    ('least axis 2, the cube turned by a quarter',
     '14 classes; fifteen hands equal on 1; cubic and mixed anomaly both zero on 1; those are the still field: True; its sixteen hands: ----------------; equal with the ten turned: 0; states on a wall: 0'),
    ('least axis 3, the cube turned by a third',
     '42 classes; fifteen hands equal on 1; cubic and mixed anomaly both zero on 1; those are the still field: True; its sixteen hands: ----------------; equal with the ten turned: 0; states on a wall: 0'),
    ('the sign of type 3 + 2 along the run (g = diag(1, 1, 1, -1, -1)), on the three least axes',
     'none: goes over True, hands ---++--++-++++-, cubic anomaly zero False; a quarter: goes over True, hands ---++--++-++++-, cubic anomaly zero False; a third: goes over True, hands ---++--++-++++-, cubic anomaly zero False'),
    ('cubic anomaly as a map of the fifteen hands',
     'rank 14; kernel [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]; the mixed anomaly vanishes on it: True'),
    ('axes m times the least one, m = 1, 3, ..., 13, the cube turned by none',
     'fields with fifteen equal hands and a hand: [1, 2, 6, 14, 31, 54, 98]; with no charged hand at all: [0, 0, 0, 0, 0, 0, 0]; equal only with the ten turned: [0, 0, 4, 2, 6, 8, 14]; S(U(3) x U(2)) is first left by such a field at m = 13, axis 13'),
    ('axes m times the least one, m = 1, 3, ..., 13, the cube turned by a quarter',
     'fields with fifteen equal hands and a hand: [1, 2, 6, 14, 31, 54, 98]; with no charged hand at all: [0, 0, 0, 0, 0, 0, 0]; equal only with the ten turned: [0, 0, 0, 0, 0, 0, 0]; S(U(3) x U(2)) is first left by such a field at m = 13, axis 26'),
    ('axes m times the least one, m = 1, 3, ..., 13, the cube turned by a third',
     'fields with fifteen equal hands and a hand: [1, 2, 6, 14, 31, 54, 98]; with no charged hand at all: [0, 0, 12, 10, 32, 48, 88]; equal only with the ten turned: [0, 0, 0, 0, 0, 0, 0]; S(U(3) x U(2)) is first left by such a field at m = 13, axis 39'),
    ('the lift of a run, last letter leftmost: U rho(x) U^-1 = rho(psi(x)) on', '390 of 390 odd runs of up to 12 adds'),
    ('the moves\' own field, the four variants (c = 1, 2; beta = +i, -i) give the same lines', 'True'),
    ('the moves\' own field', 'relations hold True, swap parity a function of the matrix True, determinants one True'),
    ('the moves\' own field', 'doublet 96, five 240, pairs 11520, odd pairs 5760'),
    ('the moves\' own field', 'orders of W on the odd elements [(2, 30), (4, 2), (12, 40), (20, 48)]'),
    ('the moves\' own field', 'the record\'s count without the quarter: L 524, Q 2124, nu e u d 0 0 0 0'),
    ('the moves\' own field', "odd pairs with a hand [('0', 240), ('1/6', 1920), ('1/8', 1440)]; W goes over the least axis on [('0', 60), ('1/6', 480), ('1/8', 384)]"),
    ('the moves\' own field', "first axis by (turn, order of W): [(('0', 2), ['1']), (('0', 4), ['none']), (('0', 12), ['none']), (('0', 20), ['none']), (('1/6', 2), ['3']), (('1/6', 4), ['none']), (('1/6', 12), ['none']), (('1/6', 20), ['none']), (('1/8', 2), ['2']), (('1/8', 4), ['2']), (('1/8', 12), ['6']), (('1/8', 20), ['10'])]"),
    ('the moves\' own field', 'classes (turn, W) with the fifteen hands equal, either sign of the ten: 0 of 27'),
    ('the moves\' own field', 'the tick F: b = 1/6, order 20, first axes none; F F F: b = 0, order 20, first axes none; L F (add, add, swap): b = 1/8, order 12, first axes [6, 18]; F L L L L: b = 1/6, order 2, first axes [3, 9]'),
    ('the moves\' own field', "the 390 runs: [('a hand', 233), ('a larger axis only', 94), ('least axis', 59), ('no axis', 80)]"),
    ('parities of the counts a run keeps (390 runs)', "none: [3]; a quarter: [1]; a third: [0]; the kept parity's unit commutes with U on 165 of 165"),
    ('sign of type 3 + 2 on the fibre, least axis 1, the cube turned by none',
     '6 classes of fields that commute with it and go over; fifteen hands equal on 1; that one is the still field: True'),
    ('sign of type 3 + 2 on the fibre, least axis 2, the cube turned by a quarter',
     '50 classes of fields that commute with it and go over; fifteen hands equal on 1; that one is the still field: True'),
]


def main():
    got = compute()
    lines, bad = [], 0
    for i, (label, value) in enumerate(got):
        ok = i < len(EXPECTED) and EXPECTED[i] == (label, value)
        bad += not ok
        lines.append('DECISIVE: %s: %s%s' % (label, value, '' if ok else '   [NOT AS EXPECTED]'))
    if len(got) != len(EXPECTED):
        bad += 1
    lines.append('DECISIVE: %d lines, %d as expected' % (len(got), len(got) - bad if len(got) == len(EXPECTED) else -1))
    text = '\n'.join(lines) + '\n'
    (HERE / 'decisive_out.txt').write_text(text)
    sys.stdout.write(text)
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
