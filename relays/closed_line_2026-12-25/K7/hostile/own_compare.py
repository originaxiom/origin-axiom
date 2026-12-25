"""K7, the hostile reader: the two computations laid beside each other and beside this reader's own numbers.

Reads, and does not write, the kept files of ../first and ../second:
    first/three_lengths.tsv, first/three_lengths_out.txt,
    second/three_lengths.tsv, second/three_lengths_out.txt, second/holonomy.tsv
and this reader's own kept files (own_runs_out.txt, own_three_lengths.tsv, own_holonomy.tsv, own_holonomy_out.txt,
own_spectrum_out.txt), which must have been made first. Writes own_compare_out.txt and three_lengths_final.tsv.

The names "class of a, of b, of a b" belong to a spelling of the run. The first computation spells some runs
otherwise than the second and this reader; its names are carried over by the exact rule of own_runs.py: if the
other spelling is the run with its first k letters moved to the end, the class c of the run is the class
pi(c) of the other spelling, pi the automorphism of those k letters.

Every line that ends in a count says how many cells were compared and how many differ. Standard library only.
No data. Nothing is compared with a measured value.
"""
import pathlib
import re
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import own_runs as R  # noqa: E402

FIRST, SECOND = HERE.parent / "first", HERE.parent / "second"
OUT = []
ORDER = ["a", "b", "ab"]


def say(s=""):
    OUT.append(s)
    print(s, flush=True)


def tsv(path):
    rows = [ln.split("\t") for ln in path.read_text().splitlines() if ln.strip()]
    return rows[0], rows[1:]


def rename(run, other):
    """for another spelling of the same cyclic word: {class of run: class of other}"""
    ks = [k for k in range(len(run)) if run[k:] + run[:k] == other]
    assert ks, (run, other)
    maps = []
    for k in ks:
        pi = R.psi_of(R.letters(run[:k]))
        maps.append(R.class_action(pi))
    return maps


