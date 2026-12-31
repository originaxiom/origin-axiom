"""B2144: the runs and what they keep, counted again from the letters; the shares on the page; the two plain reasons; the count on a line times a surface; the kept outputs; the page."""
import itertools, json, math, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
import neighbours as N, a_line_times_a_surface as L
D = json.loads((HERE / "table_60.json").read_text(encoding="utf-8"))


def test_the_table_has_every_run_and_says_what_the_letters_say():
    R = {k: A for k, A in N.runs(60).items() if len(k) % 2}; assert len(D) == len(R) == 199 and {tuple(d["run"]) for d in D} == set(R)
    for d in D:
        a = N.about(tuple(d["run"]), R[tuple(d["run"])]); assert all(d[k] == a[k] for k in ("trace", "sign", "signs", "cube", "times"))
        assert (d["signs"] == "ring") == (not d["sign"]) == (d["trace"] % 2 == 1) and d["cube"] == (d["trace"] % 3 == 0)
        assert (d["closed"] > 0) == (len(d["run"]) >= 5 or (len(d["run"]) == 3 and min(d["run"]) > 1)) and d["closed"] < d["open"]


def test_the_shares_on_the_page():
    s = lambda f: sum(map(f, D)); both = [d for d in D if d["signs"] == "each kept" and d["cube"]]
    assert (s(lambda d: d["signs"] == "ring"), s(lambda d: d["sign"]), s(lambda d: d["signs"] == "each kept"), s(lambda d: d["cube"]), len(both)) == (70, 129, 32, 88, 14)
    assert sorted(d["run"] for d in both if d["closed"] > 0) == [[1, 1, 1, 1, 2, 1, 2], [1, 1, 1, 2, 2], [1, 1, 2, 2, 3], [3, 3, 3]] and s(lambda d: d["closed"] == 0) == 134
    assert (s(lambda d: d["back"]), s(lambda d: d["back"] and d["cube"])) == (136, 47)


def test_the_cube_root_and_reading_backwards_is_arithmetic_by_threes():
    A = [m for m in itertools.product(range(3), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % 3 == 2]; no = lambda T: sum((m[0] + m[3]) % 3 == 0 for m in T)
    S = [m for m in A if m[1] == m[2]]; assert (len(A), no(A), len(S), no(S)) == (24, 12, 12, 4)


def test_a_line_times_a_surface():
    for m in range(3, 25):
        for k in range(m): a, b = L.light(m, k); assert len(a) - len(b) == 3, (m, k)
        assert [len(x) for x in L.light(m, 0)] == [3, 0]
    assert all([len(x) for x in L.light(3 * j, j)] == [4, 1] for j in range(2, 8)) and all([len(x) for x in L.light(3, k)] == [3, 0] for k in range(3)) and [k for k in range(6) if L.light(6, k)[1]] == [2, 3, 4]
    assert L.sections(1, 6, 2, 0) == 0 and L.sections(1, 6, 2, 1) == 1 and L.sections(2, 6, 2, 0) == 2                                       # by hand on the page's margin: 1 - 2/m - (1 - 2/m), and 2 - 4/m - (1 - 4/m)


def test_some_shapes_again():
    import pytest; pytest.importorskip("snappy"); import side_by_side as B
    for ms in ((3, 3, 3), (1, 1, 1, 2, 2), (2, 2, 2)):
        d = next(d for d in D if tuple(d["run"]) == ms); g = B.shape(ms); assert abs(g["open"] - d["open"]) < 1e-4 and abs(g["closed"] - d["closed"]) < 1e-4 and abs(g["way"] - d["way"]) < 1e-3


def test_the_kept_outputs():
    for n in ("a_line_times_a_surface", "two_checks"):
        o = subprocess.run([sys.executable, "-B", n + ".py"], cwd=HERE, capture_output=True, text=True, timeout=300); assert o.returncode == 0
        a, b = o.stdout.split(), (HERE / (n + "_out.txt")).read_text(encoding="utf-8").split(); assert len(a) == len(b)
        for x, y in zip(a, b):
            try: assert math.isclose(float(x), float(y), rel_tol=1e-6, abs_tol=1e-9)
            except ValueError: assert x == y


def test_the_page():
    for s in ("**3, 3, 3 is at the edge of nothing.**", "**There is none to be found.**", "One in three is 45, and 47 are there.", "on our own shelf, under another name", "0 of 19"): assert s in PAGE, s
