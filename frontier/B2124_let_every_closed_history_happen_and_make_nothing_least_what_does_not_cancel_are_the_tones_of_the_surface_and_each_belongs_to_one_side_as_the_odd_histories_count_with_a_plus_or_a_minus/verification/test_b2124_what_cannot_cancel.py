"""B2124: the programs against their outputs, the two sides, and the page."""
import pathlib, subprocess, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import what_cannot_cancel as w
PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")


def run(*a): r = subprocess.run([sys.executable, "-B", str(HERE / a[0]), *a[1:]], capture_output=True, text=True, timeout=300); assert r.returncode == 0, r.stderr[-400:]; return r.stdout


def test_the_output(): assert run("what_cannot_cancel.py", "1500") == (HERE / "what_cannot_cancel_out.txt").read_text(encoding="utf-8")


def test_each_tone_on_one_side():
    """by the counts themselves: within two hundredths of the books, none missing and none too many, and none on both sides; and with the odd ones left out all ten"""
    r = np.arange(5, 20.001, .01); E, O = w.count(1500); P, M, S = w.sides(E, O, r); p, m = w.peaks(r, P, 4), w.peaks(r, M, 4)
    for got, want in ((p, w.TONES["plus"]), (m, w.TONES["minus"])): assert len(got) == len(want) and max(abs(a - b) for a, b in zip(got, want)) < .021
    assert not {round(x, 1) for x in p} & {round(x, 1) for x in m}; at = lambda x: S[int(round((x - 5) / .01))]; assert min(at(x) for x in w.TONES["plus"] + w.TONES["minus"]) > np.median(S[r > 7]) + 1
    assert w.peaks(r, w.sides(E * 0, O * 0, r)[0], 4) == []                                     # a control: with no history there is no tone


def test_no_weight_at_all():
    """each word once: the eight highest places are tones, to within 0.13; and agy-002's two theorems made again"""
    T = w.TONES["plus"] + w.TONES["minus"]; got = w.bare(18); assert len(got) == 8 and all(min(abs(x - t) for t in T) < .13 for x in got) and "9.53, 12.21, 13.77, 14.4, 16.25, 16.56, 17.86 and 19.45" in PAGE
    assert run("campaign_check.py") == (HERE / "campaign_check_out.txt").read_text(encoding="utf-8")


def test_one_sum():
    out = run("one_sum.py"); assert "True" in out; assert "9.533695" in run("one_sum.py", "-1", "9.53", "28")


def test_the_page():
    L = (HERE / "large_runs_out.txt").read_text(encoding="utf-8"); assert "[13.78, 17.74, 19.42]" in L and "[9.53, 12.17, 14.36, 16.13, 16.65, 18.18, 19.49]" in L
    for x in ("it has been attacked piece by piece since", "0 of 19", "It is agy's.", "do the odd histories count with a plus or with a minus, and do the adds?", "| 9.53, 12.17, 14.36, 16.14, 16.64, 18.18, 19.47 |"): assert x in PAGE, x



def test_four_sides_and_the_families():
    """agy's numbers for its kinds (M72), by the closed histories themselves"""
    out = run("sides_and_families.py", "1500"); assert out == (HERE / "sides_and_families_out.txt").read_text(encoding="utf-8"); L = [eval(l.split(": ")[1]) for l in out.splitlines()]
    assert abs(L[2][0] - 3.7033) < .02 and abs(L[3][0] - 5.8794) < .02 and all(min(abs(x - y) for y in L[5]) < .02 for x in (5.4173, 7.2209, 8.2737)) and min(abs(x - 8.9229) for x in L[4]) < .02
    assert "| **minus** | plus | 3.70, 6.62, 8.52, 9.94 |" in PAGE and "the same three" in PAGE


def test_the_plate():
    import importlib.util                                      # by its own name, and the picture is what the program draws
    s = importlib.util.spec_from_file_location("b2124_plate", HERE / "plate_two_sides.py"); q = importlib.util.module_from_spec(s); s.loader.exec_module(q)
    assert (HERE.parent / "figures" / "what-does-not-cancel.svg").read_text(encoding="utf-8") == q.svg() + "\n" and "figures/what-does-not-cancel.svg" in PAGE
    P, M, n = q.curves(); at = lambda y, r: max(y[abs(q.R - r) < .1]); assert n == 332346 and all(at(P, z / 2) > at(M, z / 2) + 1 for z in q.ZEROS[:2])      # the hills of the opening are on the one side alone; the third stands beside the other side's 12.17


