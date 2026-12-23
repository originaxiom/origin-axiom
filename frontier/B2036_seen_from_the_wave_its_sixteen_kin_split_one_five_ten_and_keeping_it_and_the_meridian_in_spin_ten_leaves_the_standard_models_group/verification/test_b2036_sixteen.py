"""B2036's lock: the exact split recomputed; the group theory and the vacuum energy read from the committed outputs, with the arithmetic of the charges done here."""
import importlib.util, json, pathlib
HERE = pathlib.Path(__file__).resolve().parent


def test_one_five_ten():
    s = importlib.util.spec_from_file_location("b2036_sixteen", HERE / "sixteen.py"); M = importlib.util.module_from_spec(s); s.loader.exec_module(M); W, orb, w0, five, mer, two, ok = M.eight()
    assert all(ok.values()) and [len(o) for o in orb] == [1, 5, 5, 5] and W.parity[w0] == -1 and len(five) == 5
    assert sum(i == m for i, m in enumerate(mer)) == 1 and all(mer[mer[i]] == i for i in range(5))         # a reflection: one fixed, two pairs, so eigenvalues 3 + 2


def test_what_is_left_of_spin_ten():
    d = json.loads((HERE / "sixteen.json").read_text()); c = d["what is left of Spin(10)"]; g = lambda k: (c[k]["dimension"], c[k]["ideals"])
    assert g("keep the wave") == (24, [24]) and g("commute with the meridian") == (21, [3, 3, 15]) and g("keep the wave and commute with the meridian") == (12, [1, 3, 8])
    assert g("keep the wave's line only, and commute with the meridian")[0] == 13
    q = {int(k): n for k, n in c["keep the wave and commute with the meridian"]["charges on the sixteen, largest set to 6"]}; assert q == {-4: 3, -3: 2, 0: 1, 1: 6, 2: 3, 6: 1}
    assert sum(k*n for k, n in q.items()) == 0 == sum(k**3*n for k, n in q.items())                        # one generation's charges, with the sums that must vanish
    r = d["other rings: orbits of the group that keeps an odd wave"]; assert [sorted(x[0] for x in r[k]) for k in ("-3", "-11")] == [[1, 5, 5, 5]]*2 and all(sorted(x[0] for x in r[k]) != [1, 5, 5, 5] for k in ("-4", "-7", "-8"))


def test_the_vacuum_energy_never_picks_the_split():
    R = json.loads((HERE / "settle.json").read_text()); assert len(R) == 28 and all(r["unbroken pattern at the lowest"] == "5" and r["lowest"] < r["3 + 2 split"] for r in R)
