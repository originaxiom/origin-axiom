"""B2035's lock: the exact part recomputed, the rest read from the committed outputs."""
import importlib.util, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent


def load(n):
    if str(HERE) not in sys.path: sys.path.insert(0, str(HERE))
    s = importlib.util.spec_from_file_location("b2035_"+n, HERE / (n+".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


def test_the_figure_eight_keeps_one_odd_wave_with_24_images():
    M = load("waves"); W = M.Waves(-3); a, b = M.figure_eight(W); kept = [i for i in range(16) if W.parity[i] < 0 and a(W.lines[i]) == W.lines[i] and b(W.lines[i]) == W.lines[i]]
    assert W.parity.count(-1) == 6 and len(kept) == 1 and len(W.images(W.lines[kept[0]], -1)) == 24
    other = [i for i in range(16) if W.parity[i] < 0 and i != kept[0]]; assert all(a(W.lines[i]) != W.lines[i] or b(W.lines[i]) != W.lines[i] for i in other)


def test_the_spaces():
    d = json.loads((HERE / "spaces.json").read_text()); g = lambda D: d[str(D)]["groups"][0]
    assert (g(-3)["index in PSL(2, O)"], g(-3)["H_1"], g(-3)["cusps"]) == (12, "Z^1", 1) and abs(g(-3)["volume"]-2.029883213) < 1e-8
    assert (g(-4)["index in PSL(2, O)"], g(-4)["H_1"], g(-4)["cusps"]) == (24, "Z^3", 3) and abs(g(-4)["volume"]-7.327724753) < 1e-8 and d["Borromean rings"]["images kept as vectors by all three"] > 0
    assert all(r["elements of finite order found, words to length 5"] == 0 for k in ("-3", "-4", "-7", "-8", "-11") for r in d[k]["groups"])
    ph = next(iter(d["the sister m003"].values())); assert {"2", "6"} <= set(ph)                           # the sister turns the wave by a quarter


def test_two_zero_modes_in_one_spin_structure():
    d = json.loads((HERE / "dirac.json").read_text()); assert max(d["automorphy"].values()) < 1e-13
    for r in d["kernel"]:
        s = r["smallest singular values"]
        if r["spin structure"].startswith("the wave"): assert s[1] < 1e-7 and s[2] > .5
        else: assert s[0] > .5
