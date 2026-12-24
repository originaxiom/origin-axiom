"""B2051's checks, recomputed where that is quick: the linking formula on the small bundles against the tensor products (a
formula without the angles' sign is refused), the balance on U, 1 x 19 in SU(4), the E-groups' table with a positive and a
planted negative control, the classical theorem on a few cases with a planted one-handed combination; the long runs by output."""
import importlib.util
import itertools
import pathlib
import re

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent


def load(name):
    s = importlib.util.spec_from_file_location("b2051_" + name, HERE / (name + ".py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m


cl, gt, cc, su4 = load("cusp_link"), load("gauge_test"), load("classical_check"), load("wave_in_su4")


def bundles(maxrank):
    z, out = np.load(HERE / "all24.npz"), {}
    for k in z.files:
        if z[k].shape[1] > maxrank:
            continue
        a, b = (z[k][i].astype(complex) for i in (0, 1)); X, null, _, res = cl.lift(a, b)
        if null < 1e-6 and res < 1e-6:
            out[k] = (a, b, X, cl.cusp(a, b, X))
    one = np.eye(1, dtype=complex)
    out["trivial"] = (one, one, one, cl.cusp(one, one, one))
    return out


def test_the_linking_formula_and_a_planted_fault():
    D = bundles(4); assert len(D) == 9
    wrong = 0
    for i, j in itertools.product(D, D):
        L, w = cl.link(D[i][3], D[j][3]); S, dw = cl.direct(*D[i][:3], *D[j][:3])
        assert w == dw
        if w:
            continue
        assert L == S
        flat = sum(s * t for _, s in D[i][3]["W"] for _, t in D[j][3]["U"])          # planted: the second term left out
        wrong += flat != S
    assert wrong > 0


def test_the_signs_cancel_on_u_and_the_24_are_there():
    t = (HERE / "cusp_table_out.txt").read_text()
    assert len(re.findall(r"U balanced at every angle: yes", t)) == 24 and "24 of 24" in t and "NO" not in t


def test_the_second_symmetry_balances_u():
    rs = load("r_symmetry")
    for k, (a, b, X, d) in bundles(4).items():
        l = cl.word((a, b), "BabAAbaB")
        V, _ = rs.r_lift(a, b, l); c = np.trace(V @ X @ np.linalg.inv(np.linalg.inv(l) @ X @ V)).real / len(a)
        assert abs(c - (1 if k == "trivial" else -1)) < 1e-5                          # the trivial bundle: c = +1, U not balanced
        assert (sum(s for _, s in d["U"]) == 0) == (k != "trivial")
    assert "all with c = -1 and the two lifts anticommuting on U: yes" in (HERE / "r_symmetry_out.txt").read_text()


def test_the_long_runs():
    t = (HERE / "cusp_link_out.txt").read_text()
    assert "529 pairs: 165 with a wall (counted alike by both: yes), 0 mismatches" in t and "disagree" not in t
    for name in ("small", "self"):
        m = re.search(r"(\d+) ordered pairs with 3\|163: walls counted alike on (\d+); S alike on (\d+) of the (\d+)", (HERE / ("rank60_%s_out.txt" % name)).read_text())
        assert m and m.group(1) == m.group(2) and m.group(3) == m.group(4)


def test_the_rank_4_wave_sits_in_su4_and_the_lift_removes_the_invariant():
    a, b, X, d = bundles(4)["1|19"]; B6 = su4.basis(-1); f = lambda g: B6.T @ np.kron(g, g) @ B6
    assert max(abs(np.linalg.det(m) - 1) for m in (a, b, X, -X)) < 1e-6 and abs(cl.S_of(d)) == 2
    assert su4.invariants([f(a), f(b)]) == 1 and su4.invariants([f(a), f(b), f(X)]) == 0 and su4.invariants([a, b, X]) == 0


def rank4(t, r):
    """(what is left, the size of the 4's partner, chiral, consistent) for one standard SU(4)"""
    R = gt.roots(t, r); a1 = R[0]; ip = lambda x, y: 2 * x @ y / (a1 @ a1)
    a2 = next(x for x in R if abs(ip(x, a1) + 1) < 1e-9); a3 = next(x for x in R if abs(ip(x, a2) + 1) < 1e-9 and abs(ip(x, a1)) < 1e-9)
    l = np.stack([gt.lab(R, a) for a in (a1, a2, a3)], 1); P = gt.proj(R, [a1, a2, a3]); four = P[(l == (1, 0, 0)).all(1)]
    return (gt.name(P[(l == 0).all(1)], r - 3), len(four)) + gt.verdict(list(four))[:2]


def test_only_e8_passes_among_the_e_groups():
    assert rank4("E", 8) == ("D5", 16, True, True)
    assert rank4("E", 7) == ("A3+A1", 8, True, False) and rank4("E", 6) == ("A1+A1+U(1)^1", 4, True, False)
    e = np.eye(5) - 0.2                                                               # SU(5): 5-bar + 10 passes, 10 alone does not
    ten = [e[i] + e[j] for i in range(5) for j in range(i + 1, 5)]
    assert gt.verdict(ten + [-x for x in e])[:2] == (True, True) and gt.verdict(ten)[:2] == (True, False)
    out = (HERE / "gauge_test_out.txt").read_text()
    assert "PASSED: [('E8', 'D5', 16)]" in out and "PASSED: [('E8', 'D5', 'D5')]" in out and out.rstrip().endswith("PASSED: []")


def test_the_classical_theorem_on_a_few_cases():
    for kind, ns, ms in (("SU", (1, 3), ()), ("SO", (2, 3), (1, 1)), ("SO", (1,), (2, 3)), ("Sp", (2, 2), (2,))):
        D, C = cc.components(kind, ns, ms); tr = np.array([2.0] + [3.0] * 3) if kind == "SU" else None
        _, sv, vh = np.linalg.svd(np.array([cc.anomaly(w, D, tr) for _, w in C]).T); r = int((sv > 1e-8 * max(1, sv[0])).sum())
        assert all(cc.vectorlike(v, C) for v in vh[r:])
        assert not cc.vectorlike(np.eye(len(C))[0], C)                                # planted: one net hand alone is one-handed
    assert "948 choices" in (HERE / "classical_check_out.txt").read_text() and "counterexamples 0" in (HERE / "classical_check_out.txt").read_text()
