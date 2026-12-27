"""The stale OPEN verdicts, second part (P-334, 2026-12-27): arcs that settled something and said OPEN are labelled by what they established, by the rule for mixed arcs in docs/PRACTICES.md."""
import json
import pathlib
import subprocess

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
HEAD = "## The label of this arc, 2026-12-27 (P-334; the rule for mixed arcs in docs/PRACTICES.md)"
# arc: (the page with the sentence on which the label rests, the sentence)
TABLE = {
    'B707': ('B708', 'The program IS arithmetic Chern'),
    'B758': ('B758', '18'),
    'B834': ('B834', 'a replicated unanimous one across independent'),
    'B835': ('B835', 'They sort into three kinds'),
    'B836': ('B836', 'backlog is **zero**'),
    'B842': ('B842', '0.8732'),
    'B1168': ('B1227', '`2·I(M) = 0` in `A`.'),
    'B1207': ('B1207', 'The discharge holds.'),
    'B1210': ('B1210', 'it did not.'),
    'B1213': ('B1213', '919'),
    'B1240': ('B1240', 'the full transitive closure is vendored into the five arcs'),
    'B1': ('B1', 'the gluing identity S_A'),
    'B3': ('B3', 'zero-deficit Regge edge equations'),
    'B6': ('B6', 'is exactly'),
    'B7': ('B7', 'the potential is forced, the dynamics is not.'),
    'B23': ('B23', 'The only nonlinear term is `2uw`.'),
    'B29': ('B29', 'The hierarchy and normalization are exact and useful.'),
    'B837': ('B837', 'It has three loose ends, now named.'),
}
arc = lambda a: next((ROOT / "frontier").glob(a + "_*"))
verdict = lambda a: json.loads((arc(a) / "arc_verdict.json").read_text(encoding="utf-8"))
page = lambda a: (arc(a) / "FINDINGS.md").read_text(encoding="utf-8")


def test_the_rule_is_the_records_own():
    s = (ROOT / "docs" / "PRACTICES.md").read_text(encoding="utf-8")
    assert "**Label a mixed arc by what it ESTABLISHED, and carry the unsettled half in the claim line**" in s


def test_each_label_carries_both_halves_and_rests_on_a_sentence():
    for a, (by, q) in TABLE.items():
        assert q in page(by).split(HEAD)[0], (a, by)
        d, mine = verdict(a), page(a).split(HEAD); assert d["verdict"] == "PROVED" and len(mine) == 2, a
        for s in (d["claim_one_line"], mine[1]): assert s.count("ESTABLISHED:") == 1 and s.count("UNSETTLED:") == 1, a


def test_what_could_not_be_checked_again_stays_open():
    """B841's 167 judgements never came to main, so its count cannot be made again"""
    assert verdict("B841")["verdict"] == "OPEN"


def test_an_odd_datum_can_be_the_objects_own():
    """m003, m135 and m207 are their own mirror images and have Chern-Simons 1/4: an odd datum is its own negative there, and need not be nought"""
    snappy = pytest.importorskip("snappy")
    for name, cs in (("m004", 0), ("m003", .25), ("m135", .25), ("m207", .25)):
        M = snappy.Manifold(name); v = float(M.chern_simons())
        assert M.symmetry_group().is_amphicheiral() and abs((v - cs + .25) % .5 - .25) < 1e-9 and abs((2 * v + .25) % .5 - .25) < 1e-9, (name, v)
    M = snappy.Manifold("m015"); assert not M.symmetry_group().is_amphicheiral()                                       # and the control: a space that is not
    v = float(M.chern_simons()); assert abs((2 * v + .25) % .5 - .25) > 1e-3


def test_the_front_of_b7_runs_from_the_unstable_state():
    np = pytest.importorskip("numpy"); s5 = 5 ** .5; phi = (1 + s5) / 2; f = lambda u: 1 + u - u * u
    assert f(0) == 1 and abs(f(-1 / phi)) < 1e-12 and abs(1 + 2 / phi - s5) < 1e-12                                       # 0 does not rest; - 1/phi does, and its rate is root 5
    dx, dt, x = .1, .002, np.arange(2600) * .1; u = np.where(x < 5, phi, -1 / phi); at = {}
    for i in range(1, 30001):
        lap = np.empty_like(u); lap[1:-1] = u[2:] - 2 * u[1:-1] + u[:-2]; lap[0] = 2 * (u[1] - u[0]); lap[-1] = 2 * (u[-2] - u[-1]); u = u + dt * (f(u) + lap / dx ** 2)
        if i % 500 == 0 and i >= 12500: at[i * dt] = x[np.nonzero(u < .5)[0][0]]
    t = np.array(list(at)); c = np.polyfit(t, np.array(list(at.values())) + 1.5 / s5 ** .5 * np.log(t), 1)[0]              # a pulled front lags by (3/2) log t over the root of its rate
    assert abs(c - 2 * s5 ** .5) < .03 and c > 2.9


def test_the_ratio_of_b1_hangs_on_the_basis():
    from fractions import Fraction as F
    def parts(g):
        p, q, r, s = g; a, b, c, d = 2 * p + q, p + q, 2 * r + s, r + s; a, b, c, d = a * s - b * r, -a * q + b * p, c * s - d * r, -c * q + d * p
        assert a + d == 3 and a * d - b * c == 1; return F(b + c, a - d), F(b - c, 2)
    assert parts((1, 0, 0, 1)) == (2, 0) and parts((1, 1, 0, 1))[0] not in (2, -2) and parts((1, 1, 0, 1))[1] != 0


def test_the_runner_of_b1168_can_fail(tmp_path):
    pytest.importorskip("snappy")
    s = (arc("B1168") / "verification" / "reproduce.sh").read_text(encoding="utf-8")
    for name, change, good in (("a", lambda x: x, True), ("b", lambda x: x.replace("Mm=snappy.Manifold('m004')", "Mm=snappy.Manifold('m015')"), False)):
        d = tmp_path / name; d.mkdir(); (d / "reproduce.sh").write_text(change(s), encoding="utf-8")
        r = subprocess.run(["bash", str(d / "reproduce.sh")], capture_output=True, text=True, timeout=300); assert (r.returncode == 0) == good == r.stdout.rstrip().endswith("REPRODUCES"), (name, r.stdout[-200:], r.stderr[-300:])
