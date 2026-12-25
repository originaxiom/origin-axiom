"""K2, the hostile reader: the count, the turns, the least axes, the cover words and the first homologies, made again.

Standard library only; exact; no data.  Nothing is imported from the two computations.  The routes here are not
theirs:
  * the classes are counted by listing every binary word and keeping the least rotation, and again by the
    closed formula for necklaces of odd weight, (1 / 2m) * sum over odd d dividing m of phi(d) 2^(m/d)
    (the first computation lists; the second lists and uses Burnside's lemma without that formula);
  * rho is taken in 2 x 2 matrices over the Gaussian integers (i -> diag(i, -i), j -> [[0, 1], [-1, 0]]),
    psi is applied to the matrices letter by letter, and the turn of the cube is read as a permutation of the
    four body diagonals of the cube (the 24 rotations are the 24 permutations): identity, a cycle of four,
    a cycle of three, anything of order 2 mean nothing, a quarter, a third, a half;
  * the least axis is the least n with (T T)^n acting as the identity on V, T -> -C;
  * the matrix of psi psi on Z^2 is compared with the product of the cover word's letters of each kept table;
  * the three first homologies come from a Smith form computed here by gcds of minors.
Both kept tables are read (read only) and compared with what is computed here, column by column.
Writes own_turns_out.txt.  Exit status 0 if every line holds.
"""
import itertools
import pathlib
import sys
from math import gcd

HERE = pathlib.Path(__file__).resolve().parent
OUT = []
BAD = []


def say(ok, text):
    OUT.append(('holds: ' if ok else 'FAILS: ') + text)
    if not ok:
        BAD.append(text)


# ---------------------------------------------------------------- classes
def classes(maxadds=8):
    out = []
    for m in range(1, maxadds + 1):
        seen = set()
        for bits in itertools.product('LF', repeat=m):
            if bits.count('F') % 2 == 0:
                continue
            w = ''.join(bits)
            rep = min(w[i:] + w[:i] for i in range(m))            # 'F' < 'L': another representative than theirs
            if rep not in seen:
                seen.add(rep)
                out.append(rep)
    return out


def phi(d):
    return sum(1 for k in range(1, d + 1) if gcd(k, d) == 1)


def odd_necklaces(m):
    """Binary necklaces of length m with an odd number of F."""
    total = sum(phi(d) * 2 ** (m // d) for d in range(1, m + 1, 2) if m % d == 0)
    assert total % (2 * m) == 0
    return total // (2 * m)


def canonical(run):
    """The representative both tables use: the least rotation with L before F."""
    key = lambda s: s.replace('L', '0').replace('F', '1')
    return min((run[i:] + run[:i] for i in range(len(run))), key=key)


# ---------------------------------------------------------------- free group words and psi
def red(w):
    out = []
    for g in w:
        if out and out[-1] == -g:
            out.pop()
        else:
            out.append(g)
    return tuple(out)


def inv(w):
    return tuple(-g for g in reversed(w))


def psi_words(run):
    x, y = (1,), (2,)
    for c in run.replace('F', 'LP'):
        img = {1: (1,), 2: (2, 1)} if c == 'L' else {1: (2,), 2: (1,)}
        sub = lambda w: red(sum((img[g] if g > 0 else inv(img[-g]) for g in w), ()))
        x, y = sub(x), sub(y)
    return x, y


# ---------------------------------------------------------------- 2 x 2 matrices over the Gaussian integers
def gmul(p, q):
    (a, b), (c, d) = p
    (e, f), (g, h) = q
    return ((a * e + b * g, a * f + b * h), (c * e + d * g, c * f + d * h))


I2 = ((1, 0), (0, 1))
QI = ((1j, 0), (0, -1j))
QJ = ((0, 1), (-1, 0))
QK = gmul(QI, QJ)
UNITS = {'i': QI, 'j': QJ, 'k': QK}


def ginv(p):                     # determinant 1
    (a, b), (c, d) = p
    return ((d, -b), (-c, a))


def rho(w):
    out = I2
    for g in w:
        e = QI if abs(g) == 1 else QJ
        out = gmul(out, e if g > 0 else ginv(e))
    return out


def as_signed_axis(m):
    for idx, name in enumerate('ijk'):
        u = UNITS[name]
        if m == u:
            return idx, 1
        if m == tuple(tuple(-z for z in row) for row in u):
            return idx, -1
    raise ValueError('not plus or minus i, j, k')


def turn_matrix(run):
    """C with C e_x = the direction of rho(psi(x)), x = a, b, a b; from the words psi(a), psi(b)."""
    pa, pb = psi_words(run)
    C = [[0] * 3 for _ in range(3)]
    for col, w in enumerate((pa, pb, red(pa + pb))):
        row, s = as_signed_axis(rho(w))
        C[row][col] = s
    return C


R_L = [[1, 0, 0], [0, 0, 1], [0, -1, 0]]        # i -> i, j -> j i = -k, k -> j
R_P = [[0, 1, 0], [1, 0, 0], [0, 0, -1]]        # i <-> j, k -> -k


def mmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def turn_by_letters(run, last_leftmost):
    C = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    for c in run.replace('F', 'LP'):
        R = R_L if c == 'L' else R_P
        C = mmul(R, C) if last_leftmost else mmul(C, R)
    return C


DIAGONALS = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)]


