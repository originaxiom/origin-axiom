"""K4, second computation: the control for decisive.py.  Standard library only.

One error is planted: the frame's turn is forgotten.  A field that is smooth over the disc is then asked to come back
to itself round the edge (+1) and not to minus itself: the closing condition  n (2 theta +- 2 b) = 1/2  becomes
n (2 theta +- 2 b) = 0  modulo 1.  Everything else in decisive.py is left as it is.

    python3 control.py            the error is planted; the decisive lines must change; exit status 1 if they do
    python3 control.py --clean    nothing is planted; the same comparison must find nothing; exit status 0

Exit status 0 without --clean would mean that the decisive lines cannot tell the planted error from the truth.
"""
import pathlib
import sys
from fractions import Fraction as Q

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True               # leave no compiled file behind

import decisive  # noqa: E402


def main():
    clean = '--clean' in sys.argv[1:]
    edge = Q(1, 2) if clean else Q(0)
    try:
        got = decisive.compute(edge=edge)
    except Exception as err:                      # a planted error must show as changed lines, not as a crash
        print('CONTROL: the computation stopped: %s: %s' % (type(err).__name__, err))
        return 1
    changed = []
    for i, pair in enumerate(got):
        if i >= len(decisive.EXPECTED) or decisive.EXPECTED[i] != pair:
            changed.append(pair)
    print('CONTROL: %s' % ('nothing planted' if clean else 'planted: the edge of the disc is asked +1 in place of -1'))
    for label, value in changed:
        print('CONTROL: changed: %s: %s' % (label, value[:150] + (' ...' if len(value) > 150 else '')))
    print('CONTROL: %d of %d decisive lines changed' % (len(changed), len(decisive.EXPECTED)))
    if clean:
        return 0 if not changed else 1
    return 1 if changed else 0


if __name__ == '__main__':
    sys.exit(main())
