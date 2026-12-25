"""K3, the second computation: a SECOND PROGRAM beside the python one (GAP; a cross-check, not the decisive script).
second_program.g builds by itself the runs, psi, the lift, the closed group, its finite image, the preimage of every
subgroup class with its abelian invariants (GAP's own Reidemeister-Schreier) and, from the cyclic ones, dim H^1 with
each bundle. This script runs it and compares, run by run, with what decisive.py's functions give:
the axis, the order of the image, the abelianisation, the abelianisation of the preimage of every subgroup class
(as a multiset of: order of the subgroup, size of its class, free rank, prime powers), and dim H^1 for every bundle.
The two programs share no code; they do share the route (transfer and Artin induction). No Fox calculus in either.

    python3 second_program.py > second_program_out.txt        (needs "gap" on the path; exit 2 if it is not there)
"""
import pathlib
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decisive as d      # noqa: E402


def main():
    if shutil.which("gap") is None:
        print("GAP is not installed here: the second program was not run")
        return 2
    out = subprocess.run(["gap", "-q", "second_program.g"], cwd=str(HERE), capture_output=True, text=True, timeout=1500)
    lines = [x.split() for x in out.stdout.splitlines() if x.startswith("GAP ")]
    if any("ERROR" in x for x in lines) or not lines:
        print("the GAP run did not complete")
        return 3
    gap = {}
    for x in lines:
        g = gap.setdefault(x[1], {})
        if x[2] == "half":
            g["half"] = True
        elif x[2] == "n":
            g["n"], g["order"] = int(x[3]), int(x[5])
            g["ab"] = sorted(int(v) for v in x[7].split(","))
            g["subgroups"] = sorted((int(a), int(b), tuple(sorted(int(v) for v in c.split(",") if v)))
                                    for a, b, c in (y.split(":") for y in x[9:]))
        elif x[2] == "h1":
            g["h1"] = {y.split("=")[0]: y.split("=")[1] for y in x[3:]}
    print("GAP (second_program.g) against python (decisive.py), run by run. No Fox calculus in either.")
    ok, hand, nsub, nh1 = True, 0, 0, 0
    for run in d.runs(d.MAX_ADDS):
        r = d.study(run)
        g = gap.get(run)
        if g is None:
            print("%-6s  missing from the GAP run" % run)
            ok = False
            continue
        if r["n"] is None:
            same = g.get("half", False)
            print("%-6s  a half turn in both: %s" % (run, same))
            ok = ok and same
            continue
        hand += 1
        mine_ab = [0] * r["ab"][0] + d.primary(r["ab"][1])
        mine_sub = sorted((order, size, tuple([0] * ab[0] + d.primary(ab[1]))) for order, size, _, _, _, ab in r["subgroups"])
        mine_h1 = {k: str(v) for k, v in r["h1"].items()}
        checks = [g.get("n") == r["n"], g.get("order") == r["order"], g.get("ab") == mine_ab,
                  g.get("subgroups") == mine_sub, g.get("h1") == mine_h1]
        nsub += len(mine_sub)
        nh1 += len(mine_h1)
        ok = ok and all(checks)
        print("%-6s  n: %s;  order of the image: %s;  Gamma^ab: %s;  the preimages of all %2d subgroup classes, their "
              "abelianisations: %s;  dim H^1 for all %2d bundles: %s" % (run, checks[0], checks[1], checks[2],
                                                                        len(mine_sub), checks[3], len(mine_h1), checks[4]))
    print("runs with a hand: %d; subgroup classes compared: %d; dimensions compared: %d; the two programs agree on all: %s" % (
        hand, nsub, nh1, ok))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
