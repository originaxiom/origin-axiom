"""2026-12-01 (main's M107, from sm2's Q0068; the framework's thin path; register row P-885): two more differences M105's
residual-bound comparison accepts, each disclosed in the correction's reason.

(a) A number the sealed script tests against a tolerance, printed to that tolerance's precision (Q0068's top eigenvalue,
    "%.12f" in the sealed script, which tests it against lo - 1e-9, printed to 9 decimals): accepted when the sealed
    script's own value on the runner rounds to the printed one.
(b) A residual the sealed script printed and never tested, printed as a bound the new script tests (Q0068's Ritz residual,
    printed "below 1e-15" and tested so by the new script): accepted when the sealed run's value lies below the bound.
Everything else token for token. The lines are compared as printed, their spaces squeezed (the precision a number is
printed to is part of what is compared); the word "below" may stand before a bound; a bound is one a script tests (a
literal in a comparison, a tolerance keyword, or a name given a literal and compared), not one it merely prints."""
import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


M100 = _load("m100_tests_for_m107", "tests/test_queue_m100.py")
BT, BK = M100.BT, M100.BK

SEALED = ["DECISIVE: count = 4, top 32.172564245815, ritz 2.4e-18, worst 2.2e-16"]
SEALED_TESTS = {1e-9, 1e-10}                      # it tests top against lo - 1e-9 and worst against 1e-10
NEW_TESTS = {1e-15}                               # the new script adds the test ritz < 1e-15
REASON = "top printed to 9 decimals, the 1e-9 tolerance the count tests; ritz printed below 1e-15, a test now added"


def _new(top="32.172564246", ritz="below 1e-15", worst="1e-10", count="4"):
    return ["DECISIVE: count = %s, top %s, ritz %s, worst %s" % (count, top, ritz, worst)]


def _check(new, reason=REASON, added=NEW_TESTS):
    return BK.bound_problems(SEALED, new, 1, SEALED_TESTS, added, reason)


# ---- the acceptances


def test_a_tested_number_printed_to_its_tolerance_and_an_untested_residual_printed_as_a_new_bound_are_accepted():
    bad, done = _check(_new())
    assert bad == [], bad
    assert done == ["line 1: 32.172564245815 rounds to 32.172564246, to the precision of the tolerance 1e-09 (M107)",
                    "line 1: 2.4e-18 below 1e-15, a bound the new script tests (M107)",
                    "line 1: 2.2e-16 below 1e-10"]


def test_m105s_bound_needs_no_disclosure_and_may_be_written_below():
    assert _check(_new(top="32.172564245815", ritz="2.4e-18", worst="below 1e-10"), reason="")[0] == []


# ---- the refusals


def test_a_number_that_does_not_round_to_the_printed_one_is_refused():
    assert _check(_new(top="32.172564247"))[0] == [
        "line 1: 32.172564245815 is printed as 32.172564247: not below it as a bound, and not its value to a tested "
        "tolerance's precision"]


def test_a_number_printed_to_a_precision_no_tested_tolerance_has_is_refused():
    assert "not its value to a tested tolerance's precision" in _check(_new(top="32.1725642"))[0][0]


def test_a_bound_neither_script_tests_is_refused():
    assert _check(_new(ritz="below 1e-15"), added=set())[0] == [
        "line 1: the bound 1e-15 is not one the sealed script tests, nor one the new script tests"]


def test_a_new_bound_the_sealed_run_does_not_meet_is_refused():
    assert _check(_new(ritz="below 1e-19"), added={1e-19})[0] == ["line 1: 2.4e-18 is not below the bound 1e-19"]


def test_each_new_difference_undisclosed_in_the_reason_is_refused():
    bad = _check(_new(), reason="the residuals as their bounds")
    assert bad[0] == ["line 1: 32.172564246 (printed to the precision of 1e-09) is not disclosed in the correction's "
                      "reason (M107)",
                      "line 1: the bound 1e-15, a test the new script adds, is not disclosed in the correction's reason "
                      "(M107)"]