def test_no_level_hears_which_way_round():
    """a history, its mirror and its reverse are one at each level; with the exchange not counted among the moves, levels three and seven tell them apart (the control)"""
    import importlib.util
    import pathlib
    p = pathlib.Path(__file__).resolve().parent / "no_level_hears_which_way_round.py"
    s = importlib.util.spec_from_file_location(p.stem, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    assert [m.told(n)[1:] for n in range(2, 13)] == [(0, 0)] * 11
    assert [m.told(n, False)[1:] for n in (3, 4, 5, 7)] == [(8, 8), (0, 0), (0, 0), (48, 48)]
    assert m.over_the_whole_numbers(6) == [] and "LLLRLRR" in m.over_the_whole_numbers(7)


def test_four_ways_to_hold_a_drum():
    """nine tones of section 1 from a drum and no history, on a coarse net; held on a wrong pair of edges it gives none of them (the control)"""
    import importlib.util
    import pathlib
    p = pathlib.Path(__file__).resolve().parent / "four_ways_to_hold_a_drum.py"
    s = importlib.util.spec_from_file_location(p.stem, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    page = ((3.703, 6.620, 8.523), (5.879, 8.042, 9.860), (9.534, 12.173, 14.359)); held = [w[1] for w in m.WAYS]
    for want, h in zip(page, held):
        assert max(abs(a - b) for a, b in zip(m.tones(h, 40, 170), want)) < 0.03
    wrong = m.tones(held[3], 40, 170)
    assert all(min(abs(a - b) for a, b in zip(wrong, row)) > 0.1 for row in page)


def test_in_every_history_the_two_records_are_alike():
    """n times at right angles and n + c times alike in a round; with the changes counted for the other kind nothing fits (the control)"""
    import importlib.util
    import pathlib
    p = pathlib.Path(__file__).resolve().parent / "how_often_alike.py"
    s = importlib.util.spec_from_file_location(p.stem, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    assert m.run(4) == (22, 0, 0) and m.meets("L", 1) == (1, 2) and m.meets("LR", 0) == (2, 4)


def test_a_tone_is_nothing_where_the_two_are_alike_with_a_plus_as_with_a_minus():
    """and the opening is at its greatest there; what is no tone does not keep the rule (the control)"""
    import importlib.util
    import pathlib
    import mpmath as mp
    p = pathlib.Path(__file__).resolve().parent / "tones_where_alike.py"
    s = importlib.util.spec_from_file_location(p.stem, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    with mp.workdps(30):
        for sign, r in (m.TONES[0], m.TONES[2]):
            off, w = m.weight(mp.mpc(.5, mp.mpf(r)), sign, 22); assert off < 1e-6 and w < 1e-5, (sign, off, w)
        off, w = m.weight(mp.mpc(.25, mp.mpf(m.OPEN[0][1]) / 2), "plus", 22); assert off < 1e-6 and w > .99
        assert m.weight(mp.mpc(.5, 11), "minus", 22)[0] > .01


def test_each_of_the_four_sides_belongs_to_a_thing():
    """nothing, the area, the order of the three signs, both; one piece of matter has the first two alone, and records that commute have only the first"""
    import importlib.util
    import pathlib
    p = pathlib.Path(__file__).resolve().parent / "what_two_records_make.py"
    s = importlib.util.spec_from_file_location(p.stem, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    assert [m.joint(*m.commuting(k)) for k in range(6)] == [[(1, 1)]] + [[]] * 5
    assert [m.joint(*m.ANTI[k]) for k in range(3)] == [[(1, 1)], [], [(1, -1)]]
    assert m.matter(1) == {"none": [(1, 1)], "both": [(1, -1)]}
    for k in (2, 3): assert m.matter(k) == {"none": [(-1, -1)], "both": [(-1, 1)]}
    assert sorted(m.SIDES.values()) == [(-1, -1), (-1, 1), (1, -1), (1, 1)]
