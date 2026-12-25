"""K2, first computation: the lines the result rests on, recomputed without SnapPy or Regina.

Standard library only (with runs.py and certificates.py beside it).  Reads the kept table closings_table.tsv,
which closings_snappy.py wrote with SnapPy, and checks against it what can be recomputed exactly:
the count of classes, each run's turn and least axis, its cover word, three columns of first homology.
Then, for the closings that are not hyperbolic, exact certificates that the run's group is not the group of a
closed hyperbolic orbifold (certificates.py says how each statement is reached).
Every line the result rests on is printed with "DECISIVE:" in front and kept in decisive_out.txt.
Exit status 0 if every check holds, 1 if one fails.  No data: nothing is compared with a measured value.

plant (used by control.py only): 'axis' closes the tick with an axis of order 2 in place of 3;
'row' alters the turn of the run L L F in the table that is read.
"""
import pathlib
import sys
from collections import Counter

import runs as R
import certificates as C

H = pathlib.Path(__file__).resolve().parent
FREE = {'F': '0', 'LF': '1', 'FFF': '2', 'LLLLLF': 'not geometric', 'LLLLFFF': '2'}


def read_table():
    lines = (H / 'closings_table.tsv').read_text().strip().split('\n')
    head = lines[0].split('\t')
    return [dict(zip(head, l.split('\t'))) for l in lines[1:]]


def vec(v):
    return '(' + ', '.join(str(x) for x in v) + ')'


