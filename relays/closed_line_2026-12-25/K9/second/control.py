"""Control.  One planted error: a state with z_S = -1 is given the hand +1
instead of -1.  The lines of decisive.py are then computed again.
  python3 control.py          planted error in, must exit 1
  python3 control.py --clean  no planted error, must exit 0
"""
import sys
sys.dont_write_bytecode = True
import core
import decisive


def wrong_hand(e, order):
    e %= order
    return 1 if e == 0 or 2 * e == order else 0


def main(argv):
    clean = "--clean" in argv
    if not clean:
        core.hand = wrong_hand
    print("CONTROL: planted error:", "none" if clean else "hand of z = -1 read as +1")
    bad = 0
    for i, (line, holds) in enumerate(decisive.checks(), 1):
        print(f"CONTROL: line {i} ({line[0]}) holds: {holds}")
        bad += not holds
    print("CONTROL: lines that fail:", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
