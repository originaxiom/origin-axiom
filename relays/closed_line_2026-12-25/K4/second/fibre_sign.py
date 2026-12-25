"""K4, second computation, the second half of item 4: a sign of type 3 + 2 on the fibre.  Exact; no data.

The sign: the holonomy s = diag(1, 1, 1, -1, -1) of SU(5) along a parity of the counts, a homomorphism eps of the
free group on a, b to +-1 (three of them: the count of a, the count of b, both together), which the run must keep:
eps(psi(x)) = eps(x).  Then the relations T x T^-1 = psi(x) ask of the field g along T only that it commute with s.

What is computed:
 1. On every odd run of up to 12 adds: which parities the run keeps, against the turn it gives the cube; and that the
    unit c of a kept parity (c rho(x) c^-1 = eps(x) rho(x); c = j, i, k for the three) commutes with the run's lift U
    whenever the run has a hand.  So a state that feels the sign is the common point's doublet in another frame with
    the same T, and its hand is told by the same rule with the phase of g on its weight.
 2. The condition for going over the closing is unchanged (the sign is +1 round l and round T T): g^(2n) = 1.
    The fields are now classes of pairs (s, g) with g in S(U(3) x U(2)): three phases on the 3 and two on the 2.
    They are listed on the least axis with the hand of each piece: d (five-bar on the 3), L (five-bar on the 2),
    u (ten, 3 with 3), Q (ten, 3 with 2), e (ten, 2 with 2) and the neutral one.
"""
import itertools
import pathlib
import sys
from fractions import Fraction as Q

HERE = pathlib.Path(__file__).resolve().parent
half = Q(1, 2)


# ------------------------------------------------------------------ quaternions with coordinates a + b sqrt2, exactly
def rmul(x, y):
    return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def radd(*xs):
    return (sum(x[0] for x in xs), sum(x[1] for x in xs))


def rneg(x):
    return (-x[0], -x[1])


def qmul(p, q):
    w1, x1, y1, z1 = p
    w2, x2, y2, z2 = q
    return (radd(rmul(w1, w2), rneg(rmul(x1, x2)), rneg(rmul(y1, y2)), rneg(rmul(z1, z2))),
            radd(rmul(w1, x2), rmul(x1, w2), rmul(y1, z2), rneg(rmul(z1, y2))),
            radd(rmul(w1, y2), rneg(rmul(x1, z2)), rmul(y1, w2), rmul(z1, x2)),
            radd(rmul(w1, z2), rmul(x1, y2), rneg(rmul(y1, x2)), rmul(z1, w2)))


def qconj(p):
    return (p[0], rneg(p[1]), rneg(p[2]), rneg(p[3]))


Z, O, RT = (Q(0), Q(0)), (Q(1), Q(0)), (Q(0), half)
Q1, QI, QJ, QK = (O, Z, Z, Z), (Z, O, Z, Z), (Z, Z, O, Z), (Z, Z, Z, O)
U_L = (RT, rneg(RT), Z, Z)                # (1 - i) / sqrt2 : a -> a, b -> b a
U_P = (Z, RT, RT, Z)                      # (i + j) / sqrt2 : a <-> b


def conj_by(u, q):
    return qmul(qmul(u, q), qconj(u))


assert conj_by(U_L, QI) == QI and conj_by(U_L, QJ) == qmul(QJ, QI)
assert conj_by(U_P, QI) == QJ and conj_by(U_P, QJ) == QI
TURN = {(Q(1), Q(0)): 'none', (Q(-1), Q(0)): 'none', (Q(0), half): 'a quarter', (Q(0), -half): 'a quarter',
        (half, Q(0)): 'a third', (-half, Q(0)): 'a third', (Q(0), Q(0)): 'a half'}
PARITIES = [('the count of a', (1, 0), QJ, 'j'), ('the count of b', (0, 1), QI, 'i'), ('both together', (1, 1), QK, 'k')]
for _name, (ea, eb), c, _u in PARITIES:
    assert conj_by(c, QI) == (QI if ea == 0 else tuple(rneg(x) for x in QI))
    assert conj_by(c, QJ) == (QJ if eb == 0 else tuple(rneg(x) for x in QJ))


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


