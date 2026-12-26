"""B2121's lock: the program gives its kept output; the theorem and the four values once more, by matrices and by whole numbers; the count of hands against B2073's; the sign of three."""
import itertools, pathlib, subprocess, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")


def test_the_program():
    r = subprocess.run([sys.executable, "-B", str(HERE / "how_two_stand.py")], capture_output=True, text=True, timeout=120); assert r.returncode == 0, r.stderr[-500:]
    kept = (HERE / "how_two_stand_out.txt").read_text(encoding="utf-8"); cut = lambda s: [l for l in s.splitlines() if "e-1" not in l]; assert cut(r.stdout) == cut(kept)
    assert "42 rings; no hand, a half turn: 14; a hand: 28" in kept and "['1', '5/8', '13/32', '41/128'" in kept and "{1.0: 1, 0.5: 6, 0.25: 8, 0.0: 9}" in kept


def test_the_theorem_and_the_values_again():
    s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; pair = np.array([[0, 1], [-1, 0]]) / 2**.5
    turn = lambda ax, t: np.cos(t / 2) * np.eye(2) - 1j * np.sin(t / 2) * sum(a * m for a, m in zip(np.array(ax) / np.linalg.norm(ax), s))
    for ax, t, chance in (((1, 0, 0), np.pi / 2, .5), ((1, 1, 1), 2 * np.pi / 3, .25), ((0, 1, 1), np.pi, 0), ((0, 0, 1), np.pi, 0)):
        h = turn(ax, t); assert abs(abs((pair.conj() * (pair @ h.T)).sum())**2 - chance) < 1e-12 and abs((pair.conj() * (pair @ h.T)).sum() - np.trace(h) / 2) < 1e-12
    k = np.array([[1, 1], [0, 1]]) @ np.array([[1, 0], [1, 1]]); assert np.trace(k) / 2 == 1.5 and abs(np.arccosh(1.5) * 2 - 1.9248) < 1e-4


def test_three_have_a_sign():
    """three turns by a third of a turn, each two of them a third apart: both signs"""
    q = [np.array(v) / 2 for v in itertools.product((-1., 1.), repeat=4)]; S = {(int(np.sign(np.dot([1, 0, 0, 0], x) * np.dot(x, y) * np.dot(y, [1, 0, 0, 0])))) for x in q for y in q if abs(abs(x @ y) - .5) < 1e-12}; assert S == {1, -1}


def test_the_page():
    assert "The use is the web seat's" in PAGE and "0 of 19" in PAGE and "A reason for three." in PAGE and "**It does not say which way round.**" in PAGE


def test_three_and_four():
    r = subprocess.run([sys.executable, "-B", str(HERE / "three_and_four.py")], capture_output=True, text=True, timeout=120); assert r.returncode == 0, r.stderr[-400:]; assert r.stdout == (HERE / "three_and_four_out.txt").read_text(encoding="utf-8")
    assert "sets of four that hold nothing: 1771; tr(ABC) and tr(ACB) are unlike, so that there is a way round: 1260" in r.stdout and "all agree: 48; one is always at odds: 4" in r.stdout


def test_the_plate():
    import importlib.util                                      # by its own name, and the picture is what the program draws
    s = importlib.util.spec_from_file_location("b2121_plate", HERE / "plate_half_trace.py"); q = importlib.util.module_from_spec(s); s.loader.exec_module(q)
    assert (HERE.parent / "figures" / "one-number-asked-of-two.svg").read_text(encoding="utf-8") == q.svg() + "\n" and "figures/one-number-asked-of-two.svg" in PAGE
    assert q.turns() == {1.0: 1, 0.5: 6, 0.25: 8, 0.0: 9} and q.l_r() == 1.5 and abs(q.share(120)**2 - .25) < 1e-12 and abs(q.size(0) - q.share(0)) < 1e-12


def test_three_on_the_records():
    r = subprocess.run([sys.executable, "-B", str(HERE / "three_on_the_records.py")], capture_output=True, text=True, timeout=300); assert r.returncode == 0, r.stderr[-400:]; assert r.stdout == (HERE / "three_on_the_records_out.txt").read_text(encoding="utf-8")
    assert "all three stretch: {-6: 243, 0: 2828, 6: 255}" in r.stdout and "it is not the opposite in 0 cases" in r.stdout and "2,828" in PAGE
