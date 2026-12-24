"""B2063's lock: the seal; the exact table on 390 runs; the kept solutions of the wave equation; two of the page's small statements by linear algebra."""
import hashlib, itertools, pathlib, re, subprocess, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; kept = lambda n: (HERE / n).read_text(encoding="utf-8")


def test_the_seal():
    assert hashlib.sha256((HERE / "sealed" / "THE_QUARTER.md").read_bytes()).hexdigest() == "219000f83862141ab4b18d28f414b4e587006051bfe7c2ecfbf85112a942873f"


def test_every_odd_run_to_twelve_adds():
    r = subprocess.run([sys.executable, "-B", str(HERE / "quarter.py")], capture_output=True, text=True, timeout=300); assert r.returncode == 0 and r.stdout == kept("quarter_out.txt")
    assert "390; exceptions: 0" in r.stdout and "[[2, 2, 2, 2, 2], [2, 2, 2, 2, 2], [2, 2, 2, 2, 2]]" in r.stdout


def test_the_waves_as_kept():
    L = kept("wave_at_the_quarter_out.txt").splitlines(); assert len(L) == 8
    for l in L:
        q, r, z, h = (re.search(r"theta %s: ([^;]*)" % t, l).group(1) for t in ("0.25", "0.75", "0.00", "0.50"))
        if "LLP     parity of a" in l or "LLP     parity of b:" in l and "both" not in l: assert q.startswith("no wave") and r.startswith("no wave")
        else: assert q.startswith("+, one wave") and r.startswith("-, one wave") and z.startswith("no wave") and h.startswith("no wave"), l


def test_the_halves_and_the_phases():
    """conjugation (J, complex conjugate) commutes with SU(2) and turns the sign of i u; on the exterior algebra the parity of the degree is turned over by the star"""
    J = np.array([[0, 1], [-1, 0]]); rng = np.random.default_rng(3); q = rng.normal(size=4); q /= np.linalg.norm(q); u = np.array([[q[0] + 1j * q[1], q[2] + 1j * q[3]], [-q[2] + 1j * q[3], q[0] - 1j * q[1]]])
    assert np.allclose(J @ u.conj() @ J.T, u) and np.allclose(J @ (1j * u).conj() @ J.T, -1j * u)
    sub = [s for k in range(6) for s in itertools.combinations(range(5), k)]; assert all((-1) ** len(s) == -((-1) ** (5 - len(s))) for s in sub)


def test_the_kinds_of_lift():
    r = subprocess.run([sys.executable, "-B", str(HERE / "kinds_of_lift.py")], capture_output=True, text=True, timeout=300); assert r.returncode == 0 and r.stdout == kept("kinds_of_lift_out.txt")
    assert "swap twice = -1: runs with a hand, up to seven adds, odd and even size: ('0 of 85', '0 of 42')" in r.stdout and "the half turn (L R^-1 L)^2 is [-1]" in r.stdout and "[0.25, 0.75] of a turn" in r.stdout


def test_the_plate_is_what_its_script_draws():
    r = subprocess.run([sys.executable, "-B", str(HERE / "plate_quarter.py")], capture_output=True, text=True, timeout=120); assert r.returncode == 0 and r.stdout == (HERE.parent / "figures" / "the-quarter.svg").read_text(encoding="utf-8")


def test_the_two_readings_of_the_five_and_the_matters_side():
    import pathlib, subprocess, sys
    d = pathlib.Path(__file__).resolve().parent; r = subprocess.run([sys.executable, "-B", str(d / "both_readings.py")], capture_output=True, text=True, timeout=600); assert r.returncode == 0, r.stderr[-500:]; k = (d / "both_readings_out.txt").read_text(encoding="utf-8")
    assert "V V = 1: True" in r.stdout and "commutes with all three: True" in r.stdout and r.stdout.splitlines()[1:] == k.splitlines()[1:] and "k from -59 to 59" in k and "('1/4', '1/4', '1/4', '1/4', '1/4', '1/4'), ('3/4', '3/4', '3/4', '3/4', '3/4', '3/4')]" in k
