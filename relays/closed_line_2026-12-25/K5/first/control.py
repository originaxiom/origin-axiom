"""K5, first computation: the failing control. (The plan asks for none in this package; it is short, so it is here.)

One planted error, and it is the plan's own expectation: every point of a cover that lies above a special point of
the group is counted as a special point of the cover, whether or not the cover has an element that turns space over
there. This is the one change: decisive.PLANT = True, read at one place, in the first of the two counts (the cycles of
the points' own groups on the cosets). The groups, the enumeration, the count in space and the forms are untouched.

With it covers "with six special points" appear (above a special point whose group has order 2 a cover of index 5
has three points: one where the group stays and two where it does not), and the tests that decisive.py makes of its
own counts must catch it: the count by cycles no longer agrees with the count of fixed points in space.

Exit 1: the planted error is caught (the control FAILS, as it must).
Exit 0: the lines came out clean in spite of the error (the control is broken).
Exit 3: the sound computation has a fault of its own, or something raised; that is not a failing control.

Run as:  python3 control.py        (bounds 12 for the tick and 8 for three ticks: enough to see it)
"""
import sys
import traceback

import decisive


def six_by_cycles(kept):
    return sorted((name, r["index"]) for name, (_, _, _, rows) in kept.items() for r in rows
                  if len(r["special by cycles"]) == 6)


def main():
    b1, b3 = 12, 8
    decisive.PLANT = False
    lines, faults, kept = decisive.compute(b1, b3, alone=0)
    print("control: the sound computation to the indices %d and %d: %d decisive lines, %d faults, covers with six special points: %d"
          % (b1, b3, len(lines), len(faults), len(six_by_cycles(kept))))
    if faults or six_by_cycles(kept):
        print("CONTROL INVALID: the sound computation has faults of its own")
        return 3
    decisive.PLANT = True
    print("control: planted: every point above a special point is counted as special")
    lines2, faults2, kept2 = decisive.compute(b1, b3, alone=0)
    six = six_by_cycles(kept2)
    changed = sum(1 for x, y in zip(lines, lines2) if x != y)
    print("control: with the planted error: %d faults; %d of the %d decisive lines differ from the sound ones"
          % (len(faults2), changed, len(lines)))
    for f in faults2:
        print("control:    fault: " + f)
    print("control: covers that the planted count gives six special points: %d, the first at %s"
          % (len(six), ", ".join("%s index %d" % s for s in six[:3])))
    if faults2:
        print("CONTROL FAILS, as it must: the planted error is caught by the comparison of the two counts")
        return 1
    print("CONTROL BROKEN: no test caught the planted error")
    return 0


if __name__ == "__main__":
    try:
        code = main()
    except Exception:
        traceback.print_exc()
        print("CONTROL CRASHED: not a failing control")
        code = 3
    sys.exit(code)
