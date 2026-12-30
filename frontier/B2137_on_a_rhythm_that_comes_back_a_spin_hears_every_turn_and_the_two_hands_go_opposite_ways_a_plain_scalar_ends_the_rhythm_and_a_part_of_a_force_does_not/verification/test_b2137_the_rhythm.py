"""B2137: the eighth of a turn and the mirror; what ends it, at the corners by hand; the control of the count; what is left of the force; the kept runs; and the page."""
import pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
import how_many_shrink as H, spin_on_a_rhythm as R, what_ends_it as E, what_is_left_of_the_force as L


def test_an_eighth_and_the_mirror():
    for i in range(3):
        U = R.turn(i, "nothing beside"); one = (np.eye(4) + R.hand) / 2; other = np.eye(4) - one
        a, b = [np.angle(np.trace(P @ U) / 2) for P in (one, other)]
        assert abs(abs(a) - np.pi / 4) < 1e-7 and abs(a + b) < 1e-7
    for lab in R.LABELS:                                                       # whatever is beside: as many of either hand, for the one table is the mirror number of the other
        for ks in ([1], [2, 1, 1], [3, 1, 1]): assert all(x == y for x, y in R.back(ks, lab)[2])


def test_what_ends_it_by_hand():
    """a plain scalar: all n directions alike, p = 1/n, the scalar takes the rest: every wall is left alone by 1 - 1/n for gravity, 1 - 2/n and 1/n for a force"""
    for n in (3, 6): p = np.array([1. / n] * n + [np.sqrt(1 - 1. / n)]); assert np.min(E.walls(n, True, 1) @ p) > 0 and abs(sum(p[:n]) - 1) < 1e-12 and abs(p @ p - 1) < 1e-12
    t = (HERE / "what_ends_it_out.txt").read_text(encoding="utf-8").splitlines(); assert [l.rsplit("  ", 1)[1].strip() for l in t[1:]] == ["goes on", "goes on", "ENDS", "ENDS", "goes on", "goes on", "goes on", "ENDS", "ENDS", "goes on", "ENDS"]


def test_of_three_always_one():
    c, _, s = H.run(3, 400, 1); assert s == "goes on" and c[1] == c.sum() > 300


def test_the_force(): assert L.left([L.Y]) == 12 and L.left([L.F]) == 16 and L.left(L.block((2, 1, 1, 1))) == 9


def test_the_page():
    for w in ("no net hand by itself", "a plain scalar ends it", "No reason here", "never the known twelve", "read by nobody", "0 of 19"): assert w in PAGE, w