def main():
    diffs = []
    # ------------------------------------------------------------------ is the first's psi the task's psi
    lr = (FIRST / "list_runs_out.txt").read_text()
    n_ok = n_all = 0
    for m in re.finditer(r"^([LF]+) +\(in the record's spelling.*?lengths of the two relators: (\d+), (\d+)", lr, re.M):
        run = m.group(1)
        psi = R.psi_of(R.letters(run))
        psi2 = R.after(psi, psi)
        mine = (len(R.mul(psi2[0], R.inv(R.A))), len(R.mul(psi2[1], R.inv(R.B))))
        n_all += 1
        n_ok += mine == (int(m.group(2)), int(m.group(3)))
    say("the lengths of the two relators psi psi (a) a^-1 and psi psi (b) b^-1, freely reduced, with psi by the task's rule taken literally, against the first's list_runs_out.txt: %d of %d runs the same"
        % (n_ok, n_all))
    if n_ok != n_all:
        diffs.append("first: relator lengths differ on %d runs" % (n_all - n_ok))

    # ------------------------------------------------------------------ this reader's table
    head, rows = tsv(HERE / "own_three_lengths.tsv")
    own = {r[0]: dict(vol=r[1], len=dict(zip(ORDER, r[2:5])), tw=dict(zip(ORDER, r[5:8])), ratio=r[8]) for r in rows}

    # ------------------------------------------------------------------ the second: same spellings but one
    head, rows = tsv(SECOND / "three_lengths.tsv")
    cells = bad = 0
    for r in rows:
        if r[4] != "yes":
            continue
        run = r[0]
        mine_run = run if run in own else next(q for q in own if R.canonical(q) == R.canonical(run))
        maps = rename(mine_run, run)
        got = dict(vol=r[5], len=dict(zip(ORDER, (r[6], r[8], r[10]))), tw=dict(zip(ORDER, (r[7], r[9], r[11]))), ratio=r[12])
        best = None
        for m in maps:
            d = []
            for c in ORDER:
                if own[mine_run]["len"][c] != got["len"][m[c]]:
                    d.append("%s: length of %s here %s, of %s there %s" % (run, c, own[mine_run]["len"][c], m[c], got["len"][m[c]]))
                if own[mine_run]["tw"][c] != got["tw"][m[c]]:
                    d.append("%s: twist of %s here %s, of %s there %s" % (run, c, own[mine_run]["tw"][c], m[c], got["tw"][m[c]]))
            if best is None or len(d) < len(best):
                best = d
        if own[mine_run]["vol"] != got["vol"]:
            best.append("%s: volume here %s, there %s" % (run, own[mine_run]["vol"], got["vol"]))
        if own[mine_run]["ratio"] != got["ratio"]:
            best.append("%s: largest ratio here %s, there %s" % (run, own[mine_run]["ratio"], got["ratio"]))
        cells += 8
        bad += len(best)
        diffs += ["second: " + x for x in best]
    say("the second's table against this reader's (9 runs; three lengths, three twists, volume, largest ratio; names carried over where the spelling differs): %d cells, %d differ" % (cells, bad))

    # ------------------------------------------------------------------ the first: two spellings of each run
    head, rows = tsv(FIRST / "three_lengths.tsv")
    cells = bad = 0
    spell = {}
    for r in rows:
        if r[5] != "hyperbolic":
            continue
        run, rec = r[0], r[1]
        mine_run = next(q for q in own if R.canonical(q) == R.canonical(run))
        spell[mine_run] = (run, rec)
        for other, lens, tws in ((run, (r[7], r[9], r[11]), (r[8], r[10], r[12])), (rec, r[15:18], None)):
            got_len = dict(zip(ORDER, lens))
            best = None
            for m in rename(mine_run, other):
                d = []
                for i, c in enumerate(ORDER):
                    if own[mine_run]["len"][c] != got_len[m[c]]:
                        d.append("%s read as %s: length of %s here %s, of %s there %s" % (mine_run, other, c, own[mine_run]["len"][c], m[c], got_len[m[c]]))
                    if tws is not None and own[mine_run]["tw"][c] != dict(zip(ORDER, tws))[m[c]]:
                        d.append("%s read as %s: twist of %s differs" % (mine_run, other, c))
                if best is None or len(d) < len(best):
                    best = d
            cells += 3 if tws is None else 6
            bad += len(best)
            diffs += ["first: " + x for x in best]
        for name, a, b in (("volume", own[mine_run]["vol"], r[6]), ("largest ratio", own[mine_run]["ratio"], r[14])):
            cells += 1
            if a != b:
                bad += 1
                diffs.append("first: %s: %s here %s, there %s" % (run, name, a, b))
    say("the first's table against this reader's (9 runs, each in the first's two spellings, names carried over by the exact rule): %d cells, %d differ" % (cells, bad))
    say("   the spellings: " + "; ".join("%s is the first's %s and %s" % (k, v[0], v[1]) for k, v in spell.items()))

    # ------------------------------------------------------------------ first against second, directly, name by name
    f_head, f_rows = tsv(FIRST / "three_lengths.tsv")
    s_head, s_rows = tsv(SECOND / "three_lengths.tsv")
    cells = bad = 0
    plain = 0
    for s in s_rows:
        if s[4] != "yes":
            continue
        f = next(r for r in f_rows if R.canonical(r[0]) == R.canonical(s[0]))
        s_len = dict(zip(ORDER, (s[6], s[8], s[10])))
        f_len = dict(zip(ORDER, (f[7], f[9], f[11])))
        plain += sum(s_len[c] != f_len[c] for c in ORDER)
        best = min((sum(s_len[c] != f_len[m[c]] for c in ORDER) for m in rename(s[0], f[0])))
        cells += 3
        bad += best
    say("the first against the second, the three lengths with their names: %d cells; read with no regard to the spelling %d differ; with the names carried over %d differ"
        % (cells, plain, bad))
    if bad:
        diffs.append("first against second: %d lengths differ after the names are carried over" % bad)

    # ------------------------------------------------------------------ the second's traces to 30 places
    from decimal import Decimal, getcontext
    getcontext().prec = 45

    def cmul(u, v):
        return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])

    def csub(u, v):
        return (u[0] - v[0], u[1] - v[1])

    head, rows = tsv(SECOND / "holonomy.tsv")
    theirs = {r[0]: [Decimal(x) for x in r[3:9]] for r in rows}
    head, rows = tsv(HERE / "own_holonomy.tsv")
    worst = Decimal(0)
    count = 0
    carried = []
    for r in rows:
        run = r[0]
        x, y, z = [(Decimal(r[1 + 2 * i]), Decimal(r[2 + 2 * i])) for i in range(3)]
        if run not in theirs:
            # another spelling: the second's run is this one with its first k letters moved to the end; its a, b
            # are pi(a), pi(b) read backwards. Here the only case is k = 2 letters L L: a' = a, b' = b a^-2, so
            # tr b' = (x y - z) x - y and tr a' b' = x y - z.
            other = next(q for q in theirs if R.canonical(q) == R.canonical(run))
            k = next(k for k in range(len(run)) if run[k:] + run[:k] == other)
            assert run[:k] == "LL", (run, other)
            w = csub(cmul(x, y), z)
            x, y, z = x, csub(cmul(w, x), y), w
            sa, sb = (1 if x[0] > 0 else -1), (1 if y[0] > 0 else -1)
            x, y, z = (sa * x[0], sa * x[1]), (sb * y[0], sb * y[1]), (sa * sb * z[0], sa * sb * z[1])
            if x[1] < 0:
                x, y, z = (x[0], -x[1]), (y[0], -y[1]), (z[0], -z[1])
            carried.append("%s read as %s" % (run, other))
            run = other
        mine = [x[0], x[1], y[0], y[1], z[0], z[1]]
        for u, v in zip(mine, theirs[run]):
            worst = max(worst, abs(u - v))
            count += 1
    say("the traces of a, b, a b (lift and mirror image fixed alike), this reader's 30 places against the second's holonomy.tsv: %d numbers, largest difference below 1e-28: %s%s"
        % (count, worst < Decimal("1e-28"), "" if not carried else " (" + ", ".join(carried) + ", with a' = a, b' = b a^-2)"))
    if not worst < Decimal("1e-28"):
        diffs.append("traces differ from the second's by %s" % worst)

    # ------------------------------------------------------------------ 15 places of the lengths, the polyhedron, the counts
    mine_txt = (HERE / "own_holonomy_out.txt").read_text()
    sec_txt = (SECOND / "three_lengths_out.txt").read_text()
    fst_txt = (FIRST / "three_lengths_out.txt").read_text()
    spec_txt = (HERE / "own_spectrum_out.txt").read_text()

    def blocks(text, start):
        out, cur = {}, None
        for ln in text.splitlines():
            m = re.match(start, ln)
            if m:
                cur = m.group(1)
                out[cur] = []
            elif cur:
                out[cur].append(ln)
        return out

    mb = blocks(mine_txt, r"^([LF]+)$")
    sb = blocks(sec_txt, r"^== ([LF]+) ")
    fb = blocks(fst_txt, r"^([LF]+) +(?:volume|not)")
    pb = blocks(spec_txt, r"^([LF]+)$")
    c15 = b15 = cpoly = bpoly = cn = bn = cnext = bnext = 0
    for run in own:
        srun = run if run in sb else next(q for q in sb if R.canonical(q) == R.canonical(run))
        smap = rename(run, srun)[0]
        mine_lines, sec_lines = "\n".join(mb[run]), "\n".join(sb[srun])
        # the polyhedron
        m1 = re.search(r"polyhedron round the reflection point: (\d+) faces, (\d+) edges, (\d+) vertices, radius ([0-9.]+); .*?; (\d+) edge cycles", mine_lines)
        s1 = re.search(r"Dirichlet polyhedron about the base point: (\d+) faces, (\d+) edges, (\d+) vertices \(V - E \+ F = 2\); (\d+) edge cycles", sec_lines)
        s2 = re.search(r"circumradius R = ([0-9.]+)", sec_lines)
        for x, y, what in ((m1.group(1), s1.group(1), "faces"), (m1.group(2), s1.group(2), "edges"), (m1.group(3), s1.group(3), "vertices"),
                           (m1.group(5), s1.group(4), "edge cycles"), (m1.group(4), s2.group(1), "radius")):
            cpoly += 1
            if x != y:
                bpoly += 1
                diffs.append("%s: the polyhedron's %s: %s here, %s in the second" % (run, what, x, y))
        # 15 places and the number of least geodesics
        for c in ORDER:
            mm = re.search(r"class of %s ?: least length [0-9.]+, twist [0-9.]+ \(.*?\), closed geodesics of that length in the class: (\d+);.*\n +that word's length and twist with 40 digits, to 15: ([0-9.]+), ([0-9.]+)" % c, mine_lines)
            ss = re.search(r"class of %s ?: least length [0-9.]+, twist \+-[0-9.]+ \(both signs occur: True\); (\d+) geodesics of that length .*?next length in the class (above )?([0-9.]+); .*?at 50 digits length ([0-9.]+), twist ([0-9.]+)\)" % smap[c], sec_lines)
            for x, y in ((mm.group(2), ss.group(4)), (mm.group(3), ss.group(5))):
                c15 += 1
                if x.rstrip("0") != y.rstrip("0"):
                    b15 += 1
                    diffs.append("%s, class %s: 15 places here %s, in the second %s" % (run, c, x, y))
            cn += 1
            if mm.group(1) != ss.group(1):
                bn += 1
                diffs.append("%s, class %s: number of least geodesics %s here, %s in the second" % (run, c, mm.group(1), ss.group(1)))
            # the next length, a geodesic run three times counted (the second's convention)
            pm = re.search(r"class of %s ?: least length [0-9.]+, twist \S+, closed geodesics of that length: (\d+); in the class up to 3.000000: (\d+); the next length ([0-9.]+|none up to 3.000000); the next if a geodesic run three times counts: ([0-9.]+)" % c, "\n".join(pb[run]))
            cnext += 1
            if ss.group(2):
                if not float(pm.group(4)) > float(ss.group(3)):
                    bnext += 1
                    diffs.append("%s, class %s: the second says the next length is above %s; here it is %s" % (run, c, ss.group(3), pm.group(4)))
            elif pm.group(4) != ss.group(3):
                bnext += 1
                diffs.append("%s, class %s: next length (a geodesic run three times counted) %s here, %s in the second" % (run, c, pm.group(4), ss.group(3)))
    say("lengths and twists of the first word of each class to 15 places, this reader's (40 digits) against the second's (50 digits): %d numbers, %d differ" % (c15, b15))
    say("the polyhedron round the reflection point (faces, edges, vertices, edge cycles, radius to 6 places), this reader's against the second's: %d cells, %d differ" % (cpoly, bpoly))
    say("the number of closed geodesics of the least length in each class, this reader's against the second's: %d cells, %d differ" % (cn, bn))
    say("the next length in each class, a geodesic run three times counted, this reader's larger search against the second's column: %d cells, %d differ" % (cnext, bnext))

    # the first's counts: number at the least length, number up to its cutoff, next length (geodesics not run more than once)
    cn = bn = ccount = bcount = cnext = bnext = 0
    over = []
    for run in own:
        frun = next(q for q in fb if R.canonical(q) == R.canonical(run))
        fmap = rename(run, frun)[0]
        flines = "\n".join(fb[frun])
        for c in ORDER:
            name = {"a": "a  ", "b": "b  ", "ab": "a b"}[fmap[c]]
            ff = re.search(r"class of %s least length [0-9.]+, twist \+/- [0-9.]+, geodesics of that length: (\d+); in the class up to the cutoff: (\d+); the next length ([0-9.]+)" % name, flines)
            pm = re.search(r"class of %s ?: least length [0-9.]+, twist \S+, closed geodesics of that length: (\d+); in the class up to 3.000000: (\d+); the next length ([0-9.]+|none up to 3.000000); the next if a geodesic run three times counts: ([0-9.]+)" % c, "\n".join(pb[run]))
            cn += 1
            bn += ff.group(1) != pm.group(1)
            ccount += 1
            if ff.group(2) != pm.group(2):
                bcount += 1
                over.append("%s (the first's %s), class of %s (the first's %s): %s closed geodesics up to 3 here, %s in the first" % (run, frun, c, fmap[c], pm.group(2), ff.group(2)))
            cnext += 1
            if ff.group(3) != pm.group(3):
                bnext += 1
                diffs.append("%s, class %s: next length %s here, %s in the first" % (run, c, pm.group(3), ff.group(3)))
    say("the first's counts against this reader's larger search: number at the least length %d cells, %d differ; number in the class up to 3: %d cells, %d differ; next length (geodesics not run more than once): %d cells, %d differ"
        % (cn, bn, ccount, bcount, cnext, bnext))
    for x in over:
        say("   " + x)
    diffs += ["first: " + x for x in over]

    # the two conventions of "next length"
    conv = []
    for run in own:
        for c in ORDER:
            pm = re.search(r"class of %s ?: .*?the next length ([0-9.]+|none up to 3.000000); the next if a geodesic run three times counts: ([0-9.]+)" % c, "\n".join(pb[run]))
            if pm.group(1) != pm.group(2):
                conv.append("%s %s: %s / %s" % (run, c, pm.group(1), pm.group(2)))
    say("classes in which the next length depends on whether a geodesic run three times counts (not counted / counted): %d: %s" % (len(conv), "; ".join(conv)))
    # ------------------------------------------------------------------ the table as it should stand
    sym = {}
    for ln in (HERE / "own_runs_out.txt").read_text().splitlines():
        m = re.match(r"^([LF]+) \(own reverse.*", ln)
        if m:
            cur = m.group(1)
        m = re.match(r"^   s sends the loop.*kept: (\S+); exchanged: (\S+) (\S+)", ln)
        if m:
            sym[cur] = (m.group(1), m.group(2), m.group(3))
    what = {"FFF": "not hyperbolic: flat (K2)", "LLLLFFF": "not hyperbolic: the geometry H2 x R (K2)",
            "FFFLLLLLLLL": "not hyperbolic: a Seifert space over the projective plane with cone points 10, 10 (Regina, in both computations)",
            "FFLLLLFLLLL": "not hyperbolic: two Seifert pieces over the disc with cone points 6, 6, glued along a torus (Regina, in both computations)"}
    lines = ["run\tadds\tpower of\town reverse\tN\tvolume\tleast length, class of a\ttwist (both signs occur)\tleast length, class of b\ttwist (both signs occur)\tleast length, class of a b\ttwist (both signs occur)\twhich are equal, and the symmetry\tlargest ratio of two of the three"]
    for run in R.PREFERRED:
        rt = R.root(run)
        power = "-" if rt == run else "(%s)^%d" % (rt, len(run) // len(rt))
        rev = "yes" if R.is_own_reverse(run) else "no"
        if run not in own:
            lines.append("\t".join([run, str(len(run)), power, rev, what[run]] + ["-"] * 9))
            continue
        o = own[run]
        if rt != run:
            eq = "all three; the run %s turns the classes in a ring" % rt
        elif run in sym:
            kept, x, y = sym[run]
            eq = "%s = %s; the reversal exchanges them and keeps %s" % (x, y, kept)
        else:
            eq = "none; no symmetry of N moves a class"
        lines.append("\t".join([run, str(len(run)), power, rev, "hyperbolic", o["vol"], o["len"]["a"], o["tw"]["a"], o["len"]["b"], o["tw"]["b"],
                                 o["len"]["ab"], o["tw"]["ab"], eq, o["ratio"]]))
    (HERE / "three_lengths_final.tsv").write_text("\n".join(lines) + "\n")
    say("the table as it should stand is written to three_lengths_final.tsv (13 rows)")
    say()
    say("differences found: %d" % len(diffs))
    for d in diffs:
        say("   " + d)
    (HERE / "own_compare_out.txt").write_text("\n".join(OUT) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
