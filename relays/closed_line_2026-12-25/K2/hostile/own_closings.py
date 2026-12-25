"""K2, the hostile reader: the 28 closings by the record's route, in the reader's own lines, against both kept tables.

Needs SnapPy (3.3.2 was used): a second program, not a decisive script.  No data.  Nothing is imported from the
two computations.  This is the computation the reader made before opening the two folders, tidied; the route is
the record's (B2064's script larger_runs.py): the bundle 'b++' + w, the homological longitude,
the perpendicular slope that meets it once, the filling (n p, n q).  It is the first computation's route too, so
it is a repetition and not a new route; what it adds is that a third hand wrote it and that the numbers of both
tables are compared with it to 6 places.
Compared: cover volume, length of T T on the maximal cusp, n times that length, and for the closings SnapPy
solves with tetrahedra of one or both orientations the closed volume and the length of the axis.
One thing is added: on an axis of order n a twist is only defined modulo 1/n of a turn, so "no twist" is asked
again of the core of the cyclic manifold cover, where it is defined modulo a whole turn.
Writes own_closings_out.txt.  Exit status 0 if every number agrees.
"""
import warnings
warnings.filterwarnings('ignore')
import itertools
import pathlib
import sys
from math import gcd

sys.dont_write_bytecode = True
import snappy

HERE = pathlib.Path(__file__).resolve().parent
SOLVED = ('all tetrahedra positively oriented', 'contains negatively oriented tetrahedra')


def r6(x):
    return '%.6f' % (round(float(x), 6) + 0.0)


def classes(maxadds=8):
    out = []
    key = lambda s: s.replace('L', '0').replace('F', '1')
    for m in range(1, maxadds + 1):
        seen = set()
        for bits in itertools.product('LF', repeat=m):
            if bits.count('F') % 2 == 0:
                continue
            w = ''.join(bits)
            rep = min((w[i:] + w[:i] for i in range(m)), key=key)
            if rep not in seen:
                seen.add(rep)
                out.append(rep)
    return out


def mmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


R_L = [[1, 0, 0], [0, 0, 1], [0, -1, 0]]
R_P = [[0, 1, 0], [1, 0, 0], [0, 0, -1]]
ID3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]


def least_axis(run):
    C = ID3
    for c in run.replace('F', 'LP'):
        C = mmul(R_L if c == 'L' else R_P, C)
    CC = mmul(C, C)
    if CC == ID3 and C != ID3:
        return None
    n, M = 1, CC
    while M != ID3:
        M, n = mmul(M, CC), n + 1
    return n


def cover_word(run):
    w, flip = '', False
    for c in run.replace('F', 'LP') * 2:
        if c == 'P':
            flip = not flip
        else:
            w += 'R' if flip else 'L'
    return w


def slopes(M):
    def betti_one(p, q):
        N = M.copy()
        N.dehn_fill((p, q), 0)
        return N.homology().betti_number() == 1
    cand = [(p, q) for p in range(0, 12) for q in range(-11, 12) if gcd(p, q) == 1 and (p > 0 or q > 0)]
    ls = [s for s in cand if betti_one(*s)]
    assert len(ls) == 1, ls
    l = ls[0]
    tr = M.cusp_neighborhood().translations(0)
    a, b = complex(tr[0]), complex(tr[1])
    L = l[0] * a + l[1] * b
    cs = [(p, q) for p in range(0, 41) for q in range(-40, 41) if gcd(p, q) == 1 and (p > 0 or q > 0)
          and abs(p * l[1] - q * l[0]) == 1 and abs(((p * a + q * b) / L).real) < 1e-7]
    assert len(cs) == 1, cs
    return l, cs[0]


def read(path):
    lines = path.read_text().strip().split('\n')
    head = lines[0].split('\t')
    return {r.split('\t')[0]: dict(zip(head, r.split('\t'))) for r in lines[1:]}


