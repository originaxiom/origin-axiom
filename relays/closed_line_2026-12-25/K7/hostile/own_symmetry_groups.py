"""K7, the hostile reader: SnapPy's symmetry group of each of the nine hyperbolic closings.

The first computation says, of one closing, that SnapPy's symmetry group "has order 4 and is marked by it as the
full group", seen and not kept. This script makes that again and for all nine, on the first computation's kept
triangulations (read from ../first/positive_triangulations.tsv; nothing is written there).

What it is: one program's routine in floating numbers. "Full" is SnapPy's own mark that it has found the whole
group; where it is not given, the order printed is that of the group it found. On another build of SnapPy a line
could read otherwise; the lines below were the same on two runs with SnapPy 3.3.2.

Beside each order: the order of the group in which the symmetries that the run's shape gives permute the three
classes (exact, from own_runs.py: 1, 2 or 6).
No data. Nothing is compared with a measured value.
"""
import pathlib
import sys
import warnings

warnings.filterwarnings("ignore")
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import own_runs as R  # noqa: E402


def main():
    import snappy
    out = []
    rows = [ln.split("\t") for ln in (HERE.parent / "first" / "positive_triangulations.tsv").read_text().splitlines()[1:]]
    ok = True
    for run, sig in rows:
        mine = next(q for q in R.PREFERRED if R.canonical(q) == R.canonical(run))
        m = snappy.Manifold(sig)
        g = m.symmetry_group()
        order, full = g.order(), g.is_full_group()
        on_classes = 6 if R.is_power(mine) else 2 if R.is_own_reverse(mine) else 1
        line = "%-12s (the first's %-12s) SnapPy's symmetry group: order %d; marked by SnapPy as the full group: %s; the run's own symmetries permute the three classes in a group of order %d" % (
            mine, run, order, "yes" if full else "no", on_classes)
        ok &= order % (4 * on_classes) == 0
        out.append(line)
        print(line, flush=True)
    last = "on every closing the order is a multiple of 4 times the order on the classes: %s" % ok
    out.append(last)
    print(last)
    (HERE / "own_symmetry_groups_out.txt").write_text("\n".join(out) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
