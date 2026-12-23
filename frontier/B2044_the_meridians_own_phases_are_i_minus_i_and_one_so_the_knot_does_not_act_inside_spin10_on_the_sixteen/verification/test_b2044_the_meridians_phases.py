"""B2044's lock: the meridian's phases recomputed exactly; the fit and its control read from the committed run."""
import glob, importlib.util, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; F = HERE.parents[1]; D = json.loads((HERE / "meridian.json").read_text())


def test_the_phases_recomputed():
    for b in ("B2036", "B2035"): sys.path.insert(0, glob.glob(str(F / (b + "_*") / "verification"))[0])
    import sixteen as S6, waves as WV
    W, orb, w0, five, mer, two, ok = S6.eight(); a_o, _ = WV.figure_eight(W)
    ph = {i: W.line_of(a_o(W.lines[i])) for i in five}; fixed = [i for i in five if ph[i][0] == i]
    swaps = sorted({tuple(sorted((i, ph[i][0]))) for i in five if ph[i][0] != i})
    assert W.line_of(a_o(W.lines[w0])) == (w0, 0) and len(fixed) == 1 and ph[fixed[0]][1] == 0
    assert sorted((ph[i][1]+ph[j][1]) % 8 for i, j in swaps) == [2, 6]


def test_the_fit_fails_and_its_control_passes():
    assert D["best fit, Spin(10) torus with an extra U(1), residual"] > .1 and D["best fit inside Spin(10), residual"] > .1
    assert D["the control: B2036's lift, same cycles"] and D["the control's fit residual"] < 1e-12
    assert D["no combination of the five is kept: smallest singular value of [A - 1; B - 1]"] > .5
