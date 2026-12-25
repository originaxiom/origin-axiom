"""B2062's lock: the builder's reading of its kept list gives its kept output, and the rule holds on every orbit; main's own check of the theorem on two dimensions."""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; B = HERE / "the_builders"; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
def run(cwd, name): r = subprocess.run([sys.executable, "-B", name], capture_output=True, text=True, timeout=600, cwd=cwd); assert r.returncode == 0, r.stderr[-600:]; return r.stdout


def test_the_list_read_again():
    k = [l for l in (B / "run.txt").read_text(encoding="utf-8").splitlines() if l.strip()]; got = [l for l in (run(B, "read.py") + run(B, "rule.py")).splitlines() if l.strip()]; assert got == k
    t = "\n".join(got); assert "orbits 847 with W 63 with a turning run back 60 with waves 24 silent 36" in t and "one state, W not 0: [(8, 4, 2, 2)]" in t and "orbits 60 rule broken on 0" in t
    assert len(list((B / "states").glob("o*.txt"))) == 91 and "24 carry waves and 36 are silent" in PAGE


def test_two_dimensions_by_mains_own_route():
    sys.path.insert(0, str(HERE)); import dimension_two as D; from fractions import Fraction as Q
    for n in (1, 2, 3, 4, 5, 6):
        t, b, c = D.table(n); mean = sum(D.share[k] * v for k, v in c.items()) / b; assert Q(t, b) == D.states(n) and mean == (0 if n % 4 == 2 else Q(1, 4) if n % 4 == 0 else Q(5, 18)), n
    assert "as in the builder's table, at every n tried" in (HERE / "dimension_two_out.txt").read_text(encoding="utf-8")


def test_free_circles_by_mains_own_route():
    got = run(HERE, "free_circles.py"); assert got == (HERE / "free_circles_out.txt").read_text(encoding="utf-8") and "8: 0 (48), 9: 1 (72), 10: 0 (72), 11: 1 (120), 12: 2 (96), 13: 2 (168)" in got


def test_four_orders_made_again():
    import pathlib, subprocess, sys
    d = pathlib.Path(__file__).resolve().parent / "four_orders_again"; r = subprocess.run([sys.executable, "-B", str(d / "compare.py")], capture_output=True, text=True, timeout=300); assert r.returncode == 0, r.stderr[-400:]
    assert r.stdout == (d / "compare_out.txt").read_text(encoding="utf-8") and r.stdout.count("the same as the builder's: True") == 4
