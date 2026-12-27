#!/usr/bin/env python3
"""landing_tests.py -- the tests a landing can turn red by what it WRITES: a list that is made and not chosen (main's M158,
2026-12-25; register row P-885).

WHY. `affected_tests.py` picks tests by the words in their text: 407 files for any landing that touches an arc or a page, half
an hour and more. Main ran a short list of its own instead, chosen by hand, and eight tests stood red outside it (E-ledger,
2026-12-25). This tool asks the tests themselves. Each test file was run once with a recorder that notes every file it opened,
every folder it listed and every command it ran (`--build`; the answers are in scripts/landing_reads.json.gz). A landing then
runs the tests that read something it changed, and no other.

WHAT IT PICKS, for the files a landing changes:
  - a test that read one of them, or listed a folder in which one is new or gone;
  - a test that asks git about the present state (its log, its files, its branches): such a test can turn with any commit;
  - a test whose own file is new or changed since it was recorded, or was never recorded: it is run, not trusted;
  - for a changed code file, each test that read it or names it. Code can reach further than that, so the tool says so, and the
    full suite (scripts/run_suite.sh) stays the certificate of record.

WHAT IT CANNOT SEE: a test that turns with the day and not with a file; a test that only asks whether a file is there, when
the file goes; a test that counts the arcs' folders by a helper of another file, opens none of them, and does not say so in its
own text (a test that looks one arc up by its number lists that folder too, and is not taken to walk the arcs). Record again at every review: `--stale` says how many tests are run only because their record is old.

    python3 scripts/landing_tests.py [REF]              # the tests for REF..working tree (REF: origin/main unless given)
    python3 scripts/landing_tests.py [REF] --run [-j 8] # run them, the longest first; exit 1 if any is red
    ... --minutes 5                                      # only what fits in that time on the -j processes, the shortest first;
                                                         # what is left out is named, and is owed: run it after the push
    python3 scripts/landing_tests.py --why TEST         # what a test read
    python3 scripts/landing_tests.py --stale            # the tests whose record is missing or old
    python3 scripts/landing_tests.py --build [TEST ...] [-j 4]   # record again: all tests, or those named (needs a clean tree)
"""
import concurrent.futures
import fnmatch
import glob
import gzip
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "scripts" / "landing_reads.json.gz"
TRACE = ROOT / "scripts" / "landing_trace"
MANY = 12                                                  # a file name read in more arcs than this is kept as one pattern
ASKS_GIT = re.compile(r"\bgit\b.*\s(log|ls-files|grep|diff|status|rev-list|for-each-ref|branch|ls-tree|describe|shortlog|blame|rev-parse|show)\b(.*)")
FIXED = re.compile(r"(?:^|\s)[0-9a-f]{7,40}(?:[~^]\d*)*(?::\S*)?(?=\s|$)")


def all_tests(root=ROOT):
    root = pathlib.Path(root)
    return sorted(str(p.relative_to(root)) for pat in ("tests/test_*.py", "frontier/B*/verification/test_b*.py") for p in root.glob(pat))


def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()[:16]


def is_code(path):
    return path.endswith((".py", ".sh", ".toml", ".cfg", ".yml", ".yaml", ".c", ".g")) and not path.startswith("docs/")


# a test that names all arcs at once in its text: it can count them without opening one
ALL_ARCS = re.compile(r"""frontier['"]?\)?\s*\)?\.(?:iterdir|glob|rglob)\(|(?:listdir|scandir|walk)\([^)\n]*frontier|frontier/(?:\*|B\*['"/]|B\[)|['"]B\*|frontier/B\\d""")


def git_paths(command):
    """the files a git command is held to by `-- a b`, or None when it is held to none or by a wildcard"""
    head, sep, tail = command.partition(" -- ")
    names = tail.split()
    return names if sep and names and not any(re.search(r"[*?\[:]", n) or n == "." for n in names) else None


def turns_with_git(command):
    """true for a git command whose answer can change with a commit or a branch; one that names only fixed commits cannot, and
    one held to named files by `-- a b` changes with those files alone (record() keeps them as read)"""
    if git_paths(command) is not None and re.search(r"\bgit\b.*\s(log|diff|show|rev-list|ls-files|ls-tree|status|blame)\b", command):
        return False
    m = ASKS_GIT.search(command)
    if not m:
        return False
    rest = m.group(2)
    if m.group(1) in ("show", "diff", "ls-tree", "rev-parse", "grep", "log", "rev-list") and FIXED.search(rest) \
            and not re.search(r"HEAD|origin/|\bmain\b|--all", rest):
        return False
    return not (m.group(1) == "rev-parse" and "--show-toplevel" in rest)


