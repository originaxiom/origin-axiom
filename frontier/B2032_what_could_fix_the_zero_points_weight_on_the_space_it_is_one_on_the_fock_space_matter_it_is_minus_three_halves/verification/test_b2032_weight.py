"""B2032's lock: the exact part is recomputed; the blocks are read from weight.json and tail.json."""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import weight as K


def test_the_weight_on_the_five_bar_is_c_minus_four():
    for c in (0, 1, 2.5, 5):
        w, err = K.weight_on_the_5bar(c); assert abs(w - (c - 4)) < 1e-12 and err < 1e-12


def test_only_the_symmetric_ordering_survives_the_exchange_of_empty_and_full():
    C = K.swap(); f = lambda c: np.linalg.norm(C @ K.G(K.I5, c) @ np.linalg.inv(C) + K.G(K.I5, c))
    assert f(2.5) < 1e-10 and min(f(c) for c in (0, 1, 2, 3, 4, 5)) > 1
    n = [np.trace(K.G(K.D(*w), 2.5).conj().T @ K.G(K.D(*w), 2.5)).real for w in K.PTS]; assert max(n) - min(n) < 1e-9
    assert np.trace(K.G(K.I5, 0) @ K.G(K.I5, 0)).real > 5 * n[1]                      # the control: another ordering, another norm


def test_the_blocks():
    R = json.loads((HERE / "weight.json").read_text())["rows"]; top = [q for q in R if q["y"] == 8]
    assert len(top) == 4 and all(abs(q["two_over_three"] - 3) < 1e-3 for q in top)
    T = json.loads((HERE / "tail.json").read_text()); assert len(T) == 8
    for q in T:
        assert abs(q["-3/2"][0] - 3) < 1e-3 and all(abs(v - 1.5) < 1e-9 for v in q["0"])
        assert all(abs(v - 3) > 1 for v in q["-3/2"][1:])                             # W5 failed: the light ones do not have it
