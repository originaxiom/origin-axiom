"""B2025's lock (seconds): the expectations' seven prefix hashes (six before filing, one after); the committed census and criterion tables; no
disagreement in the left-out run; and B2004's reduction rechecked on two 72-point orbits."""
import ast, hashlib, pathlib, re, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent


def test_prefix_hashes():
    s = (HERE / "EXPECTATIONS.md").read_bytes()
    for n, h in ((911, "1a04de2b6f5efb12"), (2196, "5c05d90ccfbcaf38"), (3543, "e0ce3fa66b069c4a"),
                 (4707, "903c6574d3404968"), (5953, "7c8530d1bfd36cb9"), (7350, "c1bb53bc809910ce"),
                 (9714, "ce4abeb2ebc1c16a")):
        assert hashlib.sha256(s[:n]).hexdigest().startswith(h), n
        assert s[n:n + 4] == b"\n## ", n


def test_census_tables():
    for name, cats in (("census81_run.txt", {"a": 6, "a'": 12}), ("census243_run.txt", {"a": 6, "a'": 54, "a' (num)": 27})):
        t = (HERE / name).read_text()
        got = ast.literal_eval(re.search(r"categories: (\{.*?\})  \[", t).group(1))
        assert {k: v for k, v in got.items() if k.startswith("a")} == cats, (name, got)
    t = (HERE / "law_census_run.txt").read_text()
    assert "('a', 'fits, index 3'): 6" in t and "(\"a'\", 'fits, index 1'): 12" in t
    assert t.count("('a'") == 2 and t.count("(\"a'\"") == 2


def test_leftout_agrees():
    t = (HERE / "leftout243_run.txt").read_text()
    assert "DISAGREES" not in t
    assert "the Markoff orbit of (3, 3, 3)), leaf 0, image 3, C fixes 3, |G|, |H| = (52488, 52488) -> predicted a, found a" in t


def test_b2004_reduction_on_two_sisters():
    sys.path.insert(0, str(next(HERE.parents[2].glob("frontier/B2011_*/verification"))))
    from sectors_exact import leaf
    for v in ((3, 3, 3), (3, 3, 15)):
        pts, moves, C = leaf(27, v); idx = {p: i for i, p in enumerate(pts)}; n = len(pts)
        P = lambda f: np.array([[1.0 if idx[f(p)] == i else 0.0 for p in pts] for i in range(n)])
        WL = P(moves[0]) + P(moves[2]) + P(moves[4]); W = WL + WL.T
        ev, V = np.linalg.eig(P(C).astype(complex))
        B1 = np.linalg.qr(V[:, np.abs(ev - np.exp(2j * np.pi / 3)) < 1e-8])[0]
        A1 = B1.conj().T @ (1j * (WL - WL.T)) @ B1; W1 = B1.conj().T @ W @ B1
        assert np.abs(A1 + np.sqrt(3) * W1).max() < 1e-12


def test_exceptions_on_the_a_orbits():
    t = (HERE / "exceptions_run.txt").read_text()
    a = [l for l in t.splitlines() if " X1 (a) " in l]
    assert len(a) == 8
    six = "[(1, 0, 1, 0), (1, 0, 1, 0), (1, 1, 0, 1), (1, 1, 0, 1), (2, 0, 1, 0), (2, 1, 0, 1)]; weighted count 3"
    assert all(six in l and "|S| = 3;" in l for l in a)
    x2 = [l for l in t.splitlines() if " X2 " in l]
    assert x2 and all("(2, 0, 2, 1)" in l and "(3, 0, 3, 1)" in l for l in x2)
