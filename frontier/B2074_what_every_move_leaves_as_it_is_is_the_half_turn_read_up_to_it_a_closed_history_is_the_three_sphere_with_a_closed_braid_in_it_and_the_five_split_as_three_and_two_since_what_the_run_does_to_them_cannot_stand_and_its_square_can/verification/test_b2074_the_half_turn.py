"""B2074's lock: each script gives its kept output, the outputs say what the page says, the seal is the seal."""
import hashlib, pathlib, subprocess, sys
import pytest
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
def same(n): r = subprocess.run([sys.executable, "-W", "ignore", "-B", str(HERE / (n + ".py"))], capture_output=True, text=True, timeout=600); assert r.returncode == 0, r.stderr[-500:]; assert r.stdout == (HERE / (n + "_out.txt")).read_text(encoding="utf-8"); return r.stdout.splitlines()


def test_the_half_turn():
    a = same("the_half_turn"); assert a[0].endswith("[(-1, 0, 0, -1), (1, 0, 0, 1)]") and "on all 16 cyclic classes" in a[2] and a[2].endswith("True") and a[-1].endswith("True") and "all 16 cyclic classes" in PAGE


def test_what_can_stand_in_several_versions():
    a = same("every_version"); one = [l for l in a if l.startswith("  axis")]; assert len(one) == 10 and all(" 1 of them with matter in one version" in l for l in one)
    n = [(int(l.split(":")[1].split()[0]), int(l.split(";")[1].split()[0])) for l in one]; assert n == [(3, 1), (14, 1), (42, 8), (99, 7), (201, 38), (364, 32), (14, 5), (99, 9), (364, 94), (969, 149)]          # the second numbers are agy-exp's too, blind (M107)
    assert "| 1 of 3 | 1 of 14 | 8 of 42 | 7 of 99 | 38 of 201 | 32 of 364 |" in PAGE and "| 5 of 14 | 9 of 99 | 94 of 364 | 149 of 969 |" in PAGE
    assert "5 can stand" in one[6] and "'3+2': 2, '4+1': 2, '5': 1" in one[6]                    # no axis, read up to h: three kinds, two of them twice (the special points exchanged)
    own = [l for l in a if l.startswith("  T as the run acts")]; assert len(own) == 5 and all(l.count("False") == 2 for l in own) and any(l.startswith("h alone") and "True" in l and l.endswith("3+2") for l in a)


def test_the_two_halves():
    a = same("the_two_halves"); assert "'SU(3)^3': '-2'" in a[0] and "'Y^3': '48'" in a[0] and "'Y^3': '-48'" in a[1] and "[(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6)]" in a[3] and a[4].endswith("True") and "['doublet', 'doublet']" in a[-1]


def test_the_own_level_is_one_modulo_four():
    for t in range(1, 400):
        n = t*t + 4
        while n % 2 == 0: n //= 2
        assert n % 4 == 1


def test_the_braids():
    pytest.importorskip("snappy"); a = same("braids"); assert "the unknot" in a[0] and "L6a4" in a[3] and "4_1" in a[6]


def test_the_seal():
    assert hashlib.sha256((HERE / "sealed/WHAT_THE_RUN_DOES_TO_ITS_FIVE.md").read_bytes()).hexdigest() == "2d27dc60aa3464f3aa055682505d6c3f55115228010f5e0bba2722fc44404958" and "2d27dc60aa3464f3aa055682505d6c3f55115228010f5e0bba2722fc44404958" in PAGE


def test_the_plate_is_drawn_from_its_script_and_the_drawing_is_the_braid():
    r = subprocess.run([sys.executable, "-B", str(HERE / "plate_braids.py")], capture_output=True, text=True, timeout=600); assert r.stdout == (HERE.parent / "figures" / "ticks-as-braids.svg").read_text(encoding="utf-8")
    sys.path.insert(0, str(HERE)); import plate_braids as P
    assert all(P.word(k) == [-1, 2]*k for k in range(1, 6)) and [P.pieces(k)[1] for k in range(1, 6)] == [1, 1, 3, 1, 1]          # read off the picture


