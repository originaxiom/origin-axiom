"""B2122's lock: the kept table against the theorem's leading order and against the SM seat's lists; the four numbers; one short history by SnapPy, where it is installed."""
import math, pathlib, sys
import numpy as np, pytest
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
import longer_rows as R
T = {l.split()[0]: [float(z) for z in l.split()[1:]] for l in (HERE / "longer_rows_out.txt").read_text(encoding="utf-8").splitlines() if l[:1] == "L"}


def family(tail): return sorted((r for r in T if r.lstrip("L") == tail), key=len)


def test_it_goes_on_without_end():
    for tail in ("FLFFFF", "FFFFF", "FLFLF"):
        F = family(tail); assert len(F) >= 3
        for a, b in zip(F, F[1:]): assert T[b][2] < T[a][2] and T[b][5] > 2 * T[a][5] and T[b][1] > T[a][1]          # shorter, cheaper, a little larger
        assert all(T[r][1] < {"FLFFFF": 10.1495, "FFFFF": 7.3278, "FLFLF": 7.3278}[tail] for r in F)                  # and the volumes stay below the limit's
    k = [len(r) - 6 for r in family("FLFFFF")]; steps = [360 / T[r][3] for r in family("FLFFFF")]; assert all(1.9 < s - n < 2.4 for s, n in zip(steps, k))


def test_the_leading_order():
    for r in ("L" * 15 + "FLFFFF", "L" * 11 + "FLFFFF"):
        n, v, l, d, none, best = T[r][:6]; x = math.radians(d); lead = 12 / (l**4 * (x * x + l * l)); assert abs(best / lead - 386) < 260 * x * x and abs(none / lead + 648) < 420 * x * x          # what is missing is of the second order in the turning
        assert abs(R.worth(l, x, R.even(int(n)), int(n)) / best - 1) < 1e-2 and R.trace(r) == int(n)
    f, m = R.f(1e-6, 1e-6), R.m(1e-6, 1e-6); assert abs(f - 5) < 1e-6 and abs(m - 12) < 1e-6
    num = lambda p: 5 * (abs(sum(p))**2 - 1) - 24 * np.prod([1 + z for z in p]).real; w = np.exp(2j * np.pi / 5)
    assert abs(num([1] * 5) + 648) < 1e-9 and abs(num([-1, -1, 1, 1, 1])) < 1e-9 and abs(num([-1] * 4 + [1]) - 40) < 1e-9 and abs(num([w] * 5) - 386.17) < 0.01


def test_the_first_rows_are_on_the_lists():
    f = next(HERE.parents[1].glob("B2113_*")) / "verification/ways_up_to_2_5.txt"; W = {}
    for l in f.read_text().splitlines()[1:]: c = l.split(); W.setdefault(c[0], []).append((float(c[1]), abs(float(c[2])), int(c[3])))
    for r in ("LFLFFFF", "LLFLFFFF"): l, x, _ = min(w for w in W[r] if w[2] == 0); assert abs(l - T[r][2]) < 1e-4 and abs(math.degrees(x) - T[r][3]) < 0.02


def test_one_by_snappy():
    pytest.importorskip("snappy"); v, l, x = R.shortest("LLFFFFF"); assert abs(v - 6.6086) < 1e-3 and abs(l - 0.24103) < 1e-4 and abs(math.degrees(x) - 80.99) < 0.02


def test_the_others_do_not_keep_pace():
    L = (HERE / "the_others_out.txt").read_text(encoding="utf-8").splitlines(); assert len(L) >= 5
    short, rest = [float(l.split("worth ")[1].split()[0]) for l in L], [float(l.split("at the very most ")[1].split()[0]) for l in L]; five = [r for l, r in zip(L, rest) if l.split()[0].lstrip("L") != "FLFFFF"]
    assert max(five) <= 1350 and max(rest) <= 4300 and max(short) > 4e8 and all(float(l.split("the shortest ")[1].split(",")[0]) > 0.6 for l in L) and "1,350 at the very most" in PAGE


def test_the_page():
    assert "**It does not drop out between two histories.**" in PAGE and "0 of 19" in PAGE and "That anything in nature is chosen by cost." in PAGE and "Read hostilely by the SM seat" in PAGE


def test_all_rounds():
    """the SM seat's point: gone round twice a sign is no sign, so that a sign on two letters is not nothing"""
    def all_rounds(p): return sum((5 * (abs(sum(z**n for z in p))**2 - 1) - 24 * np.prod([1 + z**n for z in p]).real) / n**7 for n in range(1, 300))
    w = np.exp(2j * np.pi / 5)
    for p, x in (([1] * 5, -653.4), ([-1, -1, 1, 1, 1], -5.10), ([-1] * 4 + [1], 34.9), ([w] * 5, 387.2)): assert abs(all_rounds(p) - x) < 0.06
    two = {r: R.worth(T[r][2], math.radians(T[r][3]), [1, 1, 0, 0, 0], 2) for r in family("FLFFFF")}; g = lambda k: two["L" * k + "FLFFFF"]
    assert abs(g(1) - 14) < 1 and abs(g(3) - 1900) < 40 and abs(g(5) - 1200) < 30 and -1.4e8 < g(11) < -1.2e8 and -2.6e9 < g(15) < -2.4e9          # odd rows only: with an even row the ring carries no sign that is kept
