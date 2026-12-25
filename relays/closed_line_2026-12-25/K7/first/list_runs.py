"""The runs that leave the cube unturned, of up to twelve adds (package K7, first computation), task (a).

For every class of cyclic words in L and F with an odd number of F and at most 12 letters: the quaternion test
(the lift U is plus or minus one).  For each unturned run: its spelling here (the rotation that comes first with F
before L) and the record's (L before F), whether it is a power of a shorter word and what turn that shorter word
gives the cube, whether it is its own reverse as a cyclic word, and the first homology of the two-sided closing,
Z^2 / (A^2 - 1), from the presentation < a, b | psi(psi(a)) = a, psi(psi(b)) = b >.

Standard library only; exact.  Writes list_runs_out.txt.  No data.
"""
import pathlib
import sys

import words as W

H = pathlib.Path(__file__).resolve().parent
EXPECTED_ADDS = [3, 7, 9, 9, 9, 9, 11, 11, 11, 11, 11, 11, 11]


def unturned_runs(maxadds=12):
    return [r for r in W.classes(maxadds) if W.unturned(r)]


def describe(run):
    rt, e = W.root(run)
    d = W.homology(run)
    A = W.abel(W.psi(run))
    return {
        'run': run,
        'record': W.record_spelling(run),
        'adds': len(run),
        'ticks': run.count('F'),
        'root': rt,
        'exponent': e,
        'root_turn': W.turn(rt),
        'own_reverse': W.own_reverse(run),
        'homology': W.homology_string(run),
        'both_even': d[0] % 2 == 0 and d[1] % 2 == 0,
        'carries': W.lift_carries(run),
        'keeps_classes': all(A[i][j] % 2 == (1 if i == j else 0) for i in (0, 1) for j in (0, 1)),
        'relator_lengths': [len(r) for r in W.relators(run)],
    }


def main():
    out = []
    allc = W.classes(12)
    per = {}
    for r in allc:
        per.setdefault(len(r), [0, 0])
        per[len(r)][0] += 1
        per[len(r)][1] += W.unturned(r)
    out.append('classes of odd runs of up to 12 adds: %d; unturned (the lift is plus or minus one): %d' % (len(allc), sum(v[1] for v in per.values())))
    out.append('by adds, classes / unturned: ' + ', '.join('%d: %d / %d' % (n, per[n][0], per[n][1]) for n in sorted(per)))
    runs = unturned_runs(12)
    ok = [len(r) for r in runs] == EXPECTED_ADDS
    out.append('the unturned runs have 3, 7, 9, 9, 9, 9 and seven times 11 adds, 13 in all: %s' % ('yes' if ok else 'NO'))
    out.append('')
    for r in runs:
        d = describe(r)
        power = 'the power %d of %s, which turns the cube by %s' % (d['exponent'], d['root'], d['root_turn']) if d['exponent'] > 1 else 'not a power'
        out.append('%-11s (in the record\'s spelling %-11s) adds %2d, ticks %d; %s; its own reverse: %s; first homology of N: %s, both factors even: %s; psi keeps each class modulo 2: %s; the lift carries psi: %s; lengths of the two relators: %d, %d' % (
            d['run'], d['record'], d['adds'], d['ticks'], power, 'yes' if d['own_reverse'] else 'no', d['homology'],
            'yes' if d['both_even'] else 'no', 'yes' if d['keeps_classes'] else 'no', 'yes' if d['carries'] else 'no',
            d['relator_lengths'][0], d['relator_lengths'][1]))
        ok = ok and d['both_even'] and d['keeps_classes'] and d['carries']
    out.append('')
    neither = [r for r in runs if W.root(r)[1] == 1 and not W.own_reverse(r)]
    out.append('neither a power nor their own reverse: %s; each is the other\'s reverse: %s' % (
        ', '.join(neither), 'yes' if len(neither) == 2 and neither[0][::-1] in W.rotations(neither[1]) else 'no'))
    out.append('powers: %s' % ', '.join('%s = (%s)^%d' % (r, W.root(r)[0], W.root(r)[1]) for r in runs if W.root(r)[1] > 1))
    out.append('how the names of the classes move when the cyclic word is read from its next letter: a first letter L sends '
               '%s; a first letter F sends %s' % (W.show_map(W.class_map(W.S_L)), W.show_map(W.class_map(W.after(W.S_P, W.S_L)))))
    (H / 'list_runs_out.txt').write_text('\n'.join(out) + '\n')
    print('\n'.join(out))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
