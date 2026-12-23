"""B2039's lock, read from the committed run."""
import json, pathlib
R = json.loads((pathlib.Path(__file__).resolve().parent / "one_sided.json").read_text())


def test_one_sided_on_m015_and_paired_on_m004():
    m = [r["least singular value at"] for r in R if r["space"] == "m015"]; c = [r["least singular value at"] for r in R if r["space"] == "m004"]; assert len(m) == len(c) == 2
    for l in ("+1.56475231", "+3.05757348", "-3.67180291", "-3.21759181"):
        o = ("-" if l[0] == "+" else "+")+l[1:]; assert min(r[l] for r in m) < 1e-4 and min(r[o] for r in m) > .1
    assert any(r["+2.97455058"] < 1e-4 and r["-2.97455058"] < 1e-4 for r in c)
