"""B2031's lock. The projector identity is recomputed; the statements are recomputed from couplings.json for the second column at
height 8, and read from cusp.json for the rest."""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent


def test_the_clock_sum_is_five_times_a_projector_in_the_three():
    z = np.exp(2j * np.pi / 5); Z = np.diag([z ** k for k in range(5)]); S = sum(np.linalg.matrix_power(Z, b) for b in range(5))
    P = np.array([[1.0 if (x + y) % 5 == 0 else 0.0 for y in range(5)] for x in range(5)]); E = np.diag([1.0, 0, 0, 0, 0])
    assert np.allclose(S, 5 * E, atol=1e-12) and np.allclose(P @ E, E) and abs(np.trace(E @ (np.eye(5) - P) / 2)) < 1e-12
    assert not np.allclose(S + np.eye(5), 6 * E, atol=1e-3)                       # the control: weight 2 is no projector


def test_the_limit_recomputed_on_the_second_column():
    g = json.loads((HERE / "couplings.json").read_text()); z = np.exp(2j * np.pi / 5)
    M = lambda i, j, r: np.array([[complex(float(x[0]), float(x[1])) for x in row] for row in g["0.31,8.0,%d,%d" % (i, j)][r]])
    for r in ("S", "St"):
        A = M(0, 0, r); F = sum(z ** (-i * j % 5) * M(i, j, r) for i in range(5) for j in range(5) if (i, j) != (0, 0))
        assert np.linalg.norm(F - 4 * A) < 1e-3 * np.linalg.norm(F)
        assert np.linalg.norm(A - F / 4) < 1e-3 * np.linalg.norm(A + F / 6) < np.linalg.norm(2 * A - F / 4)


def test_the_run():
    R = json.loads((HERE / "cusp.json").read_text()); assert len(R) == 16
    for q in R:
        if q["y"] >= 5: assert min(min(q["diagonal"][k]) for k in "01") > 0.999
        if q["y"] == 8:
            assert abs(q["coefficient"][0] - 4) < 1e-3 and q["remainder"] < 1e-3 and q["row0"] < 1e-3 and q["others"] < 1e-3
            assert q["block2_over_block3"]["1"] < 1e-3 and abs(q["block2_over_block3"]["2"] - 0.375) < 1e-2
