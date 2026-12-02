"""Suite-wide guards over every test, the arcs' locks included (main's M96, 2026-11-29; register row P-885).

tests/conftest.py restores mpmath's precision after each test, but only for the tests under tests/; the arcs' locks,
frontier/B*/verification/test_b*.py, are collected from beside their arcs and nothing guarded them. In the full suite a
lock that changed shared state, or took another arc's module of the same name, broke a later one: B1968's lock ran
B2003's `reach` (main's M96), and every landing was refused on it. This fixture runs outermost, after every other fixture
of a test has restored what it owns, and:
  - restores mpmath's precision, as tests/conftest.py does (the E12 class), for every test;
  - fails a test that leaves sys.argv or the working directory changed (both are restored first, so that the next test
    is not harmed by it);
  - fails a test that replaces, under its name in sys.modules, a module of an arc that was there before it: the next test
    to import that name would take this one's, which is how one arc's module stands in for another's.
The static half is the gate `lock-own-modules` (scripts/checks/bare_imports.py)."""
import os
import sys

import mpmath
import pytest


def _arc_modules():
    return {n: str(getattr(m, "__file__", None)) for n, m in list(sys.modules.items())
            if "%sfrontier%s" % (os.sep, os.sep) in str(getattr(m, "__file__", None) or "")}


def shared_state_changes(before, after):
    """the changes a test left, as readers say them: (sys.argv, cwd, {name: file}) before and after"""
    bad = []
    if after[0] != before[0]:
        bad.append("sys.argv was %r and is %r" % (before[0][:3], after[0][:3]))
    if after[1] != before[1]:
        bad.append("the working directory was %s and is %s" % (before[1], after[1]))
    swapped = sorted(n for n, f in before[2].items() if n in after[2] and after[2][n] != f)
    if swapped:
        bad.append("sys.modules[%s] was %s and is %s" % (", ".join(swapped[:3]), before[2][swapped[0]], after[2][swapped[0]]))
    return bad


def guard():
    """the guard around one test, as a generator: the fixture below yields from it, and tests/test_lock_own_modules.py
    drives it by hand"""
    before = (list(sys.argv), os.getcwd(), _arc_modules())
    prec = mpmath.mp.prec
    yield
    mpmath.mp.prec = prec
    after = (list(sys.argv), os.getcwd(), _arc_modules())
    bad = shared_state_changes(before, after)
    sys.argv[:] = before[0]
    if os.getcwd() != before[1]:
        os.chdir(before[1])
    if bad:
        pytest.fail("the test left shared state changed (main's M96; restored for the next test): " + "; ".join(bad),
                    pytrace=False)


@pytest.fixture(autouse=True)
def _shared_state_unchanged():
    yield from guard()
