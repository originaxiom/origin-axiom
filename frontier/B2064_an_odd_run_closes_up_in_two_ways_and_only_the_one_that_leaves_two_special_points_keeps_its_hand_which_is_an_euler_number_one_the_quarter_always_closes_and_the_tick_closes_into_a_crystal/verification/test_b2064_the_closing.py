"""B2064's lock: each short script gives its kept output, and the outputs say what the page says. The solver's (wave_is_real.py) is read as it was kept and not run here."""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
def run(name): r = subprocess.run([sys.executable, "-B", str(HERE / name)], capture_output=True, text=True, timeout=900, cwd=HERE); assert r.returncode == 0, r.stderr[-600:]; return r.stdout
def kept(name): return (HERE / name).read_text(encoding="utf-8")
def same(name): a = run(name + ".py"); assert a == kept(name + "_out.txt"); return a


def test_the_two_closings():
    a = same("two_closings"); assert "no closing keeps the state" in a and a.count("S = +2, axes that close along T T: [") == 3 and "turned by a half   : S = +0, axes that close along T T: none" in a
    assert "('1/6', '1/4'), ('3/4', '5/6')]; Q and u both close for axes none" in a and "never -1: True" in a


def test_the_special_points_alone_give_the_open_ends_hand():
    a = same("special_points"); assert "): 1728; the special points give S/2, sign and all, in all but 0" in a and "{'none': 0.5, 'a quarter': 0.5, 'a third': 0.5}" in a and "1728 of them" in PAGE


def test_the_tick_is_the_crystal():
    a = same("crystal_group"); assert "point group of order 24" in a and "determinant of the three shifts: 1.0" in a and "do they give every whole shift: True" in a and "2 kinds, with [4, 4] positions each, own groups of order [6, 6]" in a
    # the three relators kept make the generators commute (the page, section 5): f(w) = z^-1 w z; f(x y) = y x, f(x) = x, y = x^-1 y x
    assert "(-44, 31, 31, -39, -31, 44, -31, 39), (-44, 31, 39, -31, -39, -31, 44, 31), (-44, 31, -39, -31, 44, -31, 39, 31)" in a


def test_the_wave_is_the_constant_and_the_count_an_euler_number():
    a = same("constant_wave"); assert a.count("constants kept by A and B: 1") == 2 and "T on it: -1" in a and "T on it: +1" in a
    b = same("euler_number"); assert [l.split("even less odd ")[1].split(";")[0] for l in b.splitlines()[:4]] == ["4", "2", "1", "1"] and b.count(": the same") == 3 and b.count(": not the same") == 1


def test_every_odd_run_has_a_shadow():
    a = same("flat_motions"); assert "odd runs up to 8 adds, one for each class: 42" in a and "dimension 3" in a and a.count("dimension 1") == 3


def test_farthest_and_the_hand_in_one_number():
    a = same("farthest_state"); assert "x^2/4)] = 0 :" in a and "trace\": 0; without a hand (trace 0): 1706" in a


def test_a_constant_can_pair_the_wave_with_itself():
    k = kept("wave_is_real_out.txt"); assert k.count("|f| / |psi|^2 from 1.000000 to 1.000000") == 6 and k.count("f(T P) / f(P) = +1.0000") == 6 and k.count("theta 0.25") == 6


def test_balanced_only_if_equal():
    a = same("balanced_only_if_equal"); assert "rank 14, hands without an anomaly: [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]" in a and a.strip().endswith("True")


def test_larger_runs_kept():
    k = kept("larger_runs_out.txt"); assert "closed: 14.7474 (all tetrahedra positively oriented), homology Z/76 + Z/76" in k and "homology Z/4 + Z/4" in k and len(k.strip().splitlines()) == 6


def test_things_are_points():
    a = same("things_are_points"); assert "the tie is the same relation as a x1 a^-1 = x1 x0: True" in a and "each with exactly one thing on it: True" in a and "4 points, comparison well defined: True" in a and a.strip().endswith("True")
    b = same("ties"); assert "as in the web seat's table: True" in b


def test_the_plate():
    assert run("plate_crystal.py").strip() == (HERE.parent / "figures" / "the-closed-tick.svg").read_text(encoding="utf-8").strip()
