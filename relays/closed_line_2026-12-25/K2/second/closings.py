"""The closed runs as spaces, by the second route (SnapPy 3.3.2 and Regina; NOT the decisive script; no data).

The route.  The record's route fills the bundle "b++" + word.  This one does not use the bundle notation:

  1. The automorphism psi psi of the two-sided cover fixes l = [a, b] exactly, so it is an element of the mapping class
     group of the torus with one hole, its edge fixed: the braid group on three strands.  L (a -> a, b -> b a) is the
     twist sigma_1 and R = P L P (a -> a b, b -> b) is sigma_2^-1.  A torus with one hole is the double cover of a disc
     branched at three points, so the two-sided cover of the run's bundle is the double cover of the solid torus
     branched along the closed braid, and the curve T T is the lift of the meridian of the braid's axis.  (Known
     mathematics, from memory, not read here: Birman and Hilden.  It is tested below, not assumed: see 3.)
  2. So the closing of the two-sided cover with an axis of order n is the double cover of the orbifold
         O(run, n) = the three-sphere, the closed braid with angle pi, the braid's axis with angle 2 pi / n,
     and SnapPy can make it: the link "closed braid with its axis" is the closure of the braid on four strands
     (braid on strands 2, 3, 4) (strand 1 once round the others); fill the braid's components (2, 0), the axis (n, 0);
     take the cover of degree 2 in which each meridian of the braid does not lift and the meridian of the axis does.
     SnapPy lifts the filling coefficients itself; the script asserts that they come out (n, 0) and (1, 0).
  3. Tests of the route, each printed: the translation of T T on the cusp is perpendicular to that of l (it must be:
     T is an isometry that keeps T T and turns l over); the first homology of the closing is that of the subgroup of
     index 2 of Gamma(run, n), computed from the presentation with no triangulation; twice the volume of O(run, n),
     on the link's own triangulation, is the volume of the closing on the cover's.

What is kept: closings_table.tsv (one row for each of the 42 classes) and closings_out.txt.  Floats are rounded to 6
places.  The search for a triangulation whose tetrahedra are all positively oriented uses SnapPy's random
retriangulation, so only its success is kept, not the path it took.
"""
import itertools
import pathlib
import sys
import warnings

warnings.filterwarnings("ignore")
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import runs                                                                                   # noqa: E402
import snappy                                                                                 # noqa: E402
import spherogram                                                                             # noqa: E402
import regina                                                                                 # noqa: E402

GEOMETRIC = "all tetrahedra positively oriented"


def r6(x):
    return "%.6f" % (round(float(x), 6) + 0.0)


def braid_with_axis(word):
    """Strands 2, 3, 4 carry the braid (L -> sigma_2, R -> sigma_3^-1); strand 1 goes once round them: the axis."""
    return [2 if c == "L" else -3 for c in word] + [1, 2, 3, 3, 2, 1]


def parity(word, h):
    return sum(h[c.lower()] for c in word) % 2


def orbifold_and_cover(word, n, axis_lifts=True):
    """(O, C): O the link exterior filled (n, 0) on the axis and (2, 0) on the braid; C its double cover in which
    no meridian of the braid lifts, and the meridian of the axis lifts (or, with axis_lifts False and n = 2, does not)."""
    link = spherogram.Link(braid_closure=braid_with_axis(word))
    E = link.exterior()
    k = E.num_cusps()
    lk = link.linking_matrix()
    assert sum(abs(x) for x in lk[0]) == 3 and len(lk) == k            # component 0 is the axis: it links the braid 3 times
    O = E.copy()
    O.dehn_fill((n, 0), 0)
    for c in range(1, k):
        O.dehn_fill((2, 0), c)
    G = O.fundamental_group()
    gens = G.generators()
    target = [0 if axis_lifts else 1] + [1] * (k - 1)
    found = []
    for values in itertools.product((0, 1), repeat=len(gens)):
        h = dict(zip(gens, values))
        if any(parity(r, h) for r in G.relators()):
            continue
        if [parity(G.peripheral_curves()[c][0], h) for c in range(k)] == target:
            found.append(h)
    assert len(found) == 1
    C = O.cover([[1, 0] if found[0][g] else [0, 1] for g in gens])
    fills = [tuple(int(x) for x in c["filling"]) for c in C.cusp_info()]
    assert fills == [(n if axis_lifts else 1, 0)] + [(1, 0)] * (k - 1), fills
    return O, C