def lift(run):
    U = Q1
    for letter in run:
        for c in (('L',) if letter == 'L' else ('L', 'P')):
            U = qmul(U_L if c == 'L' else U_P, U)
    return U


# ------------------------------------------------------------------ the rule and the closing
def sg(x):
    x = x % 1
    return 0 if x in (0, half) else (1 if x < half else -1)


def closes(theta, b, n):
    return all((n * (2 * theta + 2 * s * b)) % 1 == half for s in (1, -1))


def hand(phi, b):
    theta = Q(1, 4) + phi
    assert sg(theta + b) and sg(theta - b)
    return -(sg(theta + b) + sg(theta - b)) // 2


def sym(h):
    return {1: '+', -1: '-', 0: '0'}[h]


def pieces(p3, p2, b):
    """the hands, piece by piece: d, L, u, Q, e, nu"""
    d = [hand(-x, b) for x in p3]
    L = [hand(-x, b) for x in p2]
    u = [hand(p3[i] + p3[j], b) for i in range(3) for j in range(i + 1, 3)]
    Qd = [hand(x + y, b) for x in p3 for y in p2]
    e = [hand(p2[0] + p2[1], b)]
    nu = [hand(Q(0), b)]
    return d, L, u, Qd, e, nu


def group_left(p3, p2):
    def part(ps):
        return sorted((ps.count(x) for x in set(ps)), reverse=True)
    m3, m2 = part(list(p3)), part(list(p2))
    name = 'S(' + ' x '.join('U(%d)' % m for m in m3 + m2) + ')'
    return name, sum(m * m for m in m3 + m2) - 1


