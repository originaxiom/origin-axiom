"""B2068's lock: the kept output is made again, and says what the page says."""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent


def test_two_and_no_third():
    r = subprocess.run([sys.executable, "-B", str(HERE / "flat_runs.py")], capture_output=True, text=True, timeout=120); assert r.returncode == 0 and r.stdout == (HERE / "flat_runs_out.txt").read_text(encoding="utf-8")
    a = r.stdout.splitlines(); assert a[0].endswith("[(1, 3), (4, 1)]") and "1: [1, 5, 16, 45]" in a[1] and "a = abaaaabaaaabaaaabaaaa and b = baaaa" in a[2]