def make_geometric(M, tries):
    for _ in range(tries):
        if M.solution_type() == GEOMETRIC:
            return True
        M.randomize()
    return M.solution_type() == GEOMETRIC


def positively_oriented(closed, depth=2):
    """A triangulation of the same closed space with all tetrahedra positively oriented, or None: the given one,
    or one made by drilling a closed geodesic and filling it again, once or twice."""
    if make_geometric(closed, 30):
        return closed
    frontier = [closed]
    for _ in range(depth):
        nxt = []
        for M in frontier:
            try:
                curves = M.dual_curves(max_segments=10)
            except Exception:
                continue
            for c in curves[:12]:
                D = M.drill(c)
                last = D.num_cusps() - 1
                D.dehn_fill((1, 0), last)
                smooth = [i for i in range(last) if tuple(int(x) for x in D.cusp_info(i)["filling"]) in ((1, 0), (-1, 0))]
                if smooth:
                    D = snappy.Manifold(D.filled_triangulation(smooth))
                if make_geometric(D, 25):
                    return D
                nxt.append(D)
        frontier = nxt[:12]
    return None


def two_sided(word, n):
    """The two-sided cover with its cusp (T T is the slope (1, 0)), and the same filled (n, 0)."""
    O, C = orbifold_and_cover(word, n)
    k = C.num_cusps()
    N = snappy.Manifold(C.filled_triangulation(list(range(1, k))))
    assert tuple(int(x) for x in N.cusp_info(0)["filling"]) == (n, 0)
    cusped = N.copy()
    cusped.dehn_fill((0, 0), 0)
    assert make_geometric(cusped, 300)
    closed = cusped.copy()
    closed.dehn_fill((n, 0), 0)
    return O, C, cusped, closed


def regina_manifold(C, restarts=60, height=2):
    """Regina's recognition of the closed manifold C (all cusps filled with whole primitive slopes): the smallest
    triangulation met in some restarts, then every triangulation within `height` extra tetrahedra of it by Pachner
    moves, until one has a structure Regina knows.  Returns Regina's manifold object or None."""
    C = C.copy()
    best = None
    for _ in range(restarts):
        R = regina.Triangulation3(C.filled_triangulation()._to_string())
        assert R.isClosed() and R.isOrientable()
        R.intelligentSimplify()
        R.intelligentSimplify()
        st = regina.StandardTriangulation.recognise(R)
        if st is not None and st.manifold() is not None:
            return st.manifold()
        if best is None or R.size() < best.size():
            best = regina.Triangulation3(R)
        C.randomize()
    found = []

    def look(sig, tri):
        st = regina.StandardTriangulation.recognise(tri)
        if st is not None and st.manifold() is not None:
            found.append(st.manifold())
            return True
        return False

    for h in range(height + 1):
        best.retriangulate(h, 1, look)
        if found:
            return found[0]
    return None


def describe(mf):
    """A description that does not depend on the triangulation Regina was given."""
    from fractions import Fraction
    if mf is None:
        return "not recognised"
    if isinstance(mf, regina.GraphPair):
        def piece(sfs):
            assert sfs.baseClass() == regina.SFSpace.Class.bo1 and sfs.baseGenus() == 0 and sfs.punctures() == 1
            return "the disc with cone points %s" % (tuple(sorted(sfs.fibre(i).alpha for i in range(sfs.fibreCount()))),)
        meet = abs(mf.matchingReln()[0][1])
        return "two Seifert pieces, over %s and over %s, glued along a torus on which their fibres meet %d time%s" % (
            piece(mf.sfs(0)), piece(mf.sfs(1)), meet, "" if meet == 1 else "s")
    if isinstance(mf, regina.SFSpace):
        e = -Fraction(mf.obstruction()) - sum(Fraction(mf.fibre(i).beta, mf.fibre(i).alpha) for i in range(mf.fibreCount()))
        return "%s, Euler number %s" % (mf.name(), e)
    return mf.name()


