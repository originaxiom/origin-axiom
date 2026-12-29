"""The stale OPEN verdicts, fourth part (P-334, 2026-12-27): four labelled by what they established, fourteen that stay OPEN with the reason; and the ball on B4's billiard."""
import json
import math
import pathlib

import mpmath as mp

ROOT = pathlib.Path(__file__).resolve().parents[1]
HEAD, STAY = "## The label of this arc, 2026-12-27 (P-334; the rule for mixed arcs in docs/PRACTICES.md)", "## Why this arc stays OPEN, 2026-12-27 (P-334)"
# arc: (the verdict from this day, the page with the sentence on which it rests, the sentence)
TABLE = {
    'B4': ('PROVED', 'B4', 'genesis probe; every caveat load-bearing'),
    'B49': ('PROVED', 'B49', 'chi(t)=t^4-A t^3+C t^2+A t+1'),
    'B1208': ('PROVED', 'B1208', 'Seven results arrived from three seats'),
    'B477': ('NEGATIVE', 'B477', 'fertility'),
}
STAYS = ['B1028', 'B105', 'B1060', 'B1099', 'B115', 'B165', 'B232', 'B278', 'B297', 'B491', 'B768', 'B841', 'B86', 'B958']
arc = lambda a: next((ROOT / "frontier").glob(a + "_*"))
verdict = lambda a: json.loads((arc(a) / "arc_verdict.json").read_text(encoding="utf-8"))
page = lambda a: (arc(a) / "FINDINGS.md").read_text(encoding="utf-8")


def test_each_label_carries_both_halves_and_rests_on_a_sentence():
    for a, (v, by, q) in TABLE.items():
        assert q in page(by).split(HEAD)[0], (a, by); d, mine = verdict(a), page(a).split(HEAD); assert d["verdict"] == v and len(mine) == 2, a
        for s in (d["claim_one_line"].split("[LABELLED ANEW 2026-12-27")[1], mine[1]): assert s.count("ESTABLISHED:") == 1 and s.count("UNSETTLED:") == 1, a


def test_each_that_stays_open_says_why():
    for a in STAYS: assert verdict(a)["verdict"] == "OPEN" and "OPEN-BY-DESIGN(" in page(a).split(STAY)[1], a


def _fold(z, w):
    """into the triangle 0 <= x <= 1/2, |z| >= 1, by its three mirrors; w is the direction"""
    while True:
        if mp.re(z) < 0: z, w = -mp.conj(z), -mp.conj(w)
        elif mp.re(z) > mp.mpf(1) / 2: z, w = 1 - mp.conj(z), -mp.conj(w)
        elif abs(z) < 1: z, w = 1 / mp.conj(z), -mp.conj(w) / mp.conj(z) ** 2
        else: return z, w / mp.im(z)


def _returns(M):
    """at which quarters of the length of M the ball on the axis of M is back, in place and direction"""
    a, b, c, d = M; t = a + d; root = mp.sqrt(t * t - 4); hi, lo = ((a - d) + root) / (2 * c), ((a - d) - root) / (2 * c); length = 2 * mp.log((t + root) / 2)
    mid, r = (hi + lo) / 2, (hi - lo) / 2
    at = lambda s: _fold(mid + r * mp.tanh(s) + 1j * r / mp.cosh(s), r / mp.cosh(s) ** 2 - 1j * r * mp.sinh(s) / mp.cosh(s) ** 2)
    z0, w0 = at(mp.mpf("0.0137")); return length, [k for k in (1, 2, 3, 4) if sum(abs(x - y) for x, y in zip(at(mp.mpf("0.0137") + length * k / 4), (z0, w0))) < mp.mpf(10) ** -20]


def test_the_shortest_orbit_of_the_billiard_is_the_golden_step():
    with mp.workdps(40):
        phi = (1 + mp.sqrt(5)) / 2
        length, back = _returns((2, 1, 1, 1)); assert abs(length - 4 * mp.log(phi)) < mp.mpf(10) ** -30 and back == [2, 4]      # after a half already
        assert _returns((3, 2, 1, 1))[1] == [4]                                                                                  # trace 4: only after the whole, so that the test can say no
        assert abs(2 * mp.asinh(mp.mpf(1) / 2) - 2 * mp.log(phi)) < mp.mpf(10) ** -30                                            # determinant - 1, trace 1: nothing is shorter


def test_the_share_of_the_figure_eights_orbit():
    from collections import Counter
    canon, found = (lambda u: min(u[i:] + u[:i] for i in range(len(u)))), {}
    def go(m, w):
        a, b, c, d = m
        for x, n in (("L", (a, a + b, c, c + d)), ("R", (a + b, b, c + d, d))):
            v = w + x
            if (n[0] + n[3] <= 17 if "L" in v and "R" in v else len(v) < 17) and len(v) < 18:
                if len(set(v)) == 2 and canon(v) == v <= canon(v[::-1]) and len({v[i:] + v[:i] for i in range(len(v))}) == len(v): found[v] = n[0] + n[3]
                go(n, v)
    go((1, 0, 0, 1), ""); f = lambda t: math.exp(-2 * math.acosh(t / 2)) / math.sqrt(t * t - 4); c = Counter(found.values())
    share = lambda keep: f(3) / sum(f(t) for w, t in found.items() if keep(w)); assert c[3] == 1 and c[4] == 2
    assert abs(share(lambda w: True) - .368) < .001 and abs(share(lambda w: len(w) <= 10) - .378) < .001                        # with the long words, and as the page had it


def test_the_splitting_criterion_of_b49_and_the_count_of_b477():
    for a in range(-6, 7):
        for b in range(-6, 7):
            A, C = a + b, a * b - 2; assert A * A - 4 * (C + 2) == (a - b) ** 2 and (A + abs(a - b)) % 2 == 0                 # (t^2 - a t - 1)(t^2 - b t - 1)
    assert "| s776 (chain control) | 8 | 0, 4, 6" in page("B477") and 3 not in {2 ** k for k in range(4)}
