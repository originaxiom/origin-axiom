"""B1961 -- six verification debts recomputed on main: the fast scripts run live and equal their committed run files; the slow
ones (p156, p157) are read from their run files; every figure the page relies on is held here.

CHANGED 2026-12-23 (main's M136 and M137): equal as numbers, not as characters. The scripts print what the processor's
linear algebra gives: signs of zero, last digits, and each lift of w28 up to a sign. Six kernels of OpenBLAS gave none of
the record's files character for character. Words and numbers are compared apart: the words exactly, the numbers to TOL."""
import contextlib, io, pathlib, re, runpy, subprocess, sys

import numpy as np
import pytest
V = pathlib.Path(__file__).resolve().parents[1] / "frontier" / "B1961_six_verification_debts_recomputed_on_main" / "verification"
run = lambda n: (V / (n + "_run.txt")).read_text()


TOL = 1e-9
_N = r"[-+]?\d+(?:\.\d*)?(?:e[-+]?\d+)?"
# a complex number in brackets, an imaginary one, or a real one that is not part of a name (V2, S4)
NUMBER = re.compile(r"\((%s)([-+]\d+(?:\.\d*)?(?:e[-+]?\d+)?)j\)|(?<![\w.])(%s)j|(?<![\w.])(%s)(?![\w])" % (_N, _N, _N))
LIFT = re.compile(r"(?:L|R|P|-I) \[\[")                # w28's four lifts, each fixed up to a sign
SPECTRUM = "spin 3/2 char test on spectrum:"           # held by test_w28_s_spectrum_paired_by_distance


def read(line):
    """(the line's words, with # for each number; its numbers, as complex)"""
    val = lambda m: complex(float(m[1]), float(m[2])) if m[1] else complex(0, float(m[3])) if m[3] else complex(float(m[4]))
    return NUMBER.sub("#", line), np.array([val(m) for m in NUMBER.finditer(line)])


def same(a, b):
    (wa, na), (wb, nb) = read(a), read(b)
    if wa != wb or len(na) != len(nb):
        return False
    near = lambda x, y: bool((abs(x - y) <= TOL).all())
    return near(na, nb) or bool(LIFT.match(a)) and near(na, -nb)


def differ(out, record):
    """the pairs of lines that do not say the same; memory addresses and w28's spectrum line are passed over"""
    keep = lambda s: [l for l in s.splitlines() if "0x" not in l and not l.startswith(SPECTRUM)]
    a, b = keep(out), keep(record)
    return [(x, y) for x, y in zip(a, b) if not same(x, y)] + ([("%d lines" % len(a), "%d lines" % len(b))] if len(a) != len(b) else [])


@pytest.mark.parametrize("n", ["w27", "w28", "w30", "w47", "p155"])
def test_fast_scripts_live(n):
    # it read: assert strip(out) == strip(run(n)), n    (strip: the lines without "0x"; all five in one test)
    r = subprocess.run([sys.executable, "-B", str(V / (n + ".py"))], capture_output=True, text=True, cwd=V)
    assert r.returncode == 0, r.stderr[-500:]
    assert differ(r.stdout, run(n)) == []


def test_the_comparison_still_sees_a_changed_figure_or_word():
    rec = run("w28")
    assert same("L [[1j, -0j], [0j, (0.7071-0.7071j)]]", "L [[-1j, 0j], [-0j, (-0.7071+0.7071j)]]")       # one sign for all
    assert not same("L [[1j, -0j], [0j, (0.7071-0.7071j)]]", "L [[-1j, 0j], [-0j, (0.7071-0.7071j)]]")    # not one each
    assert not same("det: (1+0j)", "det: (-1+0j)")                                       # and for a lift alone
    assert same("T law rel err 1.8083585356757453e-15", "T law rel err 1.7648000510658722e-15")
    assert not same("T law rel err 1.8e-15", "T law rel err 1.8e-5")
    for a, b in (("order 48", "order 49"), ("dims [2, 4]", "dims [4, 2]"), ("all 48: True", "all 48: False"), ("0.5", "0.5001"),
                 ("V2 7", "V4 7"), ("(1+2j)", "(1-2j)"), ("a 1 2", "a 1")):
        assert same(a, a) and not same(a, b), (a, b)
    assert differ(rec, rec) == [] and differ(rec + "one more\n", rec) and differ(rec.replace("order 48", "order 47", 1), rec)
    assert sum(1 for l in rec.splitlines() if l.startswith(SPECTRUM)) == 1 and sum(1 for l in rec.splitlines() if LIFT.match(l)) == 4


def test_w28_s_spectrum_paired_by_distance():
    """w28's line "spin 3/2 char test on spectrum ... for all:" reads False in the record, and True on some machines. It sorts
    rounded angles, and an eigenvalue -1 has the angle pi or -pi by its rounding error. Paired by distance, the eigenvalues
    of each of the 48 six by six matrices are {l, l*, l, l*, l^3, l*^3}, l an eigenvalue of its two by two one."""
    with contextlib.redirect_stdout(io.StringIO()):
        G = runpy.run_path(str(V / "w28.py"))["G"]
    assert len(G) == 48 and all(A.shape == (6, 6) and a.shape == (2, 2) for A, a in G)
    for A, a in G:
        l = np.linalg.eigvals(a)[0]
        got = list(np.linalg.eigvals(A))
        for want in (l, l.conjugate(), l, l.conjugate(), l ** 3, (l ** 3).conjugate()):
            i = min(range(len(got)), key=lambda k: abs(got[k] - want))
            assert abs(got.pop(i) - want) < TOL


def test_the_figures():
    assert "three 27s: doublets 18 SU3^3 0 SU3^2Y 0 SU2^2Y 0 Y^3 0 grav 0" in run("w27")
    assert "dim{A in flavour algebra: A V ⊂ V}: V2 7 V4 7 (1 = scalars)" in run("w28")
    assert "|PSL(2,Z/4)| from L,R: 24" in run("w28") and "V2 char == tr g (spin 1/2) all 48: True" in run("w28")
    assert "order 72 mod scalars 24 commutant 2" in run("w30") and "order 648 mod scalars 216 commutant 1" in run("w30")
    assert "allowed j (Z-phase = j=0 phase): [0, 4, 8, 12, 16, 20] count 6" in run("w47") and "all exponents at allowed j odd multiples of 1/24: True" in run("w47")
    assert "4: np.float64(1.0)" in run("w47") and "20: np.float64(0.0)" in run("w47")
    assert "carry on some kernel 17 none 25" in run("p155") and "carry on EVERY kernel 12" in run("p155") and "carry on some not all (kernel-dependent): 5" in run("p155")
    assert "threads 42 carry on some reliable kernel 16" in run("p155")
    assert "order 192 commutant dim 1" in run("p156") and "(1, (6,), True, 1) 32" in run("p156")
    assert "TM2col" in run("p157") and "TM1col" in run("p157")
    f = (V.parent / "FINDINGS.md").read_text()
    assert "U(1) × U(2)" in f and "+1 at j = 4 only" in f and "32 of 64 sign choices" in f
