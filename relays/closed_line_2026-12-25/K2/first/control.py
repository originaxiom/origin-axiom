"""K2, first computation: the control.  One planted error is put into the decisive checks, and they must fail.

The planted error (the default, 'axis'): the tick is closed with an axis of order 2 in place of its least axis 3,
that is, the relation T^4 = 1 in place of T^6 = 1.  With it the flat model of the tick's closed group no longer
exists (the turn of the cube has order 3, and T^4 is not the identity on it), so the certificate that
Gamma(F, 3) holds a free abelian subgroup of rank 3 cannot be made, and the checks fail.

A second planted error can be asked for by name:  python3 control.py row  alters one row of the table that is
read (the run L L F is given a quarter turn and the axis 2), and the comparison of turns with the table fails.

Exit status 1 when the planted error is caught (the expected outcome), 0 if the checks pass in spite of it.
Nothing is written.  Standard library only.  No data.
"""
import sys

import decisive


def main():
    plant = sys.argv[1] if len(sys.argv) > 1 else 'axis'
    if plant not in ('axis', 'row'):
        print('CONTROL: unknown planted error %r; use axis or row' % plant)
        return 2
    try:
        table = decisive.read_table()
    except OSError:
        print('CONTROL: the kept table closings_table.tsv could not be read')
        return 2
    out, bad = decisive.check(table, plant=plant)
    what = {'axis': 'the tick closed with an axis of order 2 in place of 3', 'row': 'the run L L F given a quarter turn and the axis 2 in the table'}[plant]
    if bad:
        print('CONTROL: planted error (%s) caught; %d of %d checks fail:' % (what, len(bad), len(out) - 1))
        for b in bad:
            print('CONTROL:   fails: ' + b[:160])
        return 1
    print('CONTROL: planted error (%s) was NOT caught' % what)
    return 0


if __name__ == '__main__':
    sys.exit(main())
