"""K3, the second computation: the control on the OPEN run. The same method (decisive.py's functions, no Fox calculus)
on Gamma(run) = < a, b, T | T a T^-1 = psi(a), T b T^-1 = psi(b) >, without T^(2n) = 1, for three runs, one of each
turn of the cube: F (a third), LF (a quarter), FFF (nothing). Exact; standard library only; no data.

What the open space must give. Gamma(run) is the group of a bundle over the circle whose fibre is a torus with one
point taken out; the fibre's group is free on a, b. The exact sequence of the bundle (Wang) reads, for any W,
    dim H^1(Gamma(run); W) = dim coker(T - 1 on H^0(F2; W)) + dim ker(T - 1 on H^1(F2; W)).
From it, with M the whole 2 x 2 matrix of psi on the exponent sums and H^1(F2; chi) of dimension 1 for a sign chi != 1:
  (a) the trivial line W0:  1 + 2 - rank(M - 1); that is 1 when tr M != 0 (det M = -1), the rank of first homology;
  (b) the orientation sign We:  2 - rank(M + 1); that is 0 when tr M != 0;
  (c) for a kept parity:  dim H^1(chi+) + dim H^1(chi-) = 1  (T acts on a line by +1 or by -1);
  (d) V and S:  T acts on H^1(F2; V), of dimension 3, by a signed permutation over the permutation C makes of the three
      directions, and on H^1(F2; S) by its negative; so dim H^1(V) + dim H^1(S) = 3 for no turn, 1 for a third,
      and 1 or 3 for a quarter;
  (e) V: the record's own number, B2064 verification/flat_motions_out.txt (sympy, on the open group): the motions
      of flat space with the origin apart have dimension 3, 1, 1 for no turn, a quarter, a third;
  (f) inflation is injective on H^1: closed <= open for every W.
Statements (a) to (d) are read off the sequence by hand here; (a) and (b) are evaluated from M.

    python3 open_control.py > open_control_out.txt
"""
import pathlib
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decisive as d      # noqa: E402

RECORD_FLAT_MOTIONS = {"nothing": 3, "a quarter": 1, "a third": 1}


def exponent_matrix(G):
    """the matrix of psi on exponent sums: column x holds the exponent sums of psi(x)"""
    cols = [[sum(1 if g == k else -1 if g == -k else 0 for g in w) for k in (1, 2)] for w in G.psi]
    return [[cols[0][0], cols[1][0]], [cols[0][1], cols[1][1]]]


def main():
    ok = True
    print("The control on the open run: the same method without the relation T^(2n) = 1.")
    for run in ("F", "LF", "FFF"):
        o = d.study(run, closing=False)
        c = d.study(run, closing=True)
        G = o["G"]
        M = exponent_matrix(G)
        tr, det = M[0][0] + M[1][1], M[0][0] * M[1][1] - M[0][1] * M[1][0]
        w0 = 1 + 2 - d.rank([[M[0][0] - 1, M[0][1]], [M[1][0], M[1][1] - 1]])
        we = 2 - d.rank([[M[0][0] + 1, M[0][1]], [M[1][0], M[1][1] + 1]])
        h = o["h1"]
        print()
        print("run %s, the cube turned by %s; open group: Gamma^ab = %s; psi on exponent sums: %s, trace %d, determinant %d" % (
            run, o["turn"], d.group_text(*o["ab"]), M, tr, det))
        print("  each bundle is a representation of the open group: %s; the two routes agree: %s" % (
            not o["dropped"] and all(o["image_ok"]), o["h1"] == o["h1_module"]))
        print("  open:   %s" % "  ".join("%s=%d" % kv for kv in h.items()))
        print("  closed: %s" % "  ".join("%s=%d" % kv for kv in c["h1"].items()))
        checks = [("(a) W0 = %d, the free rank of Gamma^ab = %d, the sequence gives %d" % (h["W0"], o["ab"][0], w0),
                   h["W0"] == o["ab"][0] == w0 == 1),
                  ("(b) We = %d, the sequence gives %d" % (h["We"], we), h["We"] == we == 0)]
        for name in h:
            if name.startswith("chi") and name.endswith("+"):
                tot = h[name] + h[name[:-1] + "-"]
                checks.append(("(c) %s: plus and minus together %d, must be 1" % (name[:-1], tot), tot == 1))
        allowed = {"nothing": (3,), "a third": (1,), "a quarter": (1, 3)}[o["turn"]]
        checks.append(("(d) V and S together %d, must be %s" % (h["V"] + h["S"], " or ".join(str(x) for x in allowed)),
                       h["V"] + h["S"] in allowed))
        checks.append(("(e) V = %d, the record's flat motions have dimension %d" % (h["V"], RECORD_FLAT_MOTIONS[o["turn"]]),
                       h["V"] == RECORD_FLAT_MOTIONS[o["turn"]]))
        checks.append(("(f) closed <= open for every bundle; they differ on: %s" % (
            " ".join("%s (%d, %d)" % (k, c["h1"][k], h[k]) for k in h if c["h1"][k] != h[k]) or "none"),
            all(c["h1"][k] <= h[k] for k in h)))
        for text, good in checks:
            ok = ok and good and o["h1"] == o["h1_module"]
            print("  %s: %s" % (text, "holds" if good else "DOES NOT HOLD"))
    print()
    print("All eleven runs with a hand, closed against open (the bundles on which the dimension changes):")
    for run in d.runs(d.MAX_ADDS):
        c = d.study(run, closing=True, all_subgroups=False)
        if c["n"] is None:
            continue
        o = d.study(run, closing=False, all_subgroups=False)
        good = all(c["h1"][k] <= o["h1"][k] for k in o["h1"]) and o["h1"]["W0"] == 1 and o["ab"][0] == 1 and o["h1"]["We"] == 0
        ok = ok and good
        print("  %-6s open Gamma^ab = %-14s closed <= open: %s; open W0 = %d, We = %d; changed: %s" % (
            run, d.group_text(*o["ab"]), all(c["h1"][k] <= o["h1"][k] for k in o["h1"]), o["h1"]["W0"], o["h1"]["We"],
            " ".join("%s %d -> %d" % (k, o["h1"][k], c["h1"][k]) for k in o["h1"] if c["h1"][k] != o["h1"][k]) or "none"))
    print()
    print("the control: %s" % ("every statement holds" if ok else "at least one statement does not hold"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
