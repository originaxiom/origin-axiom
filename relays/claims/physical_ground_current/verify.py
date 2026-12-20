"""Run the original residue check and the full twist bounds as a single receipt."""
import sys
sys.dont_write_bytecode = True
import check
import twists


def main():
    check.require(sys.argv[1:] in ([], ["--omit-axis"]), "arguments")
    check.sum_box(check.characters(), check.sheet(False))
    error = twists.errors(False)
    lower = twists.cubic_bound("--omit-axis" in sys.argv)
    check.require(error < lower, "spectator bound fails without the meridian axis")
    print("DECISIVE: joint current constraints exclude every commuting twist")


if __name__ == "__main__":
    main()