def check(table, plant=None):
    out, bad = [], []

    def say(ok, text):
        out.append('DECISIVE: ' + text)
        if not ok:
            bad.append(text)

    if plant == 'row':
        table = [dict(r, turn='a quarter', n='2') if r['run'] == 'LLF' else r for r in table]
    rows = {r['run']: r for r in table}

    # 1. the count
    cl = [R.name(b) for b in R.classes()]
    say(len(cl) == 42 and sorted(cl) == sorted(rows), 'classes of odd runs of up to 8 adds, one for each class under rotation: %d; the table has the same runs: %s' % (
        len(cl), 'yes' if sorted(cl) == sorted(rows) else 'no'))

    # 2. the turn and the least axis
    carried = sum(R.lift_carries(run) for run in cl)
    loop = (1, 2, -1, -2)
    turned = sum(R.subst(loop, R.psi(run)) == R.inv(loop) for run in cl)
    turns = {run: R.turn(run) for run in cl}
    cnt = Counter(t for t, _ in turns.values())
    hand = [run for run in cl if turns[run][1] is not None]
    say(carried == len(cl) and turned == len(cl) and len(hand) == 28, 'psi(l) = l^-1 as words on %d of %d runs; the lift carries the moves, U rho(x) U^-1 = rho(psi(x)) for x = a, b, on %d of %d; turns: none %d, a quarter %d, a third %d, a half %d; with a hand: %d' % (
        turned, len(cl), carried, len(cl), cnt['none'], cnt['a quarter'], cnt['a third'], cnt['a half'], len(hand)))
    same = sum(run in rows and rows[run]['turn'] == turns[run][0] and rows[run]['n'] == (str(turns[run][1]) if turns[run][1] else '-')
               and rows[run]['adds'] == str(len(run)) and rows[run]['swaps'] == str(run.count('F')) for run in cl)
    say(same == len(cl), 'adds, swaps, turn and least axis equal the table\'s on %d of %d runs' % (same, len(cl)))

    # 3. the cover word
    words = sum(run in rows and rows[run]['cover_word'] == R.cover_word(run) for run in cl)
    mats = 0
    for run in cl:
        A = R.abel(run)
        mats += (A[0][0] * A[1][1] - A[0][1] * A[1][0] == -1 and R.mat_mul(A, A) == R.word_matrix(R.cover_word(run)[::-1]))
    say(words == len(cl) and mats == len(cl), 'cover word equals the table\'s on %d of %d runs; psi has determinant -1 on Z^2 and the matrix of psi psi is the product of the cover word\'s letters, read from the last, on %d of %d' % (
        words, len(cl), mats, len(cl)))

    # 4. first homology
    hom = sum(run in rows and rows[run]['first_homology'] == R.homology(run, turns[run][1], 'two-sided')
              and rows[run]['first_homology_of_the_runs_group'] == R.homology(run, turns[run][1], 'group')
              and rows[run]['first_homology_of_cyclic_cover'] == R.homology(run, turns[run][1], 'cyclic') for run in hand)
    say(hom == len(hand), 'first homology of the two-sided closing and of the cyclic cover, from the matrix of psi, equal the table\'s two columns that SnapPy wrote, on %d of %d closings (the column of the run\'s own group is written from the same formula; GAP\'s agreement on all three is in groups_gap_out.txt)' % (hom, len(hand)))

    # 5. the table's own reading of the bound
    try:
        flat = sorted((float(rows[r]['n_times_length']), r) for r in hand if rows[r]['geometry'] != 'hyperbolic')
        hyp = sorted((float(rows[r]['n_times_length']), r) for r in hand if rows[r]['geometry'] == 'hyperbolic')
        ok = (len(flat) == 5 and len(hyp) == 23 and flat[-1][0] <= 6 < hyp[0][0] and all(float(rows[r]['closed_volume']) > 1 for _, r in hyp)
              and all(rows[r]['closed_volume'] == '0.000000' for _, r in flat) and sorted(r for _, r in flat) == sorted(FREE))
        say(ok, 'read from the table (SnapPy): closings that are not hyperbolic: %d (%s), n x length of T T at most %.6f; hyperbolic: %d, n x length at least %.6f (%s); not hyperbolic exactly where n x length is at most 6: %s' % (
            len(flat), ', '.join(r for r in cl if r in [x for _, x in flat]), flat[-1][0] + 0.0, len(hyp), hyp[0][0] + 0.0, hyp[0][1], 'yes' if ok else 'no'))
    except (KeyError, ValueError, IndexError):
        say(False, 'the table could not be read for the bound')

    # 6. the three smallest closings that are not hyperbolic
    n_tick = 2 if plant == 'axis' else 3
    f = C.flat_certificate('F', n_tick)
    if f['ok']:
        say(True, 'Gamma(F, 3): a a, b b, a b a b commute (each commutator traced to the identity in a coset table over the trivial subgroup, %d cosets) and go to the independent translations %s, %s, %s of a flat model in which the relators hold: a free abelian subgroup of rank 3, so not the group of a closed hyperbolic orbifold' % (
            f['cosets'], vec(f['basis'][0]), vec(f['basis'][1]), vec(f['basis'][2])))
        say(f['point group'] == 24 and f['forms kept'] == 1, 'Gamma(F, 3): that subgroup has index %d (coset enumeration) = the size of the model\'s image modulo it = the number of its linear parts, so the model is faithful: a group of motions of flat space, point group of order %d; quadratic forms kept: %d' % (
            f['index'], f['point group'], f['forms kept']))
    else:
        say(False, 'Gamma(F, %d): no certificate (%s)' % (n_tick, f.get('why', '')))
    s = C.sol_certificate()
    if s['ok']:
        say(True, 'Gamma(LF, 2): a a and b b commute (traced, %d cosets) and go to the translations (1, 0), (0, 1) of an exact affine model on the plane in which the relators hold: a free abelian subgroup of rank 2, so not the group of a closed hyperbolic orbifold' % s['cosets'])
        say(s['trace'] == -2 and s['det'] == -1 and s['square'] == [[5, 2], [2, 1]] and s['index'] == 8,
            'Gamma(LF, 2): that subgroup is normal (four conjugations traced), a T acts on it with trace %d and determinant %d (eigenvalues -1 +- sqrt2), its square by [[5, 2], [2, 1]]; with (a T)^2 it has index %d: the group of a Sol orbifold' % (
                s['trace'], s['det'], s['index']))
    else:
        say(False, 'Gamma(LF, 2): no certificate (%s)' % s.get('why', ''))
    g = C.flat_certificate('FFF', 1)
    if g['ok']:
        say(True, 'Gamma(FFF, 1): a a, b b, a b a b commute (traced, %d cosets) and go to the independent translations %s, %s, %s of a flat model in which the relators hold: a free abelian subgroup of rank 3, so not the group of a closed hyperbolic orbifold' % (
            g['cosets'], vec(g['basis'][0]), vec(g['basis'][1]), vec(g['basis'][2])))
        with_tick = R.invariant_forms(g['mats'] + [R.rot(R.lift('F'))])
        say(g['point group'] == 8 and g['forms kept'] == 3 and with_tick == 1, 'Gamma(FFF, 1): that subgroup has index %d = the size of the model\'s image modulo it = the number of its linear parts, so the model is faithful: a group of motions of flat space, point group of order %d; quadratic forms kept: %d; kept by the tick\'s turn as well: %d' % (
            g['index'], g['point group'], g['forms kept'], with_tick))
    else:
        say(False, 'Gamma(FFF, 1): no certificate (%s)' % g.get('why', ''))

    # 7. the other two
    e = C.seifert_certificate()
    say(e['ok'], 'Gamma(LLLLFFF, 1): a^6 commutes with a and is inverted by b and by T (traced, %d cosets) and has infinite order (a translation in a flat shadow): a normal infinite cyclic subgroup, so not the group of a closed hyperbolic orbifold; the quotient by it is < x, z, r | x^6, z^2, r^2, [r, z x] > (maps both ways, traced): %s; H^1 with the sign of the fibre: dimension %s on the group, %s on the quotient' % (
        e.get('cosets'), 'yes' if e.get('quotient') else 'no', e.get('h1 fibre sign'), e.get('h1 fibre sign, base')))
    k = C.graph_certificate()
    say(k['ok'], 'Gamma(LLLLLF, 2): T T a^6 (T T)^-1 = a^-6 (traced, %d cosets); with the relator T T a (T T)^-1 = a b^6 this is (a b^6)^6 = a^-6, so a^6 and b^6 commute' % k.get('cosets'))

    # 8. what is free
    free = {'F': str(f.get('forms kept', 0) - 1), 'FFF': str(g.get('forms kept', 0) - 1), 'LF': '1', 'LLLLFFF': str(1 + (e.get('h1 fibre sign') or 0)), 'LLLLLF': 'not geometric'}
    col = all(rows.get(r, {}).get('free_shape_parameters') == free[r] for r in free) and all(rows[r]['free_shape_parameters'] == '0' for r in hand if r not in free and r in rows)
    say(col and free == FREE, 'free numbers of the shape, the unit apart: F %s and FFF %s (quadratic forms kept, less one); LF %s (Sol: the area of the torus, cited reason); LLLLFFF %s (one for the base, cited, and the fibre\'s length, the dimension above); LLLLLF %s; the 23 hyperbolic closings 0 (Mostow\'s rigidity theorem, cited); the table\'s column says the same: %s' % (
        free['F'], free['FFF'], free['LF'], free['LLLLFFF'], free['LLLLLF'], 'yes' if col else 'no'))
    out.append('DECISIVE: every check holds: %s' % ('yes' if not bad else 'no'))
    return out, bad


def main():
    try:
        table = read_table()
    except OSError:
        print('DECISIVE: the kept table closings_table.tsv could not be read')
        return 1
    out, bad = check(table)
    text = '\n'.join(out) + '\n'
    (H / 'decisive_out.txt').write_text(text)
    sys.stdout.write(text)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
