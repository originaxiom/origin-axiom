"""K1, first computation: the two-sided cover of the closed tick, with SnapPy (a second program; floating point; exploration).

The two-sided cover of the tick's space is the complement of the figure-eight knot, and T T is the knot's meridian
(B2064, section 5). Closing along T T with an axis of order n gives the three-sphere with the knot as an axis of order n.
Printed for n = 2 .. 8: the volume SnapPy finds for that orbifold (rounded to six places; "below 1e-9" is a tested
bound) and its kind of solution; and for the n-fold cyclic cover of the knot's complement the finite part of the
first homology, to set beside decisive.py's abelianisation of F(2, 2n).
Nothing here is exact and nothing here is used by decisive.py.   Run:  python3 explore_snappy.py > explore_snappy_out.txt
"""
import warnings

warnings.filterwarnings("ignore")
import snappy  # noqa: E402


def main():
    print("n: volume of the three-sphere with the figure-eight knot as an axis of order n; SnapPy's kind of solution;"
          " finite part of the first homology of the n-fold cyclic cover of the complement")
    for n in range(2, 9):
        m = snappy.Manifold("4_1")
        m.dehn_fill((n, 0))
        vol = abs(float(m.volume()))
        vol_text = "below 1e-9" if vol < 1e-9 else "%.6f" % (round(vol, 6) + 0.0)
        cover = snappy.Manifold("4_1").covers(n, cover_type="cyclic")
        hom = sorted({str(c.homology()) for c in cover})
        finite = [" + ".join(part for part in h.split(" + ") if part != "Z") for h in hom]
        print("n = %d (k = %2d): %s; %s; %s" % (n, 2 * n, vol_text, m.solution_type(), "; ".join(finite)))


if __name__ == "__main__":
    main()