def folded(paths):
    """the paths read, those of many arcs with one name inside the arc as a pattern"""
    by, out = {}, set()
    for p in paths:
        m = re.fullmatch(r"frontier/B\d+[a-zA-Z]?_[^/]+/(.+)", p)
        if m:
            by.setdefault(m.group(1), set()).add(p)
        else:
            out.add(p)
    # many arcs' own files of many names are one pattern too
    for name, ps in by.items():
        out |= {"frontier/B*/" + name} if len(ps) > MANY else ps
    loose = {p for p in out if p.startswith("frontier/B") and "*" not in p}
    if len(loose) > 400:
        out = (out - loose) | {"frontier/*"}
    return sorted(out)


def record(folder, root, test):
    """what one run of a test asked for, from the recorder's files"""
    root, reads, lists, git = pathlib.Path(root).resolve(), set(), set(), set()
    for f in pathlib.Path(folder).glob("*.txt"):
        for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
            kind, _, what = line.partition("\t")
            if kind == "R" and what != test and (root / what).is_file():
                reads.add(what)
            elif kind == "D" and (what == "." or (root / what).is_dir()) and what.split("/")[0] not in (".git", "src"):      # .github is a folder of the record (R100-6)
                lists.add(what)
            elif kind == "X":
                where, _, command = what.partition(" :: ")
                c = re.search(r"\bgit\b(?:\s+-c \S+)*\s+-C (\S+)", command)
                at = os.path.normpath(os.path.join(root, where, c.group(1) if c else "."))
                if at != str(root) and not at.startswith(str(root) + os.sep):
                    continue                               # git asked of a repository of the test's own
                command = command.replace(str(root), ".")
                if turns_with_git(command):
                    git.add(command[:120])
                elif re.search(r"\bgit\b", command):
                    reads |= {n for n in git_paths(command) or () if (root / n).is_file()}
    many = {p for p in lists if re.fullmatch(r"frontier/B[^/]+(/.*)?", p)}
    if len(many) > MANY:                                   # a test that walks the arcs
        lists = (lists - many) | {"frontier/B*"}
    elif "frontier" in lists:
        # to look one arc up by its number is to list the folder of all of them; a new arc does not turn such a test
        text = (root / test).read_text(encoding="utf-8", errors="ignore") if (root / test).is_file() else ""
        if not ALL_ARCS.search(text):
            lists.discard("frontier")
    lists -= {"tests"} if test.startswith("tests/") and not any(p.startswith("tests/") for p in reads) else set()       # pytest's own look
    return dict(reads=folded(reads), lists=sorted(lists), git=sorted(git)[:3])


def load():
    return json.loads(gzip.decompress(DATA.read_bytes()).decode("utf-8"))


def changed_files(ref, root=ROOT):
    """{path: "M" changed, "A" new, "D" gone} from REF to the working tree, new files that git does not know yet included"""
    def git(*a):
        r = subprocess.run(["git", "-c", "core.quotepath=off", *a], cwd=root, capture_output=True, text=True)
        if r.returncode != 0:
            raise SystemExit("landing_tests: git %s: %s" % (" ".join(a), r.stderr.strip()))
        return r.stdout.splitlines()
    out = {}
    for line in git("diff", "--name-status", "--no-renames", ref):
        s, p = line.split("\t", 1)
        out[p] = s[0] if s[0] in "AD" else "M"
    out.update({p: "A" for p in git("ls-files", "--others", "--exclude-standard")})
    return out


def _listed(path, lists, had):
    """whether a new or gone path shows in one of the folders listed: its folder, or the nearest one that was there before"""
    d = os.path.dirname(path) or "."
    while d != "." and d not in had:
        d = os.path.dirname(d) or "."
    return any(d == l or fnmatch.fnmatchcase(d, l) for l in lists)


