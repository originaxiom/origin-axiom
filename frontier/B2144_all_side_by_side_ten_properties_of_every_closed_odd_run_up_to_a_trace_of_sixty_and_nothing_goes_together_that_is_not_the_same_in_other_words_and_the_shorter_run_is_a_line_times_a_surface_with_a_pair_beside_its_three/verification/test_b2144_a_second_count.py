"""B2144, sections 1 and 2, counted a second time: the runs and what they keep from quadratic forms; some of the sizes, meetings and shapes; the kept output."""
import pathlib, re, subprocess, sys
import pytest
HERE = pathlib.Path(__file__).resolve().parent; KEPT = (HERE / "second_hand_out.txt").read_text(encoding="utf-8")


def run(n, *a):
    o = subprocess.run([sys.executable, "-B", n, *a], cwd=HERE, capture_output=True, text=True, timeout=600); assert o.returncode == 0, o.stderr[-400:]; return o.stdout


def test_the_runs_by_forms():
    o = run("second_count.py", "60"); assert o.split() == (HERE / "second_count_out.txt").read_text(encoding="utf-8").split()
    assert "with multiplicity: True" in o and "ring 70  each kept 32  sign 129  cube root 88  each and cube 14  back 136  back and cube 47  repeated 5" in o


def test_some_sizes_and_meetings():
    assert float(re.search(r"from the table ([0-9.e+-]+)", run("second_sizes.py", "3", "20")).group(1)) < 1e-6
    assert "not the same: []" in run("second_meetings.py", "7", "20")


def test_some_shapes():
    pytest.importorskip("snappy"); assert "not as in the table: []" in run("second_plain_numbers.py", "1", "25")


def test_the_kept_output_is_whole():
    n = [int(x) for x in re.findall(r"^part \d (\d+) runs", KEPT, re.M)]; assert len(n) == 18 and sum(n) == 3*199
    assert KEPT.count("not the same: []") == 6 and KEPT.count("not as in the table: []") == 6 and all(float(x) < 1e-6 for x in re.findall(r"from the table ([0-9.e+-]+)", KEPT))


def test_the_seats_own_controls_and_its_plant():
    o = run("contact_by_the_physical_seat.py"); assert "seam comparisons 5616" in o and "disjoint extension pairs 254" in o and "weighted primitive controls 10" in o
    p = subprocess.run([sys.executable, "-B", "contact_by_the_physical_seat.py", "--zero-seam"], cwd=HERE, capture_output=True, text=True, timeout=600); assert p.returncode == 1 and "FAILED: missed seam" in p.stdout