def diagonal_permutation(C):
    perm = []
    for d in DIAGONALS:
        v = tuple(sum(C[i][k] * d[k] for k in range(3)) for i in range(3))
        if v[0] < 0:
            v = tuple(-x for x in v)
        perm.append(DIAGONALS.index(v))
    return perm


def cycle_type(perm):
    seen, out = set(), []
    for s in range(len(perm)):
        if s not in seen:
            n, k = 0, s
            while k not in seen:
                seen.add(k)
                k = perm[k]
                n += 1
            out.append(n)
    return tuple(sorted(out))


TURN = {(1, 1, 1, 1): 'nothing', (4,): 'a quarter', (1, 3): 'a third', (2, 2): 'a half', (1, 1, 2): 'a half'}
ID3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]


def least_axis(C):
    """The least n with (T T)^n the identity on V, T -> -C; None for a half turn (B2064, theorem 1: no hand)."""
    T = [[-x for x in row] for row in C]
    TT = mmul(T, T)
    if TT == ID3 and C != ID3:
        return None
    n, M = 1, TT
    while M != ID3:
        M, n = mmul(M, TT), n + 1
    return n


# ---------------------------------------------------------------- Z^2 and the first homologies
def abel(run):
    pa, pb = psi_words(run)
    e = lambda w, x: sum((1 if g > 0 else -1) for g in w if abs(g) == x)
    return [[e(pa, 1), e(pb, 1)], [e(pa, 2), e(pb, 2)]]


