"""K7, first computation: the lines the result rests on, computed again.

It uses SnapPy (the triangulations, the presentations, the length spectrum from a Dirichlet domain) and
python-flint (the enclosures); the method needs them.  The exact parts (the list of runs, the symmetries, the
test of the naming) use the standard library only.  It reads the two kept files of constants,
positive_triangulations.tsv and markings.tsv, and no kept output.

Every line the result rests on is printed with "DECISIVE:" in front and kept in decisive_out.txt.
Exit status 0 if every check holds, 1 if one fails.  About two minutes here.
No data: nothing is compared with a measured value, and no length or ratio of lengths is given a reading.

plant (used by control.py only):
  'names'    the classes of a and of b are exchanged on SnapPy's generators (a wrong naming);
  'filling'  the enclosure is asked for a filled curve that closes with the angle 4 pi in place of 2 pi;
  'image'    one generator's image in E is multiplied by a (a wrong map of the group).
"""
import pathlib
import sys

import closings as C
import hyperbolic as HY
import name_classes as NC
import symmetries as SY
import three_lengths as TL
import words as W
from list_runs import EXPECTED_ADDS, describe, unturned_runs

H = pathlib.Path(__file__).resolve().parent


def check(plant=None):
    out, bad = [], []

    def say(ok, text):
        out.append('DECISIVE: ' + text)
        if not ok:
            bad.append(text)

    # 1. the runs
    runs = unturned_runs(12)
    ds = [describe(r) for r in runs]
    say([d['adds'] for d in ds] == EXPECTED_ADDS and all(d['both_even'] and d['keeps_classes'] and d['carries'] for d in ds),
        'unturned runs of up to 12 adds (the lift is plus or minus one), one for each class under rotation: %d, of %s adds; on each psi keeps the three classes modulo 2 and '
        'both factors of the first homology of N are even' % (len(runs), ', '.join(str(d['adds']) for d in ds)))
    powers = [d['run'] for d in ds if d['exponent'] > 1]
    neither = [d['run'] for d in ds if d['exponent'] == 1 and not d['own_reverse']]
    say(powers == ['FFF', 'FFFFFFFFF', 'FLLFLLFLL'] and neither == ['FFFLFLLLFLL', 'FFFLLFLLLFL'] and all(d['root_turn'] == 'a third' for d in ds if d['exponent'] > 1),
        'powers of a shorter word: %s, each of a word that turns the cube by a third; their own reverse: %d of 13; neither: %s, each the other\'s reverse' % (
            ', '.join(powers), sum(d['own_reverse'] for d in ds), ', '.join(neither)))

    # 2. the symmetries, exactly
    an = {r: SY.analyse(r) for r in runs}
    say(all(a['ok'] for a in an.values()),
        'by free reduction, on 13 of 13 runs: minus one commutes with psi^2; tau o psi_w^2 o tau = psi_u^-2 for the reversed word u; each root commutes with psi^2 and turns the '
        'three classes in a ring; each run that is its own reverse has sigma with sigma o psi^2 = psi^-2 o sigma: %s' % ('yes' if all(a['ok'] for a in an.values()) else 'no'))
    orders = {r: an[r]['order'] for r in runs}
    say(all(orders[r] == (6 if W.root(r)[1] > 1 else 2 if W.own_reverse(r) else 1) for r in runs),
        'the classes are permuted by the symmetries found in a group of order 6 on the powers, 2 on the other runs that are their own reverse (two classes exchanged, one kept), 1 on the two that are neither')
    kap = SY.reverse_symmetries(neither[0], neither[1])
    say(len(kap) == 1 and kap[0][2], 'kappa carries G1(%s) onto G1(%s) exactly, moving the names by %s' % (neither[0], neither[1], W.show_map(kap[0][3]) if kap else '-'))

    # 3. hyperbolic: enclosures
    kept = C.stored_triangulations()
    enc = {r: HY.enclose(kept[r], plant='filling' if plant == 'filling' else None) for r in kept}
    say(len(kept) == 9 and all(e['enclosed'] for e in enc.values()),
        'Krawczyk\'s test in complex balls encloses a solution with every tetrahedron positively oriented on the kept triangulation of %d of %d closings; volumes %s' % (
            sum(e['enclosed'] for e in enc.values()), len(kept), ', '.join('%s %s' % (r, C.r6(enc[r]['volume'].mid())) if 'volume' in enc[r] else '%s -' % r for r in kept)))

    # 4. the naming, exactly
    marks = NC.read_markings()
    if plant == 'image':
        r0 = next(iter(kept))
        pres = NC.presentation(r0)
        E, img = NC.images(r0, pres, marks[r0])
        g0 = max(img)
        img[g0] = E.mul(img[g0], (0, (1,), 0))
        res0 = NC.test(E, pres, marks[r0], img)
        say(res0['all'], 'with one image altered the test of the map on %s holds: %s (%d of %d relators)' % (r0, 'yes' if res0['all'] else 'no', res0['relators'], res0['of']))
    spellings = NC.all_spellings()
    tests = {r: NC.named(r, marks)[1] for r in spellings}
    say(all(t is not None and t['all'] and t['onto'] for t in tests.values()),
        'SnapPy\'s group of N maps onto G1 with every relator sent to the identity by free reduction, the filled curve to S or S^-1 and two words to a and b: on %d of %d presentations '
        '(9 closings, 8 of them in two spellings); relators tested: %d' % (
            sum(1 for t in tests.values() if t is not None and t['all'] and t['onto']), len(spellings), sum(t['of'] for t in tests.values() if t is not None)))

    # 5. the lengths
    data = TL.compute(plant='names' if plant == 'names' else None)
    for r in unturned_runs(11):
        if r in data:
            d = data[r]
            say(True, '%-11s volume %s; least length in the class of a: %s (twist %s), of b: %s (twist %s), of a b: %s (twist %s); %s' % (
                r, C.r6(d['volume']), C.r6(d['least']['a']), TL.twist_text(d['twist']['a']), C.r6(d['least']['b']), TL.twist_text(d['twist']['b']),
                C.r6(d['least']['a b']), TL.twist_text(d['twist']['a b']), TL.equal_text(TL.equalities(d))))
    for text, holds in TL.judge(data):
        say(holds, text)
    say(not bad, 'every check holds: %s' % ('yes' if not bad else 'no'))
    return out, bad


def main():
    out, bad = check()
    (H / 'decisive_out.txt').write_text('\n'.join(out) + '\n')
    print('\n'.join(out))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
