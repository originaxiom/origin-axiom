"""B2061's lock: the sealed files are the ones named; the exact scripts give their kept outputs; the numbers the page prints are in them; the count of all unturned runs together from the runs themselves."""
import hashlib, pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
def run(name, *a): r = subprocess.run([sys.executable, "-B", str(HERE / name), *a], capture_output=True, text=True, timeout=600, cwd=HERE); assert r.returncode == 0, r.stderr[-800:]; return r.stdout
def kept(name): return (HERE / name).read_text(encoding="utf-8")


def test_the_sealed_files():
    for f, h in (("WHERE_A_THREE_COMES_FROM.md", "0c8408e2f499622f7776eafa20f5c0e15e0eb3e10d56e7b49ad4f4a5342f915d"), ("ALL_UNTURNED_RUNS_AT_ONCE.md", "0e9d13978e3eca05c40188f1546ece9737421ce869c4476d6804121fc00ef070")):
        assert hashlib.sha256((HERE / "sealed" / f).read_bytes()).hexdigest() == h


def test_the_space_of_the_histories_and_the_three_ways():
    a = run("four_paths.py"); assert a == kept("four_paths_out.txt") and "rank of the first homology of K: 3" in a and "8 different classes" in a and "(1, 1, 1)]" in a
    b = run("count_three.py"); assert b == kept("count_three_out.txt") and "every one of the four shortest runs: 6" in b and "rings under the tick: [3, 3]" in b and "whole on all four: 0" in b


def test_the_least_the_tick_can_keep():
    a = run("least_copies.py"); assert a == kept("least_copies_out.txt") and "own run: 0\ntwo: 0\nthree: 56 ; net number on the tick's own run: Counter({3: 56}) ; all of them rings: True" in a and "56 of 330" in PAGE
    b = run("least_any_phase.py"); assert b == kept("least_any_phase_out.txt") and "one copy kept by the tick: []" in b and "each by itself: 0" in b and "three copies each kept by itself: 0" in b


def test_the_limits_on_longer_runs():
    a = run("least_longer.py"); assert a == kept("least_longer_out.txt") and "3: 6" in a.splitlines()[1] and "{12: 12}" in a
    assert "a multiple of 0" in kept("longer_lattice_out.txt")


def test_all_the_unturned_runs_together_count_a_half_for_a_line():
    t = run("whole_of_K.py", "700"); rows = [l for l in t.splitlines() if "one line" in l and "near a wall" not in l]; assert len(rows) == 7
    for l in rows:
        v = [float(x) for x in re.findall(r"[+-]0\.\d{4}", l.split(":")[1])]; s = 1 if l.rstrip().endswith("+1") else -1; assert abs(v[-1] - s / 2) < 0.007, l


def test_once_and_n_times():
    a = run("once_and_n_times.py"); assert a == kept("once_and_n_times_out.txt"); L = a.splitlines(); assert "never" in L[0] and "never" in L[1] and all("yes, first" in l for l in L[2:11]) and L[11].endswith("run: 0")


def test_the_count_taken_apart():
    t = run("pieces.py", "700"); v = [float(x) for x in re.findall(r"[+-]\d\.\d{4}", t)]; assert abs(v[0] - 5 / 8) < 2e-4 and abs(v[1] - 1 / 8) < 2e-4 and abs(v[2] + 1 / 4) < 2e-4 and abs(v[3] - 1) < 2e-3, t


def test_the_plate_is_what_its_script_draws():
    assert run("plate_ring.py") == (HERE.parent / "figures" / "the-ring-of-three.svg").read_text(encoding="utf-8")


def test_no_way_round_the_wall():
    """agy-002's M121: h(L, t) = -h(Q, 3t) and h(e, t) = h(d, 3t) at every phase, walls included; exact"""
    from fractions import Fraction as Q
    h = lambda x: 0 if x % 1 in (0, Q(1, 2)) else 1 if x % 1 < Q(1, 2) else -1; Y = {"Q": 1, "u": -4, "d": 2, "e": 6, "L": -3}
    for k in range(2880): t = Q(k, 2880); assert h(Y["L"] * t) == -h(Y["Q"] * 3 * t) and h(Y["e"] * t) == h(Y["d"] * 3 * t)


def test_the_wall_from_four_sides():
    a = run("the_wall_from_four_sides.py"); assert a == kept("the_wall_from_four_sides_out.txt") and "11520 cases, 0 exceptions" in a and a.count("class (3, -3, 3), repeats itself: False") == 3 and "e = n d for n in [3]" in a
