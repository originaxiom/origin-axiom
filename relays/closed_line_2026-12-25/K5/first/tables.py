"""K5, first computation: the exact tables that stand beside THOUGHT.md. Exact; no data.

Uses decisive.py of this folder (the same enumeration and the same two counts) and prints, for the tick's group to
index 48 and for three ticks' group to index 32:
  1. by index: subgroups up to conjugacy, those that reverse orientation, and these by their number of special points;
  2. by point group: the number of covers, the orders of the groups of their special points, the constant forms;
  3. for each number of special points: the least index, how many covers there, normal or not, kept or not;
  4. the covers that every symmetry of the group keeps, at least up to conjugacy, each with its shifts;
  5. the covers on which the three parities are three different flat lines, with their shifts, and what the symmetry
     of order three does to them and to the three lines;
  6. the symmetries themselves.

Standard library only. Run:  python3 tables.py  [bound for the tick] [bound for three ticks]   (default 48 32)
"""
import sys

import decisive as d


def fmt_shifts(b):
    return "[" + " | ".join(" ".join("%d" % x for x in r) for r in b) + "]"


def main(argv):
    b1 = int(argv[1]) if len(argv) > 1 else 48
    b3 = int(argv[2]) if len(argv) > 2 else 32
    lines, faults, kept = d.compute(b1, b3, alone=0)
    out = []
    say = out.append
    say("K5, first computation: tables. The tick's group to index %d, three ticks' group to index %d." % (b1, b3))
    say("A cover is a subgroup H up to conjugacy; its space is R^3 / H. Faults of the computation's own tests: %d." % len(faults))
    for name in kept:
        G, kinds, tables, rows = kept[name]
        rev = [r for r in rows if r["reverses"]]
        bound = max(r["index"] for r in rows)
        say("")
        say("=" * 20 + " " + name + " " + "=" * 20)
        say("")
        say("TABLE 1. By index: subgroups up to conjugacy; those with an element that reverses orientation; these by the")
        say("         number of special points of the cover (0, 2, 4, 8); and those with six.")
        say("  index   all  reversing     0     2     4     8   six")
        tot = [0] * 7
        for i in range(1, bound + 1):
            here = [r for r in rows if r["index"] == i]
            if not here:
                continue
            rv = [r for r in here if r["reverses"]]
            c = [len(here), len(rv)] + [sum(1 for r in rv if len(r["special in space"]) == v) for v in (0, 2, 4, 8, 6)]
            assert sum(c[2:6]) == len(rv)
            tot = [x + y for x, y in zip(tot, c)]
            say("  %5d %5d %10d %5d %5d %5d %5d %5d" % (i, *c))
        say("  total %5d %10d %5d %5d %5d %5d %5d" % tuple(tot))
        say("")
        say("TABLE 2. The reversing covers by point group: how many; the orders of the groups of the special points;")
        say("         the constant forms kept, of degree 0, 1, 2, 3; even less odd; half the number of special points.")
        pat = {}
        for r in rev:
            k = (r["point group order"], r["point group"], tuple(r["special in space"]), r["forms"], r["even less odd"])
            pat[k] = pat.get(k, 0) + 1
        for (order, pg, sp, forms, net), count in sorted(pat.items()):
            say("  order %2d  %-46s covers %4d  points' groups %-26s forms %s  even less odd %d  half the points %d"
                % (order, pg, count, list(sp), list(forms), net, len(sp) // 2))
            assert 2 * net == len(sp)
        say("")
        say("TABLE 3. For each number of special points: the least index of a reversing cover that has it, and the covers")
        say("         of that index: point group; normal in the group; kept by every symmetry (itself / up to conjugacy);")
        say("         number of conjugates; shifts (a basis, row by row).")
        for v in (0, 2, 4, 6, 8):
            have = [r for r in rev if len(r["special in space"]) == v]
            if not have:
                say("  %d special points: no cover to index %d" % (v, bound))
                continue
            i0 = min(r["index"] for r in have)
            first = [r for r in have if r["index"] == i0]
            say("  %d special points: least index %d, covers of that index: %d" % (v, i0, len(first)))
            for r in first:
                say("      %-46s normal %-5s kept %-5s / %-5s conjugates %2d  shifts %s"
                    % (r["point group"], r["normal"], r["kept"], r["class kept"], r["conjugates"], fmt_shifts(r["shifts"])))
        say("")
        say("TABLE 4. The reversing covers that every symmetry keeps at least up to conjugacy:")
        say("         index; special points; point group; normal; kept itself; conjugates; shifts.")
        for r in sorted((r for r in rev if r["class kept"] and (name == "three ticks" or r["normal"])),
                        key=lambda r: (r["index"], r["shifts"])):
            say("  index %2d  special points %d  %-46s normal %-5s kept itself %-5s conjugates %2d  shifts %s"
                % (r["index"], len(r["special in space"]), r["point group"], r["normal"], r["kept"], r["conjugates"],
                   fmt_shifts(r["shifts"])))
        if name != "three ticks":
            say("  (for the tick only the normal ones are listed: its symmetries are two, and %d of its %d reversing covers"
                % (sum(1 for r in rev if r["class kept"]), len(rev)))
            say("   are kept up to conjugacy)")
        say("")
        say("TABLE 5. The covers with special points on which the three parities of the two records are three different")
        say("         flat lines (the point group holds -1 and all three half turns): by index, with the shifts; and into")
        say("         how many covers the symmetries carry each.")
        three = sorted((r for r in rev if r["three lines"] and r["special in space"]), key=lambda r: (r["index"], r["shifts"]))
        for r in three:
            diag = all(r["shifts"][i][j] == 0 for i in range(3) for j in range(3) if i != j)
            say("  index %2d  shifts %-24s diagonal %-5s special points %d  carried into %d cover%s"
                % (r["index"], fmt_shifts(r["shifts"]), diag, len(r["special in space"]), r["images"],
                   "" if r["images"] == 1 else "s"))
        say("  in all %d. Reversing covers by point group and by the number of different flat lines the three parities give"
            % len(three))
        say("  (0: the point group turns the axes into each other, and the parities are not lines there):")
        pat = {}
        for r in rev:
            k = (r["lines"], r["point group"], len(r["special in space"]))
            pat[k] = pat.get(k, 0) + 1
        for (nl, pg, sp), count in sorted(pat.items(), reverse=True):
            say("      lines %d  %-46s special points %d  covers %4d" % (nl, pg, sp, count))
        say("")
        say("TABLE 6. The symmetries: affine motions n with n G n^-1 = G, one from each class modulo G:")
        say("         linear part (rows), shift, order of the linear part, and where it sends the lines x, y, z of the")
        say("         directions (the line i is the sign that an element's linear part gives the axis i).")
        for n in d.normaliser(G):
            m, order = n[0], 1
            while m != d.I3:
                m = d.mmul(m, n[0])
                order += 1
            # the line i pulled along n: the axis i goes to the axis where the column i of the linear part is not 0
            to = ["xyz"[next(j for j in range(3) if n[0][j][i] != 0)] for i in range(3)]
            say("  %-36s shift (%s)  order %d  lines x, y, z go to %s"
                % (" | ".join(" ".join("%2d" % x for x in r) for r in n[0]), ", ".join(str(x) for x in n[1]), order,
                   ", ".join(to)))
    say("")
    say("The lines of the directions and the two records: a acts on x, y, z by the signs -, +, - and b by -, -, +; so y is the")
    say("parity of the second record alone (a +, b -), z that of the first alone (a -, b +), x that of both together.")
    G1 = d.tick_group()
    to = ["xyz"[next(j for j in range(3) if G1.gen[3][0][j][i] != 0)] for i in range(3)]
    say("The tick T, with linear part %s, sends the lines x, y, z to %s: a ring."
        % (" | ".join(" ".join("%2d" % x for x in r) for r in G1.gen[3][0]), ", ".join(to)))
    print("\n".join(out))
    return 2 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
