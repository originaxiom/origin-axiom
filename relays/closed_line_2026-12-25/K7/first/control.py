"""K7, first computation: the control.  One planted error is put into the decisive checks, and they must fail.

The planted error (the default, 'names'): on SnapPy's generators the classes of a and of b are exchanged, that
is, the naming is wrong by one transposition.  Then on a run whose reversing symmetry keeps the class of a (or
of b), the symmetry no longer pairs classes of equal length; the run read in the record's spelling no longer
has its names moved as the letters say; and the two mirror runs no longer share a triple class by class.

Two more can be asked for by name:
  python3 control.py filling   the enclosure is asked for a filled curve closing with the angle 4 pi;
  python3 control.py image     one generator's image in E is multiplied by a.

Exit status 1 when the planted error is caught (the expected outcome), 0 if the checks pass in spite of it.
Nothing is written.  Needs what decisive.py needs.  No data.
"""
import sys

import decisive

WHAT = {'names': 'the classes of a and of b exchanged on SnapPy\'s generators',
        'filling': 'the filled curve asked to close with the angle 4 pi',
        'image': 'one generator\'s image multiplied by a'}


def main():
    plant = sys.argv[1] if len(sys.argv) > 1 else 'names'
    if plant not in WHAT:
        print('CONTROL: unknown planted error %r; use names, filling or image' % plant)
        return 2
    try:
        out, bad = decisive.check(plant=plant)
    except OSError:
        print('CONTROL: a kept file of constants could not be read')
        return 2
    except ArithmeticError as err:
        print('CONTROL: planted error (%s) caught: the computation stops with: %s' % (WHAT[plant], err))
        return 1
    if bad:
        print('CONTROL: planted error (%s) caught; %d of %d checks fail:' % (WHAT[plant], len(bad), len(out)))
        for b in bad:
            print('CONTROL:   fails: ' + b[:170])
        return 1
    print('CONTROL: planted error (%s) was NOT caught' % WHAT[plant])
    return 0


if __name__ == '__main__':
    sys.exit(main())