def test_the_neutral_sixteenth_can_stand_apart_and_the_counts_are_the_scripts():
    r = subprocess.run([sys.executable, "-B", str(HERE / "the_sixteenth.py")], capture_output=True, text=True, timeout=600); assert r.stdout == (HERE / "the_sixteenth_out.txt").read_text(encoding="utf-8")
    sys.path.insert(0, str(HERE)); import every_version as E; from collections import Counter; from fractions import Fraction as Q
    def hand(f, n): m = E.by_solving(f, n); return m.get((0, Q(0)), 0) - m.get((0, Q(1, 2)), 0)
    count = lambda n, turned: Counter(hand(f, n) for f in E.all_fields(n, turned) if E.by_rule(f))
    assert [count(n, False) for n in (1, 2, 3, 4)] == [Counter({1: 1}), Counter({1: 1}), Counter({1: 8}), Counter({1: 3, -1: 4})] and [count(n, True) for n in (1, 2, 3)] == [Counter({1: 5}), Counter({1: 9}), Counter({1: 90, 0: 4})]
    f = ((0, Q(1, 8)),)*4 + ((0, Q(1, 2)),); assert E.by_rule(f) and (0, Q(1, 2)) in E.states(f) and hand(f, 4) == -1          # a charged state with the number -1: the neutral one has the other hand


def test_the_lines_of_the_history_itself_are_the_runs_cycles_on_the_three_parities():
    def cycles(word, times):
        P = [(1, 0), (0, 1), (1, 1)]; M = [[1, 0], [0, 1]]
        for s in word*times: N = {"L": [[1, 1], [0, 1]], "P": [[0, 1], [1, 0]]}[s]; M = [[sum(M[i][k]*N[k][j] for k in (0, 1)) % 2 for j in (0, 1)] for i in (0, 1)]
        go = {v: tuple((M[i][0]*v[0] + M[i][1]*v[1]) % 2 for i in (0, 1)) for v in P}; seen, n = set(), 0
        for v in P:
            n += v not in seen
            while v not in seen: seen.add(v); v = go[v]
        return n
    runs = ("LP", "LLP", "LLLP", "LPLPLP", "LLPLPLP"); assert [cycles(w, 2) for w in runs] == [1, 3, 1, 3, 3] and [cycles(w, 1) for w in runs] == [1, 2, 1, 3, 2]


def test_the_other_reading_of_the_runs_action_hangs_on_how_it_is_made_a_move_of_determinant_one():
    r = subprocess.run([sys.executable, "-B", str(HERE / "weil_reading.py")], capture_output=True, text=True, timeout=600); out = r.stdout; assert r.returncode == 0 and out.count("with the quarter turn: stands alone False, with h False") == 6 and out.count("with h True") == 6
    assert [l.split()[0] for l in out.splitlines() if "| as 3H" in l and "stands alone True" in l] == ["LLLLP", "LPLPLP", "LLLP"] and out.count("a five of its own: True") == out.count("closes when 5 divides the axis") == 4


def test_a_phase_of_odd_order_and_its_opposite_are_one_version_with_both_halves():
    r = subprocess.run([sys.executable, "-B", str(HERE / "one_version_again.py")], capture_output=True, text=True, timeout=600); assert r.stdout == (HERE / "one_version_again_out.txt").read_text(encoding="utf-8")
    l = r.stdout.splitlines(); assert len(l) == 4 and all("1+ 1 / 0, 1- 0 / 1" in x for x in l) and [x.split()[-3:] for x in l] == [["1", "/", "1"]]*3 + [["4", "/", "4"]]


def test_minus_the_run_is_the_backward_run_undone_and_no_phase_gives_spin_a_home():
    r = subprocess.run([sys.executable, "-B", str(HERE / "minus_the_run.py")], capture_output=True, text=True, timeout=600); assert r.returncode == 0 and r.stdout == (HERE / "minus_the_run_out.txt").read_text(encoding="utf-8")
    assert "on 4089 of 4089 words" in r.stdout and "is its own negative: True ; done twice it is -1.0" in r.stdout and r.stdout.rstrip().endswith("one of them is always odd, since three is: True")
