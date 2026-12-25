"""Four orders of the builder's list made again by main with the group program (2026-12-25; states.g, unchanged): read by the builder's own read.py, are
the orbits, their sizes and their hands the same?  The lists differ line by line, since a run may start an orbit from another of its states."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; OLD = HERE.parent / "the_builders" if (HERE.parent / "the_builders").is_dir() else pathlib.Path(sys.argv[1]); sys.path.insert(0, str(OLD))
import read
def seen(f): return sorted((o["N"], o["id"], o["d"], o["w"], o["size"], o["ol"], o["H"], tuple(sorted((x[0], round(x[1], 6), int(round(x[2])), round(x[3], 6)) for x in o["odd"]))) for o in read.orbits(str(f)))
for n in (8, 24, 36, 56):
    a, b = seen(HERE / ("o%d.txt" % n)), seen(OLD / ("states/o%d.txt" % n))
    print("order %2d: %2d orbits, %d with room for a wave, %d with a hand; the same as the builder's: %s" % (n, len(a), sum(o[3] > 0 for o in a), sum(any(x[1] > 0 for x in o[7]) for o in a), a == b))
