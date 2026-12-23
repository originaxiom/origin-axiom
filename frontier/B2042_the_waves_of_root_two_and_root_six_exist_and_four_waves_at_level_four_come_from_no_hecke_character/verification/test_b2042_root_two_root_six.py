"""B2042's lock: the validation recomputed; the units' phases recomputed; the support table recomputed from the committed coefficients; the record's run read."""
import importlib.util, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent


def _mod(name):
    s = importlib.util.spec_from_file_location("b2042_" + name, HERE / (name + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


def test_the_validation_recomputed():
    n, res, _ = _mod("cm_waves").residuals(-1, 1, 1, 1., 12, 12)
    assert len(res) == 12 and (res < 1e-6).all()


def test_the_two_non_galois_fields_carry_no_such_character():
    U = _mod("units")
    for _, poly, unit in U.FIELDS:
        m1, m2, f1, f2, hits = U.check(poly, unit); assert hits == [] and abs(m1*m2-1) < 1e-9 and abs(m1-1) > .5


def test_the_support_excludes_the_three_cm_fields_and_the_control_shows_it():
    T = _mod("support").table(); ctl = T["control, 2 x no. 9 (frequencies integral)"]
    assert ctl["13"] > 1 and ctl["91"] < 1e-8 and ctl["133"] < 1e-6
    assert T["opposite pattern, 2'' x no. 15 (twice the frequency integral)"]["91"] > 1 and T["its conjugate, 2' x no. 18"]["91"] > 1
    assert all(T["triplet wave %d, 3 x no. 13" % m]["91"] > .5 and T["triplet wave %d, 3 x no. 13" % m]["133"] > .5 for m in (0, 1))


def test_the_record_run():
    s = (HERE / "cm_run.txt").read_text(); blocks = dict(re.findall(r"## (.*?) \(cm_waves.py [^)]*\)\n(.*?)(?=\n## |\Z)", s, re.S))
    def passing(block, g):           # (passing, of, failing by more than 0.1) on the line for b^g
        return [int(x) for x in re.search(r"  b\^%s: \d+ terms;.*?passing \(< 1e-6\): (\d+) of (\d+); failing by more than 0.1: (\d+)" % re.escape(g), block).groups()]
    v = blocks["the validation: the twelfth roots, m = 2 sqrt-3"]; assert passing(v, "6 a^0") == [0, 12, 12] and passing(v, "12 a^0") == [12, 12, 0]
    r2 = blocks["sqrt2 (d = 2), m = 4"]; assert [passing(r2, g)[0] for g in ("4 a^0", "8 a^0", "16 a^0", "32 a^0")] == [0, 0, 0, 47] and passing(r2, "16 a^0")[2] == 47
    assert passing(blocks["sqrt2, loxodromic"], "32 a^12") == [47, 47, 0]
    r6 = blocks["sqrt6 (d = -2), m = 4"]; assert [passing(r6, g)[0] for g in ("4 a^0", "8 a^0", "16 a^0", "32 a^0")] == [0, 0, 24, 44]
    assert passing(blocks["sqrt6, loxodromic"], "16 a^12")[0] == 24
