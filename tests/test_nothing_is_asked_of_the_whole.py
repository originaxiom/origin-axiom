"""The line "nothing is asked of the whole" of docs/THE_ARGUMENT.md, made again by main (R104-7): the program, its plant, the kept run, and one step by hand."""
import pathlib, subprocess, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parents[1] / "relays/main_2026-12-31_together"


def run(*a): return subprocess.run([sys.executable, "-B", "nothing_is_asked.py", *a], cwd=HERE, capture_output=True, text=True, timeout=300)


def test_the_run_and_its_plant():
    o = run(); assert o.returncode == 0 and o.stdout == (HERE / "nothing_is_asked_out.txt").read_text(encoding="utf-8") and "False" not in o.stdout
    p = run("plant"); assert p.returncode == 1 and "waves in the smallest knot 3, even: False" in p.stdout


def test_one_wave_by_hand():
    """S_i s_i for three directions: each is one or minus one, they go together, and their product is minus one; all three alike only if all are minus one, once in four"""
    s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)]; P = [np.kron(a, a) for a in s]
    assert np.allclose(P[0] @ P[1] @ P[2], -np.eye(4)); u, d, v = np.linalg.svd(np.vstack([p + np.eye(4) for p in P])); assert (d > 1e-9).sum() == 3
