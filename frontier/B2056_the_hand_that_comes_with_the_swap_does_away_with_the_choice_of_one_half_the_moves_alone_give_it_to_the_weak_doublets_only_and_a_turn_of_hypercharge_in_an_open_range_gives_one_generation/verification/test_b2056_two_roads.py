"""B2056's checks: the sealed expectation byte for byte; where the swap acts; a state against its conjugate; the exact ranges, a planted wrong charge
refused; the singlets and the doublets on every class of runs, a planted real doublet refused; the wave equation by its output."""
import hashlib
import importlib.util
import pathlib
import re
from fractions import Fraction as Fr

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("b2056_two_roads", HERE / "two_roads.py")
tr = importlib.util.module_from_spec(spec); spec.loader.exec_module(tr)


def test_the_sealed_expectation():
    f = HERE / "sealed" / "THE_LINK_EXPECTED.md"
    assert hashlib.sha256(f.read_bytes()).hexdigest() == "24fd5c445a0d68c698177179c17577a9e5c4ee8a7a1117f251907d8f5c8043db"
    assert "So I expect: IN PART." in f.read_text(encoding="utf-8")


def test_where_the_swap_acts():
    assert [len(tr.swaps(*tr.weil(p, 1))) for p in (3, 5, 7, 11, 13)] == [0, 2, 0, 0, 2]
    L, R, Q, W, ev, det = tr.the_swap_on_the_five()
    assert sorted(int(round(z)) for z in ev[3] if abs(z) > 1e-6) in ([-1, 1, 1], [-1, -1, 1]) and sorted(int(round(z)) for z in ev[2] if abs(z) > 1e-6) == [-1, 1] and abs(det[2] + 1) < 1e-9


def test_a_state_and_its_conjugate():
    th = (np.arange(911) + 0.31) / 911
    for _, b in tr.TURNS:
        assert (tr.S(-th, float(b)) == -tr.S(th, float(b))).all() and (tr.S(th + 0.5, float(b)) == -tr.S(th, float(b))).all()


def test_the_ranges_exactly():
    got = {name: [(lo, hi, s) for lo, hi, s, _ in tr.ranges(b)] for name, b in tr.TURNS}
    assert got == {"by nothing": [(Fr(1, 6), Fr(1, 4), 2.0), (Fr(3, 4), Fr(5, 6), -2.0)], "by a quarter": [], "by a third": [], "by a half": []}
    keep = dict(tr.SIXY)
    try:
        tr.SIXY["e"] = 5; assert tr.ranges(Fr(0)) != [(Fr(1, 6), Fr(1, 4), 2.0, tr.ranges(Fr(0))[0][3] if tr.ranges(Fr(0)) else None)]      # a planted wrong charge moves the range
        assert not any(lo == Fr(1, 6) and hi == Fr(1, 4) for lo, hi, _, _ in tr.ranges(Fr(0)))
    finally:
        tr.SIXY.clear(); tr.SIXY.update(keep)


def nets(a, c, b, doublet=0.25):
    """the net hands with no phase put in: the 3 at 1/2, 1/2 +- a, the 2 at doublet +- c"""
    t3, t2 = (0.5, 0.5 + a, 0.5 - a), (doublet + c, doublet - c); return {k: tr.S(np.array(tr.states(k, t3, t2)), b) for k in tr.PIECES}


def test_the_singlets_have_none_and_the_doublets_can():
    some = 0
    for b in (0.0, 1 / 8, 1 / 6, 1 / 4):
        for a in (0.01, 1 / 5, 1 / 3 + 0.003, 2 / 5, 0.49):
            for c in (0.02, 1 / 10, 1 / 6 + 0.004, 1 / 5):
                H = nets(a, c, b)
                assert all(np.nansum(H[k]) == 0 for k in ("nu", "e", "u", "d"))
                assert np.isnan(H["L"]).any() or H["L"][0] == H["L"][1]; some += bool(np.nansum(H["L"]))
                assert np.nansum(nets(a, c, b, doublet=0.0)["L"]) == 0                              # a planted real doublet has no hand
    assert some > 0
    t = (HERE / "two_roads_out.txt").read_text()
    assert t.count("the net hand of nu, e, u, d is 0 on 5760/5760/5760/5760 of them; the two members of L have one hand, or none, on 5760; L has a net hand on 524, Q on 2124") == 2
    assert t.count("d = -u and e = -nu at all 45360; one hand for Q, u, d, e, L at 0;") == 2


def test_the_wave_equation_by_its_output():
    t = (HERE / "wave_hands_out.txt").read_text()
    assert "at 16 angles: + + + + + + + + - - - - - - - -" in t and float(re.search(r"m psi = \+-psi to ([0-9.e-]+)", t).group(1)) < 1e-5
    rows = dict(re.findall(r"phi = (\S+)\s*: .*?   (one hand on all five|not one hand)", t))
    assert {k for k, v in rows.items() if v.startswith("one")} == {"1/5", "7/40", "9/40", "4/5"} and {"3/20", "11/40", "2/5"} <= set(rows)
    for name in ("LP", "LLP"):
        t = (HERE / ("wave_hands_%s_out.txt" % name)).read_text()
        assert "phi = 1/4   : Q +, u none, d none, e none, L +" in t and "phi = 3/4   : Q -, u none, d none, e none, L -" in t
        assert float(re.search(r"m psi = \+-psi to ([0-9.e-]+)", t).group(1)) < 1e-5
