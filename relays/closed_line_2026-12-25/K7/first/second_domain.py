"""A second Dirichlet domain for each closing: the same lengths, class by class (package K7, first
computation), for task (d).

three_lengths.py uses SnapPy's default Dirichlet domain, centred where the injectivity radius is largest.  Here
the domain is centred at a displaced point (three_lengths.DISPLACEMENT, in SnapPy's own coordinates, with the
search for the best centre switched off): another polyhedron, another tiling, the same group.  The spectrum is
made up to 2, on the bundle's own triangulation (with the names of the classes) and on the kept positively
oriented one (with its own sign characters), and laid beside the lists of three_lengths.py cut at 2.

It is slower than the default (the tiling has to reach farther): about 6 minutes here.

Needs SnapPy.  Writes second_domain_out.txt.  No data.
"""
import sys

import closings as C
import name_classes as NC
import three_lengths as TL
from list_runs import unturned_runs

CUT = 2.0


def below(lists):
    return {c: [x for x in v if x[0] < CUT - 1e-6] for c, v in lists.items() if [x for x in v if x[0] < CUT - 1e-6]}


def main():
    kept = C.stored_triangulations()
    marks = NC.read_markings()
    out = ['The spectrum up to %.1f from Dirichlet domains centred at a displaced point (three_lengths.DISPLACEMENT), beside that of the default domains.' % CUT, '']
    ok = True
    for run in unturned_runs(11):
        if run not in kept:
            continue
        _, _, n0, u0 = TL.named_and_unnamed(run, kept, marks)
        _, _, n1, u1 = TL.named_and_unnamed(run, kept, marks, displaced=True, cutoff=CUT)
        A0, B0, A1, B1 = below(TL.split(n0)), below(TL.split(u0)), below(TL.split(n1)), below(TL.split(u1))
        same_named = A0 == A1
        same_unnamed = B0 == B1
        least = {c: (A1[c][0][0] if c in A1 else None) for c in TL.ORDER}
        good = same_named and same_unnamed and TL.matchings(A1, B1) >= 1 and all(least[c] is not None for c in TL.ORDER)
        ok = ok and good
        out.append('%-11s geodesics shorter than %.1f: %d and %d (the two triangulations, second domain); the named lists are those of the default domain: %s; '
                   'the unnamed lists too: %s; least lengths in the classes of a, b, a b: %s' % (
                       run, CUT, sum(len(v) for v in A1.values()), sum(len(v) for v in B1.values()), 'yes' if same_named else 'NO',
                       'yes' if same_unnamed else 'NO', ', '.join(C.r6(least[c]) if least[c] is not None else '-' for c in TL.ORDER)))
        print(out[-1], flush=True)
    out.append('')
    out.append('the second domain gives the same lists on every run: %s' % ('yes' if ok else 'NO'))
    (C.H / 'second_domain_out.txt').write_text('\n'.join(out) + '\n')
    print(out[-1])
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
