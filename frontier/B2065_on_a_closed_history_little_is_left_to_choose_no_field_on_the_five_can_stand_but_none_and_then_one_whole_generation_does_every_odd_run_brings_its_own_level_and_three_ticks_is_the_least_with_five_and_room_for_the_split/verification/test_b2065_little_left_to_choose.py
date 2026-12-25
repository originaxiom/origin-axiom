"""B2065's lock: each script gives its kept output, and the outputs say what the page says."""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
def same(n): r = subprocess.run([sys.executable, "-B", str(HERE / (n + ".py"))], capture_output=True, text=True, timeout=900); assert r.returncode == 0, r.stderr[-500:]; assert r.stdout == (HERE / (n + "_out.txt")).read_text(encoding="utf-8"); return r.stdout.splitlines()


def test_one_field_closes_and_balances():
    a = same("closed_and_still"); least = [a[0], a[2], a[4]]
    for l, n in zip(least, (3, 14, 42)): assert (" %d fields that close" % n) in l and "'a whole generation': 1" in l and "nothing charged" not in l and "whole at [('0', '0', '0', '0', '0')]" in l
    assert all("'a whole generation': 2" in l for l in (a[1], a[3], a[5]))


def test_the_moves_own_field_never_stands():
    a = "\n".join(same("field_on_the_five")); assert "order 20; T^6 = 1 on it: False; three ticks: T^2 = 1 on it: False" in a and "odd pairs (cube, level five): 2880" in a and " whole " not in a


def test_every_run_brings_its_level():
    a = "\n".join(same("own_level")); assert "part ways in 0 cases" in a and "of these without an axis: ['LPLPLP']" in a and "one for each class: 26" in a


def test_only_two_phases_of_a_closed_doublet_have_a_hand():
    from fractions import Fraction as Q
    h = Q(1, 2); sg = lambda x: 0 if x % 1 in (0, h) else 1 if x % 1 < h else -1
    for b, n in ((Q(0), 1), (Q(1, 8), 2), (Q(1, 6), 3)):
        cl = [Q(d, 96*n) for d in range(96*n) if all((n*(2*Q(d, 96*n) + 2*b*s)) % 1 == h for s in (1, -1))]; assert [t for t in cl if sg(t + b) + sg(t - b)] == [Q(1, 4), Q(3, 4)], (b, cl)


def test_the_ticks_things():
    a = "\n".join(same("things_by_order")); assert "k = 3: 8 things, group of order 24" in a and "k = 4: 5 things, group of order 20" in a and "k = 5: 11 things" in a and "k = 6: no end up to 60000 cosets" in a
    assert same("seven") == ["k = 7: 29 things"] and "at seven there is an end, 29" in PAGE


def test_the_hands_by_one_formula():
    a = same("hands_by_the_formula"); assert "gone through: 944; the sum over angles and the formula part ways: 0" in a[0] and a[1].endswith("hands 16, first moment 0, third moment 0") and a[2].endswith("third moment -2*x1*x2*x3") and "first moment -8*x1," in a[3]


def test_every_flat_field_on_the_closed_tick():
    a = same("beyond_commuting"); assert a[0].endswith("128; of them commuting: 42") and a[1].endswith("they leave: 1; it is no field at all: True")
