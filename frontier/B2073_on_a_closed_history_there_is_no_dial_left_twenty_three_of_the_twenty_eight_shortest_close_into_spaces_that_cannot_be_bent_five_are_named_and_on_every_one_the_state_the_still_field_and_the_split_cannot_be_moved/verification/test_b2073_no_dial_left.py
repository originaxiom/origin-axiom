"""B2073's lock: the cohomology is what the page says; main's volumes agree with the session's on all 28; the plate is drawn from its script; five are not hyperbolic and lie below six."""
import csv, pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
def run(n): r = subprocess.run([sys.executable, "-B", str(HERE / n)], capture_output=True, text=True, cwd=HERE, timeout=600); assert r.returncode == 0, r.stderr[-400:]; return r.stdout
ROWS = [r for r in csv.DictReader((HERE / "session/closings_table.tsv").open(), delimiter="\t") if r["closed_volume"] not in ("-", "")]


def test_nothing_can_be_moved():
    a = run("still.py"); assert a == (HERE / "still_out.txt").read_text(encoding="utf-8"); l = a.splitlines()
    assert l[-2].startswith("11 runs") and l[-2].endswith(": True") and l[-1].endswith("12 x 1 = 12")
    halves = [x for x in l if " a half " in x]; assert len(halves) == 5 and not any("'state': 0" in x for x in halves)


def test_the_volumes_agree():
    t = (HERE / "closings_out.txt").read_text(encoding="utf-8")
    mine = {tuple(int(x) for x in m.group(1).replace(" ", "").strip(",").split(",")): float(m.group(2)) for m in re.finditer(r"swaps between adds \(([\d, ]+)\).*?volume found ([\d.]+)", t)}; assert len(mine) == 42
    for r in ROWS:
        a = tuple(len(x) + 1 for x in r["run"].split("F")[:-1]); v = mine[min(a[i:] + a[:i] for i in range(len(a)))]; w = float(r["closed_volume"]); assert abs(v - w) < ((0.05 if r["n"] == "1" else 2e-3) if w == 0 else 2e-4), (r["run"], v, w)      # 0: a solution that runs together leaves a little; without an axis nothing below 0.94 is a volume


def test_five_are_not_hyperbolic_and_lie_below_six():
    assert len(ROWS) == 28; five = [r for r in ROWS if r["geometry"] != "hyperbolic"]; assert sorted(r["run"] for r in five) == ["F", "FFF", "LF", "LLLLFFF", "LLLLLF"]
    assert max(float(r["n_times_length"]) for r in five) < 6 < min(float(r["n_times_length"]) for r in ROWS if r["geometry"] == "hyperbolic") and "**23 of the 28 are hyperbolic,**" in PAGE


def test_the_plate_is_drawn_from_its_script():
    assert run("plate_no_dial.py") == (HERE.parent / "figures" / "no-dial-left.svg").read_text(encoding="utf-8")


def test_how_many_histories_there_are_and_the_size_is_not_forgotten():
    assert run("how_many_runs.py") == (HERE / "how_many_runs_out.txt").read_text(encoding="utf-8")
    n = {int(a): int(b) for a, b in re.findall(r"up to +(\d+) adds: +\d+ odd runs, +(\d+) with a hand", (HERE / "how_many_runs_out.txt").read_text(encoding="utf-8"))}; assert n == {4: 5, 8: 28, 12: 233, 16: 2604}
    third = sum(1 for r in ROWS if r["n"] == "3"); assert third == 12 and "12 of the 28, the tick among them" in PAGE and "**The size is left.**" in PAGE
