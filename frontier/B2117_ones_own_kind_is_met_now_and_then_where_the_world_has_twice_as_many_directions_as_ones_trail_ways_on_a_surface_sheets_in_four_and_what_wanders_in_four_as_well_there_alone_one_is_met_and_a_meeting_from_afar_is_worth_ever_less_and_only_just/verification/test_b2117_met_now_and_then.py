"""B2117's lock: the exact counts again, against closed forms and a small run by another way; the kept counts of worth.c say what the page says; the sealed page is the sealed page."""
import hashlib, math, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); PAGE = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
import how_often as H


def test_how_often_and_the_four():
    ns = (64, 256, 1024); r = {d: H.meetings(d, ns) for d in (2, 3, 4, 5)}
    assert abs(r[2][2] / r[2][1] - 4) < 0.02 and abs(r[3][2] / r[3][1] - 2) < 0.06 and abs(r[4][2] - r[4][1] - 4 / math.pi**2 * math.log(4)) < 1e-3 and r[5][2] - r[5][1] < 0.04
    for x in ("28.7 | 113.6 | 452.7", "5.62 | 11.80 | 24.17", "**1.740** | **2.300** | **2.862**"): assert x in PAGE
    p = H.back(2, 40); assert all(abs(p[k] - (math.comb(2 * k, k) / 4**k)**2) < 1e-12 for k in range(21))          # two directions: known in closed form


def test_the_worth_of_a_meeting():
    T = H.worth(); one = {j: [T[4][n][0] / T[4][n][1][j][0] for n in sorted(T[4])] for j in range(4)}
    assert all(0.75 < b - a < 1.15 for g in one.values() for a, b in zip(g, g[1:]))                                   # four: the same step for every price
    last = [x for x, _ in T[3][4096][1]]; first = [x for x, _ in T[3][64][1]]; assert last[0] / last[3] > 0.78 > 0.42 > first[0] / first[3]          # three: the prices become one
    assert all(1.6 < T[5][a][1][j][0] / T[5][b][1][j][0] < 2.6 for j in range(4) for a, b in ((64, 256), (256, 1024), (1024, 4096)))          # five: half at each fourfold


def test_a_small_run_by_another_way():
    """sorting instead of a table of places, other chances; four and three directions, 64 steps"""
    rng = np.random.default_rng(5); T = H.worth()
    for d, pairs in ((4, 24000), (3, 8000)):
        n = 64; w = np.zeros(4); m = 0.0; K = np.array([0.1, 0.5, 2.0, 1e9])
        def walk(size, steps): a = rng.integers(0, d, (size, steps)); s = rng.choice([-1, 1], (size, steps)); x = np.zeros((size, steps + 1, d), int); [np.add.at(x[:, 1:, j], np.where(a == j), s[a == j]) for j in range(d)]; return np.cumsum(x, 1)
        code = (np.int64(1000)**np.arange(d)); X = walk(pairs, n) @ code; away = walk(pairs, n)[:, -1] @ code; Y = walk(pairs, n) @ code + away[:, None]
        for x, y in zip(X, Y): u, c = np.unique(x, return_counts=True); k = np.searchsorted(u, y).clip(max=len(u) - 1); M = float((c[k] * (u[k] == y)).sum()); m += M; w += 1 - np.exp(-K * M) if M else 0
        for j in range(4): v, e = T[d][64][1][j]; assert abs(w[j] / pairs - v) < 4.5 * math.hypot(e, math.sqrt(max(v * (1 - v), 0) / pairs)), (d, j, w[j] / pairs, v)
        assert abs(m / pairs - T[d][64][0]) < 0.06 * T[d][64][0] + 0.02


def test_the_seal_and_what_is_not_said():
    assert hashlib.sha256((HERE / "sealed/WHAT_MEETS_WHAT.md").read_bytes()).hexdigest() == "8594202c29c6520ba6c66845100ce931a98f727fca57b0a168a56417fc4814f9"
    assert "**It is no reason for four**" in PAGE and "0 of 19" in PAGE and "That is not so." in PAGE


def test_three_at_once():
    """sm2's point: for three that have to meet at once the edge is at three directions; exact counts, main's own"""
    L = [l for l in (HERE / "three_meet_out.txt").read_text(encoding="utf-8").splitlines()]; more = {tuple(int(x) for x in l.split(":")[0].replace(" ways at once,", "").replace(" directions", "").split()): [float(x) for x in l.split("more by")[1].split()] for l in L}
    grow = lambda k: more[k][2] / more[k][1]; assert 1.0 < grow((2, 4)) < 1.05 and 1.0 < grow((3, 3)) < 1.2 and grow((2, 3)) > 1.9 and grow((3, 2)) > 3.5 and grow((2, 5)) < 0.6 and grow((3, 4)) < 0.8
