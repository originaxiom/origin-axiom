"""B2067's lock: each script gives its kept output, and the outputs say what the page says."""
import hashlib, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
def same(n): r = subprocess.run([sys.executable, "-B", str(HERE / (n + ".py"))], capture_output=True, text=True, timeout=600); assert r.returncode == 0, r.stderr[-500:]; assert r.stdout == (HERE / (n + "_out.txt")).read_text(encoding="utf-8"); return r.stdout.splitlines()


def test_as_many_versions_as_the_trace_and_the_hands_by_the_rule():
    a = same("versions"); assert a[0].endswith(": 42") and all(l.endswith("exceptions: []") for l in a[1:4])
    row = {l.split()[0]: l.split() for l in a[5:]}; assert row["LLPLPLP"][-3:] == ["6", "3", "5"] and row["LLLLLLP"][-3:] == ["6", "3", "5"] and row["LP"][-3:] == ["1", "1", "5"] and row["LPLPLP"][-3:] == ["4", "1", "5"] and row["LLLLP"][-3:] == ["4", "2", "5"]


def test_one_wave_for_each():
    a = same("one_wave_each"); assert "71 cases" in a[0] and a[0].endswith("except: []") and "[(0, 0, 1, 0), (1, 0, 0, 0)]" in a[1]


def test_level_five_is_five_histories():
    a = same("level_five"); assert a[0].endswith("[1, 4, 6]") and "4: [(1, 1, 1), (4,)]" in a[1] and "6: [(1, 1, 2), (6,)]" in a[1] and "1: [(1,)]" in a[1]


def test_no_square_and_one_is_a_multiple_of_four():
    assert {(m * m + 1) % 4 for m in range(4)} == {1, 2}


def test_state_and_five_close_together_only_at_trace_six():
    a = same("together"); assert [("together: yes" in l, l.split()[0]) for l in a] == [(False, "LP"), (False, "LPLPLP"), (False, "LLLLP"), (True, "LLPLPLP"), (True, "LLLLLLP")]


def test_the_seal_and_the_plate():
    assert hashlib.sha256((HERE / "sealed/SIX_THINGS.md").read_bytes()).hexdigest() == "c207bb2060e7c33f58ceaf0c96972c73bc08b418905d578d5f96ed0a04734943"
    r = subprocess.run([sys.executable, "-B", str(HERE / "plate_versions.py")], capture_output=True, text=True, cwd=HERE, timeout=600); assert r.stdout == (HERE.parent / "figures/versions-by-trace.svg").read_text(encoding="utf-8")


def test_the_odd_part_for_every_run_and_the_sets_that_stand():
    a = same("by_residues"); assert a[0].endswith("modulo 4: True") and "768" in a[0] and a[1].endswith("[4]; signs kept [4]") and a[2].endswith("[2, 6]; signs kept [2]") and a[3].endswith("[1, 3, 5, 7]; signs kept [1]")
    b = same("exact_versions"); assert b[0].startswith(" 3 versions:    3 of    7") and b[2].startswith(" 7 versions:   15 of  127") and b[5] == "for three: [(0,), (1, 2), (0, 1, 2)]" and b[6].count("e0 o0") == 2 and all("has 3;" in l for l in b[:5])
