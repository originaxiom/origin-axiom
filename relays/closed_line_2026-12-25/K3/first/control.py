"""K3, first computation: the failing control.

One planted error: in the Fox derivative the term of an inverse letter is taken as -1 in place of -x^-1, that is,
d(x^-1)/dx = -(what stands before the letter) and not -(what stands before the letter, and the letter).  This is the one
change: decisive.INVERSE_TERM_HAS_THE_LETTER = False.  Runs, psi, lifts, bundles, relators and ranks are untouched.

With it the Jacobian is wrong wherever an inverse letter acts on W other than by 1, and the tests that decisive.py makes
of its own method must catch it: a vector of the wrong Jacobian's kernel, put into the affine group of W, no longer makes
the relators the identity.

Exit 1: the planted error is caught and the decisive lines do not come out (the control FAILS, as it must).
Exit 0: the lines came out in spite of the error (the control is broken).
Exit 3: the sound computation itself has a fault, or something raised; that is not a failing control.

Run as:  python3 control.py
"""
import sys
import traceback

import decisive


def main():
    decisive.REACH_ADDS = decisive.MAX_ADDS                  # the stated list is enough here
    sound_lines, sound_faults, _ = decisive.compute()
    if sound_faults:
        print("CONTROL INVALID: the sound computation has %d faults of its own" % len(sound_faults))
        return 3
    print("control: the sound computation: %d decisive lines, %d faults of the method" % (len(sound_lines), len(sound_faults)))
    decisive.INVERSE_TERM_HAS_THE_LETTER = False
    print("control: planted: d(x^-1)/dx = -1 in place of -x^-1 in the Fox derivative")
    lines, faults, _ = decisive.compute()
    changed = sum(1 for x, y in zip(sound_lines, lines) if x != y) + abs(len(sound_lines) - len(lines))
    print("control: with the planted error: %d faults of the method; %d of the %d decisive lines differ from the sound ones" % (len(faults), changed, len(sound_lines)))
    for f in faults[:4]:
        print("control:    " + f)
    sound_tick = next(x for x in sound_lines if x.startswith("run F "))
    wrong_tick = next(x for x in lines if x.startswith("run F "))
    print("control: the tick, sound : " + " ".join(sound_tick.split()))
    print("control: the tick, planted: " + " ".join(wrong_tick.split()))
    if faults:
        print("CONTROL FAILS, as it must: the planted error is caught by the tests of the method")
        return 1
    print("CONTROL BROKEN: no test of the method caught the planted error")
    return 0


if __name__ == "__main__":
    try:
        code = main()
    except Exception:
        traceback.print_exc()
        print("CONTROL CRASHED: not a failing control")
        code = 3
    sys.exit(code)
