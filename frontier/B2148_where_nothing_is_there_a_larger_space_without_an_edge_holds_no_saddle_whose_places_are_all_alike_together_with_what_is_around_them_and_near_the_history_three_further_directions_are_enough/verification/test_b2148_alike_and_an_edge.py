"""B2148: the example without a formula for its slopes, with a plant; the stretch in every set of motions of the saddle; the page."""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")


def test_the_example_its_plant_and_the_stretch():
    P = [subprocess.Popen([sys.executable, "-B", "alike_and_an_edge.py", *a], cwd=HERE, stdout=subprocess.PIPE, text=True) for a in ([], ["plant"])]
    a, b = (p.communicate(timeout=900)[0] for p in P)
    assert a.split() == (HERE / "alike_and_an_edge_out.txt").read_text(encoding="utf-8").split() and "the same: True" in a.split("\n")[0]
    assert "the same: False" in b.split("\n")[0] and a.count("stretches by 1.0") == 4 and "no stretch: True True" in a


def test_the_edge_by_hand():
    import mpmath as mp
    P = lambda w: (mp.mpf(3)/2*(w - mp.sin(w)*mp.cos(w)))**(mp.mpf(1)/3)              # the way out: half the root of dP/dw, dP/dw = sin^2 w / P^2
    way = mp.mpf('0.0005') + mp.quad(lambda w: mp.sin(w)/P(w)/2, [mp.mpf('0.001'), 1, mp.pi])      # it begins with a half for each w
    assert abs(way - mp.mpf('1.046358')) < 1e-5


def test_the_page():
    for s in ("The web seat's", "made to measure", "Two kinds of even", "sm2 is asked", "0 of 19"): assert s in PAGE, s