def pick(changed, data, tests, digest, had=None, text_of=None):
    """{test: why}: the tests that a landing with these changed files can turn. `changed` is {path: M, A or D}; `digest` gives
    a test file's present digest; `had` the folders there before the landing (every folder of the record when not given)"""
    recs, out = data["tests"], {}
    moved = [p for p, s in changed.items() if s != "M"]
    code = sorted(p for p in changed if is_code(p) and p not in tests)
    names = {pathlib.PurePosixPath(p).stem for p in code if p.endswith(".py")} - {"__init__"}
    pages = sorted(p for p in changed if not p.endswith(".py"))      # R101-8: a page or a data file that a test names by its path and did not open when it was recorded
    had = set(had) if had is not None else {os.path.dirname(p) for r in recs.values() for p in r["reads"]} | {l for r in recs.values() for l in r["lists"]}
    for t in tests:
        r = recs.get(t)
        if t in changed:
            out[t] = "the test itself changed"
        elif r is None:
            out[t] = "never recorded"
        elif r["sha"] != digest(t):
            out[t] = "changed since it was recorded"
        else:
            exact = set(r["reads"])
            pats = [p for p in exact if "*" in p]
            hit = next((p for p in changed if p in exact or any(fnmatch.fnmatchcase(p, q) for q in pats)), None)
            new = next((p for p in moved if _listed(p, r["lists"], had)), None) if hit is None else None
            if hit:
                out[t] = "reads " + hit
            elif new:
                out[t] = "lists the folder of " + new
            elif r["git"]:
                out[t] = "asks git: " + r["git"][0]
            elif names and text_of and any(re.search(r"\b%s\b" % re.escape(n), text_of(t)) for n in names):
                out[t] = "names a changed code file"
            elif pages and text_of:
                said = text_of(t)
                named = next((p for p in pages if p in said), None)
                if named:
                    out[t] = "names " + named
    return out


def within(picked, seconds, minutes, jobs):
    """(taken, left): the picked tests that fit in `minutes` on `jobs` processes, the shortest first. The packing onto the
    processes is the one run() makes, so the time is kept and not only the sum; an unmeasured test counts as a minute"""
    s = lambda t: seconds.get(t, 60)
    order, limit = sorted(picked, key=lambda t: (s(t), t)), minutes * 60

    def span(tests):
        ends = [0.0] * jobs
        for t in sorted(tests, key=lambda t: -s(t)):
            i = ends.index(min(ends))
            ends[i] += s(t)
        return max(ends)
    lo, hi = 0, len(order)
    while lo < hi:                                         # the span grows with the number taken
        mid = (lo + hi + 1) // 2
        lo, hi = (mid, hi) if span(order[:mid]) <= limit else (lo, mid - 1)
    return order[:lo], order[lo:]


def _run_one(test, limit=1800):
    t = time.time()
    try:
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", test], cwd=ROOT, capture_output=True, text=True, timeout=limit)
        return test, r.returncode, time.time() - t, r.stdout
    except subprocess.TimeoutExpired:
        return test, 124, time.time() - t, "ran past %d seconds" % limit


def tracked_state(root=ROOT):
    """{a tracked file that differs from the commit: the hash of what is on the disk, or "gone"}"""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    out = subprocess.run(["git", "--no-optional-locks", "status", "--porcelain", "--no-renames", "-z", "--untracked-files=no"], cwd=root, capture_output=True, text=True, env=env, check=True).stdout
    return {e[3:]: hashlib.sha256((root / e[3:]).read_bytes()).hexdigest() if (root / e[3:]).is_file() else "gone" for e in out.split("\0") if len(e) > 3}


def moved_under_the_run(before, after):
    """what the run says of the tracked files that are not as they were when it began (the seat's PV27); empty if there is none"""
    moved = sorted(p for p in {*before, *after} if before.get(p) != after.get(p))
    return "%d TRACKED FILE(S) CHANGED WHILE THE TESTS RAN, by a test or by a hand, so this run is of no one tree: %s" % (len(moved), ", ".join(moved)) if moved else ""


def run(tests, seconds, jobs):
    """run the files, the longest first, each in its own process; the red ones are said at the end"""
    t, red, before = time.time(), [], tracked_state()
    with concurrent.futures.ThreadPoolExecutor(jobs) as ex:
        for test, rc, s, out in ex.map(_run_one, sorted(tests, key=lambda f: -seconds.get(f, 60))):
            if rc not in (0, 5):                           # 5: nothing collected
                red.append(test)
                print("RED  %s\n%s" % (test, "\n".join(l for l in out.splitlines() if re.match(r"FAILED|ERROR|E  |ran past", l))[:1500]), flush=True)
    print("%d test file(s), %d red, %.1f minutes on %d process(es)" % (len(tests), len(red), (time.time() - t) / 60, jobs))
    moved = moved_under_the_run(before, tracked_state())
    if moved:
        print(moved)
    return 1 if red or moved else 0


