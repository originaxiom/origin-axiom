"""B2033's lock, read from powers.json and higher.json; the arithmetic of the charges is recomputed."""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent


def test_the_charges_give_the_powers():
    d = json.loads((HERE / "powers.json").read_text()); c = d["charges"]
    for r, want in (("S", (0, .25, .5)), ("St", (0, .25, .25))):
        for s in ("UL", "UR"): assert all(abs(a - b) < 1e-9 for a, b in zip(c[r][s], want))
    l, r = c["S"]["UL"], c["S"]["UR"]; m = [a + b for a, b in zip(l, r)]; p = d["powers"]["S"]
    want = {"2/3": m[1] - m[0], "1/2": m[2] - m[1], "V23": l[1] - l[0], "V12": l[2] - l[1], "V13": l[2] - l[0]}
    for k, (v, _) in p.items():
        if k == "the 3, 0: 1/2": continue                                 # T5 failed here; followed in higher.json
        assert abs(v - want[k.split(": ")[1]]) < 0.03, k
    assert abs(p["the 3, 0: 1/2"][0] - 0.5) > 0.03                        # the failure is kept, not smoothed over
    assert abs(d["powers"]["St"]["up: 1/2"][0]) < 0.03 and d["powers"]["St"]["the 3, 0: V12"][1] > 0.99


def test_the_failing_power_returns_to_one_half():
    h = json.loads((HERE / "higher.json").read_text()); off = [abs(x[2]["weight 0"] - 0.5) for x in h]
    assert off[0] > off[1] > off[2] and off[2] < 0.01 and all(abs(x[2]["weight -3/2"] - 0.5) < 0.005 for x in h)