def smith2(M):
    """Invariant factors of a 2 x 2 integer matrix with non-zero determinant, from the gcd of its entries."""
    det = abs(M[0][0] * M[1][1] - M[0][1] * M[1][0])
    assert det
    d1 = gcd(gcd(abs(M[0][0]), abs(M[0][1])), gcd(abs(M[1][0]), abs(M[1][1])))
    return [d1, det // d1]


def join(orders):
    """Z/k1 + Z/k2 + ... in invariant factors, as the tables print it."""
    primes = {}
    for k in orders:
        p = 2
        while k > 1:
            q = 1
            while k % p == 0:
                k //= p
                q *= p
            if q > 1:
                primes.setdefault(p, []).append(q)
            p += 1
    width = max((len(v) for v in primes.values()), default=0)
    fac = [1] * width
    for p, v in primes.items():
        for idx, q in enumerate(sorted(v, reverse=True)):
            fac[idx] *= q
    fac = sorted(fac)
    return ' + '.join('Z/%d' % f for f in fac) if fac else '0'


def homologies(run, n):
    A = abel(run)
    one = lambda B: [[B[0][0] - 1, B[0][1]], [B[1][0], B[1][1] - 1]]
    A2 = mmul(A, A)
    An = [[1, 0], [0, 1]]
    for _ in range(2 * n):
        An = mmul(An, A)
    return (join([2 * n] + smith2(one(A))), join([n] + smith2(one(A2))), join(smith2(one(An))))


def word_matrix(w, reverse):
    M = [[1, 0], [0, 1]]
    for c in (reversed(w) if reverse else w):
        M = mmul(M, [[1, 1], [0, 1]] if c == 'L' else [[1, 0], [1, 1]])
    return M


def read(path):
    lines = path.read_text().strip().split('\n')
    head = lines[0].split('\t')
    return {r.split('\t')[0]: dict(zip(head, r.split('\t'))) for r in lines[1:]}


def main():
    cl = classes()
    by_size = [sum(1 for r in cl if len(r) == m) for m in range(1, 9)]
    formula = [odd_necklaces(m) for m in range(1, 9)]
    say(len(cl) == 42 and by_size == formula == [1, 1, 2, 2, 4, 6, 10, 16],
        'classes of odd runs of 1 to 8 adds: %s by listing, %s by the formula for necklaces of odd weight; in all %d' % (by_size, formula, len(cl)))
    say(sum(by_size[:5]) == 10, 'classes of up to five adds: %d (PLAN.md, in its paragraph on what was explored, says eleven)' % sum(by_size[:5]))

    info, order_ok, det_ok, l_ok = {}, 0, 0, 0
    for run in cl:
        C = turn_matrix(run)
        order_ok += (turn_by_letters(run, True) == C)
        det_ok += (C[0][0] * (C[1][1] * C[2][2] - C[1][2] * C[2][1]) - C[0][1] * (C[1][0] * C[2][2] - C[1][2] * C[2][0])
                   + C[0][2] * (C[1][0] * C[2][1] - C[1][1] * C[2][0]) == 1)
        pa, pb = psi_words(run)
        l_ok += (red(pa + pb + inv(pa) + inv(pb)) == (2, 1, -2, -1))            # psi(l) = l^-1 as a word
        info[canonical(run)] = (TURN[cycle_type(diagonal_permutation(C))], least_axis(C), C)
    say(order_ok == 42 and det_ok == 42, 'the turn read from the words psi(a), psi(b) is the product of the letters\' turns with the last letter leftmost on %d of 42 runs, and is a rotation on %d' % (order_ok, det_ok))
    other = sum(turn_by_letters(r, False) == turn_matrix(r) for r in cl)
    say(True, 'with the first letter leftmost the product is the same matrix on %d of 42 runs only (so the order had to be checked); its class of turn is the same on %d of 42' % (
        other, sum(TURN[cycle_type(diagonal_permutation(turn_by_letters(r, False)))] == info[canonical(r)][0] for r in cl)))
    say(l_ok == 42, 'psi(l) = l^-1 as reduced words on %d of 42 runs' % l_ok)
    tally = {}
    for t, n, _ in info.values():
        tally[t] = tally.get(t, 0) + 1
    say(tally == {'nothing': 2, 'a quarter': 14, 'a third': 12, 'a half': 14},
        'turns, as permutations of the four body diagonals: nothing %d, a quarter %d, a third %d, a half %d; with a hand %d' % (
            tally.get('nothing', 0), tally.get('a quarter', 0), tally.get('a third', 0), tally.get('a half', 0), 42 - tally.get('a half', 0)))
    axes = {t: sorted(set(n for tt, n, _ in info.values() if tt == t), key=str) for t in tally}
    say(axes == {'nothing': [1], 'a quarter': [2], 'a third': [3], 'a half': [None]},
        'least n with (T T)^n the identity on V: 1 for nothing, 2 for a quarter, 3 for a third; a half turn is left out (T T is the identity on V there, and B2064 gives it no hand)')
    family = [(m, info[canonical('L' * (m - 1) + 'F')][0]) for m in range(1, 9)]
    say([t for _, t in family] == ['a third', 'a quarter', 'a third', 'a half'] * 2,
        'the runs L^(m-1) F, m = 1 to 8: %s' % ', '.join('%d %s' % f for f in family))
    say(info['LLF'][0] == 'a third' and info['LLF'][1] == 3 and info['LF'][0] == 'a quarter' and info['LF'][1] == 2,
        'L L F (three adds, one swap; PLAN.md\'s "add, add, tick") turns the cube by a third and has least axis 3; the run with one swap and least axis 2 is L F (two adds)')

    for label, sub, cols in (('first', 'first', ('turn', 'n', 'cover_word', 'first_homology_of_the_runs_group', 'first_homology', 'first_homology_of_cyclic_cover')),
                             ('second', 'second', ('turn', 'n', 'cover word', 'first homology of the closed space', 'first homology', None))):
        path = HERE.parent / sub / 'closings_table.tsv'
        try:
            rows = read(path)
        except OSError:
            say(False, 'the kept table of the %s computation could not be read' % label)
            continue
        same_runs = sorted(rows) == sorted(info)
        t_ok = n_ok = w_ok = h_ok = 0
        for run, (t, n, C) in info.items():
            r = rows.get(run, {})
            t_ok += r.get(cols[0]) in (t, 'none' if t == 'nothing' else t)
            n_ok += r.get(cols[1]) in ((str(n),) if n else ('-', 'none'))
            w = r.get(cols[2], '')
            A = abel(run)
            w_ok += bool(w) and len(w) == 2 * len(run) and (mmul(A, A) in (word_matrix(w, True), word_matrix(w, False)))
            if n:
                hg, h2, hc = homologies(run, n)
                h_ok += (r.get(cols[3]) == hg and r.get(cols[4]) == h2 and (cols[5] is None or r.get(cols[5]) == hc))
        say(same_runs and t_ok == 42 and n_ok == 42 and w_ok == 42 and h_ok == 28,
            'the %s computation\'s kept table: the same 42 runs: %s; turn the same on %d of 42; least axis on %d of 42; the product of the cover word\'s letters is the matrix of psi psi on %d of 42; the first homologies (of Gamma, of its subgroup of index 2%s) on %d of 28' % (
                label, 'yes' if same_runs else 'no', t_ok, n_ok, w_ok, ', of the kernel of T -> Z/2n' if cols[5] else '', h_ok))
    OUT.append('%d of %d lines hold' % (len(OUT) - len(BAD), len(OUT)))
    text = '\n'.join(OUT) + '\n'
    (HERE / 'own_turns_out.txt').write_text(text)
    sys.stdout.write(text)
    return 1 if BAD else 0


if __name__ == '__main__':
    sys.exit(main())
