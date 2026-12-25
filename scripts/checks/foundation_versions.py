#!/usr/bin/env python3
"""The versions of the foundation (GENESIS.md) and their locks (main's M158, 2026-12-25; arc B2070).

THE FORM. Every version from 1.65 on has an arc `frontier/B<n>_the_foundation_at_version_<M>_<m>/` with a lock
`verification/test_b<n>_the_foundation_at_version_<M>_<m>.py`. From 1.68 on the lock has a function `_taken_back(text)`: the
page with that version taken back. So an older lock can ask for the page as it stood at its own version, each later version
taken back by its own lock, newest first, and does not go red because the foundation has moved on.

WHAT THIS STOPS. Version 1.70 came on 2026-12-23 without a lock. The locks of 1.65, 1.67, 1.68 and 1.69 stood red from then on
and nothing said why. `problems` refuses a version of the log that has no lock in this form; the gate `genesis-cited` asks it.

    python3 scripts/checks/foundation_versions.py      # the versions, their locks, and what is wrong; exit 1 if anything is
"""
import importlib.util
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
FIRST_IN_THE_FORM = (1, 65)                                # the first version whose arc has the name and the lock of the form
FIRST_TAKEN_BACK = (1, 68)                                 # the first whose lock can take its version back
NAME = re.compile(r"test_b(\d+)_the_foundation_at_version_(\d+)_(\d+)\.py")


def in_the_log(text):
    """[(M, m)] of the version log's entries, as they stand on the page"""
    return [(int(a), int(b)) for a, b in re.findall(r"(?m)^- \*\*v(\d+)\.(\d+) · ", text)]


def of_the_header(text):
    m = re.search(r"\*\*Version (\d+)\.(\d+) ·", text)
    return (int(m.group(1)), int(m.group(2))) if m else None


def locks(root=ROOT):
    """{(M, m): [the lock files of that version]}"""
    out = {}
    for f in sorted(pathlib.Path(root).glob("frontier/B*_the_foundation_at_version_*/verification/test_b*_the_foundation_at_version_*.py")):
        m = NAME.fullmatch(f.name)
        if m and f.parents[1].name == "B%s_the_foundation_at_version_%s_%s" % m.groups():
            out.setdefault((int(m.group(2)), int(m.group(3))), []).append(f)
    return out


def _load(path):
    spec = importlib.util.spec_from_file_location("lock_" + path.stem, path)
    m = importlib.util.module_from_spec(spec)
    was, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:
        spec.loader.exec_module(m)
    finally:
        sys.dont_write_bytecode = was
    return m


def page_at(version, text=None, root=ROOT):
    """the page as it stood at `version` (a pair): every later version taken back by its own lock, newest first"""
    text = (pathlib.Path(root) / "GENESIS.md").read_text(encoding="utf-8") if text is None else text
    have = locks(root)
    while of_the_header(text) > tuple(version):
        now = of_the_header(text)
        assert len(have.get(now, [])) == 1, "version %d.%d has no lock that takes it back" % now
        text = _load(have[now][0])._taken_back(text)
        assert of_the_header(text) < now, "the lock of version %d.%d does not take it back" % now
    assert of_the_header(text) == tuple(version), "the page was never at version %d.%d" % tuple(version)
    return text


def problems(root=ROOT):
    """what is wrong with the versions and their locks, in words; [] when nothing is. It reads files and runs none"""
    page = pathlib.Path(root) / "GENESIS.md"
    if not page.is_file():
        return []                                          # said by the gate itself
    text = page.read_text(encoding="utf-8", errors="replace")
    bad, log, have = [], in_the_log(text), locks(root)
    if len(set(log)) != len(log):
        bad.append("the version log names a version twice")
    if log and of_the_header(text) and max(log) > of_the_header(text):
        bad.append("the version log holds v%d.%d, later than the version the page says it is at" % max(log))
    for v in sorted(set(log)):
        if v < FIRST_IN_THE_FORM:
            continue
        files = have.get(v, [])
        if len(files) != 1:
            bad.append("GENESIS.md v%d.%d has %s: an arc B<n>_the_foundation_at_version_%d_%d with its lock is asked "
                       "(scripts/checks/foundation_versions.py)" % (v + ("no lock" if not files else "%d locks" % len(files),) + v))
        elif v >= FIRST_TAKEN_BACK and not re.search(r"(?m)^def _taken_back\(", files[0].read_text(encoding="utf-8")):
            bad.append("the lock of GENESIS.md v%d.%d cannot take its version back (no _taken_back)" % v)
    return bad


def main():
    have = locks()
    for v in in_the_log((ROOT / "GENESIS.md").read_text(encoding="utf-8")):
        if v >= FIRST_IN_THE_FORM:
            print("v%d.%d  %s" % (v + (", ".join(str(f.relative_to(ROOT)) for f in have.get(v, [])) or "NO LOCK",)))
    bad = problems()
    for b in bad:
        print("PROBLEM: " + b)
    print("%d problem(s)" % len(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