def build(tests, jobs, limit=1200):
    if subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True).stdout.strip():
        raise SystemExit("landing_tests --build: the tree is not clean; a record of an unfinished tree is refused")
    data = load() if DATA.is_file() else {"tests": {}}
    everything = all_tests()
    data["tests"] = {t: r for t, r in data["tests"].items() if t in everything}

    def one(test):
        with tempfile.TemporaryDirectory() as d:
            env = dict(os.environ, LANDING_TRACE=d, LANDING_ROOT=str(ROOT), PYTHONPATH=os.pathsep.join([str(TRACE)] + os.environ.get("PYTHONPATH", "").split(os.pathsep)).rstrip(os.pathsep))
            t = time.time()
            try:
                rc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", test], cwd=ROOT, env=env, capture_output=True, timeout=limit).returncode
            except subprocess.TimeoutExpired:
                rc = 124
            return test, dict(record(d, ROOT, test), sha=sha(ROOT / test), seconds=round(time.time() - t, 1), exit=rc)
    with concurrent.futures.ThreadPoolExecutor(jobs) as ex:
        for test, r in ex.map(one, tests or everything):
            data["tests"][test] = r
            print("%-90s %3d %6.1f s, %d read" % (test, r["exit"], r["seconds"], len(r["reads"])), flush=True)
    data["made_at"] = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    write(data)
    return 0


def write(data):
    text = json.dumps(data, indent=0, sort_keys=True, ensure_ascii=False)
    DATA.write_bytes(gzip.compress(text.encode("utf-8"), 9, mtime=0))


def main(argv):
    val = lambda k, d: argv[argv.index(k) + 1] if k in argv and argv.index(k) + 1 < len(argv) and not argv[argv.index(k) + 1].startswith("-") else d
    jobs = int(val("-j", 8 if "--run" in argv else 4))
    if "--why" in argv:
        r = load()["tests"].get(val("--why", ""))
        print(json.dumps(r, indent=1, ensure_ascii=False) if r else "never recorded")
        return 0 if r else 1
    if "--build" in argv:
        named = [a for a in argv if a.endswith(".py")]
        return build(named, jobs)
    data, tests = load(), all_tests()
    if "--stale" in argv:
        old = [t for t in tests if t not in data["tests"] or data["tests"][t]["sha"] != sha(ROOT / t)]
        print("\n".join(old + ["%d of %d test files have no record or an old one (recorded at %s)" % (len(old), len(tests), data.get("made_at", "?")[:9])]))
        return 0
    args = [a for i, a in enumerate(argv) if not a.startswith("-") and (i == 0 or argv[i - 1] not in ("-j", "--minutes"))]
    ref = args[0] if args else "origin/main"
    changed = changed_files(ref)
    before = subprocess.run(["git", "-c", "core.quotepath=off", "ls-tree", "-r", "-d", "--name-only", ref], cwd=ROOT, capture_output=True, text=True).stdout.splitlines()
    picked = pick(changed, data, tests, lambda t: sha(ROOT / t), had=before, text_of=lambda t: (ROOT / t).read_text(encoding="utf-8", errors="ignore"))
    seconds = {t: r["seconds"] for t, r in data["tests"].items()}
    code = [p for p in sorted(changed) if is_code(p) and p not in tests]
    total, left = sum(seconds.get(t, 60) for t in picked), []
    if "--minutes" in argv:
        taken, left = within(picked, seconds, float(val("--minutes", 5)), jobs)
    if "--run" not in argv:
        for t in sorted(set(picked) - set(left)):
            print("%-100s %6.1f s  %s" % (t, seconds.get(t, 0), picked[t]))
    print("%d of %d test files for %d changed path(s); %.0f minutes of work, about %.0f on %d processes" % (
        len(picked), len(tests), len(changed), total / 60, max(total / 60 / jobs, max([seconds.get(t, 60) for t in picked] or [0]) / 60), jobs))
    if code:
        print("CODE CHANGED (%s): what reads it or names it is in the list; code can reach further, and the full suite is the certificate" % ", ".join(code[:6]))
    if left:
        print("LEFT OUT BY THE TIME GIVEN, AND OWED (%d, %.0f minutes of work): %s" % (len(left), sum(seconds.get(t, 60) for t in left) / 60, " ".join(sorted(left))))
    return run(sorted(set(picked) - set(left)), seconds, jobs) if "--run" in argv else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
