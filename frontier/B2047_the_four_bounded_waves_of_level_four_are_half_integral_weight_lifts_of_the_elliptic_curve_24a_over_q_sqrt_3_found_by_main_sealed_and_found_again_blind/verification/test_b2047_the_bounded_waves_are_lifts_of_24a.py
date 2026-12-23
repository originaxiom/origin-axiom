"""B2047's checks, read from its committed outputs (seconds; the PARI and solver runs are the scripts beside this file).

Each check can fail: the seal against the published text, the identities against their stated precision, the curve scan
against the one twist class it leaves."""
import glob
import hashlib
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SEAL = "370dca01af5a7f67fd7df3bf6f4ca2cf884f62577d977be294430ea21b1a9179"


def out(name):
    return open(os.path.join(HERE, name), encoding="utf-8").read()


def nums(pattern, text):
    return [float(x) for x in re.findall(pattern, text)]


def test_the_published_answer_is_the_one_sealed_before_the_blind_card():
    held = os.path.join(HERE, "sealed", "B2045_DRAFT_HELD.md")             # byte for byte the held draft
    assert hashlib.sha256(open(held, "rb").read()).hexdigest() == SEAL


def test_the_two_value_law_on_the_doublets_waves():
    t = out("sw_exact_out.txt")
    ab = re.findall(r"N\(pi\)\s+(\d+) .*=> A ([-+]?\d+\.\d+) B ([-+]?\d+\.\d+)", t)
    assert ab, "no fitted (A, B) lines"
    for n, a, b in ab:
        assert abs(abs(float(b)) - 1) < 2e-3 or abs(float(b)) < 2e-3, (n, b)       # B = +-1, or 0 on the control
    seen = {(int(n), round(abs(float(a)))) for n, a, b in ab if abs(abs(float(b)) - 1) < 2e-3}
    assert {(7, 0), (13, 2), (19, 4)} <= seen, seen


def test_only_the_twist_class_of_24a_matches_among_the_rational_newforms():
    t = out("which_curve_out.txt")
    assert sorted({int(n) for n in re.findall(r"MATCH  N=(\d+)", t)}) == [24, 48, 72, 144, 192, 576]
    assert "a2..a31: [0, -1, -2, 0, 4, -2, 2, -4, -8, 6, 8]" in t                  # 24a's own a_p
    assert "levels scanned: 35" in t


def test_waldspurger_over_q_squares_in_the_ratio_64_and_zeros_where_l_vanishes():
    t = out("wald_L_out.txt").split("twist class d = -1")[0]           # the class of 24a itself, d = 1
    assert "twist class d = 1" in t
    v = dict((int(m), float(x)) for m, x in re.findall(r"m=\s*(-?\d+) .*\|m\|LL=([0-9.]+)", t))
    assert abs(v[-11] / v[1] - 64) < 1e-6
    assert v[-23] == 0 and v[-35] == 0


def test_the_central_values_at_primes_and_the_tate_shafarevich_group_of_order_9():
    t = out("sha127_out.txt")
    base = 4.1977371588
    vals = dict((int(p), max(float(a), float(b))) for p, a, b in
                re.findall(r"p =\s*(\d+) .*= ([0-9.]+) .*= ([0-9.]+)", t))
    for p in (7, 19, 31, 43):
        assert abs(vals[p] - base) < 1e-9, p
    for p, k in ((13, 2), (37, 4), (127, 9)):
        assert abs(vals[p] / base - k) < 1e-9, (p, vals[p] / base)


def test_the_true_norm_is_an_integer_and_72_at_127():
    t = out("truenorm_out.txt")
    assert re.search(r"127: true 72\.000", t)
    for x in nums(r": true ([0-9.]+)", t):
        assert abs(x - round(x)) < 2e-3, x


def test_the_triplets_ratios_are_one_and_eight_thirds():
    t = out("wald_true_out.txt")
    r = nums(r"\b([0-9]\.[0-9]{4})\b", t)
    assert r and all(min(abs(x - 1), abs(x - 8 / 3)) < 2e-3 for x in r), sorted(set(round(x, 4) for x in r))


def test_two_models_one_isogeny_class_one_l_function():
    t = out("curvelabel_out.txt")
    assert t.count("N = 24") == 2 and "same a_p up to 100: 1" in t
    assert "j = 35152/9" in t and "j = 2048/3" in t
    assert re.search(r"L\(E/K, 1\) = .* = 0\.524717144850104879", t)


def test_the_symmetric_square_against_the_period_lattice():
    assert re.search(r"L\(Sym2,2\)/\(pi \* area\) = 0\.0833333333333333333", out("sym2_out.txt"))
