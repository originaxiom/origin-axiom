"""K3, the second computation, in full: for every odd run of at most 6 adds, everything the table rests on.
It uses the functions of decisive.py (same folder) and adds nothing to the method; it prints what decisive.py sums up,
and writes h1_table.tsv and h0_table.tsv beside itself. Exact; standard library only; no data.

    python3 closed_runs.py > closed_runs_out.txt
"""
import pathlib
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decisive as d      # noqa: E402

COLUMNS = (["W0", "We"] + ["chi(%d,%d)%s" % (p, q, s) for p, q in ((0, 1), (1, 0), (1, 1)) for s in "+-"] + ["V", "S"]
           + ["%sxchi(%d,%d)" % (b, p, q) for p, q in ((0, 1), (1, 0), (1, 1)) for b in "VS"])


def frac(x):
    return str(x.numerator) if x.denominator == 1 else "%d/%d" % (x.numerator, x.denominator)


def main():
    print("K3, the second computation: dim H^1(Gamma(run, n); W) by transfer and Reidemeister-Schreier, no Fox calculus.")
    print("Conventions: L: a -> a, b -> b a.  P: a <-> b.  F = L P.  psi: x, y = a, b; for each letter: x, y = subst(x), subst(y).")
    print("The lifts of the moves at the common point a -> i, b -> j carry it: %s" % d.moves_lift())
    print()
    rows1, rows0, hand = [], [], 0
    for run in d.runs(d.MAX_ADDS):
        r = d.study(run)
        G = r["G"]
        print("run %s   (letters %s)" % (run, run.replace("F", "LP")))
        print("  psi(a) = %s,  psi(b) = %s" % (d.show(G.psi[0]), d.show(G.psi[1])))
        print("  U rho(x) U^-1 = rho(psi(x)) for x = a, b holds with: %s" % "; ".join(r["orders_held"]))
        print("  |tr U|^2 = %s: the cube is turned by %s;  C = %s" % (frac(G.tr2), r["turn"], [list(x) for x in G.C]))
        if r["n"] is None:
            print("  a half turn: no hand; not closed here")
            print()
            continue
        hand += 1
        print("  least axis n = %d;  Gamma = < a, b, T | %s >" % (r["n"], ", ".join(G.relator_names)))
        print("  Gamma^ab = %s" % d.group_text(*r["ab"]))
        print("  kept parities (p, q), for the word and each of its rotations: %s" % "; ".join(
            "%s: %s" % (w, " ".join("(%d,%d)" % pq for pq in d.Run(w).kept()) or "none") for w in d.rotations(run)))
        print("  the finite image G of g -> (S(g), e(g)): order %d; each relator goes to 1 in G: %s" % (
            r["order"], " ".join(str(x) for x in r["image_ok"])))
        print("  bundles: name, dimension, each relator goes to 1 (%s), factors through G, dim H^0 (by rank; by character), "
              "dim H^1 (route 1; route 2)" % "; ".join(G.relator_names))
        for name in r["h1"]:
            print("    %-11s %d   %s   %s   H^0 %d; %s   H^1 %d; %d" % (
                name, r["dims"][name], " ".join(str(x) for x in r["rep_checks"][name]), r["chars"][name] is not None,
                r["h0"][name], frac(r["h0_by_character"][name]), r["h1"][name], r["h1_module"][name]))
        print("  dropped (not a representation of Gamma(run, n)): %s" % (" ".join(r["dropped"]) or "none"))
        print("  route 1, the cyclic subgroups of G up to conjugacy (order, size of the class, b1 of the preimage): %s" % " ".join(
            "(%d, %d, %d)" % c for c in r["cyclic"]))
        for name in r["h1"]:
            print("    %-11s = sum c_H 1_H^G with c = (%s):  dim H^1 = %s = %d" % (
                name, ", ".join(frac(c) for c in r["coefficients"][name]),
                " + ".join("(%s)(%d)" % (frac(c), b) for c, (_, _, b) in zip(r["coefficients"][name], r["cyclic"])),
                r["h1"][name]))
        tally = {}
        for m, x in zip(G.elems, r["theta"]):
            key = (-sum(m[0][i][i] for i in range(3)), -m[1], -x)
            tally[key] = tally.get(key, 0) + 1
        print("  route 2, theta on the %d elements of G (the element's trace on S, its sign e, theta), counted: %s" % (
            r["order"], " ".join("(%d, %+d, %s) x %d" % (-t, -e, frac(-x), k) for (t, e, x), k in sorted(tally.items()))))
        print("  every subgroup of G up to conjugacy: order, size of the class, cyclic, the abelianisation of its preimage, "
              "b1, < theta, 1_H^G >")
        for order, size, is_cyc, b, want, ab in r["subgroups"]:
            print("    %2d  %d  %-5s  %-28s b1 = %d   %s" % (order, size, is_cyc, d.group_text(*ab), b, frac(want)))
        two_sided = tuple(k for k, m in enumerate(G.elems) if m[1] == 1)
        print("  the two-sided cover (the kernel of e, index 2): abelianisation %s" % d.group_text(*G.abelianisation(two_sided)))
        print("  the kernel of Gamma -> G (index %d): abelianisation %s" % (r["order"], d.group_text(*G.abelianisation((0,)))))
        print("  as flat gauge fields (infinitesimal: the tangent space at rho is H^1(Gamma; ad rho)):")
        for text, dim in d.readings(r):
            print("    %s = %d" % (text, dim))
        print("    the sign 3 + 2 on T alone: 12 dim H^1(W0) + 12 dim H^1(We) = %d" % (12 * r["h1"]["W0"] + 12 * r["h1"]["We"]))
        print()
        rows1.append([run, str(r["n"]), d.group_text(*r["ab"])] + [str(r["h1"][c]) if c in r["h1"] else "-" for c in COLUMNS])
        rows0.append([run, str(r["n"]), d.group_text(*r["ab"])] + [str(r["h0"][c]) if c in r["h0"] else "-" for c in COLUMNS])
    head = ["run", "n", "Gamma^ab"] + COLUMNS
    for name, rows in (("h1_table.tsv", rows1), ("h0_table.tsv", rows0)):
        (HERE / name).write_text("\n".join("\t".join(x) for x in [head] + rows) + "\n")
    print("runs with a hand: %d; tables written beside this script: h1_table.tsv, h0_table.tsv ('-': the run does not keep that parity)" % hand)
    print()
    print("dim H^1, the table:")
    width = [max(len(x[i]) for x in [head] + rows1) for i in range(len(head))]
    for x in [head] + rows1:
        print("  " + "  ".join(v.ljust(w) for v, w in zip(x, width)).rstrip())
    print()
    print("dim H^0, the table:")
    for x in [head] + rows0:
        print("  " + "  ".join(v.ljust(w) for v, w in zip(x, width)).rstrip())


if __name__ == "__main__":
    main()
