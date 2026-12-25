"""B2066's lock: each script gives its kept output, and the outputs say what the page says."""
import importlib.util, itertools, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
def same(n): r = subprocess.run([sys.executable, "-B", str(HERE / (n + ".py"))], capture_output=True, text=True, timeout=600); assert r.returncode == 0, r.stderr[-500:]; assert r.stdout == (HERE / (n + "_out.txt")).read_text(encoding="utf-8"); return r.stdout


def test_three_free_lengths_and_T_is_minus_one():
    a = same("crystal_of_three_ticks"); assert "minus one    (0, 0, 0)" in a and a.count("half-turn") == 3 and a.count("mirror") == 3 and a.count("shift  ") == 4


def test_every_sign_is_undone_on_a_spinor():
    a = same("blind_fermions"); assert "so T is a number on it: True" in a and [l.split("undone by ")[1] for l in a.splitlines() if "undone by" in l] == ["['1']", "['i']", "['j']", "['k']"]


def test_su5_whole_is_the_lowest_at_every_shape_tried():
    a = same("energy_of_the_split"); rows = [l.split("above SU(5) whole: ")[1] for l in a.splitlines() if l.startswith("lengths")]; assert len(rows) == 5 and all(r.startswith("SU(5) whole 0.0; 4 + 1 ") for r in rows)
    s = importlib.util.spec_from_file_location("e", HERE / "energy_of_the_split.py"); e = importlib.util.module_from_spec(s); sys.dont_write_bytecode = True; s.loader.exec_module(e)
    for L in itertools.product((.4, 1, 2.7), repeat=3): d, rows = e.table(L); assert min(d.values()) > 0 and all(v > 0 for k, v in rows.items() if k != (5, 0, 0, 0)) and rows[(5, 0, 0, 0)] == 0
    u = e.table((1, 1, 1)); assert [round(u[1][k] / u[0]["x"], 6) for k in ((1, 4, 0, 0), (3, 2, 0, 0), (0, 3, 1, 1), (1, 2, 2, 0), (2, 1, 1, 1))] == [8, 12, 14, 16, 18]


def test_the_waves_agree_with_the_closed_paths():
    a = same("check_by_waves"); assert a.count("True") == 2 and "False" not in a


def test_the_plate_is_drawn_from_the_script():
    r = subprocess.run([sys.executable, "-B", str(HERE / "plate_split.py")], capture_output=True, text=True, cwd=HERE, timeout=600); assert r.stdout == (HERE.parent / "figures" / "the-split-costs.svg").read_text(encoding="utf-8")


def test_the_six_that_do_not_commute_are_out():
    a = same("six_that_do_not_commute"); assert "first moment 0, third moment -6*x1*x2*x3" in a and "third moment 4*(y1 + y2)*(5*y1**2 + 4*y1*y2 + 5*y2**2)" in a
