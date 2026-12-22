"""B2030's lock. The exact statement is recomputed here for every even placement; the run (a few minutes) is read from placement.json."""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
Q = {"up": (1, -4, 3), "down": (1, 2, -3), "lep": (-3, 6, -3)}
shifted = lambda s, c: (Q[s][0] - c * Q[s][2] // 2, Q[s][1] - c * Q[s][2] // 2)
E = lambda s, c: sum(q * q for q in shifted(s, c)) % 5


def test_up_closes_only_where_both_charges_vanish_mod_5():
    closing = [c for c in range(-20, 21, 2) if E("up", c) == 0]
    assert closing and all(q % 5 == 0 for c in closing for q in shifted("up", c)) and 2 not in closing and 4 in closing
    seen = [c for c in range(-20, 21, 2) if E("down", c) == 0 and any(q % 5 for q in shifted("down", c))]
    assert 0 in seen                                                   # the control: down closes while it sees the points


def test_the_run():
    R = json.loads((HERE / "placement.json").read_text()); assert len(R) == 36
    for x in R:
        assert x["E"] == E(x["sector"], x["c"]) and tuple(x["charges"]) == shifted(x["sector"], x["c"])
        assert x["t5"] == [x["E"] * a * a % 5 for a in range(5)] and x["t5_off"] < 1e-9 and x["t5_one_per_row"]
        assert (x["table_error"] < 1e-9) == (x["E"] == 0) and (x["E"] == 0 or x["table_error"] > 0.1)
        blind = x["sector"] == "up" and x["c"] == 4
        assert (x["distance_to_the_zero_point"] < 1e-9) == blind
        assert (x["law_residual"] < 1e-9) != blind                     # there the solver cannot fix the unitaries; B2029 covers it
