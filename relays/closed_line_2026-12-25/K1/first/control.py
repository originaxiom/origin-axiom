"""K1, first computation: the control.

It runs decisive.py's own run() twice: once as it is, once with ONE deliberate error.

  python3 control.py              the planted error "certificate": in the action of G_8 on 10 points that certifies
                                  that G_8 is infinite, the images of the points 0 and 1 under B are exchanged. B is
                                  still a permutation, but the relators no longer hold on the points. The check must
                                  refuse the certificate, and the line "DECISIVE: G_8 is infinite" must not come out.
  python3 control.py table        the planted error "table": in the finished coset table of G_7 over the trivial
                                  subgroup, the images of the cosets 0 and 1 under T are exchanged. The routine that
                                  reads a finished table must refuse it, and the line with the order 203 must not come out.

Exit 1: the decisive line did not come out with the error in (the control FAILS, as it must).
Exit 0: the decisive line came out in spite of the error (the control is broken).
Exit 3: the run without the error did not pass, or something raised (not a failing control).
"""
import sys
import traceback

import decisive


def collect(plant):
    lines = []
    got, good = decisive.run(plant=plant, out=lines.append)
    return lines, got, good


def main():
    plant = sys.argv[1] if len(sys.argv) > 1 else "certificate"
    if plant not in ("certificate", "table"):
        print("CONTROL INVALID: the planted error must be 'certificate' or 'table'")
        return 3
    target = {"certificate": "DECISIVE: G_8 is infinite", "table": "DECISIVE: the orders of G_k"}[plant]
    try:
        clean_lines, clean, clean_good = collect(None)
        lines, got, good = collect(plant)
    except Exception:
        traceback.print_exc()
        print("CONTROL CRASHED: not a failing control")
        return 3
    if not clean_good or not any(x.startswith(target) for x in clean_lines):
        print("CONTROL INVALID: without the planted error the decisive line does not come out")
        return 3
    print("control: one planted error, '%s'" % plant)
    for x in lines:
        if "FAILED" in x:
            print(x)
    untouched = ["fibonacci", "abelian"] + (["orders", "cosets", "conjugates", "structure"] if plant == "certificate"
                                            else ["infinite", "certificates"])
    if any(got.get(key) != clean.get(key) for key in untouched):
        print("CONTROL INCOMPLETE: more than the planted place changed, so the error is not what was tested")
        return 3
    if good or any(x.startswith(target) for x in lines):
        print("CONTROL BROKEN: the line '%s ...' still came out" % target)
        return 0
    print("CONTROL FAILS: as it must; with the error in, the line '%s ...' does not come out" % target)
    return 1


if __name__ == "__main__":
    sys.exit(main())
