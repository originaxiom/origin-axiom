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


def test_one_table_on_waves_as_kept():
    """the kept run: the first table is the same from every cut-out; the second is small beside it everywhere; the third moves by more than ten on some history"""
    runs = {}
    for l in (HERE / "one_table_on_waves_out.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"(\w+) +sign (\d) .*M0: size ([\d.]+), \|M p\|/\|M p across\| ([\d.]+).*M1: size ([\d.]+),.*M2: size ([\d.]+),", l)
        if m: runs.setdefault(m[1] if m[1] == "LFLFFFF" else m[1] + m[2], []).append([float(x) for x in m.groups()[2:]])
    assert len(runs) == 7 and all(r[2] < .04 * r[0] for x in runs.values() for r in x)
    assert all(max(r[0] for r in x) / min(r[0] for r in x) < 1.03 for w, x in runs.items() if w != "LFLFFFF") and max(max(r[3] for r in x) / min(r[3] for r in x) for w, x in runs.items() if w != "LFLFFFF") > 10
    assert all(.5 < r[1] < .54 for r in runs["LFLFLFFF0"]) and all(.43 < r[1] < .45 for r in runs["LFFFFF0"])


def test_a_direction_from_two_bendings_in_one_way():
    """spin two with spin two holds spin one once"""
    J = range(abs(2 - 2), 2 + 2 + 1); assert sum(j == 1 for j in J) == 1


def test_how_strong_it_may_be():
    r = subprocess.run([sys.executable, "-B", str(HERE / "how_strong_it_may_be.py")], capture_output=True, text=True, timeout=120); assert r.returncode == 0
    off = {l.split(" (")[0][-13:]: float(l.split("nine in ten below ")[1][:-1]) for l in r.stdout.splitlines()}; low = [float(l.split("nine in ten below ")[1][:-1]) for l in r.stdout.splitlines() if "middle 0.30 " in l]; high = [float(l.split("nine in ten below ")[1][:-1]) for l in r.stdout.splitlines() if "middle 1.00 " in l]; assert off and len(low) == len(high) == 3 and max(low) < .05 < .2 < min(high)


def test_on_which_spin_the_force_acts():
    """beside the label it joins no like labels; on the label's own spin it does; the label's own turning goes as 4/3 and 2/3"""
    r = subprocess.run([sys.executable, "-B", str(HERE / "which_spin.py")], capture_output=True, text=True, timeout=60); assert r.returncode == 0
    a, b, c = r.stdout.splitlines(); assert a.endswith("at the most 0.0000") and float(b.split()[-1]) > 1 and "1.3333" in c and "0.6667" in c


def test_two_keepers_by_hand():
    """rows step, bending, lone bending; columns size, bending, lone. the reversal leaves the lone one with the lone one; the charge leaves step with bending and bending with size: every row and every column has one entry, so that nothing turns"""
    kept = {(0, 1), (1, 0)}; assert len({r for r, _ in kept}) == len({c for _, c in kept}) == 2 and not any(2 in k for k in kept)


def test_the_strengths_by_hand():
    d, e = Q(4, 3) + Q(3, 5) * Q(1, 9), Q(3, 5); assert (d, e) == (Q(7, 5), Q(3, 5)) and Q(12, 5) - d == 1 and Q(18, 5) - e == 3


def test_the_page():
    for s in ("Nobody looks before.", "We say that we know, and nothing else.", "on waves nobody has made it.", "0 of 19"): assert s in PAGE, s