def main():
    first = read(HERE.parent / 'first' / 'closings_table.tsv')
    second = read(HERE.parent / 'second' / 'closings_table.tsv')
    out, bad, products, unsolved = [], 0, {}, []
    agree = {'cover volume': 0, 'length of T T': 0, 'n times length': 0, 'closed volume': 0, 'length of the axis': 0}
    solved = on_cover = 0
    runs = [(r, least_axis(r)) for r in classes()]
    for run, n in runs:
        M = snappy.Manifold('b++' + cover_word(run))
        l, c = slopes(M)
        H = M.high_precision()
        C = H.cusp_neighborhood()
        C.set_displacement(C.stopping_displacement(0), 0)
        t = C.translations(0)
        length = abs(c[0] * t[0] + c[1] * t[1])
        mine = {'cover volume': r6(H.volume()), 'length of T T': r6(length)}
        keys = [('cover volume', 'cover_volume'), ('length of T T', 'length_TT')]
        if n:
            N = H.copy()
            N.dehn_fill((n * c[0], n * c[1]), 0)
            mine['n times length'] = r6(n * length)
            keys.append(('n times length', 'n_times_length'))
            products[run] = float(n * length)
            if N.solution_type() in SOLVED:
                solved += 1
                core = N.cusp_info(0)['core_length']
                mine['closed volume'] = r6(N.volume())
                mine['length of the axis'] = r6(core.real())
                keys += [('closed volume', 'closed_volume'), ('length of the axis', 'axis_length')]
                if abs(float(core.imag())) > 1e-9:
                    bad += 1
                # the same axis on the cyclic manifold cover, where a twist is defined modulo a whole turn
                Mn = snappy.Manifold('b++' + cover_word(run) * n)
                _, cn = slopes(Mn)
                Mn.dehn_fill(cn, 0)
                cc = Mn.cusp_info(0)['core_length']
                on_cover += (abs(float(cc.real()) - float(core.real())) < 1e-6 and abs(float(cc.imag())) < 1e-6)
            else:
                unsolved.append(run)
        for k2, k1 in keys:
            if mine[k2] == first[run][k1] == second[run][k2]:
                agree[k2] += 1
            else:
                bad += 1
                out.append('DIFFERENT %s %s: here %s, first %s, second %s' % (run, k2, mine[k2], first[run][k1], second[run][k2]))
    hand = sum(1 for _, n in runs if n)
    out.append('runs: %d; with a hand: %d; closings SnapPy solves (tetrahedra of one or of both orientations): %d; not solved: %d (%s)' % (
        len(runs), hand, solved, len(unsolved), ', '.join(unsolved)))
    out.append('the same to 6 places here and in both kept tables: cover volume on %d of %d runs; length of T T on %d of %d; n times length on %d of %d closings; closed volume on %d of %d solved closings; length of the axis on %d of %d, each without twist to 1e-9' % (
        agree['cover volume'], len(runs), agree['length of T T'], len(runs), agree['n times length'], hand, agree['closed volume'], solved, agree['length of the axis'], solved))
    out.append('on the cyclic manifold cover (the bundle of w done n times, filled along its perpendicular slope) the core has the same length to 1e-6 and no twist to 1e-6, modulo a whole turn: %d of %d' % (on_cover, solved))
    if on_cover != solved:
        bad += 1
    low = sorted(r for r in products if products[r] <= 6)
    out.append('n times length at most 6: %s; the least above 6: %s' % (
        ', '.join('%s %s' % (r, r6(products[r])) for r in sorted(low, key=lambda r: products[r])),
        ', '.join('%s %s' % (r, r6(products[r])) for r in sorted((r for r in products if products[r] > 6), key=lambda r: products[r])[:3])))
    same_list = low == sorted(unsolved)
    if not same_list:
        bad += 1
    out.append('the closings not solved are those with n times length at most 6: %s' % ('yes' if same_list else 'no'))
    out.append('these lengths are floating-point numbers of one program; no ball arithmetic was run on them here')
    text = '\n'.join(out) + '\n'
    (HERE / 'own_closings_out.txt').write_text(text)
    sys.stdout.write(text)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
