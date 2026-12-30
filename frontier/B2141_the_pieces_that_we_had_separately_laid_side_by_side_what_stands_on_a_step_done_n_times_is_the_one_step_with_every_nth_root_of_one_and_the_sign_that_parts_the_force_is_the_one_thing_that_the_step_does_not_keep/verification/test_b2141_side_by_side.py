"""B2141: no run has both the ring and a sign; three times is once with the three cube roots of one; the minus has the other hand; the kept outputs are what the programs say; the page."""
import itertools, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8"); sys.path.insert(0, str(HERE))
import step_and_roots as F
import classes_of_runs as T


def test_a_sign_is_kept_or_moved():
    """for every matrix modulo two that can be undone, by itself and not by the program's own words"""
    n = 0
    for a, b, c, d in itertools.product((0, 1), repeat=4):
        if (a * d - b * c) % 2 == 0: continue
        moved = [((a * x + c * y) % 2, (b * x + d * y) % 2) for x, y in ((1, 0), (0, 1), (1, 1))]; kept = sum(p == q for p, q in zip(moved, ((1, 0), (0, 1), (1, 1)))); n += 1
        assert kept in (0, 1, 3) and (kept == 0) == ((a + d) % 2 == 1) and sorted(moved) == [(0, 1), (1, 0), (1, 1)]
    assert n == 6


def test_the_step_done_n_times():
    A = T.M["L"]; A = T.mul(A, T.M["P"]); B = ((1, 0), (0, 1)); got = []
    for n in range(1, 7): B = T.mul(B, A); f = T.facts(B); got.append((f["hand"], f["ring"], f["sign"], f["tr"]))
    assert got == [(True, True, False, 1), (False, True, False, 3), (True, False, True, 4), (False, True, False, 7), (True, True, False, 11), (False, False, True, 18)]


def test_three_times_is_once_with_three_roots():
    S = [(s, 1) for s in F.SCREWS]; T3 = (F.TURN, 1)
    for off in (0, 1):
        whole = F.light(2, off, True, S + [T3])[1]; parts = [F.light(2, off, True, S + [T3, (F.STEP, pow(F.W, k, F.P))])[1] for k in range(3)]
        assert whole == [0, 3, 0, 0] and parts == [[0, 1, 0, 0]] * 3 and F.light(2, off, True, S + [(F.TURN, F.P - 1)])[1] == [0, 0, 3, 0]
        plain = [F.light(2, off, False, S + [T3, (F.STEP, pow(F.W, k, F.P))])[1] for k in range(3)]; assert [sum(p) for p in plain] == [1, 0, 0]


def test_all_three_signs_at_once():
    """each of the three signs minus on two letters: one way; what is left of the force of 24, without the step and with it"""
    import numpy as np
    ways = [n for n in itertools.product(range(6), repeat=4) if sum(n) == 5 and n[0] + n[1] == n[1] + n[2] == n[0] + n[2] == 2]; assert ways == [(1, 1, 1, 2)]           # letters with the first, the second, the third sign, with none
    a, b = np.diag([-1., 1, -1, 1, 1]), np.diag([1., -1, -1, 1, 1]); step = np.eye(5)[[1, 2, 0, 3, 4]]                                                              # a letter with the sign (1, 0), (0, 1), (1, 1)
    assert all((np.diag(x) < 0).sum() == 2 for x in (a, b, a @ b)) and np.allclose(step @ a @ step.T @ np.linalg.inv(step @ a @ step.T), np.eye(5)) and any(np.allclose(step @ a @ step.T, x) for x in (b, a @ b))
    def left(gens): return 25 - np.linalg.matrix_rank(np.vstack([np.kron(g, np.eye(5)) - np.kron(np.eye(5), g.T) for g in gens])) - 1
    assert left([a]) == 12 and left([a, b]) == 6 and left([a, b, step]) == 4


def test_the_kept_output_is_what_the_programs_say_now():
    for name in ("classes_of_runs", "step_and_roots"):
        out = subprocess.run([sys.executable, "-B", name + ".py"], cwd=HERE, capture_output=True, text=True, timeout=300); assert out.returncode == 0 and out.stdout == (HERE / (name + "_out.txt")).read_text(encoding="utf-8"), name


def test_the_page():
    for s in ("No run has both the ring and a sign.", "are one and the same fact", "either the three are one thing, or the force is parted", "It explains neither the direction", "0 of 19"): assert s in PAGE, s
