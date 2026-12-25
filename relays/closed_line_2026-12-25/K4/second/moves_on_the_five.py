"""K4, second computation, item 3: the moves' own action on the five as a field along the run.  Exact; no data.

The five is the space of functions on Z/5.  The add L acts by D = diag(e(c x^2 / 5)), the swap P by a matrix V with
V V = 1, det V = 1, V D V the other add, built from the finite Fourier transform F(x, y) = e(lam x y / 5) / sqrt5:
V = eta F on the even functions and beta F on the odd ones, eta = +-1 fixed by det V = 1, beta = +i or -i (one sign is
left).  Four variants are run: c = 1, 2 (the two characters, exchanged by a Galois conjugation) and beta = +i, -i.
All arithmetic is exact, in Z[x] / Phi_60(x) with x = e(1/60), entries kept as integer vectors over a common
denominator.  The doublet: quaternions with coordinates in Q(sqrt2), the swap carrying the quarter (i times its lift).

The field along a run is g = W(run), the product of the letters' matrices (last letter leftmost, the order for which
the doublet's lift U satisfies U rho(x) U^-1 = rho(psi(x)); that is tested here on every run of up to 12 adds).
Asked: on which runs does g go over a closing along T T (g^(2n) = 1, n an odd multiple of the least axis), and are
the fifteen charged hands ever equal.

Compared with the record: B2056's page gives, for the pairs (turn of the cube, action on the five) without the quarter,
5760 odd pairs, a net hand for L on 524, for Q on 2124 and for the four singlets on none.  The same construction is
counted here in the same way as a test that this script's matrices are the record's.
"""
import itertools
import pathlib
import sys
from fractions import Fraction as Q
from math import gcd

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
half = Q(1, 2)

# ---------------------------------------------------------------------------------------------- the ring Z[x]/Phi_60
def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        if u:
            for j, v in enumerate(b):
                out[i + j] += u * v
    return out


def pdivexact(a, b):                      # a / b for integer polynomials (lowest degree first), b monic, exact
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for k in range(len(q) - 1, -1, -1):
        q[k] = a[k + len(b) - 1]
        for j, v in enumerate(b):
            a[k + j] -= q[k] * v
    assert not any(a), 'division not exact'
    return q


