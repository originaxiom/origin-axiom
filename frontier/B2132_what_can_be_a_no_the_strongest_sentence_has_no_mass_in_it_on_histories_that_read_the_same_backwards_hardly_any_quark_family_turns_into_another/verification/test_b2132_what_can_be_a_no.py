"""B2132: the kept runs again; two keepers by hand; the four strengths by hand; and what the page says."""
import pathlib, re, subprocess, sys
from fractions import Fraction as Q
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")


def test_the_exact_one_again():
    r = subprocess.run([sys.executable, "-B", str(HERE / "two_sorts_of_ways.py")], capture_output=True, text=True, timeout=60); assert r.returncode == 0 and r.stdout == (HERE / "two_sorts_of_ways_out.txt").read_text(encoding="utf-8")


def test_the_tables_again():
    r = subprocess.run([sys.executable, "-B", str(HERE / "hardly_any_turning.py")], capture_output=True, text=True, timeout=120); assert r.returncode == 0
    got = [[float(x) for x in re.findall(r"(\d\.\de[+-]\d\d) \(", l)] for l in r.stdout.splitlines()[1:]]; assert len(got) == 6 and all(len(g) == 4 for g in got)
    assert all(x < 1e-12 for x in got[0]) and all(g[1] < 1e-12 and g[2] < 1e-12 for g in got[1:3]) and .3 < got[1][0] / got[1][3] < 5 and got[5][2] > .3


def test_the_heaviest_alone():
    """the charge alone, without a reversal: nothing without a count, and with it as the count goes"""
    r = subprocess.run([sys.executable, "-B", str(HERE / "the_heaviest_alone.py")], capture_output=True, text=True, timeout=120); assert r.returncode == 0
    got = [float(l.split(":")[1].split("|")[0]) for l in r.stdout.splitlines()[1:]]; assert len(got) == 8 and max(got[:2]) < 1e-12 and all(1 < g / e < 3 for g, e in zip(got[2:], (1e-4, 1e-4, 1e-3, 1e-3, 1e-2, 1e-2))) and "CORRECTED WITHIN THE HOUR" in PAGE


def test_one_number_of_the_history():
    """T = R L: the departure goes as the square of the middle over the heaviest, and not with the count"""
    r = subprocess.run([sys.executable, "-B", str(HERE / "one_number_of_the_history.py")], capture_output=True, text=True, timeout=120); assert r.returncode == 0
    for line, square in zip(r.stdout.splitlines()[:3], (9e-2, 1e-2, 9e-4)):
        off = [float(x.split(",")[0]) for x in line.split(": ")[2:]]; assert len(off) == 2 and all(square / 2 < x < 2 * square for x in off), line
    assert "SHARPER, AND ONE WORD TAKEN BACK" in PAGE


def test_which_pairs_may_join():
    """the law's term joins unlike labels alone; by it T over L does not move with the count, by the rule turned round it goes with the count"""
    r = subprocess.run([sys.executable, "-B", str(HERE / "which_pairs_may_join.py")], capture_output=True, text=True, timeout=120); assert r.returncode == 0
    L = r.stdout.splitlines(); law = [float(x) for x in next(l for l in L if "7d" in l).split()[-3:]]; other = [float(x) for x in next(l for l in L if "7b" in l).split()[-3:]]; assert law[0] == law[1] == 0 < law[2] and other[2] == 0 < min(other[:2])
    for l in [l for l in L if "the other rule" in l]:
        ours, turned = ([float(x) for x in part.split(":")[1].split()] for part in l.split("|")); assert abs(ours[0] / ours[2] - 1) < 2e-3 and 80 < turned[0] / turned[2] < 120, l
    assert "WHICH PAIRS MAY JOIN" in PAGE


def test_two_keepers_by_hand():
    """rows step, bending, lone bending; columns size, bending, lone. the reversal leaves the lone one with the lone one; the charge leaves step with bending and bending with size: every row and every column has one entry, so that nothing turns"""
    kept = {(0, 1), (1, 0)}; assert len({r for r, _ in kept}) == len({c for _, c in kept}) == 2 and not any(2 in k for k in kept)


def test_the_strengths_by_hand():
    d, e = Q(4, 3) + Q(3, 5) * Q(1, 9), Q(3, 5); assert (d, e) == (Q(7, 5), Q(3, 5)) and Q(12, 5) - d == 1 and Q(18, 5) - e == 3


def test_the_page():
    for s in ("Nobody looks before.", "We say that we know, and nothing else.", "on waves nobody has made it.", "0 of 19"): assert s in PAGE, s