def main():
    out = []
    say = out.append
    say('K4 second computation: a sign of type 3 + 2 on the fibre. Exact.')
    say('')
    say('1. THE PARITIES A RUN KEEPS (390 odd runs of up to 12 adds)')
    tab = {}
    commute_checked = commute_ok = axis_ok = axis_checked = 0
    for n in range(1, 13):
        for r in necklaces(n):
            pa, pb = psi_words(r)
            U = lift(r)
            turn = TURN[U[0]]
            kept = []
            for name, (ea, eb), c, uname in PARITIES:
                va = (ea * pa.count('a') + eb * pa.count('b')) % 2
                vb = (ea * pb.count('a') + eb * pb.count('b')) % 2
                if (va, vb) == (ea, eb):
                    kept.append((name, c, uname))
                    if turn != 'a half':
                        commute_checked += 1
                        commute_ok += conj_by(c, U) == U
                    if turn == 'a quarter':
                        axis_checked += 1
                        vec = dict(zip('ijk', U[1:]))
                        axis_ok += all(v == Z for k, v in vec.items() if k != uname) and vec[uname] != Z
            tab.setdefault(turn, {}).setdefault(len(kept), 0)
            tab[turn][len(kept)] += 1
    for turn in ('none', 'a quarter', 'a third', 'a half'):
        say('   the cube turned by %-9s: %3d runs; parities kept: %s'
            % (turn, sum(tab[turn].values()), ', '.join('%d on %d runs' % (k, v) for k, v in sorted(tab[turn].items()))))
    assert tab['none'] == {3: sum(tab['none'].values())} and tab['a quarter'] == {1: sum(tab['a quarter'].values())}
    assert tab['a third'] == {0: sum(tab['a third'].values())}
    say('   a kept parity\'s unit commutes with the lift U, on the runs that have a hand: %d of %d' % (commute_ok, commute_checked))
    say('   on a quarter turn the one kept parity is that of the turn\'s own axis: %d of %d' % (axis_ok, axis_checked))
    assert commute_ok == commute_checked and axis_ok == axis_checked
    say('   so: the sign can sit on the fibre of every run that leaves the cube unturned (three ways) or turns it by a quarter')
    say('   (one way), and of no run that turns it by a third, the tick among them.  Where it sits, the states that feel it')
    say('   have the same T, so the same rule for the hand, with the phase of g on their weight.')
    say('')
    say('2. THE FIELDS THAT COMMUTE WITH THE SIGN, on the least axis: three phases on the 3, two on the 2')
    for name, b, n in (('none', Q(0), 1), ('a quarter', Q(1, 8), 2)):
        N = 2 * n
        allowed = [k for k in range(N) if closes(Q(1, 4) - Q(k, N), b, n)]
        assert allowed == list(range(N))
        rows = []
        for t3 in itertools.combinations_with_replacement(range(N), 3):
            for t2 in itertools.combinations_with_replacement(range(N), 2):
                if (sum(t3) + sum(t2)) % N:
                    continue
                p3, p2 = [Q(k, N) for k in t3], [Q(k, N) for k in t2]
                ok = closes(Q(1, 4), b, n) and all(closes(Q(1, 4) + x + y, b, n) for x in p3 + p2 for y in p3 + p2)
                assert ok
                rows.append((p3, p2))
        say('   --- the cube turned by %s, axis %d: %d classes of (s, g) ---' % (name, n, len(rows)))
        say('   phases on the 3 | on the 2 | group left, dimension | d | L | u | Q | e | nu | fifteen equal')
        n_eq = 0
        for p3, p2 in rows:
            d, L, u, Qd, e, nu = pieces(p3, p2, b)
            eq = len(set(d + L + u + Qd + e)) == 1
            n_eq += eq
            gname, dim = group_left(p3, p2)
            say('   %-12s | %-8s | %-34s %2d | %s | %s | %s | %s | %s | %s | %s'
                % (' '.join(map(str, p3)), ' '.join(map(str, p2)), gname, dim, ''.join(map(sym, d)), ''.join(map(sym, L)),
                   ''.join(map(sym, u)), ''.join(map(sym, Qd)), ''.join(map(sym, e)), ''.join(map(sym, nu)), eq))
            if eq:
                assert all(x == 0 for x in p3 + p2)
        say('   classes with the fifteen charged hands equal: %d' % n_eq)
        assert n_eq == 1
    say('   so with the sign on the fibre and the least axis the still field is again the one field with equal hands; the group')
    say('   left is S(U(3) x U(2)), of dimension 12, and d, L, u, Q, e and the neutral state all have one hand.')
    say('   The sign put along T as well (g = s, the line "0 0 0 | 1/2 1/2") gives L and Q the other hand.')
    say('')
    say('3. LARGER AXES with the sign on the fibre: n = m times the least axis')
    say('   turn | m | n | classes of (s, g) | fifteen equal, with a hand | of them with the group S(U(3) x U(2)) left')
    for name, b, n0 in (('none', Q(0), 1), ('a quarter', Q(1, 8), 2)):
        for m in (1, 3, 5, 7, 9, 11, 13):
            n = n0 * m
            N = 2 * n
            h = [hand(Q(k, N), b) for k in range(N)]
            total = eq_n = sm = 0
            for t3 in itertools.combinations_with_replacement(range(N), 3):
                s3 = sum(t3)
                for t2 in itertools.combinations_with_replacement(range(N), 2):
                    if (s3 + sum(t2)) % N:
                        continue
                    total += 1
                    ks = t3 + t2
                    h0 = h[(-ks[0]) % N]
                    if h0 == 0 or any(h[(-k) % N] != h0 for k in ks):
                        continue
                    if any(h[(ks[i] + ks[j]) % N] != h0 for i in range(5) for j in range(i + 1, 5)):
                        continue
                    eq_n += 1
                    sm += len(set(t3)) == 1 and len(set(t2)) == 1
            say('   %-9s | %2d | %2d | %6d | %3d | %d' % (name, m, n, total, eq_n, sm))
    text = '\n'.join(out) + '\n'
    (HERE / 'fibre_sign_out.txt').write_text(text)
    sys.stdout.write(text)


if __name__ == '__main__':
    main()
