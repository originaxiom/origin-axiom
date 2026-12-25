#!/usr/bin/env python3
"""suite_collects.py -- the whole suite can be loaded, in one process, as scripts/run_suite.sh does it (main's M163, 2026-12-25;
register row P-885).

THE INSTANCE. tests/test_b540.py puts its arc's folder on the path and imports its `flow`; the wave tools, loaded by another test,
then imported their own `flow` bare and were given that one. The test failed as it was loaded, and with it the run of every test.
Nobody saw it, since every run of that time picked its files.

WHAT THIS DOES.
  1. It lets pytest collect everything pyproject's testpaths name, in one process, and runs none of it. A file that cannot be loaded
     is named, with its reason.
  2. A bare import can be answered by another arc's file and fail nowhere. So for each module name that several files of the
     repository bear with different contents, each test that meets one is loaded once more by itself, and what it was given there is
     compared with what it was given in the whole. A difference is named; two copies of one file are no difference.
What a test imports only while it runs is not met here; the gate `lock-own-modules` reads that from the code (bare_imports.py).

    python3 scripts/checks/suite_collects.py [--root REPO] [-j 4]      # about a minute and a half; exit 1 when something is named
"""
import builtins
import collections
import concurrent.futures
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
LOG = "SUITE_COLLECTS_LOG"

# --- the half that runs inside pytest (-p suite_collects): who asks for a module of the repository, while what is loaded, and who answers
if os.environ.get(LOG):
    import pytest
    _asked, _loading, _base = {}, [""], os.path.realpath(os.getcwd()) + os.sep
    _real = builtins.__import__

    def _inside(path):
        p = os.path.realpath(path) if path else ""
        return p[len(_base):] if p.startswith(_base) else ""

    def _import(name, globals=None, locals=None, fromlist=(), level=0):
        m = _real(name, globals, locals, fromlist, level)
        if level == 0 and globals:
            top = name.split(".")[0]
            who, got = _inside(globals.get("__file__")), _inside(getattr(sys.modules.get(top), "__file__", None))
            if who and got:
                _asked.setdefault((_loading[0], who, top), got)
        return m
    builtins.__import__ = _import

    @pytest.hookimpl(hookwrapper=True)
    def pytest_make_collect_report(collector):
        if isinstance(collector, pytest.Module):
            _loading[0] = _inside(str(collector.path))
        yield

    def pytest_collection_finish(session):
        pathlib.Path(os.environ[LOG]).write_text(json.dumps([[*k, v] for k, v in sorted(_asked.items())]), encoding="utf-8")


def collect(root, files=(), limit=1500):
    """(pytest's exit code, its output, [(test being loaded, who asks, name, the file that answers)])"""
    with tempfile.TemporaryDirectory() as d:
        log = pathlib.Path(d, "log.json")
        env = dict(os.environ, **{LOG: str(log)}, PYTHONDONTWRITEBYTECODE="1")
        env["PYTHONPATH"] = os.pathsep.join([str(pathlib.Path(__file__).resolve().parent), *filter(None, [env.get("PYTHONPATH")])])
        r = subprocess.run([sys.executable, "-m", "pytest", "--collect-only", "-q", "-p", "no:randomly", "-p", "no:cacheprovider", "-p", "suite_collects", *files],
                           cwd=root, env=env, capture_output=True, text=True, timeout=limit)
        return r.returncode, r.stdout + r.stderr, [tuple(x) for x in json.loads(log.read_text(encoding="utf-8"))] if log.is_file() else []


def broken(output):
    """["file: the reason"] for each file pytest could not load"""
    out = []
    for m in re.finditer(r"(?ms)^_+ ERROR collecting (\S+) _+\n(.*?)(?=^_+ ERROR collecting |^=+ )", output):
        why = [l[2:].strip() for l in m.group(2).splitlines() if l.startswith("E ")]
        out.append("%s: %s" % (m.group(1), why[0] if why else "no reason given"))
    return out


def two_minded(root, asked, jobs=4):
    """[...] for each import that is answered by one file in the whole run and by a different one when its test is loaded alone"""
    root = pathlib.Path(root)
    listed = subprocess.run(["git", "ls-files", "*.py"], cwd=root, capture_output=True, text=True)
    files = listed.stdout.splitlines() if listed.returncode == 0 and listed.stdout else [str(p.relative_to(root)) for p in root.rglob("*.py")]
    same = lambda f: hashlib.sha256((root / f).read_bytes()).hexdigest() if (root / f).is_file() else f
    bear = collections.defaultdict(set)
    for f in files:
        bear[pathlib.PurePath(f).stem].add(f)
    several = {n for _, _, n, _ in asked if len({same(f) for f in bear[n]}) > 1}
    asks, given, tests = collections.defaultdict(set), collections.defaultdict(set), collections.defaultdict(set)
    for test, who, name, got in asked:
        asks[who].add((name, got))
        given[who, name].add(got)
        given[name].add(got)
        tests[test].add(who)

    def meets(who, seen):
        """the names a file asks for, and those the files it is given ask for: a module loaded before is not loaded again"""
        if who in seen:
            return set()
        seen.add(who)
        out = {n for n, _ in asks[who]}
        for _, got in list(asks[who]):
            out |= meets(got, seen)
        return out
    again = sorted(t for t in tests if t and set().union(*(meets(w, set()) for w in {t, *tests[t]})) & several)
    out = []
    with concurrent.futures.ThreadPoolExecutor(jobs) as pool:
        for t, (code, text, alone) in zip(again, pool.map(lambda t: collect(root, [t]), again)):
            if code not in (0, 5):
                out.append("%s cannot be loaded by itself: %s" % (t, (broken(text) or ["?"])[0]))
            for _, who, name, got in alone:
                whole = given.get((who, name)) or given.get(name) or set()
                if name in several and whole and {same(f) for f in whole} != {same(got)}:
                    out.append("%s: `import %s` in %s means %s, and in the whole run it is given %s" % (t, name, who, got, ", ".join(sorted(whole))))
    return sorted(set(out)), len(again)


def main(argv):
    val = lambda o, d: argv[argv.index(o) + 1] if o in argv and argv.index(o) + 1 < len(argv) else d
    root = pathlib.Path(val("--root", ROOT)).resolve()
    code, text, asked = collect(root)
    bad = broken(text)
    if code != 0 and not bad:
        bad = ["pytest ended with %d and named no file: %s" % (code, " | ".join(text.strip().splitlines()[-3:])[:400])]
    minds, n = two_minded(root, asked, int(val("-j", 4)))
    for b in bad:
        print("CANNOT BE LOADED  " + b)
    for m in minds:
        print("GIVEN ANOTHER FILE  " + m)
    count = re.search(r"(\d+) tests? collected|(\d+)/\d+ tests? collected|collected (\d+)", text)
    print("%s; %d file(s) that cannot be loaded; %d of the tests loaded again by themselves, %d import(s) answered otherwise" % (
        count.group(0) if count else "nothing collected", len(bad), n, len(minds)))
    return 1 if bad or minds else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
