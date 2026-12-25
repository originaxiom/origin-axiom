"""K4, first computation: the control. One error is planted in the decisive script's premises and the decisive
comparison is run again. It must fail: this script then exits with status 1 and no traceback. If the comparison still
passed, the decisive script would not be testing that premise; the exit status is then 2.

The planted error (default):
  disc   the holonomy of T T done n times is asked to be +1 where B2064, section 2, asks for -1
         (the turn of the frame round the disc's edge is forgotten).
A second one can be chosen:  python3 control.py swap
  swap   the swap is given the factor 1 on the odd functions on Z/5 where B2056, section 1, has i
         (then the swap done twice is not 1 on the five).

Run:  python3 control.py          (exit status 1 is the expected outcome)
Nothing is written to disk.
"""
import contextlib
import io
import pathlib
import sys
from fractions import Fraction as Q

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decisive

PLANTS = {'disc': ('DISC', Q(0), 'the disc is asked for +1 in place of -1'),
          'swap': ('SWAP_FACTOR', 0, 'the swap takes the factor 1 in place of i on the odd functions')}


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else 'disc'
    if which not in PLANTS:
        print('CONTROL: unknown planted error %r; choose one of %s' % (which, sorted(PLANTS)))
        return 2
    name, value, text = PLANTS[which]
    # first without the error: the decisive comparison must pass
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        clean = decisive.main(write=False)
    if clean != 0:
        print('CONTROL: the decisive comparison fails before anything is planted; the control says nothing')
        return 2
    decisive.PLANT[name] = value
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        planted = decisive.main(write=False)
    shown = [line for line in buf.getvalue().splitlines() if line.startswith('NOT AS WRITTEN') or 'stopped on a failed check' in line]
    print('CONTROL: without the planted error the decisive comparison passes.')
    print('CONTROL: planted error: %s.' % text)
    for line in shown:
        print('CONTROL: the decisive script then says: ' + line)
    if planted == 0:
        print('CONTROL: the planted error was NOT caught.')
        return 2
    print('CONTROL: the planted error is caught; exit status 1.')
    return 1


if __name__ == '__main__':
    sys.exit(main())