# What the five closings that are not hyperbolic are; the reasons are in RESULT.md, the names come from Regina below
# and from groups_out.txt.  "shape" counts the continuous numbers of the geometric structure besides the unit.
NOT_HYPERBOLIC = {
    ("F", 3): ("flat", "0"),
    ("FFF", 1): ("flat", "2"),
    ("LF", 2): ("Sol", "1"),
    ("LLLLFFF", 1): ("H2 x R", "2"),
    ("LLLLLF", 2): ("no one geometry", "not defined"),
}

if __name__ == "__main__":
    classes = runs.classes()
    rows, hyperbolic, lines = [], [], []
    isometric = 0
    products = {}
    for run in classes:
        name, n, _ = runs.turn(run)
        word = runs.cover_word(run)
        O, C, cusped, closed = two_sided(word, n if n else 1)
        m, l = (complex(z) for z in cusped.cusp_translations()[0])
        assert abs((m / l).real) < 1e-9, run                         # T T is perpendicular to l
        length, cover_volume = abs(m), float(cusped.volume())
        try:                                                          # a test only: the route does not use the bundle notation
            isometric += bool(cusped.is_isometric_to(snappy.Manifold("b++" + word)))
        except Exception:
            pass
        row = [run, str(runs.adds(run)), str(runs.swaps(run)), name, str(n) if n else "none", word, r6(cover_volume), r6(length)]
        if n == 0:
            rows.append(row + ["-"] * 10)
            print("%-9s a half turn: no hand, no closing" % run, flush=True)
            continue
        h_gamma, h_cover = runs.first_homology(run, n)
        assert str(closed.homology()) == h_cover, (run, str(closed.homology()), h_cover)
        products[run] = n * length
        if (run, n) in NOT_HYPERBOLIC:
            geometry, shape = NOT_HYPERBOLIC[(run, n)]
            assert positively_oriented(closed.copy(), depth=1) is None, run
            rows.append(row + ["0.000000", geometry, h_cover, shape, r6(n * length), "-", "-", "0.000000", h_gamma, "none found"])
            print("%-9s n=%d  not hyperbolic: %s" % (run, n, geometry), flush=True)
            continue
        volume = float(closed.volume())
        core = complex(closed.cusp_info(0)["core_length"])
        assert abs(2 * float(O.volume()) - volume) < 1e-6, run        # the link's own triangulation gives the same
        where = "on the closing"
        good = positively_oriented(closed.copy())
        if good is None:                                              # the cyclic cover of degree n: a manifold
            Ocyc, Ccyc, cusped_n, closed_n = two_sided(word * n, 1)
            good = positively_oriented(closed_n.copy())
            assert good is not None and abs(float(good.volume()) - n * volume) < 1e-6, run
            where = "on its cyclic cover of degree n"
        else:
            assert abs(float(good.volume()) - volume) < 1e-6, run
        assert abs(core.imag) < 1e-6 and core.real > 0.1, (run, core)
        hyperbolic.append(run)
        rows.append(row + [r6(volume), "hyperbolic", h_cover, "0", r6(n * length), r6(core.real), r6(abs(core.imag)), r6(volume / 2),
                           h_gamma, "found"])
        print("%-9s n=%d  closed volume %s, n times length %s, positively oriented %s" % (run, n, r6(volume), r6(n * length), where),
              flush=True)

    assert all(len(r) == 18 for r in rows)
    header = ["run", "adds", "swaps", "turn", "n", "cover word", "cover volume", "length of T T", "closed volume", "geometry",
              "first homology", "free shape parameters", "n times length", "length of the axis", "twist of the axis",
              "volume of the closed space itself", "first homology of the closed space", "positively oriented solution"]
    (HERE / "closings_table.tsv").write_text("\n".join("\t".join(r) for r in [header] + rows) + "\n")

    out = lines
    out.append("classes: %d; with a hand: %d; hyperbolic closings: %d; not hyperbolic: %d" % (
        len(classes), len(products), len(hyperbolic), len(products) - len(hyperbolic)))
    out.append("columns of closings_table.tsv: 'closed volume' and 'first homology' are those of the two-sided cover of the closed")
    out.append("space (the filled bundle, as in the record's larger_runs); the closed space itself has half the volume; its own first")
    out.append("homology, the group Gamma(run, n) made abelian, is in the column 'first homology of the closed space'.")
    out.append("")
    out.append("tests of the route, on all %d classes: T T perpendicular to l to 1e-9; SnapPy's lifted fillings (n, 0), (1, 0);" % len(classes))
    out.append("the cusped cover isometric, by SnapPy, to SnapPy's own bundle b++ with the cover word (a test only): %d of %d;" % (isometric, len(classes)))
    out.append("on the %d closings: first homology of the filled cover equal to that of the subgroup of index 2 of Gamma(run, n)" % len(products))
    out.append("made abelian from the presentation; on the %d hyperbolic ones: twice the orbifold's volume equal to the cover's to 1e-6," % len(hyperbolic))
    out.append("the axis without twist to 1e-6, and a triangulation with all tetrahedra positively oriented found for each")
    out.append("(on the closing itself, or after drilling and refilling closed geodesics, or on its cyclic cover of degree n).")
    out.append("")
    out.append("n times the length of T T, in order (the closings that are not hyperbolic are marked *):")
    for run in sorted(products, key=lambda r: (round(products[r], 6), r)):
        out.append("   %-9s %s%s" % (run, r6(products[run]), "" if run in hyperbolic else "  *"))
    low = [r for r in products if products[r] <= 6]
    out.append("not hyperbolic exactly where n times the length is at most 6: %s (largest marked %s, smallest unmarked %s)" % (
        sorted(low) == sorted(r for r in products if r not in hyperbolic),
        r6(max(products[r] for r in products if r not in hyperbolic)), r6(min(products[r] for r in hyperbolic))))
    out.append("")
    out.append("the closings that are not hyperbolic, named by Regina on a closed manifold that covers the closed space:")
    for (run, n), (geometry, shape) in NOT_HYPERBOLIC.items():
        word = runs.cover_word(run)
        _, Cn = orbifold_and_cover(word * n, 1)                      # the cover of degree 2n of the closed space
        mf = regina_manifold(Cn)
        print("Regina:", run, n, mf.name() if mf else None, flush=True)
        out.append("   %-8s n=%d  cover of degree %d: %s   [first homology %s]" % (run, n, 2 * n, describe(mf), Cn.homology()))
        if n == 2:                                                    # another cover: branched along all four circles
            _, C2 = orbifold_and_cover(word, 2, axis_lifts=False)
            mf = regina_manifold(C2)
            print("Regina:", run, "branched along all four circles", mf.name() if mf else None, flush=True)
            out.append("   %-8s      double cover of O(run, 2) branched along all four circles: %s   [first homology %s]" % (
                "", describe(mf), C2.homology()))
    out.append("")
    out.append("the record's rows of 9 adds, made again by this route (volume of the cover, length of T T, closed volume, homology):")
    for run in ("LLFLLFLLF", "LLFFLFLFF", "LFFLFFFFF", "FFFFFFFFF"):
        name, n, _ = runs.turn(run)
        O, C, cusped, closed = two_sided(runs.cover_word(run), n)
        m = complex(cusped.cusp_translations()[0][0])
        out.append("   %-9s n=%d  %s  %s  %s  %s" % (run, n, r6(cusped.volume()), r6(abs(m)), r6(closed.volume()), closed.homology()))
    (HERE / "closings_out.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out))
