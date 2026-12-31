"""B2145: at rest among eleven and not alone; the wrong power fails; the edge; the mirrors; the page."""
import pathlib, subprocess, sys
import mpmath as mp
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
import at_rest_among_eleven as E
P = [mp.mpf(1) / 5, mp.mpf(-2) / 3, mp.mpf(7) / 5, mp.mpf(1) / 4, mp.mpf(-1) / 3, mp.mpf(1) / 7, mp.mpf(2) / 9]


def test_at_rest_with_four_more_and_not_alone():
    R, g = E.ricci(E.metric, P); assert max(abs(R[i, j]) for i in range(7) for j in range(7)) < mp.mpf(10)**-18
    R, g = E.ricci(lambda p: mp.diag([1 / p[2]**2] * 3), P[:3]); assert all(abs(R[i, i] / g[i, i] + 2) < mp.mpf(10)**-18 for i in range(3))


def test_the_wrong_power_is_not_at_rest():
    out = subprocess.run([sys.executable, "-B", "at_rest_among_eleven.py", "--control"], cwd=HERE, capture_output=True, text=True, timeout=120); assert out.returncode == 0 and out.stdout.strip().endswith("DECISIVE: not at rest")


def test_the_edge_is_near():
    assert abs(mp.quad(lambda s: 2 * (1 - s * s)**(-mp.mpf(1) / 6), [0, 1]) / mp.sqrt(3) - mp.mpf("1.29355")) < 1e-4


def test_three_mirrors_done_twice():
    """by the rule alone: p things that change sign when they change places, each done twice s; the whole done twice is s^p times (-1)^(p (p - 1) / 2)"""
    twice = lambda p, s: s**p * (-1)**(p * (p - 1) // 2); assert [p for p in range(1, 8) if twice(p, 1) == 1] == [1, 4, 5] and [p for p in range(1, 8) if twice(p, -1) == 1] == [3, 4, 7]
    out = (HERE / "what_it_costs_out.txt").read_text(encoding="utf-8"); assert "{1: 1, 2: -1, 3: -1, 4: 1, 5: 1, 6: -1, 7: -1}" in out and "{1: -1, 2: -1, 3: 1, 4: 1, 5: -1, 6: -1, 7: 1}" in out


def test_the_digits_do_not_hang_on_the_caller():
    with mp.workdps(12): R, g = E.ricci(E.metric, P)
    assert max(abs(R[i, j]) for i in range(7) for j in range(7)) < mp.mpf(10)**-18


def test_line_nine_and_the_turns():
    import line_nine as L
    c = lambda x, y: L.content([p + q for p, q in zip(L.sg(x), L.sg(y))]); assert c(L.J, L.left) == {0: 4, .5: 8, 1: 4} == c(L.J, L.right) and c(L.J, L.along) == {0: 8, 1: 8} and L.content(L.J) == {.5: 16}
    rows = [l for l in (HERE / "which_turns_out.txt").read_text(encoding="utf-8").splitlines() if "and over" in l and "nothing on the seven: True" in l]; assert sorted(int(l.split(" in all")[0].split()[-1]) for l in rows) == [3, 3, 7]


def test_after_the_attack():
    """the web seat's cheaper door, and its quarter turn (row 2734)"""
    import after_the_attack as T, sympy as sp
    ok, end = T.cheaper_door(); assert ok and end == sp.oo and [m for m in range(1, 17) if T.goes(m)] == [4, 8, 12, 16]


def test_the_page():
    for s in ("Two of the three have been had, and not yet all.", "the headline was wrong", "**The size stays free:**", "With five letters, or any odd number of them, what holds the history takes the hand.", "*and allows every other number as well.*", "**Line 9 of the argument comes by itself.**", "these four do not go together", "0 of 19"): assert s in PAGE, s


def test_the_three_programs_give_what_was_kept():
    for n in ("what_it_costs", "line_nine", "which_turns"):
        o = subprocess.run([sys.executable, "-B", n + ".py"], cwd=HERE, capture_output=True, text=True, timeout=300); assert o.returncode == 0 and o.stdout == (HERE / (n + "_out.txt")).read_text(encoding="utf-8"), n
