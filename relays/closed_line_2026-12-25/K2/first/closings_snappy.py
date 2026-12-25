"""The closings of the odd runs of up to eight adds, on the two-sided cover, with SnapPy (package K2, first computation).

For each of the 42 classes: the cover word w (the run done twice, the letters exchanged after each P), the bundle
'b++' + w, the longitude l (the slope whose filling has first Betti number 1), the slope of T T (primitive, meets
l once, translation perpendicular to l's) and its length on the maximal cusp.  For each run with a hand, with
least axis n: the closing 'b++' + w filled by (n p, n q), (p, q) the slope of T T; and its cyclic cover of degree
n, the manifold 'b++' + w^n filled along its own perpendicular slope.

Writes closings_snappy_out.txt and closings_table.tsv.  Needs SnapPy (3.3.2 was used).  Numbers are computed at
SnapPy's high precision and printed rounded to 6 places.  No data: nothing is compared with a measured value.

The names of the five closings that are not hyperbolic are not found here: they are made in
name_closings_regina.py (Regina) and shapes_exact.py (exact, by hand and by coset enumeration); this script only
checks that the runs for which SnapPy finds no hyperbolic structure (a degenerate solution or none) are those five.
"""
import warnings
warnings.filterwarnings('ignore')
import pathlib
import sys
from math import gcd

import snappy

import runs as R

H = pathlib.Path(__file__).resolve().parent
POSITIVE = 'all tetrahedra positively oriented'
NEGATIVE = 'contains negatively oriented tetrahedra'
NAMED = {            # run: (geometry, free shape parameters, the unit apart)
    'F': ('flat', '0'),
    'LF': ('Sol', '1'),
    'FFF': ('flat', '2'),
    'LLLLLF': ('none (two Seifert pieces)', 'not geometric'),
    'LLLLFFF': ('H2 x R', '2'),
}


def r6(x):
    return '%.6f' % (round(float(x), 6) + 0.0)


def kind(st):
    return st if st in (POSITIVE, NEGATIVE) else 'degenerate or none'


def slopes(M):
    """The longitude and the slope of T T of a one-cusped bundle, in SnapPy's framing."""
    def betti_one(p, q):
        N = M.copy()
        N.dehn_fill((p, q), 0)
        return N.homology().betti_number() == 1
    cand = [(p, q) for p in range(0, 10) for q in range(-9, 10) if gcd(p, q) == 1 and (p > 0 or q > 0)]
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


def lengths(M, l, c):
    """The lengths of the longitude and of T T on the maximal cusp, at high precision."""
    C = M.high_precision().cusp_neighborhood()
    C.set_displacement(C.stopping_displacement(0), 0)
    t = C.translations(0)
    return abs(l[0] * t[0] + l[1] * t[1]), abs(c[0] * t[0] + c[1] * t[1])


def dirichlet_agrees(N, vol):
    """Does SnapPy build a Dirichlet domain of the closing with the same volume?"""
    try:
        return abs(float(N.dirichlet_domain().volume()) - vol) < 1e-6
    except RuntimeError:
        return False


def positive_somewhere(N, Nn, n):
    """Is a solution with all tetrahedra positively oriented found: on the closing, on its cyclic cover, or on
    the cover described again by drilling a curve and filling it back?  Volume and homology are compared."""
    if N.solution_type() == POSITIVE or Nn.solution_type() == POSITIVE:
        return True
    snappy.set_rand_seed(0)
    for Q in (N.copy(), Nn.copy()):
        for _ in range(40):
            Q.randomize()
            if Q.solution_type() == POSITIVE:
                return True
    vol, hom = float(Nn.volume()), str(Nn.homology())
    for seg in (6, 10, 14):
        try:
            curves = Nn.dual_curves(max_segments=seg)
        except Exception:
            continue
        for i in range(len(curves)):
            try:
                Q = Nn.drill(i).filled_triangulation()
            except Exception:
                continue
            Q.dehn_fill((1, 0), Q.num_cusps() - 1)
            for _ in range(200):
                if Q.solution_type() == POSITIVE:
                    break
                Q.randomize()
            if Q.solution_type() == POSITIVE and abs(float(Q.volume()) - vol) < 1e-6 and str(Q.homology()) == hom:
                return True
    return False


