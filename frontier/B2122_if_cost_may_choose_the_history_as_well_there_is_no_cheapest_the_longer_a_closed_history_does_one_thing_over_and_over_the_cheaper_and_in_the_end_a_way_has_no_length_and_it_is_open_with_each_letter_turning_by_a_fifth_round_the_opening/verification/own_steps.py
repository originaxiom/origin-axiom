"""B2122, section 3: the best phases, if the shortest way takes only as many steps as it has of its own (B2120, own_phases.py) and not as many as the trace. Lengths and turns from longer_rows_out.txt.
For up to twenty steps every way of sharing is tried; the most even one is the best each time.      python3 own_steps.py"""
import itertools, math, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(next(HERE.parents[1].glob("B2120_*")) / "verification")]
import longer_rows as R
import own_phases as O


def rows():
    for line in (HERE / "longer_rows_out.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("#"): continue
        p = line.split(); run, trace, l, x = p[0], int(p[1]), float(p[3]), math.radians(float(p[4])); H, res = O.phases(run); own = min(res[max(res)]); w = R.worth(l, x, R.even(own), own)
        best = max(R.worth(l, x, list(t) + [-sum(t) % own], own) for t in itertools.combinations_with_replacement(range(own), 4)) if own <= 20 else None
        yield run, trace, own, float(p[6]), w, best


if __name__ == "__main__":
    print("history | trace | steps that its shortest way has | worth with as many steps as the trace | with its own | the best of all sharings")
    for r, t, o, k, w, b in rows(): print("%s %d %d %.3e %.3e %s" % (r, t, o, k, w, "%.3e" % b if b else "-"))
