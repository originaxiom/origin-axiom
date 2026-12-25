"""How the kept triangulations of positive_triangulations.tsv were found (package K7, first computation).

For each unturned run whose closing has a hyperbolic structure in SnapPy: if the bundle's own triangulation,
filled along T T, has every tetrahedron positively oriented, it is taken.  Otherwise a closed curve dual to
the triangulation is drilled out of N, the bundle's cusp is filled for good, and the new cusp is filled back
along its meridian (slope (1, 0)); the triangulation is then changed by random moves, with a fixed seed, until
SnapPy's solution has every tetrahedron positively oriented, the same volume and the same first homology.  The
one with the fewest tetrahedra is taken.

This is a search: on another build of SnapPy it may end with other triangulations.  Its result is therefore kept
as constants (positive_triangulations.tsv), which the other scripts read; nothing else of this script is kept.
python3 find_triangulations.py          prints what it finds and compares it with the kept file
python3 find_triangulations.py write    writes the kept file anew

Needs SnapPy.  No data.
"""
import sys

import snappy

import closings as C
from list_runs import unturned_runs


def candidates(run):
    N = C.closing(run)
    if abs(float(N.volume())) < 0.5:
        return None
    vol, hom = float(N.high_precision().volume()), str(N.homology())
    out = []
    if N.solution_type() == C.POSITIVE:
        out.append((N.num_tetrahedra(), N.triangulation_isosig()))
        return out
    snappy.set_rand_seed(11)
    curves = N.dual_curves(max_segments=12)
    for i in range(len(curves)):
        try:
            Q = N.drill(i).filled_triangulation()
        except Exception:
            continue
        if Q.num_cusps() != 1:
            continue
        Q.dehn_fill((1, 0), 0)
        for _ in range(60):
            if Q.solution_type() == C.POSITIVE and abs(float(Q.volume()) - vol) < 1e-7 and str(Q.homology()) == hom:
                sig = Q.triangulation_isosig()
                R = snappy.Manifold(sig)
                if R.solution_type() == C.POSITIVE and abs(float(R.volume()) - vol) < 1e-7 and str(R.homology()) == hom:
                    out.append((Q.num_tetrahedra(), sig))
                    break
            Q.randomize()
    out.sort()
    return out


def main():
    write = len(sys.argv) > 1 and sys.argv[1] == 'write'
    rows = []
    for run in unturned_runs(12):
        c = candidates(run)
        if c is None:
            print('%-11s no hyperbolic structure in SnapPy: nothing kept' % run)
        elif not c:
            print('%-11s NOTHING FOUND' % run)
        else:
            print('%-11s %d tetrahedra  %s' % (run, c[0][0], c[0][1]))
            rows.append((run, c[0][1]))
    if write:
        (C.H / 'positive_triangulations.tsv').write_text('run\ttriangulation\n' + ''.join('%s\t%s\n' % r for r in rows))
        print('written: positive_triangulations.tsv')
    else:
        try:
            kept = C.stored_triangulations()
            print('the kept file has the same %d lines: %s' % (len(rows), 'yes' if kept == dict(rows) else 'no'))
        except OSError:
            print('there is no kept file; run with the word write')
    return 0


if __name__ == '__main__':
    sys.exit(main())