def test_everything_else_is_token_for_token():
    assert "the new line does not keep" in _check(_new(count="four"))[0][0]
    assert "only a number may be printed as its bound" in _check([SEALED[0].replace("ritz", "Ritz").replace(
        "2.4e-18", "below 1e-15").replace("32.172564245815", "32.172564246").replace("2.2e-16", "1e-10")])[0][0]
    assert _check(_new(count="5"))[0] == ["line 1: 4 is printed as 5: not below it as a bound, and not its value to a "
                                          "tested tolerance's precision"]
    assert "the new line does not keep" in _check(["DECISIVE: count = 4, top 32.172564246, ritz below 1e-15"])[0][0]
    assert "is printed as" in _check(_new(top="below 33"))[0][0]


def test_a_bound_is_one_a_script_tests_not_one_it_prints():
    src = "TOL = 1e-12\nprint(5e-7)\nok = a < 1e-10 and b > lo - 1e-9 and c < TOL\nnp.allclose(x, y, atol=1e-8)\n"
    assert BK.tested_bounds(src) == {1e-10, 1e-9, 1e-12, 1e-8}


# ---- on the runner, end to end

SEALED_SCRIPT = ("import sys\nif '--plant' in sys.argv:\n    raise SystemExit(1)\nlo = 32.0\ntop = 32.172564245815\n"
                 "ritz = 2.4e-18\nok = top > lo - 1e-9\nn = 4\nprint('DECISIVE: count =', n, 'top %.12f, ritz %.1e' % (top, ritz))\n")
NEW_SCRIPT = SEALED_SCRIPT.replace("ok = top > lo - 1e-9\n", "ok = top > lo - 1e-9 and ritz < 1e-15\n").replace(
    "'top %.12f, ritz %.1e' % (top, ritz)", "'top %.9f, ritz below %s' % (top, 1e-15)")


def test_on_the_runner_the_disclosed_correction_is_accepted_and_an_undisclosed_one_refused(tmp_path):
    for name, reason, ok in (("disclosed", REASON, True), ("not", "residuals printed as bounds, nothing else", False)):
        rec, att, _ = BT._bank(tmp_path / name, {"V1": "ACCEPT", "V2": "ACCEPT"}, scripts={"V1": SEALED_SCRIPT})
        assert att["banking"]["V1"]["ok"] is False
        rec, att, report = M100._correct(tmp_path / name, script=NEW_SCRIPT, reason=reason)
        v1 = att["banking"]["V1"]
        if ok:
            assert v1["ok"] is True and rec["status"] == "VERIFIED", v1["reasons"]
            assert v1["corrected"]["residual_bounds"] == [
                "line 1: 32.172564245815 rounds to 32.172564246, to the precision of the tolerance 1e-09 (M107)",
                "line 1: 2.4e-18 below 1e-15, a bound the new script tests (M107)"]
        else:
            assert v1["ok"] is False and "is not disclosed in the correction's reason" in v1["reasons"][0], v1["reasons"]


def test_the_lines_are_compared_as_printed_so_a_trailing_zero_keeps_its_precision(tmp_path):
    """32.172564239815 to 9 decimals prints 32.172564240; normalised it would read 32.17256424, to 1e-8, no tolerance's"""
    sealed = SEALED_SCRIPT.replace("32.172564245815", "32.172564239815")
    BT._bank(tmp_path, {"V1": "ACCEPT", "V2": "ACCEPT"}, scripts={"V1": sealed})
    new = NEW_SCRIPT.replace("32.172564245815", "32.172564239815")
    rec, att, _ = M100._correct(tmp_path, script=new, reason=REASON)
    v1 = att["banking"]["V1"]
    assert v1["ok"] is True, v1["reasons"]
    assert v1["corrected"]["residual_bounds"][0] == ("line 1: 32.172564239815 rounds to 32.172564240, to the precision of "
                                                     "the tolerance 1e-09 (M107)")
