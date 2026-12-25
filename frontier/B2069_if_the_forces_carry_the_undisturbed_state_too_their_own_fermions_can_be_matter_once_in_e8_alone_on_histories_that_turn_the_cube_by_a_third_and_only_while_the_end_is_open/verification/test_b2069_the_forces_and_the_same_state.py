"""B2069's lock: the case that passes, by hand and exact, and that it does not close."""
import hashlib, importlib.util, pathlib, subprocess, sys
from fractions import Fraction as Q
HERE = pathlib.Path(__file__).resolve().parent
def mod(): s = importlib.util.spec_from_file_location("bh", HERE / "by_hand.py"); m = importlib.util.module_from_spec(s); sys.dont_write_bytecode = True; s.loader.exec_module(m); return m


def test_the_kept_output():
    r = subprocess.run([sys.executable, "-B", str(HERE / "by_hand.py")], capture_output=True, text=True, timeout=300); assert r.returncode == 0 and r.stdout == (HERE / "by_hand_out.txt").read_text(encoding="utf-8")
    assert "[('1/3', '3/8', 'hand -1'), ('5/8', '2/3', 'hand +1')]" in r.stdout and "at 700 angles: True" in r.stdout and "phase 0: []" in r.stdout


def test_inside_and_outside_the_range():
    m = mod()
    for y, ok in ((Q(7, 20), True), (Q(1, 3) - Q(1, 500), False), (Q(3, 8) + Q(1, 500), False), (Q(1, 4) - Q(1, 500), False), (Q(1, 10), False)):
        c = m.content(y / 3); assert (len({c[k] for k in ("16 of the 27", "10 of the 27", "1 of the 27")}) == 1 and c["16 of the 27"] != 0 and c["16 of the 78"] == 0) == ok, y


def test_free_of_anomalies_inside_the_range_and_not_beside_it():
    m = mod(); assert m.anomalies(Q(7, 60)) == (0, 0, 0) and m.anomalies(Q(13, 60)) == (0, 0, 0)                          # 3x = 7/20, inside; 3x = 13/20, inside the mirror image
    assert all(m.anomalies(y / 3) != (0, 0, 0) for y in (Q(1, 3) - Q(1, 500), Q(3, 8) + Q(1, 500), Q(3, 40), Q(1, 5)))


def test_the_seal():
    assert hashlib.sha256((HERE / "sealed/STEPPING_BACK.md").read_bytes()).hexdigest() == "242056a6c91461d43bf75507b74ac03a0171b0eac1d5647bfadc61eb1d6df422"
