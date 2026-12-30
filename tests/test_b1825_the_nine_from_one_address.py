"""B1825's lock (M224; it had none). The census behind it took 29 GB and 17 minutes and is not run here. What is run again
is its referee's fresh evaluation at the best address, from the committed frame code: chi2_ten there is above 291, as the
page says, against a gate of 23.21. The page's verdict, its two brackets and its table of pulls are held as banked."""
import contextlib, glob, io, json, math, pathlib, sys
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parents[1]
ARC = pathlib.Path(glob.glob(str(ROOT / "frontier" / "B1825_*"))[0])
REF = ARC / "verification" / "referee"
X0, Y0 = 0.093359375, 2.742578125


def test_the_verdict_and_its_brackets_stand_as_banked():
    v = json.loads((ARC / "arc_verdict.json").read_text(encoding="utf-8"))
    c = v["claim_one_line"]
    assert v["verdict"] == "NEGATIVE" and "291.4" in c and "23.21" in c
    assert "NOT FOUND" in c and "H = I" in c and "PROVISIONAL" in c
    run = json.loads((ARC / "verification" / "run.json").read_text(encoding="utf-8"))
    assert run["S"]["in_support"] is False and abs(run["S"]["least_chi2_ten"] - 291.4096900277224) < 1e-9
    assert run["S"]["address"]["tau"] == [X0, Y0]


def test_the_fresh_evaluation_at_the_address_is_made_again():
    np = __import__("numpy")
    import importlib.util
    b1741 = ROOT / "frontier" / "B1741_tau_from_the_thread_rule_the_line_free" / "verification"
    sys.path.insert(0, str(b1741))
    sys.path.insert(0, str(ROOT / "frontier" / "B1821_the_frames_mirror_symmetry_in_re_tau" / "verification"))
    # many arcs ship a compare.py: load B1741's by its path, under a name of its own
    spec = importlib.util.spec_from_file_location("b1825_lock_compare", b1741 / "compare.py")
    compare = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(compare)
        import cm_zero_line as C
    T9 = np.array(compare.arrays()["T9"], float)
    tt = np.concatenate([T9, [math.log(3.12e-5)]]); tt[4] -= math.log(3); tt[5] += math.log(3)
    sig = np.array(json.loads((ROOT / "scripts" / "stepb" / "sigma" / "SIGMA_ONLY.json").read_text())["sigma_natural_log"])
    with contextlib.redirect_stdout(io.StringIO()):
        rows = C.rows_at(complex(X0, Y0), (Fraction(3, 8), Fraction(3, 8)))
    best = None
    for r in rows:
        if r["direction"] == C.DIRS[6]:
            continue
        a = [r["up"][1], r["up"][0], r["down"][1], r["down"][0], r["lepton"][1], r["lepton"][0], *r["V"], abs(r["J"])]
        if not r["V defined"] or min(a) <= 0:
            continue
        z = (np.log(a) - tt) / sig
        chi2 = float((z ** 2).sum())
        if best is None or chi2 < best[0]:
            best = (chi2, r["direction"], r["radius"], r["reading"])
    banked = json.loads((REF / "fresh_address.json").read_text(encoding="utf-8"))["least"]
    assert best is not None and abs(best[0] - banked["chi2_ten"]) < 1e-6, (best, banked["chi2_ten"])
    assert best[1:] == (banked["direction"], banked["radius"], banked["reading"])
    assert best[0] > 291 > 23.21