def cyclotomic(n):                        # Phi_n by the product over d | n of (x^d - 1)^mu(n/d)
    def mu(m):
        r, p = 1, 2
        while m > 1:
            if m % p == 0:
                m //= p
                if m % p == 0:
                    return 0
                r = -r
            p += 1
        return r
    num, den = [1], [1]
    for d in range(1, n + 1):
        if n % d == 0:
            f = [-1] + [0] * (d - 1) + [1]
            if mu(n // d) == 1:
                num = pmul(num, f)
            elif mu(n // d) == -1:
                den = pmul(den, f)
    return pdivexact(num, den)


M_ORD = 60
PHI = cyclotomic(M_ORD)
DEG = len(PHI) - 1
assert DEG == 16 and PHI == [1, 0, 1, 0, 0, 0, -1, 0, -1, 0, -1, 0, 0, 0, 1, 0, 1]


def reduce_power(k):                      # x^k modulo Phi_60 as an integer vector of length 16
    v = [0] * (k + 1)
    v[k] = 1
    for d in range(k, DEG - 1, -1):
        c = v[d]
        if c:
            for j, u in enumerate(PHI):
                v[d - DEG + j] -= c * u
    return (v + [0] * DEG)[:DEG]


RED = np.array([reduce_power(k) for k in range(2 * DEG - 1)], dtype=np.int64)          # 31 x 16
TENS = np.zeros((DEG, DEG, DEG), dtype=np.int64)
for i_ in range(DEG):
    for j_ in range(DEG):
        TENS[i_, j_] = RED[i_ + j_]
ROOT = np.array([reduce_power(k) for k in range(M_ORD)], dtype=np.int64)               # x^k for k < 60
assert (np.array(reduce_power(M_ORD)) == ROOT[0]).all()                                # x^60 = 1


def smul(a, b):                           # product of two ring elements
    return np.einsum('i,j,ijk->k', a, b, TENS)


class Mat:
    """a 5 x 5 matrix over Q(x): integer numerators (5, 5, 16) over one positive integer denominator, in lowest terms"""
    __slots__ = ('num', 'den')

    def __init__(self, num, den=1):
        num = np.array(num, dtype=np.int64)
        g = int(np.gcd.reduce(np.abs(num).ravel()))
        g = gcd(g, den)
        if g > 1:
            num = num // g
            den //= g
        self.num, self.den = num, den

    def __mul__(self, other):
        t = np.tensordot(self.num, other.num, axes=([1], [0]))                        # a i c j
        return Mat(np.einsum('aicj,ijk->ack', t, TENS), self.den * other.den)

    def key(self):
        return (self.den, self.num.tobytes())

    def trace(self):                      # (numerator vector, denominator)
        return self.num[range(5), range(5)].sum(axis=0), self.den


def const(k):                             # the root of unity x^k as a ring element
    return ROOT[k % M_ORD].copy()


def identity():
    n = np.zeros((5, 5, DEG), dtype=np.int64)
    for a in range(5):
        n[a, a] = const(0)
    return Mat(n)


ZETA5 = 12                                # e(1/5) = x^12
SQRT5 = const(ZETA5) - const(2 * ZETA5) - const(3 * ZETA5) + const(4 * ZETA5)         # the Gauss sum
assert (smul(SQRT5, SQRT5) == 5 * const(0)).all()
IUNIT = 15                                # i = x^15


def weil(c, beta_sign):
    lam = c
    D = np.zeros((5, 5, DEG), dtype=np.int64)
    for x in range(5):
        D[x, x] = const(ZETA5 * (c * x * x % 5))
    PAR = np.zeros((5, 5, DEG), dtype=np.int64)
    for x in range(5):
        PAR[x, (-x) % 5] = const(0)
    # F = sqrt5 / 5 * [e(lam x y / 5)]
    Fn = np.zeros((5, 5, DEG), dtype=np.int64)
    for x in range(5):
        for y in range(5):
            Fn[x, y] = smul(SQRT5, const(ZETA5 * (lam * x * y % 5)))
    F = Mat(Fn, 5)
    par = Mat(PAR)
    one = identity()
    found = []
    for eta in (1, -1):
        coef_e = eta * const(0)
        coef_o = beta_sign * const(IUNIT)
        # V = (eta (1 + Par) / 2 + beta (1 - Par) / 2) F
        A = np.zeros((5, 5, DEG), dtype=np.int64)
        for a in range(5):
            for b in range(5):
                A[a, b] = smul(coef_e, one.num[a, b] + par.num[a, b]) + smul(coef_o, one.num[a, b] - par.num[a, b])
        V = Mat(A, 2) * F
        tr, den = V.trace()
        assert (V * V).key() == one.key(), 'V V = 1 fails'
        # V V = 1, so the eigenvalues are +-1 and det V = (-1)^(number of -1) with that number = (5 - tr V) / 2
        assert not tr[1:].any() and tr[0] % den == 0
        minus = (5 - tr[0] // den)
        assert minus % 2 == 0
        if (minus // 2) % 2 == 0:
            found.append((eta, V, tr[0] // den))
    assert len(found) == 1
    eta, V, trV = found[0]
    return Mat(D), V, par, eta, trV


def order_and_phases(W, par=None):
    """the order N of W and the multiplicity of each eigenvalue e(k/N), exactly:
    m_k = (1/N) sum_j tr(W^j) e(-jk/N).  With par, the same on the even and on the odd functions separately."""
    one = identity()
    powers = [one]
    P = W
    while P.key() != one.key():
        powers.append(P)
        P = P * W
        assert len(powers) <= M_ORD
    N = len(powers)
    assert M_ORD % N == 0
    step = M_ORD // N

    def mults(traces):
        out = []
        for k in range(N):
            acc = np.zeros(DEG, dtype=object)
            for j, (tn, td) in enumerate(traces):
                term = smul(tn, const(-step * j * k))
                acc = acc + np.array([Q(int(v), td) for v in term], dtype=object)
            assert not any(acc[1:]), 'a multiplicity is not rational'
            m = acc[0] / N
            assert m.denominator == 1 and m >= 0
            out.append(int(m))
        return out

    full = mults([p.trace() for p in powers])
    phases = sorted(Q(k, N) for k in range(N) for _ in range(full[k]))
    assert len(phases) == 5 and sum(phases).denominator == 1, 'determinant is not one'
    if par is None:
        return N, tuple(phases)
    wp = [(p * par).trace() for p in powers]
    ev, od = [], []
    for (tn, td), (pn, pd) in zip([p.trace() for p in powers], wp):
        assert td == pd or True
        ev.append((tn * pd + pn * td, 2 * td * pd))
        od.append((tn * pd - pn * td, 2 * td * pd))
    me, mo = mults(ev), mults(od)
    pe = tuple(sorted(Q(k, N) for k in range(N) for _ in range(me[k])))
    po = tuple(sorted(Q(k, N) for k in range(N) for _ in range(mo[k])))
    assert len(pe) == 3 and len(po) == 2
    return N, tuple(phases), pe, po


# ---------------------------------------------------------------------------------------------- the doublet, exactly
class R2:
    """a + b sqrt2 with rational a, b"""
    __slots__ = ('a', 'b')

    def __init__(self, a=0, b=0):
        self.a, self.b = Q(a), Q(b)

    def __add__(self, o):
        return R2(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        return R2(self.a - o.a, self.b - o.b)

    def __neg__(self):
        return R2(-self.a, -self.b)

    def __mul__(self, o):
        return R2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    def key(self):
        return (self.a, self.b)


def qmul(p, q):
    w1, x1, y1, z1 = p
    w2, x2, y2, z2 = q
    return (w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
            w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
            w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
            w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2)


def qconj(p):
    return (p[0], -p[1], -p[2], -p[3])


def qkey(p):
    return tuple(c.key() for c in p)


ZERO, ONE, RT = R2(0), R2(1), R2(0, half)           # RT = sqrt2 / 2
Q1 = (ONE, ZERO, ZERO, ZERO)
QI = (ZERO, ONE, ZERO, ZERO)
QJ = (ZERO, ZERO, ONE, ZERO)
QK = (ZERO, ZERO, ZERO, ONE)
U_L = (RT, -RT, ZERO, ZERO)                         # (1 - i) / sqrt2
U_P = (ZERO, RT, RT, ZERO)                          # (i + j) / sqrt2


def conj_by(u, q):
    return qmul(qmul(u, q), qconj(u))


assert qkey(qmul(U_L, qconj(U_L))) == qkey(Q1) and qkey(qmul(U_P, qconj(U_P))) == qkey(Q1)
assert qkey(conj_by(U_L, QI)) == qkey(QI) and qkey(conj_by(U_L, QJ)) == qkey(qmul(QJ, QI))        # L: a -> a, b -> b a
assert qkey(conj_by(U_P, QI)) == qkey(QJ) and qkey(conj_by(U_P, QJ)) == qkey(QI)                  # P: a <-> b

TRACE_TO_B = {(Q(1), Q(0)): Q(0), (Q(-1), Q(0)): half, (Q(0), half): Q(1, 8), (Q(0), -half): Q(3, 8),
              (half, Q(0)): Q(1, 6), (-half, Q(0)): Q(1, 3), (Q(0), Q(0)): Q(1, 4)}


def xnorm(k, u):
    """X = i^k u with k modulo 4, written with k in {0, 1}"""
    k %= 4
    if k >= 2:
        k -= 2
        u = tuple(-c for c in u)
    return k, u


def xkey(X):
    return (X[0], qkey(X[1]))


def xmul(X, Y):
    return xnorm(X[0] + Y[0], qmul(X[1], Y[1]))


def turn_of(X):
    """X = e(t) U with tr U = 2 cos 2 pi b, 0 <= b <= 1/4: returns (t, b)"""
    k, u = X
    bu = TRACE_TO_B[u[0].key()]
    t = Q(k, 4)
    if bu > Q(1, 4):
        t, bu = (t + half) % 1, half - bu
    return t, bu


# ---------------------------------------------------------------------------------------------- the rule for the hand
def sg(x):
    x = x % 1
    return 0 if x in (0, half) else (1 if x < half else -1)


def S(t, b):
    return sg(t + b) + sg(t - b)


def hand(theta, b):
    """the net hand -S/2 of a state with the phase theta; 'w' if the state stands on a wall, where the rule does not speak"""
    if sg(theta + b) == 0 or sg(theta - b) == 0:
        return 'w'
    return -S(theta, b) // 2


def fifteen(phases, b, t=Q(1, 4)):
    fb = [hand(t - p, b) for p in phases]
    ten = [hand(t + phases[i] + phases[j], b) for i in range(5) for j in range(i + 1, 5)]
    return fb, ten


def least_axis(b):
    return {Q(0): 1, Q(1, 8): 2, Q(1, 6): 3}[b]


def axes_for(order, b, how_many=3, limit=400):
    """the axes n, odd multiples of the least one, with g^(2n) = 1"""
    n0 = least_axis(b)
    return [n for n in range(n0, limit, 2 * n0) if (2 * n) % order == 0][:how_many]


def sym(h):
    return {1: '+', -1: '-', 0: '0', 'w': 'w'}[h]


def all_equal(hands):
    return 'w' not in hands and len(set(hands)) == 1


# ---------------------------------------------------------------------------------------------- runs
def necklaces(n):
    """cyclic words of n letters in L, F with an odd number of F, one for each class of rotations"""
    out = set()
    for w in itertools.product('LF', repeat=n):
        if w.count('F') % 2:
            out.add(min(w[i:] + w[:i] for i in range(n)))
    return sorted(''.join(w) for w in out)


def psi_words(run):
    """the run's automorphism by substitution, first letter first, as the task states it"""
    x, y = 'a', 'b'
    for letter in run:
        steps = ('L',) if letter == 'L' else ('L', 'P')
        for c in steps:
            if c == 'L':
                sub = {'a': 'a', 'b': 'ba'}
            else:
                sub = {'a': 'b', 'b': 'a'}
            x = ''.join(sub[ch] for ch in x)
            y = ''.join(sub[ch] for ch in y)
    return x, y


# the quaternion group as (sign, unit) with unit in '1ijk'
Q8 = {('1', '1'): (1, '1'), ('1', 'i'): (1, 'i'), ('1', 'j'): (1, 'j'), ('1', 'k'): (1, 'k'),
      ('i', '1'): (1, 'i'), ('i', 'i'): (-1, '1'), ('i', 'j'): (1, 'k'), ('i', 'k'): (-1, 'j'),
      ('j', '1'): (1, 'j'), ('j', 'i'): (-1, 'k'), ('j', 'j'): (-1, '1'), ('j', 'k'): (1, 'i'),
      ('k', '1'): (1, 'k'), ('k', 'i'): (1, 'j'), ('k', 'j'): (-1, 'i'), ('k', 'k'): (-1, '1')}
UNIT = {'1': Q1, 'i': QI, 'j': QJ, 'k': QK}


def rho_word(word):
    s, u = 1, '1'
    for ch in word:
        ds, u = Q8[(u, 'i' if ch == 'a' else 'j')]
        s *= ds
    return s, u


def main():
    out = []
    say = out.append
    say('K4 second computation, item 3: the moves\' own action on the five as a field along the run. Exact.')
    say('ring: Z[x]/Phi_60, degree %d; e(1/5) = x^12, i = x^15, sqrt5 = x^12 - x^24 - x^36 + x^48' % DEG)
    say('')

    # ------------------------------------------------------------------ the doublet group
    XL = xnorm(0, U_L)
    XF = xmul(xnorm(1, U_P), XL)                      # the tick: L, then P with its quarter
    xs = {xkey(xnorm(0, Q1)): 0}
    xlist = [xnorm(0, Q1)]
    todo = [0]
    nx = {'L': {}, 'F': {}}
    while todo:
        i = todo.pop()
        for g, G in (('L', XL), ('F', XF)):
            Y = xmul(G, xlist[i])
            k = xkey(Y)
            if k not in xs:
                xs[k] = len(xlist)
                xlist.append(Y)
                todo.append(xs[k])
            nx[g][i] = xs[k]
    say('the doublet with the quarter: %d elements X = i^k U' % len(xlist))

    # ------------------------------------------------------------------ the lift's order, tested on words
    runs = [r for n in range(1, 13) for r in necklaces(n)]
    by_size = [len(necklaces(n)) for n in range(1, 13)]
    say('odd runs of 1 to 12 adds, up to rotation: %s, together %d (the record counts 42 up to 8 and 390 up to 12)'
        % (by_size, len(runs)))
    assert sum(by_size[:8]) == 42 and len(runs) == 390
    ok_last, ok_first = 0, 0
    for r in runs:
        pa, pb = psi_words(r)
        letters = []
        for letter in r:
            letters += ['L'] if letter == 'L' else ['L', 'P']
        for which in ('last', 'first'):
            U = Q1
            for c in letters:
                u = U_L if c == 'L' else U_P
                U = qmul(u, U) if which == 'last' else qmul(U, u)
            good = True
            for word, unit in ((pa, QI), (pb, QJ)):
                s, u = rho_word(word)
                target = UNIT[u] if s == 1 else tuple(-c for c in UNIT[u])
                good &= qkey(conj_by(U, unit)) == qkey(target)
            if which == 'last':
                ok_last += good
            else:
                ok_first += good
    say('U rho(x) U^-1 = rho(psi(x)) for x = a, b:  with the last letter leftmost on %d of %d runs;'
        '  with the first letter leftmost on %d of %d' % (ok_last, len(runs), ok_first, len(runs)))
    assert ok_last == len(runs) and ok_first < len(runs)
    pa, pb = psi_words('F')
    say('the tick: psi(a) = %s, psi(b) = %s' % (pa, pb))
    assert (pa, pb) == ('b', 'ab')
    say('')

    summary = {}
    for c in (1, 2):
        for beta_sign in (1, -1):
            tag = 'c = %d, beta = %si' % (c, '+' if beta_sign == 1 else '-')
            D, V, par, eta, trV = weil(c, beta_sign)
            one = identity()
            say('--- variant %s ---' % tag)
            R = V * D * V
            # inverses by powers: D^5 = 1
            D4 = D * D * D * D
            assert (D4 * D).key() == one.key()
            R4 = V * D4 * V
            say('V V = 1: True;  det V = 1 with tr V = %d (eigenvalues +1 three times, -1 twice);  eta = %+d' % (trV, eta))
            assert trV == 1
            braid = (D * R4 * D).key() == (R4 * D * R4).key()
            Sm = D * R4 * D
            s2 = (Sm * Sm).key() == par.key()
            comm = (par * D).key() == (D * par).key() and (par * V).key() == (V * par).key()
            say('the adds\' own relation L R^-1 L = R^-1 L R^-1 (R = V L V): %s;  (L R^-1 L)^2 = the count\'s sign: %s;'
                '  the count\'s sign commutes with L and V: %s' % (braid, s2, comm))
            assert braid and s2 and comm
            Np, php, pe, po = order_and_phases(par, par)
            say('the count\'s own sign j -> -j: phases %s on the even functions, %s on the odd ones: type 3 + 2, in SU(5)'
                % ([str(p) for p in pe], [str(p) for p in po]))
            Nv, phv, ve, vo = order_and_phases(V, par)
            say('the swap V: phases %s on the 3 and %s on the 2' % ([str(p) for p in ve], [str(p) for p in vo]))

            # the group of the W
            WL, WF = D, V * D
            ML, MF = ((1, 1), (0, 1)), ((1, 1), (1, 0))               # the count matrices modulo 5, F = P L

            def mm(A, B):
                return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % 5 for j in range(2)) for i in range(2))

            ws = {one.key(): 0}
            wlist = [one]
            wmat = [((1, 0), (0, 1))]
            wpar = [0]
            todo = [0]
            nw = {'L': {}, 'F': {}}
            while todo:
                i = todo.pop()
                for g, G, M in (('L', WL, ML), ('F', WF, MF)):
                    Y = G * wlist[i]
                    k = Y.key()
                    Mi = mm(M, wmat[i])
                    p = (wpar[i] + (g == 'F')) % 2
                    if k not in ws:
                        ws[k] = len(wlist)
                        wlist.append(Y)
                        wmat.append(Mi)
                        wpar.append(p)
                        todo.append(ws[k])
                    else:
                        assert wmat[ws[k]] == Mi and wpar[ws[k]] == p, 'the matrix on the five does not tell the counts modulo 5'
                    nw[g][i] = ws[k]
            say('the matrices on the five: %d, each with one count matrix modulo 5 (%d different), %d of them odd'
                % (len(wlist), len(set(wmat)), sum(wpar)))
            assert len(wlist) == 240 and len(set(wmat)) == 240 and sum(wpar) == 120
            wdata = [order_and_phases(W, par) for W in wlist]

            # order against the trace of the count matrix, on the odd elements
            tab = {}
            for i in range(len(wlist)):
                if wpar[i]:
                    M = wmat[i]
                    tr = (M[0][0] + M[1][1]) % 5
                    scalar = M[0][1] == 0 and M[1][0] == 0 and M[0][0] == M[1][1]
                    tab.setdefault((min(tr, 5 - tr) if tr else 0, scalar), set()).add(wdata[i][0])
            say('odd elements: order of W by the trace of the count matrix modulo 5 (up to sign), and whether it is a multiple of 1:')
            for (tr, scalar), orders in sorted(tab.items()):
                say('    trace +-%d%s: order %s' % (tr, ', a multiple of the identity' if scalar else '', sorted(orders)))
            assert tab == {(0, False): {2}, (1, False): {20}, (1, True): {4}, (2, False): {12}}

            # the pairs
            seen = {(0, 0): 0}
            todo = [(0, 0)]
            while todo:
                xi, wi = todo.pop()
                p = seen[(xi, wi)]
                for g in 'LF':
                    y = (nx[g][xi], nw[g][wi])
                    q = (p + (g == 'F')) % 2
                    if y in seen:
                        assert seen[y] == q, 'the parity of the number of swaps is not a function of the pair'
                    else:
                        seen[y] = q
                        todo.append(y)
            odd = [y for y, p in seen.items() if p]
            say('pairs (doublet, five): %d, with an odd number of swaps %d' % (len(seen), len(odd)))
            assert len(seen) == 11520 and len(odd) == 5760

            # the record's own count (B2056, no quarter on the doublet): hands of the pieces by the 3 and the 2
            cnt = {'nu': 0, 'e': 0, 'u': 0, 'd': 0, 'Q': 0, 'L': 0}
            for xi, wi in odd:
                k, u = xlist[xi]
                bu = TRACE_TO_B[u[0].key()]                # U alone: the phase is the five's own
                N, ph, p3, p2 = wdata[wi]
                d3, d2 = sum(p3) % 1, sum(p2) % 1
                pieces = {'nu': [Q(0)], 'e': [d2], 'u': [p3[i] + p3[j] for i in range(3) for j in range(i + 1, 3)],
                          'd': [p3[i] + p3[j] + d2 for i in range(3) for j in range(i + 1, 3)],
                          'Q': [a + b for a in p3 for b in p2], 'L': [d3 + b for b in p2]}
                for name, phs in pieces.items():
                    if sum(S(x, bu) for x in phs) != 0:
                        cnt[name] += 1
            say('the record\'s count made again (B2056, no quarter): a net hand for L on %d, Q on %d, nu, e, u, d on %d, %d, %d, %d'
                '  (the record: 524, 2124, 0, 0, 0, 0)' % (cnt['L'], cnt['Q'], cnt['nu'], cnt['e'], cnt['u'], cnt['d']))
            assert (cnt['L'], cnt['Q'], cnt['nu'], cnt['e'], cnt['u'], cnt['d']) == (524, 2124, 0, 0, 0, 0)

            # the question: the field g = W along the run, the doublet with its quarter
            table = {}
            for xi, wi in odd:
                t, b = turn_of(xlist[xi])
                N, ph = wdata[wi][0], wdata[wi][1]
                table[(b, ph, N, t)] = table.get((b, ph, N, t), 0) + 1
            say('odd pairs by the turn of the cube and the class of W (phases as fractions of a turn); hands at phase 1/4 + weight:')
            say('    turn b | phases of W | order | pairs (t = 1/4, t = 3/4) | axes that close | five-bar | ten | fifteen equal | equal with the ten\'s sign turned')
            any_balanced = 0
            goes_least = {}
            total_hand = {}
            for b in (Q(0), Q(1, 8), Q(1, 6), Q(1, 4)):
                classes = sorted({(ph, N) for (bb, ph, N, t) in table if bb == b}, key=lambda z: (z[1], z[0]))
                for ph, N in classes:
                    n1, n3 = table.get((b, ph, N, Q(1, 4)), 0), table.get((b, ph, N, Q(3, 4)), 0)
                    if b == Q(1, 4):
                        continue
                    ax = axes_for(N, b)
                    fb, ten = fifteen(ph, b)
                    eq = all_equal(fb + ten)
                    eq_turned = all_equal(fb + [h if h == 'w' else -h for h in ten])
                    if ax:
                        assert 'w' not in fb + ten, 'a state on a wall on a closing'
                    any_balanced += eq or eq_turned
                    total_hand[b] = total_hand.get(b, 0) + n1 + n3
                    if ax and ax[0] == least_axis(b):
                        goes_least[b] = goes_least.get(b, 0) + n1 + n3
                    say('    %-4s | %-34s | %2d | %4d, %4d | %-13s | %s | %s | %s | %s'
                        % (b, ' '.join(str(p) for p in ph), N, n1, n3, (str(ax)[1:-1] + ', ...') if ax else 'none',
                           ''.join(sym(h) for h in fb), ''.join(sym(h) for h in ten), eq, eq_turned))
                if b == Q(1, 4):
                    say('    1/4  | (a half turn: no hand, and no closing keeps the state) | pairs %d'
                        % sum(v for (bb, ph, N, t), v in table.items() if bb == b))
            say('W = 1 on an odd pair: %s' % any(wdata[wi][0] == 1 for xi, wi in odd))
            say('pairs with a hand: %s; of them the moves\' field goes over the least axis on %s'
                % ({str(b): v for b, v in sorted(total_hand.items())}, {str(b): v for b, v in sorted(goes_least.items())}))
            say('classes with the fifteen hands equal (either sign of the ten): %d' % any_balanced)

            # the runs themselves
            per = {}
            listed = []
            shortest = {}
            for r in runs:
                xi, wi = 0, 0
                for letter in r:
                    xi, wi = nx[letter][xi], nw[letter][wi]
                t, b = turn_of(xlist[xi])
                N, ph = wdata[wi][0], wdata[wi][1]
                M = wmat[wi]
                key = (str(b), N)
                per[key] = per.get(key, 0) + 1
                if b != Q(1, 4):
                    ax = axes_for(N, b)
                    if ax and ax[0] == least_axis(b) and len(r) <= 6:
                        listed.append('%s (b = %s, order %d, trace %d mod 5)' % (r, b, N, (M[0][0] + M[1][1]) % 5))
                    if ax and ax[0] == least_axis(b) and str(b) not in shortest:
                        shortest[str(b)] = '%s (%d adds, order %d)' % (r, len(r), N)
            say('the 390 runs by (turn b, order of W): %s' % ', '.join('(%s, %d): %d' % (k[0], k[1], v) for k, v in sorted(per.items())))
            n_hand = sum(v for k, v in per.items() if k[0] != '1/4')
            n_least = sum(v for k, v in per.items() if (k[0] != '1/4' and k[1] == 2) or (k[0] == '1/8' and k[1] == 4))
            n_larger = sum(v for k, v in per.items() if k[0] == '1/8' and k[1] in (12, 20))
            say('runs with a hand: %d; the moves\' field goes over the least axis on %d, over a larger axis only on %d, over none on %d'
                % (n_hand, n_least, n_larger, n_hand - n_least - n_larger))
            say('runs of up to 6 adds on which it goes over the least axis: %s' % ('; '.join(listed) if listed else 'none'))
            say('the shortest run on which it goes over the least axis, by the turn b: %s'
                % '; '.join('b = %s: %s' % kv for kv in sorted(shortest.items())))
            say('')
            summary[tag] = (tuple(sorted(per.items())), any_balanced, tuple(sorted(goes_least.items())), tuple(sorted(shortest.items())))

    same = len(set(summary.values())) == 1
    say('the four variants give the same table of runs, the same counts and no balanced class: %s' % same)
    assert same
    text = '\n'.join(out) + '\n'
    (HERE / 'moves_on_the_five_out.txt').write_text(text)
    sys.stdout.write(text)


if __name__ == '__main__':
    main()
