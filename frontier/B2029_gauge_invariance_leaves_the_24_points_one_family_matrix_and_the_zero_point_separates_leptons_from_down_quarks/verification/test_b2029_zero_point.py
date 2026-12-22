"""B2029's lock. Part 1 is recomputed here for random symbols, with a control that must break it; the frame's run (about four
minutes) is read from zero_point.json, whose bounds are the expectations'."""
import json, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
z = np.exp(2j * np.pi / 5)
X = np.roll(np.eye(5), 1, axis=0).astype(complex); Z = np.diag([z ** k for k in range(5)])
D = lambda a, b: z ** (3 * a * b % 5) * np.linalg.matrix_power(X, a) @ np.linalg.matrix_power(Z, b)
P = np.array([[1.0 if (x + y) % 5 == 0 else 0.0 for y in range(5)] for x in range(5)])
P3, P2 = (np.eye(5) + P) / 2, (np.eye(5) - P) / 2
PTS = [(a, b) for a in range(5) for b in range(5) if (a, b) != (0, 0)]


def blocks(y, zero=None):
    O = sum(np.kron(y[p], D(*p)) for p in PTS) + (0 if zero is None else np.kron(zero, np.eye(5)))
    tr = lambda Q: np.einsum("ixjy,yx->ij", O.reshape(3, 5, 3, 5), Q)
    return tr(P3) / 3, tr(P2) / 2


def test_the_invariant_part_of_any_symbol_on_the_24_points_is_one_family_matrix():
    rng = np.random.default_rng(2029)
    for _ in range(5):
        y = {p: rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)) for p in PTS}; Y3, Y2 = blocks(y); F = sum(y.values())
        assert np.allclose(Y3, F / 6, atol=1e-12) and np.allclose(Y2, -F / 4, atol=1e-12)
        A, B = blocks(y, rng.normal(size=(3, 3)))                         # the control: a trace part breaks the ratio
        assert np.linalg.norm(B + 1.5 * A) > 0.1 * np.linalg.norm(A)


def test_the_frames_run_meets_the_expectations():
    d = json.loads((HERE / "zero_point.json").read_text())
    assert len(d["X1"]) == 4 and len(d["X2"]) == len(d["X4"]) == 8 and len(d["X3"]) == len(d["X5"]) == 4
    assert max(x[2] for x in d["X1"]) < 1e-12
    assert max(x[3] for x in d["X2"]) < 1e-9 and max(abs(x[4]) for x in d["X2"]) < 1e-9
    assert max(x[2] for x in d["X3"]) < 1e-9 and min(x[3] for x in d["X3"]) > 1e-2
    assert max(x[3] for x in d["X4"]) < 1e-9
    assert max(x[2] for x in d["X5"]) < 1e-9                               # covariance does not fix the weight
