"""B2072's lock: each script gives its kept output, the outputs say what the page says, and a law that is not natural is refused."""
import importlib.util, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
def same(n): r = subprocess.run([sys.executable, "-B", str(HERE / (n + ".py"))], capture_output=True, text=True, timeout=600); assert r.returncode == 0, r.stderr[-500:]; assert r.stdout == (HERE / (n + "_out.txt")).read_text(encoding="utf-8"); return r.stdout.splitlines()
def load(): s = importlib.util.spec_from_file_location("laws", HERE / "laws_that_need_nothing.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


def test_only_the_differences_of_forms():
    a = same("laws_that_need_nothing"); assert len(a) == 6 and all(l.endswith("the same: True") for l in a[1::2])
    tried = [int(l.split(":")[1].split()[0]) for l in a[::2]]; assert tried == [77, 120, 50] and "%d kinds" % sum(tried) in PAGE


def test_the_moves_alone_leave_two_laws_for_each_rank():
    a = same("the_moves_alone"); assert "1: [2, 0], 2: [3, 1]" in a[0] and a[1].endswith("[(0, 0, 0), (0, 0, -1), (0, -1, -1)]") and "(1, 0, -1)" in a[2] and "(2, 0, 0)" in a[2]


def test_single_fields_by_name():
    m = load(); law = lambda lam, w: m.law(3, lam, w)
    assert law((1, 1, 0), -1) == (3, 3)                      # a one-form: its differences, three numbers
    assert law((1, 0, 0), 0) == (3, 0)                       # a direction: nothing
    assert law((1, 0, 0), -1) == (3, 1)                      # a direction with a density is a two-form: its divergence
    assert law((2, 2, 0), -2) == (6, 0) and law((2, 1, 0), -1) == (8, 0)      # lengths themselves; a direction carried by a one-form
    assert law((0, 0, 0), -1) == (1, 0)                      # a density: nothing beyond the top degree