def main():
    out, rows = [], []
    cl = R.classes()
    out.append('classes of odd runs of up to 8 adds: %d' % len(cl))
    hyp, flat = [], []
    for bits in cl:
        run = R.name(bits)
        tname, n = R.turn(run)
        w = R.cover_word(run)
        M = snappy.Manifold('b++' + w)
        assert M.num_cusps() == 1
        l, c = slopes(M)
        len_l, len_tt = lengths(M, l, c)
        vol = M.high_precision().volume()
        line = '%-9s adds %d swaps %d turn %-9s cover b++%s volume %s  l %s length %s  T T %s length %s' % (
            run, len(bits), sum(bits), tname, w, r6(vol), l, r6(len_l), c, r6(len_tt))
        row = [run, str(len(bits)), str(sum(bits)), tname, str(n) if n else '-', w, r6(vol), r6(len_tt)]
        if n is None:
            out.append(line + '  no hand: not closed')
            rows.append(row + ['-'] * 9)
            continue
        N = M.copy()
        N.dehn_fill((n * c[0], n * c[1]), 0)
        NH = N.high_precision()
        cvol, st, hom = float(NH.volume()), N.solution_type(), str(N.homology())
        own = R.homology(run, n, 'two-sided')
        assert hom == own, (run, hom, own)
        Mn = snappy.Manifold('b++' + w * n)
        ln, cn = slopes(Mn)
        _, len_n = lengths(Mn, ln, cn)
        assert abs(float(len_n) - n * float(len_tt)) < 1e-9, run
        Nn = Mn.copy()
        Nn.dehn_fill(cn, 0)
        homn = str(Nn.homology())
        ownn = R.homology(run, n, 'cyclic')
        assert homn == ownn, (run, homn, ownn)
        gam = R.homology(run, n, 'group')
        if kind(st) == 'degenerate or none':
            assert run in NAMED, run
            flat.append((n * float(len_tt), run))
            geom, free = NAMED[run]
            line += '  | axis %d, n x length %s: no hyperbolic structure in SnapPy (%s); first homology %s; cyclic cover b++(%s)^%d filled by %s: first homology %s' % (
                n, r6(n * len_tt), kind(st), hom, w, n, cn, homn)
            rows.append(row + ['0.000000', geom, hom, free, r6(n * len_tt), '-', gam, homn, kind(st)])
        else:
            assert run not in NAMED and kind(NH.solution_type()) == kind(st) and cvol > 1, run
            hyp.append((n * float(len_tt), run))
            core = NH.cusp_info(0)['core_length']
            assert abs(float(core.imag())) < 1e-9, run
            assert abs(float(Nn.volume()) - n * cvol) < 1e-6, run
            dom = dirichlet_agrees(N, cvol)
            pos = positive_somewhere(N, Nn, n)
            line += '  | axis %d, n x length %s: closed volume %s (%s); axis of length %s, no twist; first homology %s; cyclic cover b++(%s)^%d filled by %s: volume / %d the same, first homology %s; Dirichlet domain of the same volume: %s; a positively oriented solution found: %s' % (
                n, r6(n * len_tt), r6(cvol), kind(st), r6(core.real()), hom, w, n, cn, n, homn, 'yes' if dom else 'not made', 'yes' if pos else 'no')
            rows.append(row + [r6(cvol), 'hyperbolic', hom, '0', r6(n * len_tt), r6(core.real()), gam, homn, kind(st)])
        out.append(line)
    assert sorted(r for _, r in flat) == sorted(NAMED), flat
    out.append('')
    out.append('runs with a hand: %d; no hyperbolic structure in SnapPy (its solution is degenerate or none): %d (%s); hyperbolic in SnapPy: %d' % (
        len(hyp) + len(flat), len(flat), ', '.join(r for _, r in sorted(flat, key=lambda x: (len(x[1]), x[1]))), len(hyp)))
    out.append('n x length of T T, closings without a hyperbolic structure: ' + ', '.join('%s %s' % (r, r6(x)) for x, r in sorted(flat)))
    out.append('n x length of T T, the six least among the hyperbolic closings: ' + ', '.join('%s %s' % (r, r6(x)) for x, r in sorted(hyp)[:6]))
    out.append('largest n x length without a hyperbolic closing: %s; least with one: %s; the closings that are not hyperbolic are exactly those with n x length at most 6: %s' % (
        r6(max(flat)[0]), r6(min(hyp)[0]), 'yes' if max(flat)[0] <= 6 < min(hyp)[0] else 'no'))
    out.append('in every case the perpendicular slope of the cyclic cover has length n x (length of T T), and SnapPy\'s first homology of the closing and of its cyclic cover equals the abelianisation of the presentation (runs.py)')
    out.append('')
    out.append('outside the census and not in the table, the next two members of each of the two families of shapes_exact.py:')
    for run in ('L' * 9 + 'F', 'L' * 13 + 'F', 'L' * 8 + 'FFF', 'L' * 12 + 'FFF'):
        tname, n = R.turn(run)
        M = snappy.Manifold('b++' + R.cover_word(run))
        l, c = slopes(M)
        _, len_tt = lengths(M, l, c)
        N = M.copy()
        N.dehn_fill((n * c[0], n * c[1]), 0)
        out.append('   %s: turn %s, axis %d, n x length %s: %s' % (run, tname, n, r6(n * len_tt), 'no hyperbolic structure in SnapPy (degenerate or none)' if kind(N.solution_type()) == 'degenerate or none' else kind(N.solution_type())))
    (H / 'closings_snappy_out.txt').write_text('\n'.join(out) + '\n')
    head = ['run', 'adds', 'swaps', 'turn', 'n', 'cover_word', 'cover_volume', 'length_TT', 'closed_volume', 'geometry', 'first_homology',
            'free_shape_parameters', 'n_times_length', 'axis_length', 'first_homology_of_the_runs_group', 'first_homology_of_cyclic_cover', 'snappy_solution']
    (H / 'closings_table.tsv').write_text('\n'.join('\t'.join(r) for r in [head] + rows) + '\n')
    print('\n'.join(out))
    return 0


if __name__ == '__main__':
    sys.exit(main())
