"""B2147: the near neighbourhood of the sheet from the metric, with a plant; the way back; the source law; the page."""
import math, pathlib, subprocess, sys
import sympy as sp
HERE = pathlib.Path(__file__).resolve().parent; PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")


def run(*a): return subprocess.run([sys.executable, "-B", "near_the_sheet.py", *a], cwd=HERE, capture_output=True, text=True, timeout=300)


def test_the_near_neighbourhood_and_its_plant():
    o = run(); assert o.returncode == 0 and o.stdout.split() == (HERE / "near_the_sheet_out.txt").read_text(encoding="utf-8").split()
    assert "Ricci along the history: {2}  out of it: {3}  mixed all nothing: True" in o.stdout and run("plus").returncode != 0


def test_the_way_back_must_be_slow():
    """a factor e^(2u) over flat space, u' = -p, p = r^b: the least of Ricci over p/r, from the law for a changed scale, against the seat's three numbers"""
    for N, q in ((13, 10), (27, 24)):
        for b in (sp.Rational(-1, 2), sp.Integer(-1), sp.Integer(1)):
            u1, u2 = -1, -b                                        # at r = 1, first order in u: Ric = -(N-2) Hess u - (Lap u) g
            lap = u2 + (q - 1)*u1; got = (-(N - 2)*u2 - lap, -(N - 2)*u1 - lap, -lap)
            assert got == (q - 1 + (N - 1)*b, q - 1 + b + N - 2, q - 1 + b)
        assert q - 1 - (N - 1) < 0 < q - 1 - sp.Rational(1, 2)*(N - 1)


def test_a_ball_shaped_history_cannot_do_without_the_twist():
    """without the twist a field that is the same everywhere lowers the area: the second order is -3 V^2"""
    s, v = sp.symbols('s v'); assert sp.diff((1 - s**2*v**2)**sp.Rational(3, 2), s, 2).subs(s, 0) == -3*v**2


def test_the_page():
    for w in ("The physical seat's", "made to measure", "What it does not say", "it hears nothing of a history", "0 of 19"): assert w in PAGE, w


def test_every_sheet_can_be_paid_for():
    """sources at the sheet with own curvings a, b, d and planes one way out bent by c, from the metric: along a + b + q c and so on, across 3 c; and whatever a, b, d, a large c does"""
    q = 2; x = sp.symbols('x1:4'); y = sp.symbols('y1:3'); X = list(x) + list(y); a, b, d, c = sp.symbols('a b d c'); n = 5
    w = 1 - c*sum(v*v for v in y)                                              # near a place, to second order: a metric with sectional curvings a (12), b (13), d (23)
    g = sp.zeros(n); K = {(0, 1): a, (0, 2): b, (1, 2): d}
    for i in range(3): g[i, i] = 1
    for (i, j), k in K.items(): g[i, i] -= k*x[j]**2/3; g[j, j] -= k*x[i]**2/3; g[i, j] += k*x[i]*x[j]/3; g[j, i] = g[i, j]
    g = sp.Matrix(n, n, lambda i, j: w*g[i, j] if i < 3 and j < 3 else int(i == j)); at = {v: 0 for v in X}
    D2 = lambda i, j, k, l: sp.diff(g[i, j], X[k], X[l]).subs(at)              # first slopes are nothing there
    Rm = lambda i, j, k, l: (D2(i, l, j, k) + D2(j, k, i, l) - D2(i, k, j, l) - D2(j, l, i, k))/2
    ric = [[sp.expand(sum(Rm(m, i, m, j) for m in range(n))) for j in range(n)] for i in range(n)]
    assert [ric[i][i] for i in range(n)] == [sp.expand(e) for e in (a + b + q*c, a + d + q*c, b + d + q*c, 3*c, 3*c)] and all(ric[i][j] == 0 for i in range(n) for j in range(n) if i != j)


def test_what_a_fold_can_be_on_an_odd_history():
    """an odd closed space of three has b1 = 1 + b2; a free turn of order n across has a mirror number in it only for n = 2"""
    from math import gcd
    import sympy as sp                                                                                      # counted from the run itself: its ways round, and its closed sheets
    for t in ((1,), (2,), (1, 1, 1), (1, 1, 2, 2, 3), (3, 3, 3)):
        M = sp.eye(2)
        for n in t: M = M * sp.Matrix([[1, n], [0, 1]]) * sp.Matrix([[0, 1], [1, 0]])
        still = 2 - (M - sp.eye(2)).rank(); assert M.det() == -1; b1, b2 = 1 + still, still + (1 if M.det() == 1 else 0); assert b1 == 1 + b2
    assert [n for n in range(2, 40) if any(2*k == n for k in range(1, n) if gcd(k, n) == 1)] == [2]
