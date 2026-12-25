"""K3, first computation: the full table, run by run, with every object written out. Standard library only; exact. No data.

It uses the functions of decisive.py (beside this file) and adds nothing to the mathematics: for each odd run of at most 6
adds it prints psi, the lift U as a quaternion with integer entries, the turn C of the cube, the least axis n, the parities
kept, the relators of Gamma(run, n), the group made abelian, and h0 and h1 of each bundle.  It writes h1_table.tsv and
h0_table.tsv: run, turn, n, the group made abelian (its invariant factors), then one column for each W; "-" where the run
does not keep the parity, so that the bundle is not defined.

Run as:  python3 closed_run_h1.py > closed_run_h1_out.txt
"""
import math
import pathlib
import sys

import decisive as d

HERE = pathlib.Path(__file__).resolve().parent


def quat(u):
    names = ("", "i", "j", "k")
    parts = ["%d%s" % (x, nm) if nm else "%d" % x for x, nm in zip(u, names) if x]
    return " + ".join(parts).replace("+ -", "- ") if parts else "0"


def main():
    lines, faults, studies = d.compute()
    hand = [s for s in studies if s["n"]]
    print("K3, first computation: H^1 of Gamma(run, n) with the bundles of the line, every odd run of at most %d adds" % d.MAX_ADDS)
    print("a, b, T: the generators.  psi is built letter by letter from the first.  U is given times a power of sqrt2.")
    print()
    for s in studies:
        u = s["U"]
        print("run %s  (in L and P: %s)" % (s["run"], d.letters(s["run"])))
        print("   psi(a) = %s" % d.show(s["psi"][0]))
        print("   psi(b) = %s" % d.show(s["psi"][1]))
        print("   U = %s, of norm %d;  (tr U)^2 = %s;  C = %s, tr C = %d: the cube is turned by %s"
              % (quat(u), d.qnorm(u), d.Fraction(4 * u[0] * u[0], d.qnorm(u)), s["C"], s["turn"], d.TURN[s["turn"]]))
        print("   parities kept: %s" % (", ".join("(%d,%d)" % pq for pq in s["kept"]) if s["kept"] else "none"))
        if not s["n"]:
            print("   a half turn: no hand, left out")
            print()
            continue
        print("   least axis n = %d;  relators: %s" % (s["n"], ";  ".join(d.show(r) if len(set(r)) > 1 else "T^%d" % len(r) for r in s["rel"])))
        print("   the group made abelian: %s (order %d)" % (d.fmt_ab(s["ab"]), math.prod(s["ab"])))
        for name in d.COLUMNS:
            if name in s["h1"]:
                print("   %-9s dim %d   h0 = %d   h1 = %d" % (name, len(d.bundles(s["run"], s["C"])[name][d.A]), s["h0"][name], s["h1"][name]))
        for p, q in d.PARITIES:
            if (p, q) not in s["kept"]:
                bad = d.failed_relators(d.line(p, q, 1), s["rel"])
                print("   chi%d%d+-   not kept: of the relators, number %s fails; not a bundle on this run" % (p, q, " and number ".join(str(k + 1) for k in bad)))
        for name, bad in s["dropped"].items():
            print("   %-9s NOT a representation: relators %s fail; dropped" % (name, bad))
        print("   flat fields, first order: %s" % "; ".join("%s: %d" % kv for kv in d.gauge_counts(s)))
        print()
    for which in ("h1", "h0"):
        rows = ["\t".join(["run", "turn", "n", "ab"] + d.COLUMNS)]
        for s in hand:
            rows.append("\t".join([s["run"], d.TURN[s["turn"]], str(s["n"]), ",".join(map(str, s["ab"])) or "1"]
                                  + [str(s[which][k]) if k in s[which] else "-" for k in d.COLUMNS]))
        (HERE / ("%s_table.tsv" % which)).write_text("\n".join(rows) + "\n", encoding="utf-8")
        print("%s_table.tsv:" % which)
        for r in rows:
            print("   " + r.replace("\t", " | "))
        print()
    print("tests of the method that failed: %d" % len(faults))
    for f in faults[:12]:
        print("   " + f)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
