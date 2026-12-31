"""B2149: the theorem's bones by lot; main's count on the first runs, with its control; the kept table whole; the page."""
import pathlib, re, subprocess, sys
import pytest
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); KEPT = (HERE / "two_or_four_out.txt").read_text(encoding="utf-8").strip().split("\n")


def run(n, *a):
    o = subprocess.run([sys.executable, "-B", n, *a], cwd=HERE, capture_output=True, text=True, timeout=900); assert o.returncode == 0, o.stderr[-400:]; return o.stdout


def bendings(line): return {int(k): int(v) for k, v in re.findall(r"(-?\d+): (\d+)", re.search(r"'bendings': \{([^}]*)\}", line).group(1))}


def test_what_the_run_does():
    o = run("what_the_run_does.py"); assert o.count("good") == 3 and "WRONG" not in o


def test_the_first_eight_runs_again_and_the_control():
    pytest.importorskip("snappy"); L = run("two_or_four.py", "first", "8").strip().split("\n")
    assert [bendings(l) for l in L] == [bendings(l) for l in KEPT[:8]] and all("'as_foretold': True" in l for l in L)
    assert all(4 in bendings(l) and "'as_foretold': False" in l for l in run("two_or_four.py", "first", "3", "plain").strip().split("\n"))


def test_the_kept_table():
    assert len(KEPT) == 65 and all("'as_foretold': True" in l for l in KEPT); B = [bendings(l) for l in KEPT]
    assert max(k for b in B for k in b) == 2 and sum(sum(b.values()) for b in B) == 129586 and sum(b[2] for b in B) == 5432
    odd = [l.split(" {")[0] for l, b in zip(KEPT, B) if 1 in b]
    assert odd == ["16 [1, 1, 1, 1, 2]", "24 [1, 1, 1, 2, 2]", "32 [1, 1, 1, 2, 3]", "40 [1, 1, 1, 2, 4]", "48 [1, 1, 1, 2, 5]", "56 [1, 1, 1, 2, 6]"]


def test_the_page():
    for s in ("The SM seat's", "nothing stands behind it", "Scannell", "Curved like a saddle", "Read hostilely by sm3", "lies flat in the room", "A number that is just nought has a reason,", "the two lists overlap and are not one", "0 of 19"): assert s in PAGE, s
