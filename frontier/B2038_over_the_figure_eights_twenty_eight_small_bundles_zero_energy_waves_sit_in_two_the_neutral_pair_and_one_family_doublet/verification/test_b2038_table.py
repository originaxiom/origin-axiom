"""B2038's lock, read from the committed table."""
import json, pathlib
D = json.loads((pathlib.Path(__file__).resolve().parent / "table.json").read_text())


def test_two_bundles_of_twenty_eight():
    B = D["bundles"]; hit = {(r["family side (2T)"], r["five side (D_5)"]): r["zero modes"] for r in B if r["zero modes"]}; assert len(B) == 28 and hit == {("1", "1"): 2, ("2", "sign"): 1}
    assert all(r["smallest singular values"][0] > .6 for r in B if not r["zero modes"]) and all(r["smallest singular values"][r["zero modes"]] > .7 for r in B if r["zero modes"])


def test_the_hits_sharpen_and_the_counts_stay():
    for r in D["again, finer"]:
        s = r["smallest singular values"]; n = 2 if r["family side (2T)"] == "1" else 1; assert s[n-1] < 1e-9 and s[n] > .7


def test_the_second_wave_is_not_on_squares():
    c = {round(r["norm of k / (pi/3)"]): r["size squared over the first"] for r in D["the second wave's coefficients"] if r["size squared over the first"] > 1e-3}; assert abs(c[13]-3.2111) < 1e-3 and abs(c[25]-18) < 1e-2 and abs(c[49]-7) < 1e-2
