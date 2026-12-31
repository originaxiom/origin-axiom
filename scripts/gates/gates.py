"""Automated repository gates (GOVERNANCE §11, instituted 2026-07-03).

Each gate is a fast, deterministic check of a governance invariant. The suite lock
`tests/test_repo_gates.py` runs them all, so every merge (full suite green) enforces them.
Run manually:  python3 scripts/gates/gates.py            (all gates, verdict per gate)
               python3 scripts/gates/gates.py review-due (the decadal-review counter only)

Design rules: no network, no heavy imports, stdlib only; a gate returns (ok, detail);
whitelists are explicit frozen constants in this file (auditable, versioned).
"""
import ast
import base64
import bisect
import collections
import fnmatch
import hashlib
import importlib
import importlib.util
import json
import glob
import os
import pathlib
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def _read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def _git(*args):
    try:
        out = subprocess.run(["git", "-C", ROOT, *args], capture_output=True,
                             text=True, timeout=180)        # 30 until 2026-12-25 (S310j): the whole history's names take 7 s of work, and more than 30 of the clock on a busy machine
        return out.returncode, out.stdout
    except Exception as exc:                                   # git absent: soft-skip
        return 1, str(exc)


# --- a gate is a function of the commit (the closure programme's WP-0.7; the advisor seat's planted case PV9) -------------
# Where there was no git at all -- a `git archive` export, a copy of the tree -- nine gates passed: three answered "skipped",
# and six asked git for the tracked files, were given none, and found nothing wrong among none.  A gate that could not look
# has not looked.  What kind of tree this is, is read here once; the table READS_GIT below says which gates it concerns; and
# each gate of that table is replaced, below the table, by a gate that asks this first and is refused where it cannot look.
# Git's own variables that make it read elsewhere than in the folder it is run in.  With GIT_DIR on another repository an archive passed for a full clone, and ten gates were
# green on it, git answering for the other place (the seat's PV29, found 2026-11-11, planted again 2026-12-27).  A hook may name the folder's own repository: that is let be.
_GIT_REDIRECTS = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY", "GIT_COMMON_DIR")


def _where_git_reads(repo, env=None):
    """the repository, top, index and objects that git takes for the folder `repo`, as real paths; None where it has no answer"""
    try:
        r = subprocess.run(["git", "-C", repo, "rev-parse", "--absolute-git-dir", "--show-toplevel", "--git-common-dir", "--git-path", "index", "--git-path", "objects"],
                           capture_output=True, text=True, timeout=30, env=env)
    except Exception:
        return None
    return [os.path.realpath(os.path.join(repo, p)) for p in r.stdout.split("\n") if p] if r.returncode == 0 else None


def checkout_state(repo=None):
    """'full', 'shallow', 'empty', 'untracked', 'redirected' or 'export': what the tree at `repo` is to git.  'export' is a tree with no
    repository of its own: an archive, a copy, or a folder that merely sits inside some other repository (git would then answer
    for the outer one).  'empty' is a repository that holds no commit, or whose commit holds no file (main's unseen case U9.b,
    B1890): git is there and has nothing to say, whatever stands in the folder or in the index.  'untracked' is a repository
    whose commit does not hold the gates that are being run: git has something to say, about something else (the seat's own
    variant of U9.b: a note committed, and the tree beside it).  'shallow' is a clone whose history is cut (PV22): what it
    holds of the past is whatever its depth happened to keep.  'redirected' is a folder for which the environment makes git answer for another place."""
    repo = os.path.realpath(str(repo or ROOT))
    if any(os.environ.get(v) for v in _GIT_REDIRECTS):
        there = _where_git_reads(repo)
        if there is not None and there != _where_git_reads(repo, {k: v for k, v in os.environ.items() if k not in _GIT_REDIRECTS}): return "redirected"
    try:
        r = subprocess.run(["git", "-C", repo, "rev-parse", "--show-toplevel", "--is-shallow-repository"],
                           capture_output=True, text=True, timeout=30)
        out = r.stdout.split("\n")
        if r.returncode != 0 or len(out) < 2 or not out[0] or os.path.realpath(out[0]) != repo:
            return "export"
        held = subprocess.run(["git", "-C", repo, "ls-tree", "--name-only", "HEAD"], capture_output=True, text=True, timeout=30)
    except Exception:
        return "export"
    if held.returncode != 0 or not held.stdout.strip():
        return "empty"
    own = "scripts/gates/gates.py"                        # where a folder holds the gates, its commit must hold them too
    if os.path.isfile(os.path.join(repo, *own.split("/"))):
        try:
            mine = subprocess.run(["git", "-C", repo, "ls-tree", "--name-only", "HEAD", "--", own], capture_output=True, text=True, timeout=30)
        except Exception:
            return "export"
        if mine.returncode != 0 or not mine.stdout.strip():
            return "untracked"
    return "shallow" if out[1].strip() == "true" else "full"


def _today_args():
    """`--today DAY` for a debt checker, DAY being the date of HEAD's commit.  A gate is a function of the commit (PV15): the
    four debt gates aged their rows against the wall clock, and the variable that moves the date for a test moved it for the
    gate.  Passed on the command line, the commit's day cannot be moved by the environment.  Empty where there is no commit
    to read: the checker then takes its seam, or refuses (scripts/checks/commit_day.py)."""
    rc, out = _git("log", "-1", "--format=%cs %ct", "HEAD")
    if rc != 0 or not re.fullmatch(r"\d{4}-\d{2}-\d{2} \d+", out.strip()): return []
    s = importlib.util.spec_from_file_location("commit_day_of_the_gates", os.path.join(ROOT, "scripts", "checks", "commit_day.py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return ["--today", m.later(*out.split()).isoformat()]                  # P-812: the later of the day stated and the day in UTC


# A day taken from the commit can be moved by whoever makes the commit: dated a month back, a commit's debts are a month
# younger.  So the day is trusted only where time has not run backwards: after COMMIT_DAY_FROM, no commit may be dated before a
# parent of it.  (2026-12-27, P-812: only the first-parent line was read, so a branch dated back and then merged was not.)  Read at 2026-11-11: none of main's 2,985 first-parent commits is, so nothing is frozen.
# WHAT THIS DOES NOT BOUND: between its parent's date and the real time, a commit's date is its maker's to choose.  A gate
# cannot know the real time without reading a clock, and a gate that reads a clock is not a function of the commit.
# THE WAY OUT, if a mis-dated commit is ever on main (a clock that ran ahead, and then one that did not): history is not
# rewritten, so COMMIT_DAY_FROM is moved to a commit after it, in a commit that says why.  The lock pins the value, so the
# move shows in two places.
COMMIT_DAY_FROM = "ea41e6fc96012acfe5ec91478eadd7c5cfe95cbe"          # ea41e6fc9, the commit this rule was built on; read in history after it


def commit_day_problems(repo=None, root=COMMIT_DAY_FROM, limit=3):
    """every commit that HEAD reaches and `root` does not that is dated (committer time) before one of its parents.  A pure function of the
    commit graph.  With no repository it reports nothing (the gate is refused as an export before it is asked); where the
    history cannot be read back to `root` it fails closed."""
    repo = str(repo or ROOT)

    def git(*a):
        return subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True, timeout=120)
    if git("rev-parse", "--git-dir").returncode != 0:
        return []
    if git("cat-file", "-e", root + "^{commit}").returncode != 0:
        return [f"cannot verify the commit's day: {root[:9]}, the commit the rule is read from, is not in this clone (shallow or partial)"]
    if git("merge-base", "--is-ancestor", root, "HEAD").returncode != 0:
        return [f"cannot verify the commit's day: HEAD does not descend from {root[:9]}, the commit the rule is read from"]
    rows = [l.split() for l in git("log", "--format=%H %ct %cs %P", f"{root}..HEAD").stdout.splitlines() if l.strip()]
    known = {h: (int(ct), day) for h, ct, day, *_ in rows}; problems = []
    for h, ct, day, *parents in rows:
        for ph in parents:
            if ph not in known: x = git("log", "-1", "--format=%ct %cs", ph).stdout.split(); known[ph] = (int(x[0]), x[1])
            if int(ct) < known[ph][0]:
                problems.append(f"{h[:9]} is dated {day}, before its parent {ph[:9]} ({known[ph][1]}): a gate's day is the commit's, and this "
                                f"commit's cannot be trusted")
    return problems[:limit]


def _debt_checker(script, *args, timeout=300):
    """run a debt checker as its gate does: with the commit's day on the command line, and only where that day can be trusted.
    Returns (returncode, output); a day that cannot be trusted is returncode 1 with the reason."""
    bad = commit_day_problems()
    if bad:
        return 1, "refused: " + "; ".join(bad)
    r = subprocess.run([sys.executable, os.path.join(str(ROOT), "scripts", "checks", script), *args, *_today_args()],
                       capture_output=True, text=True, timeout=timeout)
    return r.returncode, (r.stdout + r.stderr).strip()


REFUSED_REDIRECTED = "refused: %s in the environment makes git answer for another place than this folder. A gate is a function of the commit in the folder it is run in: unset it"
REFUSED_EXPORT = ("refused: there is no git repository here (an export, or a copy of the tree). This gate reads %s, and "
                  "without git it cannot. Run it in a clone")
# PV22: on a clone fifty commits deep `lead-debt` dated every arc by the history that was there and passed, and `seal-order-
# unshown` accused an arc whose first commit lay beyond the cut.  A cut history gives a wrong answer either way, so a gate
# that reads the past does not answer on one, however deep the clone.
REFUSED_SHALLOW = ("refused: this clone is shallow. This gate reads the history, and a history that is cut can hide what the "
                   "gate looks for, or accuse what is only out of sight. Fetch the rest (git fetch --unshallow) and run it again")
# Main's unseen case U9.b (B1890): a folder made a repository with `git init`, holding an export's files and no commit, was read
# as a full clone, and nine gates of the table passed there with nothing to look at -- PV9 again, with git present and silent.
REFUSED_EMPTY = ("refused: this repository holds no commit, or a commit with no file in it. This gate reads %s, and git has "
                 "nothing to say here, whatever stands in the folder. A gate is a function of the commit: run it in a clone")
REFUSED_UNTRACKED = ("refused: the commit of this repository does not hold the gates that are being run. This gate reads %s, and "
                     "git would answer here for another tree than the one in this folder. A gate is a function of the commit: run it in a clone")


# --- nothing leaves a ledger, and no ceiling rises, without a recorded act (the closure programme's WP-0.7; the advisor seat's
#     planted cases PV10 to PV13 and PV19) -----------------------------------------------------------------------------------
# Five gates passed on a page that had been deleted or emptied: a ratchet that ran only if its baseline was there; a sweep with
# no registry, and so nothing to sweep for; a count of the tests that cannot fail, among none; two checks of every row of a
# page with no rows.  And one ceiling could be raised by the commit it was meant to stop.  A floor ("not empty") would catch
# each of those as planted and miss half a page deleted.  The rule is one, and it is read from history, as append-only and
# seal-immutable are: AFTER NOTHING_LEAVES_FROM, WHAT A LEDGER HAS HELD IT STILL HOLDS, unless it is named in LEFT_BY_NAME
# with its date and what became of it.  A named entry is a recorded act: it is counted in the gate's own sentence, which
# the runner prints at every push.
# WHAT THIS DOES NOT BOUND: the anchor itself.  Moved forward past a commit in which a row left, it hides that row.  The lock
# pins its value, so a move shows in two places; a chain of anchors, each checked against the one before, would close it and
# is not built.
NOTHING_LEAVES_FROM = "e6298271afcf081413141874361688ecbb42613f"     # read in history from this commit on (2026-11-11); what stands before it is not re-judged
LEFT_BY_NAME = {}      # the ledger's path -> {what left it: "the date -- what became of it, and why"}.  Empty on 2026-11-11.


RAISED_BY_NAME = {    # the ceiling's file -> {the entry that rose: "the date -- why"}.  Empty on 2026-11-11.
    "docs/ATTRIBUTION_BASELINE.json": {"docs/archive/paths/MECHANISM_CLASSES.md": "2026-11-13 -- the file moved under docs/archive/ with its ceiling (docs/REORGANIZATIONS.md, its third entry); the ceiling is its old path's", "docs/archive/paths/PATHS.md": "2026-11-13 -- the file moved under docs/archive/ with its ceiling (docs/REORGANIZATIONS.md, its third entry); the ceiling is its old path's", "docs/archive/philosophy/GOVERNANCE.md": "2026-11-13 -- the file moved under docs/archive/ with its ceiling (docs/REORGANIZATIONS.md, its third entry); the ceiling is its old path's", "docs/archive/philosophy/PHILOSOPHICAL_PATHS.md": "2026-11-13 -- the file moved under docs/archive/ with its ceiling (docs/REORGANIZATIONS.md, its third entry); the ceiling is its old path's"},
}


def ceiling_rises(path, now, then, since="the anchor", named=None):
    """a table of ceilings (entry -> count), as it is now and as it was at the anchor (None where it was not there then): the
    entries that stand higher now, an entry that was not listed then having stood at 0.  A ceiling may fall freely.  One that
    rose is a problem unless it is named in RAISED_BY_NAME with its date and why.  Returns (problem, note)."""
    if then is None:
        return None, ""
    named = RAISED_BY_NAME.get(path, {}) if named is None else named
    count = lambda v: v if isinstance(v, int) and not isinstance(v, bool) else 0
    rose = sorted(k for k, v in now.items() if count(v) > count(then.get(k)))
    loose = [k for k in rose if not str(named.get(k, "")).strip()]
    by_name = [k for k in rose if k not in loose]
    note = f"; {len(by_name)} ceiling(s) raised by name since {since}: " + "; ".join(f"{k} ({named[k]})" for k in by_name[:4]) if by_name else ""
    if loose:
        return (f"{len(loose)} ceiling(s) in {path} rose since {since} with no record: "
                + "; ".join(f"{k} {count(then.get(k))} -> {count(now[k])}" for k in loose[:4])
                + ". A ceiling does not rise without a recorded act: lower it again, or name it in RAISED_BY_NAME with its date and why"), note
    return None, note


# A TABLE OF WHAT IS HELD BY NAME SHORTENS FREELY AND GROWS ONLY BY A RECORDED ACT (P-820, 2026-12-27).  When a rule comes, what already breaks it is held by name, "as found".
# A name added later excuses what the rule was made to refuse, and nothing read that: the table and its lock could change in one commit.  Each table is compared with
# what it held at HELD_FROM, or, for a table that was not there yet, at the first commit of main's own line that has it; what is new needs its date and why in
# ENTERED_BY_NAME.  *What this does not reach:* a name that leaves and comes back; a table under another name than these; the code that reads a table.
HELD_FROM = "5e2e238dca3a9e4d7a9bc8dcae6277bc4d41d24b"
HELD_TABLES = {"CITES_NO_LOCK_AS_FOUND": "scripts/gates/gates.py", "CANNOT_FAIL_AS_FOUND": "scripts/gates/gates.py", "READS_NOTHING_AS_FOUND": "scripts/gates/gates.py",
               "MEMBER_SCOPE_AS_FOUND": "scripts/gates/gates.py", "IGNORED_ON_PURPOSE": "scripts/gates/gates.py", "RULE_AFTER_RECORD_AS_FOUND": "scripts/gates/gates.py",
               "NOT_SWEPT_BY_NAME": "scripts/checks/retraction_sweep.py", "STANDS_AS_FOUND": "scripts/checks/retraction_sweep.py",
               "LITERAL_PROOF_AS_FOUND": "scripts/checks/math_checks_held.py", "PRODUCER_IN_LOCK_AS_FOUND": "scripts/checks/math_checks_held.py"}
ENTERED_BY_NAME = {    # the table -> {the name that entered it: "the date -- why"}
    "STANDS_AS_FOUND": {"frontier/B1640_the_frame_audit/FINDINGS.md :: every coupling is" " degenerate at ω":
                        "2026-12-27 -- the sweep reads over a line break since that day; the audit that corrected the sentence quotes it"},
    "LITERAL_PROOF_AS_FOUND": {
        'frontier/B1215_codex_transcript_harvest/verification/tail_selection.py':
            '2026-12-31 -- Review 105, R105-3: an assert of arithmetic written out, seen since / // % and ** fold and a literal handed to a call is no longer taken as changed',
        'frontier/B1871_one_tick_or_two_acts_verified/verification/test_b1871_one_tick_or_two_acts_verified.py':
            '2026-12-31 -- Review 105, R105-3: an assert of arithmetic written out, seen since / // % and ** fold and a literal handed to a call is no longer taken as changed',
        'frontier/B1893_the_second_enforcement_series_verified_and_landed/verification/test_b1893_the_second_enforcement_series_verified_and_landed.py':
            '2026-12-31 -- Review 105, R105-3: an assert of arithmetic written out, seen since / // % and ** fold and a literal handed to a call is no longer taken as changed',
        'tests/test_b556_three_half_law.py':
            '2026-12-31 -- Review 105, R105-3: an assert of arithmetic written out, seen since / // % and ** fold and a literal handed to a call is no longer taken as changed',
        'tests/test_b713_chirality.py':
            '2026-12-31 -- Review 105, R105-3: an assert of arithmetic written out, seen since / // % and ** fold and a literal handed to a call is no longer taken as changed',
        'tests/test_wave_b931_b933.py':
            '2026-12-31 -- Review 105, R105-3: an assert of arithmetic written out, seen since / // % and ** fold and a literal handed to a call is no longer taken as changed',
    },
    "PRODUCER_IN_LOCK_AS_FOUND": {
        'tests/test_b1407_l209.py':
            '2026-12-31 -- Review 105, R105-3: a producer loaded or run by a path made inside a test function, which check two follows since that day',
        'tests/test_b1408_precision.py':
            '2026-12-31 -- Review 105, R105-3: a producer loaded or run by a path made inside a test function, which check two follows since that day',
        'tests/test_b1707_w111_on_main.py':
            '2026-12-31 -- Review 105, R105-3: a producer loaded or run by a path made inside a test function, which check two follows since that day',
        'tests/test_b511_d5.py':
            '2026-12-31 -- Review 105, R105-3: a producer loaded or run by a path made inside a test function, which check two follows since that day',
        'tests/test_b578_massey.py':
            '2026-12-31 -- Review 105, R105-3: a producer loaded or run by a path made inside a test function, which check two follows since that day',
        'tests/test_b775_phase2.py':
            '2026-12-31 -- Review 105, R105-3: a producer loaded or run by a path made inside a test function, which check two follows since that day',
    },
}


def names_in_table(src, table):
    """the names that a table bound at the top of a source holds: the members of a set or a list, the keys of a dictionary; a pair as "one :: two".  None if it is not
    bound there just once, or to something that is not written out"""
    try: binds = [n for n in ast.parse(src).body if isinstance(n, ast.Assign) and len(n.targets) == 1 and getattr(n.targets[0], "id", None) == table]
    except (SyntaxError, ValueError): return None
    if len(binds) != 1: return None
    v = binds[0].value
    if isinstance(v, ast.Call) and getattr(v.func, "id", None) in ("frozenset", "set", "tuple", "list") and len(v.args) <= 1: v = v.args[0] if v.args else ast.Tuple([], ast.Load())
    try: held = ast.literal_eval(v)
    except Exception: return None
    return {" :: ".join(map(str, x)) if isinstance(x, tuple) else str(x) for x in held}


def held_tables_growth(anchor=None, repo=None, tables=None, named=None):
    """(problem, note): the tables of HELD_TABLES as they are on the disk, against what each held first"""
    anchor, tables, named = anchor or HELD_FROM, HELD_TABLES if tables is None else tables, ENTERED_BY_NAME if named is None else named
    git, why = _since_the_anchor(anchor, repo)
    if why: return why, ""
    problems, by_act = [], 0
    for table, path in tables.items():
        try: now = names_in_table(open(os.path.join(str(repo or ROOT), path), encoding="utf-8").read(), table)
        except OSError: now = None
        if now is None: problems.append(f"{table} cannot be read in {path}: one plain statement at the top has to bind it to a table written out"); continue
        was = names_in_table(git("show", f"{anchor}:{path}").stdout, table)
        if was is None:
            for sha in git("log", "--first-parent", "--reverse", "--format=%H", f"{anchor}..HEAD", "--", path).stdout.split():
                was = names_in_table(git("show", f"{sha}:{path}").stdout, table)
                if was is not None: break
        if was is None: continue                                            # in no commit yet: these are its first names
        new = sorted(now - was); loose = [x for x in new if not str(named.get(table, {}).get(x, "")).strip()]; by_act += len(new) - len(loose)
        if loose: problems.append(f"{len(loose)} name(s) entered {table} with no record: " + "; ".join(loose[:4]))
    if problems: return "; ".join(problems) + ". A table of what is held by name grows only by a recorded act: mend what it would excuse, or name it in ENTERED_BY_NAME with its date and why", ""
    return None, f"; {len(tables)} tables of what is held by name, {by_act} name(s) entered by a recorded act" if by_act else ""


def _since_the_anchor(anchor, repo=None):
    """a runner of git in `repo`, or the reason the history cannot be read back to `anchor` (the gate then fails closed)"""
    repo = str(repo or ROOT)

    def git(*a):
        return subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True, errors="replace", timeout=180)
    if git("cat-file", "-e", anchor + "^{commit}").returncode != 0:
        return None, f"cannot verify: {anchor[:9]}, the commit the rule is read from, is not in this clone (shallow or partial)"
    if git("merge-base", "--is-ancestor", anchor, "HEAD").returncode != 0:
        return None, f"cannot verify: HEAD does not descend from {anchor[:9]}, the commit the rule is read from"
    return git, None


def versions_since(path, git, anchor, now):
    """what the JSON file at `path` was at each commit of main's own line that touched it since the anchor, in order, and `now` at the end. A version that
    cannot be read is left out. A ceiling is held to the lowest it has stood at along these, and not to its two ends alone: one that fell and rose again
    has risen, and lowering it again mends that (P-816; built 2026-12-26)"""
    out = []
    for sha in git("log", "--first-parent", "--reverse", "--format=%H", f"{anchor}..HEAD", "--", path).stdout.split():
        was = git("show", f"{sha}:{path}")
        try:
            v = json.loads(was.stdout) if was.returncode == 0 else None
        except Exception:
            v = None
        if isinstance(v, dict):
            out.append(v)
    return out + [now]


def held_since(path, keys, anchor=None, repo=None):
    """every key the page at `path` has held since the anchor: those it held at the anchor, and those on any line added to it
    after, on main's own line.  `keys(text)` reads the keys out of a text, line by line.  Returns (set, None), or (None, why
    the history cannot be read)."""
    anchor = anchor or NOTHING_LEAVES_FROM
    git, why = _since_the_anchor(anchor, repo)
    if why:
        return None, why
    then = git("show", f"{anchor}:{path}")
    held = set(keys(then.stdout)) if then.returncode == 0 else set()          # a page that was not there then held nothing
    log = git("log", "--first-parent", "--format=", "-p", "--unified=0", f"{anchor}..HEAD", "--", path)
    added = "\n".join(l[1:] for l in log.stdout.splitlines() if l.startswith("+") and not l.startswith("+++"))
    return held | set(keys(added)), None


def left_the_ledger(path, keys, text, what="row", anchor=None, repo=None, named=None):
    """what the page has held since the anchor and `text`, the page as it is now, holds no longer.  Returns (problem, note):
    a problem where something left with no record (or the history cannot be read), and a note for the gate's sentence where
    something left by name."""
    anchor = anchor or NOTHING_LEAVES_FROM
    held, why = held_since(path, keys, anchor, repo)
    if why:
        return why, ""
    named = LEFT_BY_NAME.get(path, {}) if named is None else named
    gone = sorted(held - set(keys(text)))
    loose = [k for k in gone if not str(named.get(k, "")).strip()]
    by_name = [k for k in gone if k not in loose]
    note = f"; {len(by_name)} {what}(s) left by name since {anchor[:9]}: " + "; ".join(f"{k} ({named[k]})" for k in by_name[:4]) if by_name else ""
    if loose:
        return (f"{len(loose)} {what}(s) left {path} since {anchor[:9]} with no record: " + "; ".join(str(k)[:60] for k in loose[:4])
                + ". Nothing leaves a ledger without a recorded act: put it back, or name it in LEFT_BY_NAME with its date and what became of it"), note
    return None, note


# --- gate: framing lock (GOVERNANCE §2/§8 + the campaign-banned phrasings) ---------------
BANNED = [
    "the gluing creates causal structure",
    "the universe is a figure-eight knot",
    "we derived Einstein's equations",
    "Fibonacci anyon physics",
    # "toward the full SM" stood here until 2026-11-11. It states an aim, and the owner has ruled that the aim is the goal
    # (the first of the eleven rulings confirmed to main on 2026-11-10; P-758, P-767; B1878).  What stays banned is a
    # statement of arrival: the gate `arrival-phrases`, below.
    "everything changes",
    "impossibility boundary completed",
    "dynamical derivation starts here",
    "the one kind of number the firewall permits",
]
FRAMING_EXEMPT = {"GOVERNANCE.md", "scripts/gates/gates.py", "tests/test_repo_gates.py",
                  "docs/atlas/FAILURE_ATLAS.md",   # the failure register quotes what it bans
                  # found when the gate first read a .json, 2026-11-11 (WP-0.7, PV21), and frozen as found: Review 38's audit of
                  # this gate, which quotes a banned phrase to say that the gate compares letter for letter
                  "frontier/B887_gate_audit/audit_reports.json"}
FRAMING_SCOPE_DIRS = ("docs", "frontier", "knowledge", "papers", "src", "scripts")
# 2026-11-13: speculations/, philosophy/ and story/ moved under docs/archive/ (docs/REORGANIZATIONS.md, its third entry) and are
# read there with docs/; legacy/, never in scope, moved there too and stays out of it, as it was.
FRAMING_OUT_OF_SCOPE = ("docs/archive/legacy/",)
# WP-0.7 (PV21): the gate read three kinds of file, .md, .py and .txt, and compared letter for letter.  A banned phrase in a .tex
# file passed, and so did one in capitals: B887's audit said so in August, in a .json the gate did not read.  It now reads every
# file in its folders that is text, whatever its name ends in, and compares as a reader does (_framing_plain).  What it does
# not read it counts in its sentence: a file that is not text, and a file above FRAMING_MAX_BYTES, which is data and not a page
# (the largest page on 2026-11-11 is 2.4 MB; the files above the limit are censuses, .jsonl and .json).
FRAMING_MAX_BYTES = 5_000_000


def _framing_plain(text):
    """a text as the framing gate compares it: in one letter case, its apostrophes plain, its marks of emphasis gone, and every
    run of white space a single space, so that a phrase broken over two lines is the phrase"""
    for a, b in (("\u2019", "'"), ("\u2018", "'"), ("*", ""), ("`", "")):
        text = text.replace(a, b)
    return " ".join(text.split()).casefold()


def gate_framing():
    hits = []
    # R37-1 repair: scan ALL root-level files, not a hardcoded name list --
    # the audit injected a banned phrase into WORKING_RULES.md and this gate passed
    # (root files outside the old 8-name list were never scanned).
    files = sorted(n for n in os.listdir(ROOT) if os.path.isfile(os.path.join(ROOT, n)))
    for d in FRAMING_SCOPE_DIRS:
        for dirpath, _dirs, names in os.walk(os.path.join(ROOT, d)):
            if ".git" in dirpath or "__pycache__" in dirpath:
                continue
            if (os.path.relpath(dirpath, ROOT).replace(os.sep, "/") + "/").startswith(FRAMING_OUT_OF_SCOPE):
                continue
            for n in names:
                files.append(os.path.relpath(os.path.join(dirpath, n), ROOT))
    banned = [(phrase, _framing_plain(phrase)) for phrase in BANNED]
    read = exempt = large = not_text = 0
    for rel in files:
        if rel.replace(os.sep, "/") in FRAMING_EXEMPT:
            exempt += 1
            continue
        try:
            if os.path.getsize(os.path.join(ROOT, rel)) > FRAMING_MAX_BYTES:
                large += 1
                continue
            text = _read(rel)
        except UnicodeDecodeError:
            not_text += 1
            continue
        except Exception:
            continue
        read += 1
        plain = _framing_plain(text)
        for phrase, as_read in banned:
            if as_read in plain:
                hits.append((rel, phrase))
    if hits:
        return False, hits[:10]
    return True, (f"ok ({read} text files read, in any letter case; not read: {large} above {FRAMING_MAX_BYTES // 1_000_000} MB, "
                  f"{not_text} that are not text; {exempt} that quote what the gate bans, exempt by name)")


# --- gate: claims-ledger integrity --------------------------------------------------------
LABEL_SECTIONS = ("## Proven", "## Conditional", "## Open", "## Dead", "## Certified data")


# WP-0.7 (PV20): the gate checked that a cited lock exists.  It did not ask that a row cite one: a proven row whose evidence read
# "(no lock)" passed.  Two tables of the claims page say their rows are locked -- Proven ("exact, checkable"), and Certified data
# ("test-locked") -- and each row of the two now cites a lock: a file tests/.../test_*.py, which is there and holds a test.  One
# row did not on 2026-11-11.  It is held by name, as found: a ceiling that may only shrink.
CLAIMS_LOCKED_SECTIONS = ("## Proven", "## Certified data")
CITES_NO_LOCK_AS_FOUND = frozenset(("P51",))            # its evidence names two arcs' folders and no test file (computed once here; main's handover names the same row)
_A_LOCK = re.compile(r"`(tests/[A-Za-z0-9_./]*test_[A-Za-z0-9_]+\.py)`")


def rows_that_cite_no_lock(text, sections=CLAIMS_LOCKED_SECTIONS):
    """the rows of the claims page's locked tables: (how many there are, the ids of those that cite no lock)"""
    heads = [(m.start(), m.group(0)) for m in re.finditer(r"^## .*$", text, flags=re.M)]
    n, without = 0, []
    for i, (pos, head) in enumerate(heads):
        if not head.startswith(tuple(sections)):
            continue
        body = text[pos:heads[i + 1][0] if i + 1 < len(heads) else len(text)]
        for m in re.finditer(r"^\| ([A-Z]+\d+[a-z]?) \|(.*)$", body, flags=re.M):
            n += 1
            if not _A_LOCK.search(m.group(2)):
                without.append(m.group(1))
    return n, without


def gate_claims():
    text = _read("CLAIMS.md")
    problems = []
    for sec in ("## Proven", "## Conditional", "## Open", "## Dead"):
        if sec not in text:
            problems.append(f"missing section {sec!r}")
    # R37-1 repair: every cited tests/ file anywhere in the ledger must exist --
    # the audit placed a fake E-row citing a nonexistent test in ## Certified data
    # and the old Proven-slice-only scan passed it. (Execution of the tests is BY
    # DESIGN the suite's job -- tests/test_repo_gates.py runs with every merge --
    # this gate owns citation integrity, not test verdicts.)
    for m in re.finditer(r"`(tests/[A-Za-z0-9_./]+\.py)`", text):
        if not os.path.exists(os.path.join(ROOT, m.group(1))):
            problems.append(f"evidence missing: {m.group(1)}")
    # row IDs well-formed in the four classic tables
    for row_id in re.findall(r"^\| ([A-Z]+\d+[a-z]?) \|", text, flags=re.M):
        if not re.fullmatch(r"(P|C|O|D|E)\d+[a-z]?", row_id):
            problems.append(f"malformed claim ID: {row_id}")
    # PV20: a row of a locked table cites a lock, and the lock holds a test
    n, without = rows_that_cite_no_lock(text)
    loose = [r for r in without if r not in CITES_NO_LOCK_AS_FOUND]
    if loose:
        problems.append(f"{len(loose)} row(s) of the locked tables cite no lock: " + ", ".join(loose[:6])
                        + ". A proven or certified row names the test that locks it")
    for path in sorted({m.group(1) for m in _A_LOCK.finditer(text)}):
        full = os.path.join(ROOT, path)
        if os.path.isdir(full):
            problems.append(f"a cited lock is not a file: {path} is a folder")             # P-820: a folder under a lock's name passed
        elif os.path.isfile(full) and not re.search(r"^\s*def test", open(full, encoding="utf-8", errors="replace").read(), re.M):
            problems.append(f"a cited lock holds no test: {path}")
    if problems:
        return False, problems[:10]
    held = sorted(r for r in without if r in CITES_NO_LOCK_AS_FOUND)
    healed = sorted(CITES_NO_LOCK_AS_FOUND - set(without))
    return True, (f"ok ({n} rows in the locked tables, {n - len(without)} citing a lock; {len(held)} held by name as found without one"
                  + (": " + ", ".join(held) if held else "")
                  + (f"; {len(healed)} of the table now cite one or are gone: shorten the table ({', '.join(healed)})" if healed else "") + ")")


# --- gate: the one-way firewall (no speculative room cited as claim evidence) -------------
def gate_firewall_oneway():
    text = _read("CLAIMS.md")
    bad = []
    for sec_name in ("## Proven", "## Conditional", "## Certified data"):
        if sec_name not in text:
            continue
        sec = text.split(sec_name, 1)[-1]
        for stop in LABEL_SECTIONS:
            if stop != sec_name and stop in sec:
                sec = sec.split(stop, 1)[0]
        for m in re.finditer(r"^\|.*$", sec, flags=re.M):
            row = m.group(0)
            if "speculations/" in row or "philosophy/" in row or "story/" in row:
                bad.append(row[:80])
    return not bad, bad[:5]


# --- gate: PROGRESS_LOG is append-only ----------------------------------------------------
# G1 of the advisor seat's audit (2026-11-10; reproduced on main, B1861 § 8): this gate compared the working file with the
# same file at HEAD, so it could see an uncommitted change only. A deletion that was COMMITTED passed, and at the push hook's
# clean checkout, where the working file IS HEAD's, the gate could not fail at all. It now also reads history: every commit
# on main's first-parent line after APPEND_ONLY_FROM that touches the log must keep its parent's log as a prefix, or be a
# roll-up whose removed prefix stands verbatim in that commit's own docs/progress/ archives.
APPEND_ONLY_FROM = "f31729801089e2b11e2a586899b6b1336da745fb"     # the rule is checked in history from this commit on (2026-11-10); earlier history is not read
APPEND_ONLY_WAIVED = {}             # full sha -> the owner's reason. A violating step stays in history; a waiver keeps it visible.


def _rollup_ok(old, new, archive):
    """the one constitutional exception (GOVERNANCE §9): a PREFIX of dated entries moved verbatim into the archives"""
    n = 0
    while n < min(len(new), len(old)) and new[-1 - n] == old[-1 - n]:
        n += 1
    retained = old[len(old) - n:]
    removed = old[:len(old) - n]
    if not retained.strip():
        return False, "no common suffix with the earlier log -- not an append, not a roll-up"
    k = removed.find("## 20")
    moved = removed[k:] if k >= 0 else removed
    ok = moved.strip() in archive
    # P-772 (d), 2026-12-27: what stood above the entries stays, and no entry comes in above what was kept.  Neither was read, so a roll-up could carry another change with it
    above, head = {l.strip() for l in removed[:max(k, 0)].splitlines() if l.strip()}, new[:len(new) - n]
    if ok and (above - {l.strip() for l in head.splitlines()} or re.search(r"(?m)^## 20", head)): return False, "roll-up: what stands above the entries was changed with it"
    return ok, f"roll-up: removed prefix archived verbatim: {ok}"


_LOG_ARCHIVE = re.compile(r"(?:PROGRESS|ARCHIVE)_[^/]*\.md$")      # the pages of docs/progress/ that hold what was moved out of the log; the reviews' page is not one


def append_only_problems(repo, root, waived=(), path="PROGRESS_LOG.md", limit=5, may_move=True):
    """The committed violations of append-only on `repo`'s first-parent line after `root`. A pure function of the commit
    graph: it reads no working file and no date. It FAILS CLOSED: a clone that does not hold `root`, or whose HEAD does not
    descend from it, cannot be verified and is reported so (a shallow clone must not pass with nothing checked)."""
    def git(*a):
        return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, timeout=120)
    if git("rev-parse", "--git-dir").returncode != 0:
        return ["cannot verify: not a git repository"], 0
    if git("cat-file", "-e", root + "^{commit}").returncode != 0:
        return [f"cannot verify: the rule's first commit {root[:9]} is not in this clone (shallow or partial)"], 0
    if git("merge-base", "--is-ancestor", root, "HEAD").returncode != 0:
        return [f"cannot verify: HEAD does not descend from the rule's first commit {root[:9]}"], 0
    commits = git("log", "--first-parent", "--reverse", "--format=%H", f"{root}..HEAD", "--", path).stdout.split()
    problems = []
    for c in commits:
        if c in waived:
            continue
        old, new = git("show", f"{c}^:{path}"), git("show", f"{c}:{path}")
        if old.returncode != 0:
            continue                                   # the log did not exist before this commit
        if new.returncode != 0:
            problems.append(f"{c[:9]} deletes {path}")
            continue
        if new.stdout.startswith(old.stdout):
            continue
        if not may_move:                               # an archive: nothing is moved out of it
            problems.append(f"{c[:9]} changes or removes earlier text of {path}")
            continue
        names = [f for f in git("ls-tree", "-r", "--name-only", c, "docs/progress/").stdout.split("\n") if _LOG_ARCHIVE.search(f)]
        archive = "".join(git("show", f"{c}:{f}").stdout for f in sorted(names))
        ok, why = _rollup_ok(old.stdout, new.stdout, archive)
        if not ok:
            problems.append(f"{c[:9]} changes or removes earlier text of {path} ({why})")
    return problems[:limit], len(commits)


def gate_append_only():
    """Append-only, with the one constitutional exception (GOVERNANCE §9): a quarterly
    roll-up may move a PREFIX of dated entries verbatim into docs/progress/ — the gate
    then requires (a) the live log ends with HEAD's retained suffix and (b) the removed
    prefix appears verbatim inside the docs/progress/ archives.

    Two checks. (1) HISTORY: every commit after APPEND_ONLY_FROM that touches the log is an append or a roll-up
    (`append_only_problems`); this is the check that can fail on a committed violation, and it fails closed without git
    or in a clone that cannot show the history. (2) THE WORKING FILE against HEAD, as before, for an uncommitted change."""
    problems, n = append_only_problems(ROOT, APPEND_ONLY_FROM, APPEND_ONLY_WAIVED)
    # the log's archives by the same rule (P-772, the seat's a1): what was moved there could be changed there, or taken away
    kept = _git("log", "--format=", "--name-only", f"{APPEND_ONLY_FROM}..HEAD", "--", "docs/progress/")[1].split()
    for path in sorted(p for p in set(kept) if _LOG_ARCHIVE.search(p)):
        problems += append_only_problems(ROOT, APPEND_ONLY_FROM, APPEND_ONLY_WAIVED, path=path, may_move=False)[0]
    if problems:
        return False, "; ".join(problems)
    rc, head = _git("show", "HEAD:PROGRESS_LOG.md")
    if rc != 0:
        return False, "git unavailable: the working log cannot be compared with HEAD's"
    cur = _read("PROGRESS_LOG.md")
    if cur.startswith(head):
        w = APPEND_ONLY_WAIVED                 # the re-audit's a2: a waived commit is not an append, and the sentence must say so
        return True, (f"HEAD prefix preserved; {n} commit(s) since {APPEND_ONLY_FROM[:9]}: {n - len(w)} an append or a roll-up, {len(w)} waived by name"
                      + "".join(f" [{c[:9]}: {why}]" for c, why in sorted(w.items())))
    arch_dir = os.path.join(ROOT, "docs", "progress")
    archive = ""
    if os.path.isdir(arch_dir):
        for f in sorted(os.listdir(arch_dir)):
            if _LOG_ARCHIVE.search(f):
                archive += _read(f"docs/progress/{f}")
    return _rollup_ok(head, cur, archive)


# --- gate: atlas freshness (the automatic-update invariant) --------------------------------
def gate_atlas_fresh():
    # R37-1 repair: SET equality, not cardinality -- opposite-direction drift
    # (one stale entry + one missing entry) used to cancel silently.
    data = json.loads(_read("scripts/atlas/atlas_data.json"))
    atlas_ids = set(data["probes"].keys())
    fdir = os.path.join(ROOT, "frontier")
    ids = set()
    for name in os.listdir(fdir):
        m = re.match(r"(B\d+[a-z]?)", name)
        if m and os.path.isfile(os.path.join(fdir, name, "FINDINGS.md")):
            ids.add(m.group(1))
    extra = sorted(atlas_ids - ids)[:5]
    miss = sorted(ids - atlas_ids)[:5]
    ok = not extra and not miss
    return ok, f"atlas-only={extra} dirs-only={miss}" if not ok else "ok"




# --- gate: arc verdicts (R37-1; the B877 lesson) -------------------------------------------
# Every frontier arc with a FINDINGS.md must carry a sibling arc_verdict.json -- Review 37
# found B877's verdict silently missing after a banking chain died mid-way and the retry
# resumed past the failed step. Grandfathered: the 13 arcs predating the verdict convention
# (frozen constants per GOVERNANCE house rule; additions require a logged amendment).
VERDICT_GRANDFATHERED = {
    "B58_stage1", "B834_wave3b", "B835_lock_repairs", "B836_route_negatives",
    "B837_file_drawer_audit", "B838_lexicon_regrounding", "B839_b685_residue",
    "B840_close_loose_ends", "B841_provenance_pass", "B842_face_attachment",
    "B845_spectral_inventory", "B89T_tower_route", "B89_sl4_symbolic_M4L",
    "P3_depth_exposure",   # cc3 stratum harvest 2026-07-22, pre-verdict-convention
}


def gate_arc_verdicts():
    fdir = os.path.join(ROOT, "frontier")
    missing = []
    for name in sorted(os.listdir(fdir)):
        d = os.path.join(fdir, name)
        if not os.path.isdir(d) or name in VERDICT_GRANDFATHERED:
            continue
        if os.path.isfile(os.path.join(d, "FINDINGS.md")) and \
                not os.path.isfile(os.path.join(d, "arc_verdict.json")):
            missing.append(name)
    return not missing, missing[:8] or "ok"


# --- gate: attribution hygiene -------------------------------------------------------------
_TOK = base64.b64decode(b"Y2xhdWRl").decode()          # encoded so this file passes itself
# B1226: the gate enforced ONE name out of the set the rule names, so "Anthropic", "Opus",
# "sonnet" and "fable" sat in tracked files looking clean. Word-bounded so ordinary English
# ("philanthropic", "ineffable", "magnum opus") cannot red the gate.
_VENDOR_TOKS = tuple(base64.b64decode(b).decode() for b in
                     (b"Y2xhdWRl", b"YW50aHJvcGlj", b"b3B1cw==", b"c29ubmV0", b"ZmFibGU="))
_VENDOR_RE = re.compile(r"\b(" + "|".join(_VENDOR_TOKS) + r")\b", re.I)


def _load_attr_baseline():
    """B1226 ratchet: the pre-existing occurrences are FROZEN, not forgiven. The gate reds on
    any new file and on any INCREASE in an existing one, so the footprint can only shrink.
    Clearing the backlog means editing append-only history — an owner decision, not a gate's."""
    try:
        with open(os.path.join(ROOT, "docs", "ATTRIBUTION_BASELINE.json")) as fh:
            return json.load(fh).get("frozen", {})
    except Exception:
        return {}


_ATTR_BASELINE = _load_attr_baseline()
ATTR_EXEMPT_PREFIXES = ("legacy/", ".claude/", "audit/",
                        # preserved forensic review artifacts (hash-pinned; quote seat transcript
                        # paths verbatim as provenance pins — editing them would break their seals)
                        "frontier/B742_negatives_hunt_p1/reviews/")
ATTR_EXEMPT_PREFIXES += ("docs/archive/legacy/",)   # 2026-11-13: legacy/ moved under docs/archive/ (docs/REORGANIZATIONS.md, its third entry)
ATTR_EXEMPT_FILES = {          # scanner tests that hunt the same tokens this gate hunts
    "tests/test_public_surface_scan.py", "tests/test_flagship_paper.py",
    "tests/test_sl4_dehn_filling_paper.py"}


def attribution_baseline_rise(anchor=None, repo=None, named=None):
    """PV19 (WP-0.7): a file fails this gate when it holds more vendor tokens than the baseline allows it, and the baseline is
    a tracked file that the commit adding the tokens could raise.  "The footprint can only shrink" is the baseline's own
    rule; it is now read against the baseline as it was at the anchor.  Returns (problem, note)."""
    anchor = anchor or NOTHING_LEAVES_FROM
    git, why = _since_the_anchor(anchor, repo)
    if why:
        return why, ""
    was = git("show", f"{anchor}:docs/ATTRIBUTION_BASELINE.json")
    try:
        then = json.loads(was.stdout).get("frozen", {}) if was.returncode == 0 else None
    except Exception:
        then = None                                                       # unreadable at the anchor: not re-judged
    if not isinstance(then, dict):
        return ceiling_rises("docs/ATTRIBUTION_BASELINE.json", _load_attr_baseline(), None, anchor[:9], named)
    count = lambda v: v if isinstance(v, int) and not isinstance(v, bool) else 0
    now, line = _load_attr_baseline(), [then]
    for v in versions_since("docs/ATTRIBUTION_BASELINE.json", git, anchor, {})[:-1]:
        line.append(v.get("frozen") if isinstance(v.get("frozen"), dict) else {})
    lowest = {k: min(count(v.get(k)) for v in line) for k in now}                                                   # and not as it was at the anchor alone (P-816)
    return ceiling_rises("docs/ATTRIBUTION_BASELINE.json", now, lowest, anchor[:9], named)


def gate_attribution(_anchor=None):
    rc, out = _git("ls-files")
    if rc != 0:
        return True, "git unavailable — skipped"
    hits = []
    for rel in out.splitlines():
        if rel.startswith(ATTR_EXEMPT_PREFIXES) or rel in ATTR_EXEMPT_FILES \
                or rel == "scripts/gates/gates.py":
            continue
        if not rel.endswith((".md", ".py", ".txt", ".json", ".yml", ".yaml", ".toml")):
            continue
        try:
            n = len(_VENDOR_RE.findall(_read(rel)))
            if n > _ATTR_BASELINE.get(rel, 0):
                hits.append(f"{rel} ({n} vendor tokens, baseline {_ATTR_BASELINE.get(rel, 0)})")
        except Exception:
            continue
    rc2, author = _git("log", "-1", "--format=%an")
    author_ok = (rc2 != 0) or (author.strip() == "originaxiom")
    if not author_ok:
        hits.append(f"last-commit author: {author.strip()}")
    # the owner's ruling R3 (confirmed to main 2026-11-10; the advisor seat's finding G9): the rule is about commits, and this
    # gate read only tracked files and the last commit's author.  It now reads every commit message after ATTRIBUTION_FROM.
    problems, n = attribution_history_problems(ROOT, ATTRIBUTION_FROM)
    hits += problems
    rise, note = attribution_baseline_rise(_anchor)
    if rise:
        hits.append(rise)
    return not hits, (hits[:10] if hits else f"ok ({n} commit(s) since {ATTRIBUTION_FROM[:9]} read: each by originaxiom in all four fields, no vendor token and no co-author trailer in its message)" + note)


# The rule is read in history AFTER this commit: the most recent one on the first-parent line whose message carries a vendor
# token or a co-author trailer (2026-09-16; 693 commits at or before it do).  The 696 after it, to Review 78, all pass.
ATTRIBUTION_FROM = "da25c4f497adf5b137f95e5f5ee98d6513c159d9"
_TRAILER_RE = re.compile(r"^\s*co-authored-by\s*:", re.I | re.M)


def attribution_history_problems(repo, root, limit=5):
    """(problems, commits read) for EVERY commit reachable from `repo`'s HEAD and not from `root`: each is authored `originaxiom`
    and its message carries no vendor token and no co-author trailer.  A pure function of the commit graph.  With no repository it
    reports nothing (the caller says 'skipped'); where a repository is there and the history cannot be read, it fails closed.
    As first written (B1878) it read the first-parent line only, and a commit that arrived by a merge was not read (the advisor
    seat's fourth re-audit, its cases c3 and c4: a trailer, and a foreign author, on a side branch merged in with a clean message).
    Main's history is one line, so nothing on main was affected; from B1880 every reachable commit is read, the merged ones too."""
    def git(*a):
        return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, errors="replace", timeout=120)
    if git("rev-parse", "--git-dir").returncode != 0:
        return [], 0
    if git("cat-file", "-e", root + "^{commit}").returncode != 0:
        return [f"cannot verify: the commit the attribution rule is read from, {root[:9]}, is not in this clone (shallow or partial)"], 0
    if git("merge-base", "--is-ancestor", root, "HEAD").returncode != 0:
        return [f"cannot verify: HEAD does not descend from {root[:9]}, the commit the attribution rule is read from"], 0
    fields = ("author", "author's address", "committer", "committer's address")
    us = git("log", "-1", "--format=%ae", root).stdout.strip()              # the address is read from the commit the rule is read from, and never printed
    out = git("log", "--format=%H%x00%an%x00%ae%x00%cn%x00%ce%x00%B%x01", f"{root}..HEAD").stdout
    problems, n = [], 0
    for rec in out.split("\x01"):
        if "\x00" not in rec:
            continue
        h, an, ae, cn, ce, body = rec.strip("\n").split("\x00", 5)
        n += 1
        if an.strip() != "originaxiom":
            problems.append(f"{h[:9]}: authored by {an.strip()!r}, not originaxiom")
        else:                                                               # P-812: one field of four was read
            other = next((f for f, got, want in zip(fields, (an, ae, cn, ce), ("originaxiom", us, "originaxiom", us)) if got.strip() != want), None)
            if other: problems.append(f"{h[:9]}: its {other} is not originaxiom's" + (f" ({cn.strip()!r})" if other == "committer" else ""))
        if _VENDOR_RE.search(body):
            problems.append(f"{h[:9]}: a vendor token in the commit message")
        if _TRAILER_RE.search(body):
            problems.append(f"{h[:9]}: a co-author trailer in the commit message")
    return problems[:limit], n


# --- gate: forbidden tracked artifacts -----------------------------------------------------
def gate_tracked_forbidden():
    rc, out = _git("ls-files")
    if rc != 0:
        return True, "git unavailable — skipped"
    # Cross-seat RELAY files are correspondence, not substrate, and must not be committed
    # LOOSE (at root or in docs/). Relays ARCHIVED INSIDE a frontier arc directory are that
    # arc's evidence record and are allowed — the same distinction the path guard already
    # makes for cc2_packets ("archived cross-seat packet records: history, not live code").
    #
    # WIDENED 2026-09-06 (B1290's follow-through). The rule above says "cross-seat relay
    # files"; the REGEX enforced only CC2/CC3 relays, so CC_TO_FC, CC_TO_CLOUD, CC_TO_CODEX
    # and CC_TO_ALL_SEATS were invisible to it. That is B1226's shape exactly ("the gate
    # enforced ONE vendor token of the five the standing rule names"), and it had already
    # cost two violations — BOTH committed by this bench on 2026-09-06, the day it was found.
    # The matcher now keys on a KNOWN SEAT as sender plus the relay convention's DATE stamp,
    # which is what separates a relay from docs/STRUCTURE_TO_NATURE_MASTERPLAN.md. Validated
    # both directions: 53/53 loose relays on disk matched, and the masterplan, README, and
    # arc-archived relays all correctly unmatched.
    #
    # Three loose relays predate the widening and are grandfathered — GOVERNANCE §12 forbids
    # moving banked paths ("locks, hashes, and the atlas depend on path stability"), so the
    # gate's job is to stop the NEXT one, not to relitigate these. NEW relays go inside the
    # arc directory they belong to.
    _SEAT = r"(?:CC|CC2|CC3|CLOUD|CODEX|FC|OWNER)"
    _RELAY_RE = re.compile(
        rf"^(?:docs/)?{_SEAT}(?:_[A-Z0-9]+)?_TO_[A-Z0-9_]+_\d{{4}}-\d{{2}}-\d{{2}}.*\.md$")
    # 2026-11-13: the three grandfathered relays were removed from the tree (git keeps them; the last commit to hold them
    # is 5e7f335c9) under GOVERNANCE section 12's rule for a physical move (docs/REORGANIZATIONS.md, its first entry; scripts/reorganize/root_2026_11_13.py). The
    # set is empty and stays empty: a relay at the root or loose in docs/ fails this gate.
    GRANDFATHERED_RELAYS = set()
    # 2026-11-26 (the framework's thin path, T7; draft 1 section 9, agreed by the author: the intake runs on GitHub
    # Actions): the one workflow file that may be tracked. Every other path under .github/ is still forbidden.
    GITHUB_ALLOWED = {".github/workflows/intake.yml"}
    bad = [f for f in out.splitlines()
           if (f.startswith(".github/") and f not in GITHUB_ALLOWED) or f == "Archive.zip"
           or (f.startswith("papers/flagship/a-self-generating-object") and f.endswith(".pdf"))
           or (_RELAY_RE.match(f) and os.path.basename(f) not in GRANDFATHERED_RELAYS)]
    return not bad, bad


# --- the decadal review counter ------------------------------------------------------------
REVIEWS = "docs/progress/REVIEWS.md"
REVIEW_EVERY = 20  # raised from 10 (owner, 2026-07-14): merge cadence densified; ~10 fired too often


def review_anchor_unresolved():
    """(Review 91, reader B; main's M98) the last anchor of REVIEWS.md when it names no commit this clone holds, else None.
    The two review gates passed as if no review had ever been entered when the count could not be made"""
    text = _read(REVIEWS) if os.path.exists(os.path.join(ROOT, REVIEWS)) else ""
    anchors = [sha for sha, _ in review_anchors(text)]
    if anchors and _git("rev-list", "--first-parent", "--count", f"{anchors[-1]}..HEAD")[0] != 0:
        return anchors[-1]
    return None


# WHAT AN ANCHOR IS, AND WHO MAY SET THE COUNT (P-806, the advisor seat's audit of 2026-11-11; built 2026-12-26, main's M177). The block of an overdue review
# could be switched off in two ways: any "anchor-commit: <sha>" anywhere on the reviews' page was the last review's anchor, in a sentence too; and
# OA_REVIEW_MERGES set the count in any shell. An anchor is now the FIRST one of a review that was entered, on a line of its own or in the review's heading; and
# the variables that stand in for the record are for a test, which pytest says in PYTEST_CURRENT_TEST. Outside a test the gate refuses while one is set.
_ENTERED_HEAD = re.compile(r"^#{1,2} Review \d+\b(?! \(opened)[^\n]*$", re.M)
_ANCHOR_LINE = re.compile(r"^(?:#{1,2} Review [^\n]*|\s*(?:[-*]\s+)?\**)anchor-commit: `?([0-9a-f]{7,40})`?", re.M)


def review_anchors(text):
    """[(sha, where it ends)]: the first anchor of each review entered, in the order of the page"""
    heads = [m.start() for m in re.finditer(r"^#{1,2} Review \d+\b[^\n]*$", text or "", re.M)] + [len(text or "")]
    out = []
    for a, b in zip(heads, heads[1:]):
        if _ENTERED_HEAD.match(text, a):
            m = _ANCHOR_LINE.search(text, a, b)
            if m:
                out.append((m.group(1), m.end()))
    return out


def stand_in(name):
    """(the value of a variable that stands in for the record, what is wrong): a value under a test, a refusal outside one"""
    v = os.environ.get(name)
    if not v:
        return None, None
    if "PYTEST_CURRENT_TEST" not in os.environ:
        return None, "%s is set outside a test: it would stand in for the record. Unset it" % name
    return v, None


def review_status():
    """(merges_since_last_review, due?) counted on main's first-parent chain."""
    text = _read(REVIEWS) if os.path.exists(os.path.join(ROOT, REVIEWS)) else ""
    anchors = [sha for sha, _ in review_anchors(text)]
    if not anchors:
        return None, False
    rc, out = _git("rev-list", "--first-parent", "--count", f"{anchors[-1]}..HEAD")
    if rc != 0:
        return None, False
    n = int(out.strip() or 0)
    return n, n >= REVIEW_EVERY


def _carry_leaks(text):
    """R50's carry-continuity core (unit-tested in test_review_carry_gate.py).
    For every `- [>]` item in a NON-latest action block whose line names a review key
    (R<nn>-<m>), that key must reappear SOMEWHERE LATER in the file (a later block or a
    later review's body). A [>] whose key never recurs is a SILENT DROP — exactly how
    R48-4..10 vanished (R49 named none of them) and how R46-6/7/11 evaporated (carried
    'to R47-10', whose content was a different item). Enforced from Review 46 onward
    (older blocks predate the key convention)."""
    leaks = []
    for m in re.finditer(r"### Action items \(Review (\d+)\)\n", text):
        rev = int(m.group(1))
        if rev < 46:
            continue
        block_start = m.end()
        nxt = text.find("### Action items (Review", block_start)
        block_end = nxt if nxt != -1 else len(text)
        if nxt == -1:
            continue  # the latest block: its carries are the live queue, not leaks
        block = text[block_start:block_end].split("anchor-commit")[0]
        rest = text[block_end:]
        for line in re.findall(r"^- \[>\].*$", block, re.M):
            for key in re.findall(r"\bR\d+-\d+\b", line):
                # the item's own key (R<rev>-<m>) or a carried ancestor key must recur later
                if key not in rest:
                    leaks.append(f"Review {rev}: carried item key {key} never recurs later — silent drop")
                    break
    return leaks


def gate_review_actions():
    """GOVERNANCE §15: action-item blocks in REVIEWS.md. Any block that is
    NOT the latest must contain zero open `- [ ]` items (resolved `[x]` or
    carried `[>]` only). The latest block's open count is advisory.
    R50 extension: carried `[>]` items must RECUR later by key (see _carry_leaks) —
    the carry chain leaked twice (R46-6/7/11 mis-keyed; R48-4..10 silently dropped)
    while this gate stayed green, because it never verified continuity."""
    path = os.path.join(ROOT, REVIEWS)
    if not os.path.exists(path):
        # FAIL-CLOSED (restart-resistance audit): deleting REVIEWS.md silently disabled BOTH
        # this gate and views-fresh. The review register is constitutive (GOVERNANCE §15).
        if os.path.isdir(os.path.dirname(path)):
            return False, "docs/progress/ exists but REVIEWS.md is MISSING -- §15 register gone"
        return True, "no docs/progress/ yet"
    text = _read(REVIEWS)
    # Split on the block HEADERS and take everything up to the next section, rather than matching a
    # contiguous run of "- [.]" lines. Action items wrap onto continuation lines, and the old regex
    # stopped at the first one -- so for recent reviews it saw ONE item each and reported 0 open
    # items in superseded blocks when the true count was 13 (B844). Fail-open by drift, same class
    # as B827's: the gate was sound when every item fit on one line.
    parts = re.split(r"### Action items \(Review [^)]+\)\n", text)
    blocks = [p.split("\n## ")[0].split("anchor-commit")[0] for p in parts[1:]]
    if not blocks:
        return True, "no action-item blocks yet (pre-§15 reviews)"
    stale_open = 0
    for b in blocks[:-1]:
        stale_open += len(re.findall(r"^- \[ \]", b, re.M))
    if stale_open:
        return False, (f"{stale_open} open item(s) in a superseded review's "
                       "block — resolve [x] or carry [>] them")
    leaks = _carry_leaks(text)
    if leaks:
        return False, "; ".join(leaks[:4])
    latest_open = len(re.findall(r"^- \[ \]", blocks[-1], re.M))
    return True, f"ok ({latest_open} open in the latest block, advisory; carry chain continuous)"



# --- gate: navigation-view freshness (owner, 2026-07-29; Review 32) --------------------------
# GOVERNANCE §12 ("freeze the substrate; GENERATE THE VIEWS") + §15 (reviews).
# The decadal review must REFRESH the navigation views, not just the ledgers. Review 32 found
# MASTERPLAN 25 days / ~55 arcs stale, LEAD_REGISTER listing already-closed items as its top
# HIGH targets, and the Maass work off-register for four arcs because nobody could see the
# register was stale. A written rule did not prevent that; this gate does.
VIEWS = (
    "README.md",          # the front door: it described B152–B230 as "the frontier" at Review 32
    # "ROADMAP.md" and "docs/MASTERPLAN.md" are retired since 2026-12-26 (main's M176): the reviews had added a view to each for five months, the newest at
    # the end of a thousand lines. The plan and where it stands are docs/THE_ROADMAP_2026-12-01.md and docs/THE_PATH.md
    "docs/THE_PATH.md",
    "docs/CAMPAIGN_STATUS.md",
    "docs/LEAD_REGISTER.md",
    # "docs/OPEN_PROBLEMS.md" is retired since 2026-12-26 (the reading for Review 100): docs/THE_PATH.md has the questions, docs/POINT_REGISTER.md the points
    "docs/PRICED_DOORS.md",
    "docs/OPEN_LEADS.md",
)


def gate_views_fresh():
    """Every navigation view must have been touched at or after the LAST review anchor.
    Zero commits touching a view since the anchor == that review did not refresh it."""
    path = os.path.join(ROOT, REVIEWS)
    if not os.path.exists(path):
        # FAIL-CLOSED (restart-resistance audit): deleting REVIEWS.md silently disabled BOTH
        # this gate and views-fresh. The review register is constitutive (GOVERNANCE §15).
        if os.path.isdir(os.path.dirname(path)):
            return False, "docs/progress/ exists but REVIEWS.md is MISSING -- §15 register gone"
        return True, "no docs/progress/ yet"
    anchors = [sha for sha, _ in review_anchors(_read(REVIEWS))]
    if not anchors:
        return True, "no review anchor yet"
    anchor = anchors[-1]
    stale = []
    for v in VIEWS:
        if not os.path.exists(os.path.join(ROOT, v)):
            continue
        rc, out = _git("rev-list", "--count", f"{anchor}..HEAD", "--", v)
        if rc == 0 and int(out.strip() or 0) == 0:
            stale.append(os.path.basename(v))
    if stale:
        return False, ("not refreshed since the last review anchor: "
                       + ", ".join(stale) + " — the review must regenerate the views")
    return True, "ok"


# --- gate: arc-ID collisions (owner, 2026-07-29; Review 32) ----------------------------------
# Five documented collisions (B788 three-way, B793 two-way, B372, L108, and the B569-B574
# renumbering the repo already records). TWO were created in a single session, costing a
# duplicated Step-2 computation and two renumbering rulings.
# Historical collisions predating the gate. GOVERNANCE §12 forbids renaming banked paths
# ("zero file moves"), so these are GRANDFATHERED explicitly rather than fixed — auditable and
# versioned, per this file's design rule. NEW collisions still fail.
# P-420 phase 0 (2026-10-29): the folder pattern below read only a lower-case suffix, so B89T_tower_route (an upper-case
# suffix, carrying "id": "B89") collided with B89_sl4_symbolic_M4L unseen. The pattern now reads either case; B89 is
# historical (both folders banked in June) and is grandfathered beside B58.
GRANDFATHERED_IDS = frozenset({"B58", "B89"})


def gate_id_collisions():
    """No NEW frontier arc directory may share a B-number with another.

    Historical collisions are grandfathered (§12 forbids renaming banked paths); the gate's
    job is to stop the next one. Two were created in a single session (2026-07-28/29), costing
    a duplicated Step-2 computation and two renumbering rulings."""
    fdir = os.path.join(ROOT, "frontier")
    if not os.path.isdir(fdir):
        # FAIL-CLOSED (restart-resistance audit): frontier/ is the lab bench; its absence in
        # this repository means a broken checkout, not a repository without arcs.
        return False, "frontier/ is MISSING -- broken checkout, not an empty lab bench"
    seen, dups = {}, []
    for name in sorted(os.listdir(fdir)):
        if not os.path.isdir(os.path.join(fdir, name)):
            continue
        m = re.match(r"(B\d+)[A-Za-z]?_", name)
        if not m:
            continue
        bid = m.group(1)
        if bid in seen:
            if bid not in GRANDFATHERED_IDS:
                dups.append(f"{bid}: {seen[bid]} vs {name}")
        else:
            seen[bid] = name
    if dups:
        return False, "arc-ID collision — " + "; ".join(dups)
    nxt = max((int(k[1:]) for k in seen), default=0) + 1
    return True, f"ok ({len(seen)} arcs, next free B{nxt})"


def gate_knowledge_index():
    """Every knowledge/K*.md must appear in knowledge/INDEX.md, and vice versa.

    INDEX.md is the knowledge layer's only entry point: an explainer missing from it is
    invisible to a reader and effectively unwritten. Four had drifted out (K021-K024,
    caught in the Review 32 sweep) because rows are appended by hand. Checked both ways --
    an indexed row whose file is gone is a dead link, the same defect mirrored."""
    kdir = os.path.join(ROOT, "knowledge")
    index = os.path.join(kdir, "INDEX.md")
    if not os.path.isfile(index):
        # FAIL-CLOSED (2026-07-29 restart-resistance audit): this gate previously PASSED when
        # the very index it guards was deleted -- verified by deleting it in a fresh clone.
        # A gate that goes quiet when its subject vanishes is worse than no gate.
        if os.path.isdir(kdir):
            return False, ("knowledge/ exists but INDEX.md is MISSING -- the layer's only entry "
                           "point is gone")
        return True, "no knowledge/ layer"
    on_disk = {m.group(1) for f in os.listdir(kdir)
               if (m := re.match(r"(K\d{3})_.*\.md$", f))}
    body = _read(index)
    indexed = set(re.findall(r"\bK(\d{3})\b", body))
    indexed = {f"K{n}" for n in indexed}
    missing = sorted(on_disk - indexed)
    dangling = sorted(indexed - on_disk)
    problems = []
    if missing:
        problems.append("not in INDEX: " + ", ".join(missing))
    if dangling:
        problems.append("in INDEX but no file: " + ", ".join(dangling))
    if problems:
        return False, "knowledge index drift — " + "; ".join(problems)
    return True, f"ok ({len(on_disk)} explainers, all indexed)"


def gate_path_refs():
    """Every backticked repo-path cited in a tracked .md must resolve.

    The repo cites its artifacts as backticked paths (~1300) far more than as markdown links
    (~32), so this covers the reference graph a link-checker misses. Resolution is tried
    repo-root-relative AND relative to the citing file's own directory (the B600 packet README
    legitimately cites its own `scripts/engine.py`). Exemptions for append-only history and
    hash-pinned seals live in the checker module, documented there.

    NB the checker lives under scripts/checks/, not scripts/audit/: .gitignore line 11 is a
    bare `audit/`, which is UNANCHORED and so swallows any directory named audit at any
    depth. A scripts/audit/ would be silently untracked and the gate would soft-skip on a
    fresh clone -- passing while checking nothing."""
    sys.path.insert(0, os.path.join(ROOT, "scripts", "checks"))
    try:
        import check_path_references as cpr
    except Exception as exc:
        # FAIL-CLOSED, deliberately. The near-miss above (a scripts/audit/ copy would have been
        # silently gitignored) showed that "module missing" is exactly the state in which this
        # gate must not report ok — a gate that soft-skips when its checker vanishes passes
        # while checking nothing, which is worse than having no gate at all.
        return False, f"path-reference checker missing or unimportable: {exc}"
    finally:
        sys.path.pop(0)
    total, bad = cpr.scan()
    if bad:
        pairs = sorted({f"{r} -> {t}" for r, t in bad})
        return False, f"{len(pairs)} unresolved path citation(s): " + "; ".join(pairs[:5])
    return True, f"ok ({total} citations resolve)"


# NAME = Path(__file__).resolve().parent  |  .parents[k]  |  either followed by / "a" / "b" (a base inside another folder)
_FILE_BASE = re.compile(r'^(\w+)\s*=\s*(?:pathlib\.)?Path\(__file__\)(?:\.resolve\(\))?\.(parent|parents\[(\d+)\])'
                        r'((?:\s*/\s*"[^"]+")*)(?=\s*(?:$|;|#))', re.M)


_OS_DIR = r'os\.path\.dirname\(\s*(?:os\.path\.abspath\(\s*__file__\s*\)|__file__)\s*\)'
_OS_BASE = re.compile(r'^(\w+)\s*=\s*(' + _OS_DIR + r'|os\.path\.dirname\(\s*' + _OS_DIR + r'\s*\))\s*$', re.M)


def _file_relative_refs(rel, txt):
    """The paths a file reads relative to ITSELF, in the two idioms the record uses:
    `HERE = pathlib.Path(__file__).resolve().parent`, then `HERE / "a" / "b"`; and
    `HERE = os.path.dirname(os.path.abspath(__file__))`, then `os.path.join(HERE, "a", "b")` (or the dirname inline)."""
    out = set()

    def add(base, parts):
        out.add(os.path.normpath(os.path.join(base, *parts)).replace(os.sep, "/"))
    for m in _FILE_BASE.finditer(txt):
        up = 1 if m.group(2) == "parent" else int(m.group(3)) + 1
        base = rel
        for _ in range(up):
            base = os.path.dirname(base)
        base = os.path.join(base, *re.findall(r'"([^"]+)"', m.group(4)))
        for ch in re.finditer(r'(?<![\w.])%s((?:\s*/\s*"[^"]+")+)' % re.escape(m.group(1)), txt[:m.start()] + txt[m.end():]):
            add(base, re.findall(r'"([^"]+)"', ch.group(1)))
    here = os.path.dirname(rel)
    bases = {}
    for m in _OS_BASE.finditer(txt):
        bases[m.group(1)] = os.path.dirname(here) if m.group(2).count("dirname") == 2 else here
    for name, base in bases.items():
        for ch in re.finditer(r'os\.path\.join\(\s*%s\s*((?:,\s*"[^"]+"\s*)+)\)' % re.escape(name), txt):
            add(base, re.findall(r'"([^"]+)"', ch.group(1)))
    for ch in re.finditer(r'os\.path\.join\(\s*' + _OS_DIR + r'\s*((?:,\s*"[^"]+"\s*)+)\)', txt):
        add(here, re.findall(r'"([^"]+)"', ch.group(1)))
    return out


def _git_would_ignore(paths):
    """which of these repository-relative paths git would ignore, whether or not they exist on disk"""
    if not paths:
        return set()
    import subprocess
    r = subprocess.run(["git", "-C", str(ROOT), "check-ignore", "--no-index", "--stdin"], input="\n".join(sorted(paths)) + "\n",
                       capture_output=True, text=True)
    return {l for l in r.stdout.split("\n") if l}


# The files that git ignores and a lock names on purpose, each with why (P-757, 2026-12-27).
IGNORED_ON_PURPOSE = {
    "docs/workdesk/the_ledger_desk.html": "tests/test_workdesk_builds.py builds the page in a folder of its own, and reads this one only where somebody has made it",
    "frontier/B1854_the_tubes_tau_beyond_k1_on_main/verification/_e94_never_created_run.log": "tests/test_tracked_deps_locks.py says that it is not there, and plants a lock that names it",
    "frontier/B1862_the_audits_first_corrections/verification/never_created_run.log": "the arc's lock says that it is not there, and plants a lock that names it",
}


def gate_tracked_deps(_plant=None):
    """Every repo path a tracked test/script names must itself be TRACKED, not merely present.

    E57 (B1238, 2026-09-02): B1237 committed `tests/test_paper_ledger_counts.py` and pushed it
    with the tool it runs, `scripts/checks/paper_ledger_counts.py`, still untracked -- the
    file sat on the bench, so the local suite was green and `path-refs` resolved it; only a
    fresh clone would have redded. This is the complement of `path-refs`: that gate asks
    "does the cited path exist?", this one asks "does git HAVE it?". Scope is tracked .py
    under tests/ and scripts/ (the executable reference graph); a path is checked only when it
    exists on disk (a missing path is `path-refs`' business, or an intentional skipif).
    Fail-closed if git is unavailable -- an index we cannot read is not an index we may vouch for.

    E94, second scope (Review 77, 2026-11-10): a LOCK -- a tracked test_*.py under tests/ or frontier/ -- is also read for
    the paths it names relative to its own file (`HERE / "run.txt"`).  B1671's three logs (Review 73) and B1854's three
    (Review 77) were read that way and ignored by `*.log`, so each lock passed at home and failed on a fresh clone, and
    this gate saw neither: it read only tests/ and scripts/ and only repo-root paths.  Scripts are left out on purpose:
    a generator may keep an ignored cache; a lock may not depend on one.  `_plant` is the control's door: one more
    (path, text) pair read as if tracked.

    Third scope, the same day (main's own planted run of the advisor seat's PV25): as first widened, the gate flagged a
    lock's path only when the file was ON DISK and untracked, so it could fire on the author's tree and never in a clean
    checkout, which is where the push hook runs it.  A lock's own-directory path that git WOULD IGNORE is now refused
    whether or not the file exists; and the `os.path.join(os.path.dirname(__file__), ...)` idiom is read as well.

    Fourth scope (main's M162, 2026-12-25): a lock, or a script a lock runs, that reaches into a FOLDER git ignores is refused
    however the path is put together.  A lock of B1957 read a helper through `V.parents[2] / "audit" / "claims"` from 2026-11-18
    on, and could pass on one machine only; the shapes read above are written out, and this one was not among them.  The paths
    are worked out from the syntax by scripts/checks/ignored_reach.py, which says what it cannot see.
    """
    rc, out = _git("ls-files")
    if rc != 0:
        return False, f"git ls-files failed: {out[:80]}"
    tracked = set(out.split("\n"))
    lit = re.compile(r"(?:scripts|frontier|docs|tests|data|paper)/[\w./-]+\.(?:py|sh|json|md|txt|csv)")
    chain = re.compile(r'ROOT(?:\s*/\s*"[^"]+")+')
    try:
        ir = sys.modules.get("ignored_reach_for_the_gate")
        if ir is None:                                     # kept: it remembers how each file reads
            import importlib.util
            spec = importlib.util.spec_from_file_location("ignored_reach_for_the_gate", os.path.join(str(ROOT), "scripts", "checks", "ignored_reach.py"))
            ir = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(ir)
            sys.modules["ignored_reach_for_the_gate"] = ir
    except Exception as exc:
        return False, f"scripts/checks/ignored_reach.py cannot be read: {exc}"          # fail-closed, as path-refs does
    bad, absent = {}, {}
    sources = sorted(tracked) + ([_plant[0]] if _plant else [])
    for rel in sources:
        core = rel.startswith(("tests/", "scripts/")) and rel.endswith(".py")
        lock = rel.startswith(("tests/", "frontier/")) and os.path.basename(rel).startswith("test_") and rel.endswith(".py")
        if not (core or lock):
            continue
        try:
            txt = _plant[1] if (_plant and rel == _plant[0]) else _read(rel)
        except OSError:
            continue                                   # deleted-but-tracked: not this gate's class
        refs = set()
        if core:
            refs |= set(lit.findall(txt))
            for ch in chain.findall(txt):
                refs.add("/".join(re.findall(r'"([^"]+)"', ch)))
        own = _file_relative_refs(rel, txt) if lock else set()
        refs |= own
        for r in refs:
            if r not in tracked and os.path.isfile(os.path.join(ROOT, r)):
                bad.setdefault(r, rel)
        if lock:                                       # P-757 (the seat's PV32): and, for what git ignores, those put together from names, `V = A / "verification"`, `V / "run.log"`
            named = (ir.read(rel, txt) or [()])[0]
            own = own | {q for p in named if ir.OPEN not in p and not re.search(r"[*?\[\]\n]", p) for q in (os.path.normpath(p.lstrip("/")),)
                    if re.search(r".\.\w+$", os.path.basename(q)) and not q.startswith("..") and "/" in q and (q not in IGNORED_ON_PURPOSE or _plant and rel == _plant[0])}
        for r in own:
            if r not in tracked and not os.path.isdir(os.path.join(ROOT, r)):
                absent.setdefault(r, rel)
    for r in sorted(_git_would_ignore(set(absent) - set(bad))):
        bad.setdefault(r, absent[r] + " (git ignores this path: a clean checkout will not have it)")
    # a plant is read with the tree as it stands; without one, every lock is
    reach = ir.problems(tracked | ({_plant[0]} if _plant else set()), lambda r: _plant[1] if _plant and r == _plant[0] else _read(r), ROOT,
                        [_plant[0]] if _plant and ir.is_lock(_plant[0]) else [] if _plant else None)
    if reach and not bad:
        return False, f"{len(reach)} reach(es) into an ignored folder: " + "; ".join(reach[:5])
    if bad:
        pairs = [f"{r} <- {src}" for r, src in sorted(bad.items())]
        return False, f"{len(pairs)} untracked-but-referenced path(s): " + "; ".join(pairs[:5])
    return True, "ok"


_LOCK_FILE = re.compile(r"(^|/)test_[^/]*\.py$")


def locks_that_left(anchor=None, repo=None, named=None):
    """the lock files (tracked files named test_*.py, in tests/ or in an arc) the repository has held since the anchor and
    holds no longer.  A lock that was moved is where it went, and has not left.  Returns (problem, note), as left_the_ledger
    does; the named ones are under "locks" in LEFT_BY_NAME."""
    anchor = anchor or NOTHING_LEAVES_FROM
    repo = str(repo or ROOT)
    git, why = _since_the_anchor(anchor, repo)
    if why:
        return why, ""
    held = {n for n in git("ls-tree", "-r", "--name-only", anchor).stdout.splitlines() if _LOCK_FILE.search(n)}
    moved = {}
    log = git("log", "--first-parent", "--reverse", "-M", "--name-status", "--format=", f"{anchor}..HEAD", "--", ":(glob)**/test_*.py")
    for line in log.stdout.splitlines():
        parts = line.split("\t")
        if parts[0].startswith("R") and len(parts) == 3:
            moved[parts[1]] = parts[2]
            held.add(parts[2])
        elif parts[0].startswith(("A", "C")):
            held.add(parts[-1])
    tracked = set(git("ls-files", "--", ":(glob)**/test_*.py").stdout.splitlines())

    def there(n):
        return n in tracked and os.path.isfile(os.path.join(repo, n))

    def still(n, seen=()):
        return there(n) or (n in moved and n not in seen and still(moved[n], seen + (n,)))
    named = LEFT_BY_NAME.get("locks", {}) if named is None else named
    gone = sorted(n for n in held if not still(n))
    loose = [n for n in gone if not str(named.get(n, "")).strip()]
    by_name = [n for n in gone if n not in loose]
    note = f"; {len(by_name)} lock file(s) left by name since {anchor[:9]}: " + "; ".join(f"{n} ({named[n]})" for n in by_name[:4]) if by_name else ""
    if loose:
        return (f"{len(loose)} lock file(s) left the repository since {anchor[:9]} with no record: " + "; ".join(loose[:4])
                + ". A lock is not deleted without a recorded retirement: put it back, or name it under 'locks' in LEFT_BY_NAME with its date and why"), note
    return None, note


# WP-0.7 (PV24): the checker listed an assert between two literals "for review", and the gate refused only a test with no assert
# and a tautology.  A test whose only assert was `assert 1 != 2` passed; main has one, by that name.  The checker now has a fourth
# class, CANNOT-FAIL: a test in which no assert can fail, each being made of literals alone and true.  The gate refuses it.  One
# literal assert among real ones stays in the review queue, as before.  The scan had read tests/ only; it now reads the arcs'
# own locks as well, and all four classes apply there.  The tests of this class that stood on 2026-11-11 are held by name, as
# found: a ceiling that may only shrink.  Mending one (an assert on something computed) takes it off this list.
CANNOT_FAIL_AS_FOUND = frozenset((          # 26 test functions, as found on 2026-11-11: computed once by the checker's class, each then read once; not independently checked
    "tests/test_b1017_recount.py::test_the_two_closings_differ_on_both_discriminants",
    "tests/test_b1233_zai_audit.py::test_class_bit_is_not_our_c",
    "tests/test_b1233_zai_audit.py::test_two_is_inert_in_both_ends_and_splits_in_the_meeting",
    "tests/test_b1255_generation_type.py::test_the_dimension_count_that_closes_the_single_27_route",
    "tests/test_b1407_l209.py::test_branch_B_dies_on_the_tie",
    "tests/test_b237_silver_2O.py::test_2O_is_double_cover_of_S4_order",
    "tests/test_b428_spin_walls.py::test_involution_cascade", "tests/test_b521.py::test_gateA_seam_disc_minus15",
    "tests/test_b545.py::test_c1_class_on_level", "tests/test_b553.py::test_sl5_dimension_is_n2_minus_1_not_rank",
    "tests/test_b568_results.py::test_aq4_salience_exists", "tests/test_b582_chiral_play.py::test_closure_dimension_is_full",
    "tests/test_b709_turok.py::test_monodromy_is_hyperbolic_not_a_bang",
    "tests/test_b710_thimbles.py::test_orbit_counts_differ", "tests/test_b714_spine.py::test_no_order3_symmetry_route",
    "tests/test_b723_observer.py::test_observer_is_a_phase_transition_not_one_state",
    "tests/test_b724_seeing.py::test_Path1_only_common_integer_is_forced_prime_3",
    "tests/test_b736_abc.py::test_P2_H3_is_not_hermitian_symmetric_so_no_shimura",
    "tests/test_b736_abc.py::test_P3_zero_SM_parameters_reduced",
    "tests/test_b754_p2_spectral.py::test_tomb_l277_golden_weld_census",
    "tests/test_b754_p2_spectral.py::test_wall1_cusp_cm_disc_separates",
    "tests/test_b754_p2_spectral.py::test_wall1_palette_sizes", "tests/test_b769_audit.py::test_aut_v4_is_s3",
    "tests/test_b776_b685.py::test_symprod_trajectory_to_anchor", "tests/test_b778_cleanup.py::test_darkhyp_count_identity",
    "tests/test_b980_k3_conflation.py::test_the_three_dimensional_ratio_is_ell_over_G",
))


READS_NOTHING_AS_FOUND = frozenset((          # 16 test functions, as found on 2026-12-27 and each read (P-820): they read nothing from outside themselves and work nothing out
    "tests/test_b524.py::test_dgg_gauge_rank_is_abelian",
    "tests/test_b528.py::test_sl2_gauge_rank_is_one_abelian",
    "tests/test_b568_results.py::test_aq2_latency_values",
    "tests/test_b695_e3_close.py::test_opposite_al_signs_are_generic_even_rank",
    "tests/test_b706_rung2.py::test_rung2_kind_mismatch_discrete_vs_continuous",
    "tests/test_b709_turok.py::test_dimensionful_no_go",
    "tests/test_b714_spine.py::test_incommensurable_blocks_close_the_generation_triple",
    "tests/test_b714_spine.py::test_object_authored_region_is_rungs_0_to_6",
    "tests/test_b714_spine.py::test_values_layer_is_negative",
    "tests/test_b716_time_gap.py::test_H3_isotropic_no_time_axis",
    "tests/test_b716_time_gap.py::test_child_washes_out_the_being",
    "tests/test_b717_observer_emergence.py::test_child_washes_out_the_being",
    "tests/test_b721_thermal.py::test_being_z2_is_quotient_not_subtorsor",
    "tests/test_b724_seeing.py::test_C2_three_H1_incommensurable_not_spatial_triad",
    "tests/test_b724_seeing.py::test_C5_two_bits_cannot_parametrize_19_continuous",
    "tests/test_qp3_integration.py::test_sl2_off_block_zero",
))


def gate_test_vacuity(_anchor=None):
    """No test may be unconditionally-passing: no NO-ASSERT, no TAUTOLOGY.

    The programme's ledger already carries this failure twice (E31 vacuous verification; MB12
    check-the-criterion-can-fail), and a 2026-07-29 sweep found 8 live instances -- among them a
    'cross-seat check' comparing two hand-typed copies of the same dict, and an F11 'grep-
    verifiable' lock that counted marker hits and then executed `pass`. Every underlying claim
    turned out TRUE, so nothing banked was falsified; the locks simply were not locking.

    Only the two hard classes gate. The checker's BOTH-LITERAL class needs human judgement (a
    deliberate data-lock like `assert 52 + 26 == 78` also cannot fail but is documentation, not
    a defect), so it is reported, not enforced."""
    sys.path.insert(0, os.path.join(ROOT, "scripts", "checks"))
    try:
        import check_test_vacuity as ctv
    except Exception as exc:
        return False, f"vacuity checker missing or unimportable: {exc}"   # fail-closed
    finally:
        sys.path.pop(0)
    r = ctv.read_locks()                                 # every tracked lock: tests/, and the arcs' own
    total, elsewhere = r["total"]["tests"], r["total"]["elsewhere"]
    both_lit = [x for x in r["BOTH-LITERAL"] if x.startswith("tests/")]
    problems = r["NO-ASSERT"] + r["TAUTOLOGY"]
    if problems:
        return False, f"{len(problems)} unconditionally-passing test(s): " + \
                      "; ".join(problems[:5])
    # PV24: a test in which no assert can fail
    new = [t for t in r["CANNOT-FAIL"] if t not in CANNOT_FAIL_AS_FOUND]
    if new:
        return False, (f"{len(new)} test(s) in which no assert can fail: " + "; ".join(new[:5])
                       + ". Each assert is made of literals alone: assert on something the test computes")
    # PV31: a test that is switched off
    if r["SWITCHED-OFF"]:
        return False, (f"{len(r['SWITCHED-OFF'])} test(s) that never run, or cannot fail, whatever is the case: " + "; ".join(r["SWITCHED-OFF"][:5])
                       + ". Say when it is to be skipped (skipif, or a skip under an if), make an expected failure strict, or take the test out")
    # P-820: a test that reads nothing and works nothing out
    idle = [t for t in r["READS-NOTHING"] if t not in READS_NOTHING_AS_FOUND]
    if idle:
        return False, (f"{len(idle)} test(s) that read nothing from outside themselves and work nothing out: " + "; ".join(idle[:5])
                       + ". Such a test had its answer when it was written. Let it read what it is about (the page, a kept run, the program), or work it out")
    # PV12 (WP-0.7): this gate counts the tests that cannot fail among the tests present, and with every lock deleted it
    # counted none among none and passed.  A lock does not leave without a recorded retirement.
    gone, note = locks_that_left(_anchor)
    if gone:
        return False, gone
    held = [t for t in r["CANNOT-FAIL"] if t in CANNOT_FAIL_AS_FOUND]
    healed = len(CANNOT_FAIL_AS_FOUND) - len(held) if held else 0
    return True, (f"ok ({total} tests, 0 vacuous; {len(both_lit)} both-literal for review; {elsewhere} more in the arcs' own locks, 0 vacuous"
                  + (f"; {len(held)} in which no assert can fail, held by name as found" if held else "")
                  + (f"; {len(r['READS-NOTHING'])} that read nothing, held by name as found, and {len(r['WORKS-OUT'])} that read nothing and work something out, let be" if r["READS-NOTHING"] or r["WORKS-OUT"] else "")
                  + (f", and {healed} of that table mended or gone: shorten the table" if healed else "") + ")" + note)


def gate_views_generated():
    """The generated views under docs/views/ must be current with their sources.

    GOVERNANCE §12 clause two. Unlike `views-fresh` (which asks whether a HAND-maintained view
    was touched recently), this asks whether a GENERATED view still equals what its sources
    produce -- a strictly stronger check, and the one that makes hand-editing detectable."""
    # R57-3 (2026-09-14): THE_SPINE.md is written by a DIFFERENT generator, and this gate ran only
    # generate.py -- so the one view nothing regenerated could drift for as long as it liked inside
    # the directory the gate scans. It had: 1127 locks on disk against 1216 the generator produces,
    # while its own header read "Regenerated with the views." Same shape as B921-9b, one surface
    # over: the check read what existed and never noticed what was never RUN. Every generator that
    # writes into docs/views/ is listed here.
    gens = [os.path.join(ROOT, "scripts", "views", g) for g in ("generate.py", "spine.py")]
    missing = [g for g in gens if not os.path.isfile(g)]
    if missing:
        return False, "view generator missing: " + ", ".join(os.path.basename(g) for g in missing)
    # A CHECK MUST NOT LEAVE ITS OWN WORK BEHIND (2026-09-16, main's defect report): this gate
    # verified freshness BY REGENERATING IN PLACE and never put the originals back, so an ordinary
    # `pytest` run -- which reaches here through tests/test_repo_gates.py -> gates.run_all() --
    # left tracked files modified in the working tree. Snapshot bytes, regenerate, compare,
    # RESTORE. Strictness is unchanged: the comparison is the same one. Reporting staleness is this
    # gate's job; FIXING it stays the author's, by running the generators deliberately.
    vdir = os.path.join(ROOT, "docs", "views")
    before = {}
    if os.path.isdir(vdir):
        for f in sorted(os.listdir(vdir)):
            if f.endswith(".md"):
                before[f] = (pathlib.Path(vdir) / f).read_bytes()
    # S264b (2026-10-30, P-513): README.md carries a block generate.py fills; it is snapshotted, compared and restored too
    readme = pathlib.Path(ROOT) / "README.md"
    readme_raw = readme.read_bytes() if readme.is_file() else None

    def _restore():
        if readme_raw is not None and readme.read_bytes() != readme_raw:
            readme.write_bytes(readme_raw)
        for name, raw in before.items():
            q = pathlib.Path(vdir) / name
            if not q.is_file() or q.read_bytes() != raw:
                q.write_bytes(raw)
        for name in os.listdir(vdir):                       # remove anything the run invented
            if name.endswith(".md") and name not in before:
                try:
                    (pathlib.Path(vdir) / name).unlink()
                except OSError:
                    pass

    try:
        for gen in gens:
            # CHANGED 2026-12-02 (main's M116): generate.py runs --as-pinned, so that BANKED_BY_JOINT is rebuilt from the
            # queue's commit it names and this gate's answer for a commit does not move with the queue. It ran [gen]
            r = subprocess.run([sys.executable, gen] + (["--as-pinned"] if gen.endswith("generate.py") else []),
                               capture_output=True, text=True, timeout=300)
            if r.returncode != 0:
                return False, f"{os.path.basename(gen)} failed: {r.stderr[-200:]}"
        stale = [f for f, raw in before.items()
                 if (pathlib.Path(vdir) / f).read_bytes() != raw]
        new = [f for f in os.listdir(vdir) if f.endswith(".md") and f not in before]
        if readme_raw is not None and readme.read_bytes() != readme_raw:
            stale.append("README.md (its state block)")
    finally:
        _restore()
    if stale or new:
        return False, ("generated views out of date (regenerate: python3 scripts/views/generate.py "
                       "AND python3 scripts/views/spine.py): " + ", ".join(stale + new))
    return True, f"ok ({len(before)} views current)" + "".join("; advisory: " + w for w in banked_advisory() + figures_advisory())


def figures_advisory(root=ROOT):
    """(main's M123 point 4) the arcs and heard lines whose outputs vary and carry no plate (scripts/figures/advisory.py);
    never a refusal"""
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("figures_advisory_for_gates",
                                                      os.path.join(ROOT, "scripts", "figures", "advisory.py"))
        FA = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(FA)
        return FA.clauses(root)
    except Exception as exc:                      # advisory: it never turns the gate red
        return ["the check of the figures did not run: %s" % exc]


def banked_advisory(root=ROOT):
    """(main's M116) the warnings of the check of the banked cards, for views-generated's passing sentence: the cards the
    count's draft does not cite, read on the queue's branch as fetched, and the banked cards the queue holds that the view
    does not yet list. Never a refusal: main keeps the prose"""
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("banked_for_gates", os.path.join(ROOT, "scripts", "queue", "banked.py"))
        BQ = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(BQ)
        # ADDED 2026-12-02 (Review 95's R95-1, main's M120): a view whose pinned commit cannot be read here is kept as it
        # stands, not rebuilt; the sentence says so
        view = pathlib.Path(root, "docs", "views", BQ.VIEW)
        pin = BQ.pinned(view.read_text(encoding="utf-8")) if view.is_file() else None
        kept = ["%s was not rebuilt: the queue's commit it names, %s, cannot be read here (a shallow clone or a pruned ref), "
                "so the view stands as it is" % ("docs/views/" + BQ.VIEW, pin[:9])] if pin and BQ.read_ref(root, pin) is None \
            else []
        got = BQ.read_ref(root)
        if got is None:
            return kept
        commit, cards, texts = got
        rows = BQ.entries(cards, texts)
        out = kept + [w for w in [BQ.advisory(rows, BQ.drafts_text(root))] if w]
        listed = set(re.findall(r"^\| (Q[0-9]{4,})", view.read_text(encoding="utf-8"), re.M)) if view.is_file() else set()
        newer = [r["id"] for r in rows if r["id"] not in listed]
        if newer:
            out.append("the queue's branch holds %d banked card(s) %s does not list: %s (regenerate: python3 "
                       "scripts/views/generate.py)" % (len(newer), "docs/views/" + BQ.VIEW, ", ".join(newer)))
        return out
    except Exception as exc:                      # advisory: it never turns the gate red
        return ["the check of the banked cards did not run: %s" % exc]


PRACTICES = "docs/PRACTICES.md"


def gate_practices_register():
    """docs/PRACTICES.md and the gate registry must agree, BOTH directions.

    Instituted 2026-07-29. A day of sweeps found six drifted practices and five that held, split
    perfectly by whether a gate existed -- and found that agreed practices had no single home
    (they lived in WORKING_RULES prose, in this file's code, and in conversation, and the
    conversational ones reached neither). PRACTICES.md is that home.

    Direction (2) is the one that matters: a gate added WITHOUT a row in the register would make
    the register quietly incomplete, which is exactly how knowledge/INDEX.md lost four entries."""
    path = os.path.join(ROOT, PRACTICES)
    if not os.path.isfile(path):
        return False, "docs/PRACTICES.md missing -- the practice register is the agreement record"
    text = _read(PRACTICES)
    named = set(re.findall(r"`([a-z0-9-]+)`", text))
    problems = []
    missing = sorted(g for g in GATES if g not in named)
    if missing:
        problems.append("gates absent from the register: " + ", ".join(missing))
    # every GATED row must name a gate that exists
    for line in text.splitlines():
        if "**GATED**" not in line:
            continue
        cited = re.findall(r"`([a-z0-9-]+)`", line)
        if cited and not any(c in GATES for c in cited):
            problems.append(f"GATED row names no live gate: {line.strip()[:70]}")
    if problems:
        return False, "practice register drift -- " + "; ".join(problems[:4])
    return True, f"ok ({len(GATES)} gates all registered)"


def gate_log_changelog_paired():
    """PROGRESS_LOG and CHANGELOG must be updated together, and there must be ONE progress log.

    A standing rule cc broke on three commits in one session (2026-07-29), so it was gated. The
    gate then FAILED SILENTLY for ten days (B827): entries were going to a shadow
    `docs/PROGRESS_LOG.md` created by accident at 73d07f0e, and this check compared CHANGELOG's
    timestamp against the *canonical* file's. Once the canonical file stopped being written its
    timestamp froze, so every later CHANGELOG commit trivially satisfied "CHANGELOG at or after
    PROGRESS_LOG". A gate that watches a file nobody writes cannot detect that nobody writes it.

    Two checks now, and both can fail:
      (1) NO shadow progress log may exist outside the sanctioned archive dir. This is the one
          that would have caught B827 on day one.
      (2) CHANGELOG may not run more than ONE commit ahead of PROGRESS_LOG -- the standing rule is
          "same or next PR", so a lag of 2+ means the log is being skipped.
    """
    # (1) shadow-file check -- the defect class that hid for ten days
    shadows = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        # `legacy/` is a frozen import of the pre-2026-05-28 repository -- a genuine archive, not
        # a shadow. Excluded by name so the check stays sharp everywhere else rather than being
        # loosened into uselessness.
        dirnames[:] = [d for d in dirnames
                       if d not in (".git", "audit", "legacy", "node_modules", "__pycache__",
                                    "veins")]
        for fn in filenames:
            if fn != "PROGRESS_LOG.md":
                continue
            rel = os.path.relpath(os.path.join(dirpath, fn), ROOT)
            if rel != "PROGRESS_LOG.md":
                shadows.append(rel)
    if shadows:
        return False, (f"shadow progress log(s): {shadows} -- there is exactly ONE progress log "
                       f"(PROGRESS_LOG.md at the repo root); quarterly roll-offs live in "
                       f"docs/progress/PROGRESS_<quarter>.md. A second file with this name "
                       f"silently absorbed 37 entries over ten days (B827)")

    # (2) lag check -- "same or next PR"
    rc, out = _git("log", "-1", "--format=%H", "--", "PROGRESS_LOG.md")
    if rc != 0 or not out.strip():
        return True, "git unavailable -- skipped"
    last_log = out.strip()
    rc2, out2 = _git("rev-list", "--count", f"{last_log}..HEAD", "--", "CHANGELOG.md")
    if rc2 != 0:
        return True, "git unavailable -- skipped"
    lag = int(out2.strip() or 0)
    if lag > 1:
        return False, (f"CHANGELOG is {lag} commits ahead of PROGRESS_LOG -- the standing rule is "
                       f"that a banked arc updates both in the same or next PR")
    return True, f"ok (one progress log; changelog lag {lag})"


CHAIN = "docs/THEOREM_LEDGER.md"


def _chain_links(text):
    """the links THE CHAIN holds, by their ids"""
    return re.findall(r"^\*\*(C\d+) \[", text, re.M)


def gate_chain_locks(_anchor=None):
    """Every link in THE CHAIN must cite a resolvable test lock -- its OWN admission rule.

    THE CHAIN's stated admission bar is "exact statement + banked computation location + green
    lock". A 2026-07-29 review found four [THEOREM] links citing locks only in PROSE ("the B730
    locks", "test_b734") -- which no gate can verify and no reader can run. This enforces the
    rule the ledger already set for itself; it does not invent a new mandate."""
    if not os.path.isfile(os.path.join(ROOT, CHAIN)):
        return False, "docs/THEOREM_LEDGER.md missing -- THE CHAIN is the theorem bank"
    text = _read(CHAIN)
    blocks = re.split(r"(?=^\*\*C\d+ \[)", text, flags=re.M)
    links = [b for b in blocks if re.match(r"\*\*C\d+ \[", b)]
    bad, missing = [], []
    for b in links:
        cid = re.match(r"\*\*(C\d+) \[([A-Z-]+)", b)
        name, label = cid.group(1), cid.group(2)
        if label == "AXIOM":                      # a declared choice needs a price, not a lock
            continue
        paths = re.findall(r"tests/(test_[A-Za-z0-9_]+\.py)", b)
        if not paths:
            bad.append(f"{name}[{label}]")
            continue
        for pth in paths:
            if not os.path.isfile(os.path.join(ROOT, "tests", pth)):
                missing.append(f"{name} -> tests/{pth}")
    problems = []
    if bad:
        problems.append("links citing no resolvable lock: " + ", ".join(bad))
    if missing:
        problems.append("locks cited but absent: " + ", ".join(missing))
    # PV13 (WP-0.7): emptied, the ledger had no link that could fail.  No link leaves THE CHAIN without a record.
    gone, note = left_the_ledger(CHAIN, _chain_links, text, "link", _anchor)
    if gone:
        problems.append(gone)
    if problems:
        return False, "THE CHAIN -- " + "; ".join(problems)
    return True, f"ok ({len(links)} links, every non-AXIOM one locked)" + note


LAW_MAP = "docs/LAW_MAP.md"


def _law_titles(text):
    """the laws a page holds, each by the bold title of its row's first cell (what follows the title in that cell is a note,
    and a note may grow)"""
    out = []
    for l in text.splitlines():
        if l.startswith("|") and l.count("|") >= 4 and "---" not in l and not re.match(r"^\|\s*(law|name)", l, re.I):
            cell = l.split("|")[1]
            m = re.search(r"\*\*(.+?)\*\*", cell)
            out.append(re.sub(r"\s+", " ", m.group(1) if m else cell).strip())
    return out


def gate_law_map_provenance(_anchor=None):
    """LAW_MAP rows must be traceable, and any lock they cite must resolve.

    Review 33 (R33-4) measured LAW_MAP at 113 rows with 5 test locks (4 %) and NO gate touching
    it, then rejected "lock all 113" as an unfunded mandate (108 rows to author). The decided
    posture is UNENFORCED INDEX WITH TRACEABLE PROVENANCE, and these are the two cheap
    invariants that make that posture honest rather than an excuse."""
    if not os.path.isfile(os.path.join(ROOT, LAW_MAP)):
        return False, "docs/LAW_MAP.md missing -- the law index is constitutive"
    text = _read(LAW_MAP)
    rows = [l for l in text.splitlines()
            if l.startswith("|") and l.count("|") >= 4 and "---" not in l
            and not re.match(r"^\|\s*(law|name)", l, re.I)]
    # widened B\d{2,3} -> B\d{2,4} at R43-7 (B1027's row needed 3-digit lineage cites
    # purely to satisfy the old regex; 4-digit arcs are first-class citizens now)
    noarc = [r for r in rows if not re.search(r"\bB\d{2,4}\b", r)]
    broken = [m for r in rows for m in re.findall(r"tests/(test_[a-z0-9_]+\.py)", r)
              if not os.path.isfile(os.path.join(ROOT, "tests", m))]
    problems = []
    if noarc:
        problems.append(f"{len(noarc)} row(s) cite no arc: " +
                        "; ".join(r.split("|")[1].strip()[:40] for r in noarc[:3]))
    if broken:
        problems.append("cited locks absent: " + ", ".join(broken[:3]))
    # PV13 (WP-0.7): emptied, the page had no row that could fail.  No law leaves it without a record.
    gone, note = left_the_ledger(LAW_MAP, _law_titles, text, "law", _anchor)
    if gone:
        problems.append(gone)
    if problems:
        return False, "LAW_MAP provenance -- " + "; ".join(problems)
    locked = sum(1 for r in rows if re.search(r"tests/test_[a-z0-9_]+\.py", r))
    return True, f"ok ({len(rows)} rows all traceable; {locked} locked -- index, not ledger)" + note


# B806. A HIGH-WATER MARK, not a budget: raising it must be a deliberate, recorded act.
# 19 at measurement -> 20 the moment B806 itself was banked, because the arc DOCUMENTING the
# lexicon's blindness is invisible to the lexicon. The finding demonstrating itself is the
# strongest evidence for it, and the ceiling records that rather than hiding it.
# Blind arcs are TRIAGED, not capped (B823).
#
# B821: a raw blind count conflates thin stubs, instrument arcs and real gaps -- three unlike
# things. B822: capping it is self-referential, because the arc documenting the gate is itself an
# instrument arc and incremented the count it was fixing. There is therefore NO CEILING. Every
# substantial blind arc must carry a disposition in docs/atlas/BLIND_ARCS.md, and this gate fails
# only on UNTRIAGED arcs -- it asks for a judgement, not a number.
LEXICON_MIN_BYTES = 2000
BLIND_REGISTRY = os.path.join("docs", "atlas", "BLIND_ARCS.md")


def gate_atlas_lexicon_current():
    """The atlas lexicon must not go blind: zero-motif probes may not grow.

    B806: the LEXICON is 18 hand-authored regex sets, authored 2026-07-01 and grounded in
    K001..K022. 409 arcs have been banked since; K023-K025 are outside its grounding. An arc
    matching none of the 18 is invisible to the atlas BY CONSTRUCTION -- including B798, which
    defines the programme's own current falsifier.

    The instrument is self-sealing: 18 labels will always report the corpus concentrated in 18
    things. This gate cannot make it discover new motifs; it makes its GOING BLIND detectable,
    which is the property it lacked."""
    import json as _json
    p = os.path.join(ROOT, "scripts", "atlas", "atlas_data.json")
    if not os.path.isfile(p):
        return False, "atlas_data.json missing -- the lexicon check has no input"
    probes = _json.load(open(p, encoding="utf-8"))["probes"]

    reg = os.path.join(ROOT, BLIND_REGISTRY)
    if not os.path.isfile(reg):
        return False, (f"{BLIND_REGISTRY} is MISSING -- the triage registry is this gate's only "
                       f"input; without it no blind arc can be dispositioned")
    reg_text = open(reg, encoding="utf-8").read()

    import glob as _glob
    import re as _re

    def _size(aid):
        for d in _glob.glob(os.path.join(ROOT, "frontier", f"{aid}_*")):
            f = os.path.join(d, "FINDINGS.md")
            if os.path.isfile(f):
                return os.path.getsize(f)
        return 0

    blind_all = [k for k, v in probes.items() if not v.get("motifs")]
    blind = [k for k in blind_all if _size(k) >= LEXICON_MIN_BYTES]
    thin = len(blind_all) - len(blind)

    triaged = {m.group(1): m.group(2)
               for m in _re.finditer(r"^\| `(B\d+)` \| \*?\*?(GAP|INSTRUMENT)", reg_text, _re.M)}
    untriaged = sorted(a for a in blind if a not in triaged)
    if untriaged:
        return False, (f"{len(untriaged)} substantial blind arc(s) NOT triaged in "
                       f"{BLIND_REGISTRY}: {untriaged} -- add a row saying GAP (a real object "
                       f"topic the lexicon misses) or INSTRUMENT (an arc about our own machinery, "
                       f"which an OBJECT atlas is correct to miss)")

    # Stale rows are a defect too: a registry that outlives its arcs stops being readable.
    stale = sorted(a for a in triaged if a not in blind)
    if stale:
        return False, (f"{BLIND_REGISTRY} lists arc(s) that are no longer substantial-and-blind: "
                       f"{stale} -- remove the row (the arc now carries a motif, or shrank)")

    gaps = sorted(a for a, d in triaged.items() if d == "GAP")
    return True, (f"ok ({len(blind)} substantial blind, all triaged; {len(gaps)} open GAP"
                  f"{'s' if len(gaps) != 1 else ''}{': ' + ', '.join(gaps) if gaps else ''}; "
                  f"{thin} thin arcs excluded)")



# B946(b): the banked-identity gate ALREADY existed in docs/TOOLBOX.md as a design pattern,
# and the solo seat's session showed a good intention is not a gate -- they proposed it, then
# skipped it, and spent nine sections computing a quantity their own banked theorem forbade.
# A skipping problem is not fixed by adding another gate; it is fixed by making the existing
# requirement a CHECKABLE FIELD at the one moment it bites: seal time.
SEAL_PROVENANCE_FROM = "2026-08-08"


def _seal_ledger_rows(text):
    """the dated rows of docs/SEAL_LEDGER.md as (date, path, digest-or-None), read by their cells FROM THE RIGHT.

    2026-10-02 (B1456; found by the SM seat's lane and relayed): the two seal gates matched a row with one pattern that
    allowed no "|" inside the description cell, so a row whose description contains one never reached its path cell and
    both gates skipped it silently.  A row is: a date cell first; the digest, if any, is the rightmost cell that is a
    backticked 64-hex string; the path is the nearest cell to its left (or the rightmost cell, when there is no digest)
    that begins with a backticked token."""
    out = []
    for line in text.splitlines():
        if not line.startswith("|"): continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not cells: continue
        # B1464 (R55-13/R55-15): the ledger has TWO row shapes -- the date first, or the arc id first with the date in a
        # later cell. The old parser read the first only, so 31 of 50 digests were never recomputed and their
        # preregistrations never checked for the provenance markers, while both gates printed "ok".
        if re.match(r"^\d{4}-\d{2}-\d{2}$", cells[0]): date = cells[0]
        elif re.match(r"^B\d{1,4}[a-z]?$", cells[0]):
            dates = [c for c in cells if re.match(r"^\d{4}-\d{2}-\d{2}$", c)]
            if not dates: continue
            date = dates[0]
        else: continue
        digest = None; stop = len(cells)
        for i in range(len(cells) - 1, 0, -1):
            m = re.match(r"^`([0-9a-f]{64})`", cells[i])
            if m: digest, stop = m.group(1), i; break
        rel = None
        for i in range(stop - 1, 0, -1):
            m = re.match(r"^`([^`]*[/.][^`]*)`", cells[i])            # a path, not a short hash
            if m: rel = m.group(1); break
        if rel: out.append((date, rel, digest))
    return out


SEAL_PROVENANCE_FROM_ARC = 995      # the first arc sealed on/after SEAL_PROVENANCE_FROM (2026-08-08)
SEEN_FIRST_FROM_ARC = 1454          # from here a sealed "Seen first" section (WORKING_RULES 2026-10-02) is the prior-art half,
                                    # and a "Disclosed" section states what was known before the run (the banked-identity half)
# B1464 (Review 59; R55-13): the 41 seals of B995-B1451 that carry neither the two markers nor the two sections, 35 since six are attested (below). Sealed
# text is not repaired; they are listed, the list may only shrink, and every seal after this fix is bound.
SEAL_PROVENANCE_BASELINE = frozenset((
    "B995", "B1000", "B1006", "B1011", "B1015", "B1016", "B1018", "B1024", "B1025", "B1026", "B1027", "B1028", "B1029",
    "B1034", "B1037", "B1039", "B1040", "B1041", "B1042", "B1043", "B1044", "B1062", "B1064", "B1065",
    "B1102", "B1104", "B1410", "B1434", "B1435", "B1439", "B1441", "B1444", "B1445", "B1450", "B1451"))
# R59-2 (B1468, 2026-10-04): six of the 41 state both halves in other words -- attested with verified quotes in
# tests/SEAL_PROVENANCE_ATTESTATIONS.json (B1019, B1033, B1036, B1066, B1071, B1442) and removed from the baseline (35 left).
SEAL_PROVENANCE_ATTESTATIONS = "tests/SEAL_PROVENANCE_ATTESTATIONS.json"
# Review 66 (R65-6, P-123): vocabulary drift defeats a claim-line sweep, so from this arc on a sealed file's 'Seen first'
# section cites a full-text sweep (topic_sweep.py --full prints "full text" on its VERDICT line; the aliases are on by default)
FULL_SWEEP_FROM_ARC = 1685


def seal_attestations(root=None):
    p = os.path.join(str(root or ROOT), SEAL_PROVENANCE_ATTESTATIONS)
    if not os.path.isfile(p): return {}
    try: return json.load(open(p, encoding="utf-8"))
    except Exception: return {}


def sealed_files(root=None):
    """every preregistration-style file under frontier/B*/ with its arc number"""
    import glob
    root = str(root or ROOT); out = []
    for pat in ("PREREGISTRATION*.md", "DECLARATION.md"):
        for p in glob.glob(os.path.join(root, "frontier", "B*", pat)):
            m = re.match(r"B(\d+)", os.path.basename(os.path.dirname(p)))
            if m: out.append((int(m.group(1)), os.path.relpath(p, root)))
    return sorted(out)


def seal_provenance_problems(root=None, baseline=SEAL_PROVENANCE_BASELINE):
    """the sealed files from SEAL_PROVENANCE_FROM_ARC on that carry neither (BANKED IDENTITY: and PRIOR ART:) nor, from
    SEEN_FIRST_FROM_ARC on, a 'Seen first' section and a 'Disclosed' section -- except the frozen baseline"""
    root = str(root or ROOT); bad = []
    for arc, rel in sealed_files(root):
        if arc < SEAL_PROVENANCE_FROM_ARC: continue
        txt = open(os.path.join(root, rel), errors="replace").read()
        markers = "BANKED IDENTITY:" in txt and "PRIOR ART:" in txt
        sections = arc >= SEEN_FIRST_FROM_ARC and re.search(r"(?m)^##[^\n]*Seen first", txt) and re.search(r"(?m)^##[^\n]*Disclosed", txt)
        if sections and arc >= FULL_SWEEP_FROM_ARC:
            seen = re.search(r"(?ms)^##[^\n]*Seen first[^\n]*\n(.*?)(?=^## |\Z)", txt)
            if not (seen and "full text" in seen.group(1).lower()):
                bad.append(rel + " (its Seen-first sweep is not full text)"); continue
        if markers or sections: continue
        if "B%d" % arc in baseline: continue
        att = seal_attestations(root).get("B%d" % arc)
        if att and all(att.get(k) and att[k].strip().lower()[:40] in " ".join(txt.split()).lower() for k in ("banked_identity", "prior_art")): continue
        bad.append(rel)
    return bad


def gate_seal_provenance():
    """Every preregistration-style file sealed from B995 (2026-08-08) on must carry, in the sealed text, the two halves
    of the provenance rule: the banked identity reproduced before any new number, and the prior-art / record sweep run
    at design time -- as the markers BANKED IDENTITY: and PRIOR ART:, or, from B1454 on, as a 'Seen first' section and a
    'Disclosed' section. B1464 (Review 59): until then the gate read the ledger's rows of one shape and never the files,
    so 41 of the 46 seals in range carried neither and the gate said ok; those 41 are a frozen baseline, named above."""
    bad = seal_provenance_problems()
    if bad:
        return False, "sealed without the provenance halves: " + "; ".join(bad[:5])
    return True, "ok (every seal of the older names from B995 on, %s, carries the two halves, is attested with quotes, or is one of the %d frozen before B1464)" % (
        _newest_seal(rel for _, rel in sealed_files()), len(SEAL_PROVENANCE_BASELINE))


SEAL_PATTERNS = ("PREREG*", "*DESIGN*.md", "SEALED*.md", "DECLARATION.md")     # scripts/seal_ledger.py's own notion of a sealed-style file


# [2026-12-25, the reading of the documents: from B1842 on (2026-11-06) no arc has a seal of the names above, and the five seal gates went on saying ok of
# nothing. What is sealed today stands under these names, from the arc's folder. An old seal gate says now which arc its newest file is in.]
SEAL_PATTERNS_TODAY = ("CARD.md", "EXPECTATIONS*", "verification/EXPECTATIONS*", "verification/sealed/*")
# And the old names in any folder of an arc, with the note written before a run, which holds the rule that its looks are read by (P-772, the seat's s2 and s3 of 2026-11-10): not one of
# the 34 that lie deeper had been changed since the rule began when they were taken in, on 2026-12-27.  The order gate and the ledger read the arc's own folder, as before.
SEAL_PATTERNS_DEEPER = tuple("**/" + p for p in SEAL_PATTERNS) + ("**/PRE_RUN_NOTE.md",)


def _newest_seal(files):
    ns = [int(m.group(1)) for m in (re.match(r"frontier/B(\d+)", f) for f in files) if m]
    return "the newest in B%d" % max(ns) if ns else "NONE: this gate reads nothing"


def sealed_style_files(root=None):
    """every sealed-style file under frontier/B*/, by the ledger generator's patterns (wider than `sealed_files`, which the
    provenance and order gates read)"""
    import glob
    root = str(root or ROOT); out = set()
    for pat in SEAL_PATTERNS:
        for p in glob.glob(os.path.join(root, "frontier", "B*", pat)):
            if os.path.isfile(p):
                out.add(os.path.relpath(p, root).replace(os.sep, "/"))
    return sorted(out)


def gate_seal_ledger_current():
    """R55-14 (B1464): docs/SEAL_LEDGER.md is a generated view (scripts/seal_ledger.py); its table must list every
    sealed-style file on disk. It was ~530 arcs stale for two months with nothing watching it.

    The advisor seat's audit, G2 (2026-11-10; its PV6, reproduced on main): the gate checked only that each path was
    listed, so a generated row's hash could be changed by hand and pass. Every generated row is now RECOMPUTED from its
    file; a listed file that is gone fails; and the files required are the generator's own (a seal named PREREG.md or
    *DESIGN*.md was outside the gate's narrower list)."""
    import hashlib
    ledger = _read("docs/SEAL_LEDGER.md")
    rows = dict(re.findall(r"^\| (frontier/B[^ |]+) \| ([0-9a-f]{8}) \|", ledger, re.M))
    listed = set(re.findall(r"^\| (frontier/B[^ |]+) \|", ledger, re.M))
    missing = [rel for rel in sealed_style_files() if rel not in listed]
    if missing:
        return False, "%d sealed file(s) not in the generated table (run scripts/seal_ledger.py): " % len(missing) + ", ".join(missing[:4])
    bad = []
    for rel, h8 in sorted(rows.items()):
        f = os.path.join(ROOT, rel)
        if not os.path.isfile(f):
            bad.append("%s is listed and is not in the tree" % rel)
        elif hashlib.sha256(open(f, "rb").read()).hexdigest()[:8] != h8:
            bad.append("%s: the ledger's hash %s is not the file's" % (rel, h8))
    if bad:
        return False, "; ".join(bad[:4])
    return True, "ok (%d sealed files of the older names listed, %s, each row's hash recomputed)" % (len(listed), _newest_seal(listed))


# The advisor seat's audit, G2, graded critical (2026-11-10; its PV3 to PV5, reproduced on main): an edit of a sealed file
# AFTER its seal was detected for the few files with a hand-written ledger row only. A sentence appended to the candidate's
# pre-registration and committed passed every seal gate; so did deleting a sealed file, and editing one while regenerating
# its ledger row. This gate reads history, as the append-only gate does: after SEAL_IMMUTABLE_FROM no commit on main's
# first-parent line may modify, delete or move a sealed-style file. A seal is ADDED once. An amendment is a new file beside
# it. An exception is a waiver here that names the commit and the path, with the owner's reason.
SEAL_IMMUTABLE_FROM = "76a4ff388b719a15af955e6acd3b99ec676d42a0"     # the rule is read in history from this commit on (2026-11-10)
SEAL_IMMUTABLE_WAIVED = {}                                             # (full sha, path) -> the owner's reason
# the changes made while the gate did not read today's seals (2026-11-06 to 2026-12-25): all of them, 6 files of 134 (5 until 2026-12-27); each says in the file that it is one
SEAL_CHANGED_UNSEEN = {
    ("95f44b35d130f68514f5b3a175ee6373e57131ae", "frontier/B1932_the_big_runs_values_committed_frame_c_with_the_exact_weight_in_four_declared_options/verification/EXPECTATIONS_t90.md"): "a second set of expectations and its result added",
    ("9ed3ebdf59dd913b9e09260970d3f908bb2b79b5", "frontier/B1947_frame_d1s_coupling/CARD.md"): "amendment A1 added, before its own run",
    ("fe0e311a3bba9ed1bbc3fdbc6cce6c0932b687ed", "frontier/B2025_listening_32_up_the_tower_the_halving_spreads_and_b2009s_criterion_read_on_every_orbit/CARD.md"): "a miscount corrected by Review 95, marked so",
    ("3548542ade9d7546955814beb32349c54012ab55", "frontier/B2025_listening_32_up_the_tower_the_halving_spreads_and_b2009s_criterion_read_on_every_orbit/EXPECTATIONS_HASHED.md"): "the hash of an added section",
    ("3548542ade9d7546955814beb32349c54012ab55", "frontier/B2025_listening_32_up_the_tower_the_halving_spreads_and_b2009s_criterion_read_on_every_orbit/verification/EXPECTATIONS.md"): "a section added, marked as added",
    ("84baf38fb37f8e4bfc83d812077e303f6bcd252a", "frontier/B1882_the_v1_card_run_on_main/PRE_RUN_NOTE.md"): "a count in the note corrected after Review 79, beside the old words and dated (seen when the name was taken in, 2026-12-27)",
}


def changes_since(repo, root, specs=()):
    """[(the commit, its parents, the letter of the change, the path)] for every commit that HEAD reaches and `root` does not, oldest first.  The three guards of what is
    sealed read main's own line alone, so a sealed file that was added on a branch, changed there and then merged came to main as added (P-812, 2026-12-27).  A merge is read
    for what it changes ITSELF: a path whose state in it is the state in none of its parents; what it brings was changed on the branch and is read there"""
    r = subprocess.run(["git", "-C", str(repo), "log", "--full-history", "-c", "-M", "--reverse", "--name-status", "--format=%x01%H %P", f"{root}..HEAD", *(["--", *specs] if specs else [])], capture_output=True, text=True, timeout=300)
    if r.returncode != 0: raise RuntimeError(r.stderr.strip().split("\n")[0][:80])
    out = []
    for rec in r.stdout.split("\x01")[1:]:
        head, *rows = rec.split("\n"); c, *parents = head.split(); rows = [x.split("\t") for x in rows if x.strip()]
        for parts in rows:
            kinds = set(parts[0].rstrip("0123456789")); kind = "A" if kinds == {"A"} else sorted(kinds - {"A"})[0]      # in a merge one letter for each parent
            out.append((c, parents, kind, parts[1]))
    # A merge that takes one side's version whole changes nothing "itself", and so it can take away a sealed file unseen: the other side never had it.  Main's own line is
    # therefore read against its first parent as well, as it was before P-812 (main, 2026-12-27)
    r = subprocess.run(["git", "-C", str(repo), "log", "--first-parent", "--merges", "-M", "--diff-merges=first-parent", "--reverse", "--name-status", "--format=%x01%H %P", f"{root}..HEAD", *(["--", *specs] if specs else [])], capture_output=True, text=True, timeout=300)
    if r.returncode != 0: raise RuntimeError(r.stderr.strip().split("\n")[0][:80])
    have = {(c, path) for c, _, _, path in out}
    for rec in r.stdout.split("\x01")[1:]:
        head, *rows = rec.split("\n"); c, *parents = head.split()
        for parts in (x.split("\t") for x in rows if x.strip()):
            if not parts[0].startswith("A") and (c, parts[1]) not in have: out.append((c, parents[:1], parts[0][0], parts[1]))
    return out


def seal_immutable_problems(repo, root, waived=(), limit=5):
    """The committed changes to sealed-style files on every line of `repo`'s history after `root`: (problems, commits read).
    A pure function of the commit graph. It fails closed where the history cannot be read."""
    def git(*a):
        return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, timeout=120)
    if git("rev-parse", "--git-dir").returncode != 0:
        return ["cannot verify: not a git repository"], 0
    if git("cat-file", "-e", root + "^{commit}").returncode != 0:
        return [f"cannot verify: the rule's first commit {root[:9]} is not in this clone (shallow or partial)"], 0
    if git("merge-base", "--is-ancestor", root, "HEAD").returncode != 0:
        return [f"cannot verify: HEAD does not descend from the rule's first commit {root[:9]}"], 0
    specs = [":(glob)frontier/B*/" + pat for pat in SEAL_PATTERNS + SEAL_PATTERNS_TODAY + SEAL_PATTERNS_DEEPER]
    verbs = {"M": "edits", "D": "deletes", "R": "moves", "T": "changes the type of", "C": "copies over"}
    rows = changes_since(repo, root, specs)                                 # a new sealed file is a seal; for a move the path is the sealed file's own (old) one
    problems = [f"{c[:9]} {verbs.get(kind, 'changes')} the sealed file {path}" for c, _, kind, path in rows if kind != "A" and (c, path) not in waived]
    return problems[:limit], len({c for c, *_ in rows})


def gate_seal_immutable():
    """A sealed-style file does not change after its seal (the advisor seat's audit, G2). See the note above."""
    problems, n = seal_immutable_problems(ROOT, SEAL_IMMUTABLE_FROM, {**SEAL_CHANGED_UNSEEN, **SEAL_IMMUTABLE_WAIVED})
    if problems:
        return False, "; ".join(problems)
    w = SEAL_IMMUTABLE_WAIVED
    return True, (f"ok ({n} commit(s) since {SEAL_IMMUTABLE_FROM[:9]} touch a sealed-style file, each only adding one, or waived by name; {len(SEAL_CHANGED_UNSEEN)} changes made while it did not read today's seals are named; waived: {len(w)}"
                  + "".join(f" [{c[:9]} {p}: {why}]" for (c, p), why in sorted(w.items())) + ")")


SEAL_PUBLISHED_FROM = "1a9ef2a745373560bb8e5bfd5f5e7712a64f1274"     # the rule is asked of the sealed texts added after this commit (2026-12-25)
SEAL_PUBLISHED_IN = ("docs/POINT_REGISTER.md", "docs/seats", "docs/HARVEST_LEDGER.md", "docs/CAMPAIGN_STATUS.md", "CHANGELOG.md")


def seal_published_problems(repo, root):
    """(problems, how many read): the texts put into an arc's verification/sealed/ after `root` whose SHA-256 did not stand on main before the
    text did. A hash that comes with its text shows no order"""
    import hashlib
    def git(*a, text=True):
        return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=text, timeout=120)
    if git("cat-file", "-e", root + "^{commit}").returncode != 0 or git("merge-base", "--is-ancestor", root, "HEAD").returncode != 0:
        return ["cannot verify: the rule's first commit %s is not in this clone's history" % root[:9]], 0
    out = git("log", "--first-parent", "-m", "--reverse", "--diff-filter=A", "--name-only", "--format=@%H", root + "..HEAD", "--", ":(glob)frontier/B*/verification/sealed/*").stdout
    bad, n, c = [], 0, None
    for line in out.splitlines():
        if line.startswith("@"):
            c = line[1:]
        elif line:
            n += 1
            h = hashlib.sha256(git("show", "%s:%s" % (c, line), text=False).stdout).hexdigest()
            if git("grep", "-qF", "-e", h[:16], c + "^", "--", *SEAL_PUBLISHED_IN).returncode != 0:
                bad.append("%s %s: its SHA-256 %s... stood nowhere on main before it" % (c[:9], line, h[:16]))
    return bad, n


def gate_seal_published():
    """the seals of today: main writes the SHA-256 of its answer into the register before it asks another blind, and the text comes after. 28 of the 36
    texts sealed so by 2026-12-25 have their hash on main before them; the eight others are named in the builder's reading of that day. From then on
    the order is asked of each (P-885)"""
    bad, n = seal_published_problems(ROOT, SEAL_PUBLISHED_FROM)
    if bad:
        return False, "; ".join(bad[:4])
    return True, "ok (%d sealed text(s) since %s, each with its hash on main before it)" % (n, SEAL_PUBLISHED_FROM[:9])


# THE SCRIPTS A SEAL HASHED (the advisor seat's second re-audit, 2026-11-10; its planted case s1, measured and gated in B1874).
# A seal names two things: what will count, and the code that will compute it.  The gates above protect the first.  189 folders
# carry a list of hashed files (ARTIFACT_HASHES*.txt) and no gate read one, so a sealed criterion could not be changed after the
# fact and the script that evaluates it could.  Two checks close that:
#   (1) every entry of every tracked list still verifies against the tracked file it names -- except the entries that did not on
#       2026-11-10, frozen below by key as a ceiling that may only shrink (docs/ARTIFACT_HASHES_BROKEN.md says what each one is);
#   (2) a list itself does not change after it is committed: history is read as for the sealed files, from the rule's first commit.
# Together: a listed script cannot be edited (1), and the list cannot be edited to match (2).  A repair is a new list beside the old.
ARTIFACT_HASH_GLOB = "ARTIFACT_HASHES*.txt"
_HEX64 = re.compile(r"(?<![0-9a-f])([0-9a-f]{64})(?![0-9a-f])")
ARTIFACT_HASHES_BROKEN = frozenset((          # 63 entries, as found on 2026-11-10; each is a row of docs/ARTIFACT_HASHES_BROKEN.md
    "02ea635d28e4", "06458ed7c5bb", "06e82ea84734", "09b03b0f5a17", "0f676ba0859b", "1425dd14fa31", "1a0d44019eee", "1d6b5ee7558d",
    "1ec90f1c68fd", "21b857462e0d", "25732c881109", "2eb7fd535c37", "32d25b5ab1c0", "35c825435176", "364bd75c9f7c", "4496610d521a",
    "46b056c1d0cd", "5016a52c4e0c", "5ce1a4764092", "65bf3f5fbacc", "68f916e3c6ff", "6c6c1c530bd1", "6d730200be1c", "6ebd8e4c93f4",
    "6fc7e0fe470f", "6fcddd572169", "740cbb6a1698", "756fcc1dfcbc", "761da67ed455", "7d1d25023434", "7f11b8227c1b", "8edb72a566ef",
    "93a1fa13ed35", "94b613da1a0b", "96d7ceb60570", "9d9af43f0d7a", "a1b557f176e6", "a50ecf35c25c", "a781df3d8c83", "aa706b8423e2",
    "b0784290c658", "b08f5c13fb89", "b172cca70c9d", "b1ee7bcab53b", "bb31a0e7ad28", "c40fd50bc5f9", "c4c204301962", "c74fc59dcb91",
    "cb74650a43c6", "d8ef558d9c73", "da15d6f062e9", "e129fe00f880", "e2df6ca12f6c", "e3b1af50cac7", "e7a0d80c61dc", "e7a0e6996e21",
    "e8640674a562", "ed75482fbcf7", "ed90ccc5013d", "ef83de39507e", "efc217e26982", "f86e2456f4e8", "ffbed605bc39",
))
ARTIFACT_HASHES_IMMUTABLE_FROM = "270a27ee6c500c4f883cdd6a0e33558b89b71e5a"     # the rule is read in history from this commit on (2026-11-10)
ARTIFACT_HASHES_WAIVED = {}                                                # (full sha, path) -> the owner's reason
# A disclosed amendment after this rule: the changed file's new hash goes into a NEW list beside the old one, and the old entry's
# key is named here with the reason.  Every key named here is printed on every run, so an amendment cannot pass unseen.
ARTIFACT_HASHES_AMENDED = {}                                               # key -> where the amendment is disclosed


def _hash_list_entry(line):
    """(sha256, the file name it is recorded for) for one line of a list of hashed files, in any format the record uses;
    None for a line that records no hash; (sha256, None) for a hash with no file name beside it"""
    m = _HEX64.search(line)
    if not m:
        return None
    rest = (line[:m.start()] + " " + line[m.end():]).strip()
    rest = re.sub(r"\bsha256\b\s*[:=]?", " ", rest, flags=re.I)
    names = [t.strip("`'\",;()*:=") for t in rest.split() if "." in t or "/" in t]
    return m.group(1), (names[0] if names else None)


def artifact_hash_state(repo=None):
    """Every entry of every tracked list of hashed files under `repo`: a list of (key, list path, name, state), or None where
    the tracked files cannot be listed.  state is VERIFIES, MISMATCH, NOT TRACKED, ABSENT or NO NAME.  A name is looked for
    beside its list first, then in the list's verification folder, then from the repository's root."""
    repo = str(repo or ROOT)
    r = subprocess.run(["git", "-C", repo, "ls-files"], capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        return None
    tracked = set(r.stdout.split("\n"))
    out = []
    for lst in sorted(f for f in tracked if fnmatch.fnmatch(os.path.basename(f), ARTIFACT_HASH_GLOB)):
        d = os.path.dirname(lst)
        try:
            lines = open(os.path.join(repo, lst), encoding="utf-8", errors="replace").read().split("\n")
        except OSError:
            continue
        for line in lines:
            e = _hash_list_entry(line.strip())
            if e is None:
                continue
            h, name = e
            key = hashlib.sha256(f"{lst}|{name}|{h}".encode("utf-8")).hexdigest()[:12]
            if name is None:
                out.append((key, lst, name, "NO NAME"))
                continue
            cands = [os.path.normpath(os.path.join(d, name)), os.path.normpath(os.path.join(d, "verification", name)), os.path.normpath(name)]
            if name.split("/")[0] in ("legacy", "story", "paths", "speculations", "philosophy"):     # 2026-11-13: the historical folders moved under docs/archive/ (docs/REORGANIZATIONS.md, its third entry)
                cands.append(os.path.normpath(os.path.join("docs", "archive", name)))
            hit = next((c for c in cands if c in tracked), None)
            if hit is None:
                on_disk = any(os.path.exists(os.path.join(repo, c)) for c in cands)
                out.append((key, lst, name, "NOT TRACKED" if on_disk else "ABSENT"))
                continue
            try:
                now = hashlib.sha256(open(os.path.join(repo, hit), "rb").read()).hexdigest()
            except OSError:
                out.append((key, lst, name, "ABSENT"))
                continue
            out.append((key, lst, hit, "VERIFIES" if now == h else "MISMATCH"))
    return out


# THE SAME RULE FOR A LIST UNDER ANY NAME, FOR A NAME THAT COULD MEAN TWO FILES, AND FOR A FROZEN ENTRY (B1880; the advisor seat's
# third re-audit, 2026-11-11, its planted cases t3, t4 and t7, each reproduced on main before this was written):
#   t3  a list names a file found from the repository's root; a COPY with the sealed content is added where the gate looks first
#       (beside the list), and the real file is then free to change.  338 of the 1,497 entries were found from the root, and 177
#       files only so; eight are the candidate's.  Now: a name that could be read as more than one tracked file is refused, unless
#       HASH_LIST_RESOLVED declares which one is meant (two old entries, each naming the file beside its list).
#   t4  the 63 entries that did not verify were frozen by a key of the list, the name and the RECORDED hash; the key did not hold
#       what the file is now, so a frozen file could change again unseen (23 of them are scripts).  Now: each frozen entry is
#       frozen with the state it was found in -- for a file that does not match, the hash of its content as found.
#   t7  the gate read ARTIFACT_HASHES*.txt only; a seal list under another name was not read.  Now: a tracked text file is a list
#       of hashed files BY CONTENT (at least a quarter of its lines are a hash and a file name), whatever it is called.
# The frozen table is a tracked file whose own hash is pinned here, so that changing it is a change to this source.
HASH_LIST_SUFFIXES = (".txt", ".sha256", ".sha", ".sums", ".sha256sum", ".lst", ".manifest", "")
HASH_LIST_MIN_SHARE = 0.25                 # measured 2026-11-11: every list on main is at 0.375 or above (6 lines of 16), every run output that prints a hash at 0.06 or below
HASH_LIST_MAX_BYTES = 2_000_000
HASH_LISTS_BY_CONTENT_FROM = "3e25c8ec3d0bbe99b969206d28b408ebde140942"     # the rule for lists under other names is read in history from this commit on (2026-11-11)
HASH_LISTS_FROZEN_FILE = "scripts/gates/hash_lists_frozen.json"
HASH_LISTS_FROZEN_SHA256 = "01621ae48200b20c3e50d8974844aa09fc0ee291ff050b24fcbbf57a42cd7bdc"     # 417 keys, as found on 2026-11-11 (B1880)
HASH_LIST_RESOLVED = {                     # key -> the tracked file the entry is declared to mean, where its name could be read as more than one
    "e47b80624906": "frontier/B688_eisenstein_campaign/GOVERNANCE.md",       # the arc's own copy of the page as it stood, beside its list; not the living page at the root
    "e637319e4a92": "frontier/B936_cohomology_reading/results.json",         # the arc's own results, beside its list; not the file of the same name at the root
}


def is_hash_list(name, text):
    """whether a tracked file is a list of hashed files: by its name (ARTIFACT_HASHES*.txt), or by its content"""
    base = os.path.basename(name)
    if fnmatch.fnmatch(base, ARTIFACT_HASH_GLOB):
        return True
    if os.path.splitext(base)[1].lower() not in HASH_LIST_SUFFIXES or not _HEX64.search(text):
        return False
    lines = [l.strip() for l in text.split("\n") if l.strip() and not l.strip().startswith("#")]
    n = sum(1 for l in lines if (_hash_list_entry(l) or (None, None))[1] is not None)
    return n >= 1 and n >= HASH_LIST_MIN_SHARE * len(lines)


_PACKED = {".gz": "gzip", ".bz2": "bz2", ".xz": "lzma"}
UNPACKED_MAX_BYTES = 1_000_000_000


def unpacked_hash(path):
    """the SHA-256 of what a packed file holds, read piece by piece; None where it cannot be unpacked as its name says or holds more than the bound"""
    h, n = hashlib.sha256(), 0
    try:
        with importlib.import_module(_PACKED[os.path.splitext(path)[1]]).open(path, "rb") as f:
            while piece := f.read(1 << 20):
                n += len(piece); h.update(piece)
                if n > UNPACKED_MAX_BYTES: return None
    except Exception: return None
    return h.hexdigest()


def hash_list_state(repo=None, _resolved=None):
    """Every entry of every tracked list of hashed files under `repo`, whatever the list is called: a list of
    (key, list path, file or name, state, signature), or None where the tracked files cannot be listed.  state is VERIFIES,
    MISMATCH, NOT TRACKED, ABSENT, NO NAME, AMBIGUOUS or UNREADABLE.  The signature is what a frozen entry is held to: 'M:' and the first 16
    hex digits of the file's content hash for a mismatch, 'N' where no tracked file is named (absent, or on disk and not tracked:
    the same in every clone), 'X' for a hash with no name.  A name is looked for beside its list, then in the list's verification
    folder, then from the repository's root; if more than one of those is a tracked file the entry is AMBIGUOUS."""
    repo = str(repo or ROOT)
    r = subprocess.run(["git", "-C", repo, "ls-files"], capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        return None
    tracked = set(r.stdout.split("\n")); tracked.discard("")
    resolved = HASH_LIST_RESOLVED if _resolved is None else _resolved
    out = []
    for lst in sorted(tracked):
        base = os.path.basename(lst)
        named = fnmatch.fnmatch(base, ARTIFACT_HASH_GLOB)
        if not named and os.path.splitext(base)[1].lower() not in HASH_LIST_SUFFIXES:
            continue
        full = os.path.join(repo, lst)
        try:
            if not named and os.path.getsize(full) > HASH_LIST_MAX_BYTES:
                continue
            text = open(full, encoding="utf-8", errors="replace").read()
        except OSError as why:
            if named: out.append((hashlib.sha256(lst.encode("utf-8")).hexdigest()[:12], lst, None, "UNREADABLE", "U:" + type(why).__name__))      # P-812: it was passed over, and every entry with it
            continue
        if not is_hash_list(lst, text):
            continue
        d = os.path.dirname(lst)
        for line in text.split("\n"):
            e = _hash_list_entry(line.strip())
            if e is None:
                continue
            h, name = e
            key = hashlib.sha256(f"{lst}|{name}|{h}".encode("utf-8")).hexdigest()[:12]
            if name is None:
                out.append((key, lst, name, "NO NAME", "X"))
                continue
            every = [os.path.normpath(os.path.join(d, name)), os.path.normpath(os.path.join(d, "verification", name)), os.path.normpath(name)]
            if name.split("/")[0] in ("legacy", "story", "paths", "speculations", "philosophy"):     # 2026-11-13: the historical folders moved under docs/archive/ (docs/REORGANIZATIONS.md, its third entry)
                every.append(os.path.normpath(os.path.join("docs", "archive", name)))
            cands = []
            for c in every:
                if c in tracked and c not in cands:
                    cands.append(c)
            packed = [c + s for c in dict.fromkeys(every) for s in _PACKED if c + s in tracked] if not cands else []
            if len(packed) == 1:                                            # P-812: the content is hashed under its own name and tracked packed (B1786's census)
                now = unpacked_hash(os.path.join(repo, packed[0]))
                out.append((key, lst, packed[0], "VERIFIES" if now == h else "MISMATCH" if now else "UNREADABLE", "V" if now == h else "M:" + now[:16] if now else "U:packed"))
                continue
            if not cands:
                on_disk = any(os.path.exists(os.path.join(repo, c)) for c in every)
                out.append((key, lst, name, "NOT TRACKED" if on_disk else "ABSENT", "N"))
                continue
            if len(cands) > 1 and resolved.get(key) not in cands:
                out.append((key, lst, name, "AMBIGUOUS", "A:" + " or ".join(cands)))
                continue
            hit = resolved[key] if len(cands) > 1 else cands[0]
            try:
                now = hashlib.sha256(open(os.path.join(repo, hit), "rb").read()).hexdigest()
            except OSError as why:                                          # tracked, and not to be read: it was given the state of a file that is not there
                out.append((key, lst, name, "UNREADABLE", "U:" + type(why).__name__))
                continue
            out.append((key, lst, hit, "VERIFIES" if now == h else "MISMATCH", "V" if now == h else "M:" + now[:16]))
    return out


def hash_lists_frozen(repo=None):
    """the frozen entries of this repository, key -> signature, from the tracked table; None if the table is not the one pinned here"""
    try:
        raw = open(os.path.join(str(repo or ROOT), HASH_LISTS_FROZEN_FILE), "rb").read()
    except OSError:
        return None
    if hashlib.sha256(raw).hexdigest() != HASH_LISTS_FROZEN_SHA256:
        return None
    return json.loads(raw.decode("utf-8"))["frozen"]


def _history_guards(git, root, what):
    if git("rev-parse", "--git-dir").returncode != 0:
        return "cannot verify: not a git repository"
    if git("cat-file", "-e", root + "^{commit}").returncode != 0:
        return f"cannot verify: {what} {root[:9]} is not in this clone (shallow or partial)"
    if git("merge-base", "--is-ancestor", root, "HEAD").returncode != 0:
        return f"cannot verify: HEAD does not descend from {what} {root[:9]}"
    return None


def hash_lists_immutable_problems(repo, root, waived=(), limit=5):
    """The committed changes to a list of hashed files on `repo`'s first-parent line after `root`: (problems, commits read).
    A pure function of the commit graph, as seal_immutable_problems is; it fails closed where history cannot be read."""
    def git(*a):
        return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, timeout=120)
    bad = _history_guards(git, root, "the rule's first commit")
    if bad:
        return [bad], 0
    verbs = {"M": "edits", "D": "deletes", "R": "moves", "T": "changes the type of", "C": "copies over"}
    rows = changes_since(repo, root, [":(glob)**/" + ARTIFACT_HASH_GLOB])   # a new list is a seal
    problems = [f"{c[:9]} {verbs.get(kind, 'changes')} the list of hashed files {path}" for c, _, kind, path in rows if kind != "A" and (c, path) not in waived]
    return problems[:limit], len({c for c, *_ in rows})


def hash_lists_by_content_problems(repo, root, waived=(), limit=5):
    """The same rule for a list under any other name: on `repo`'s first-parent line after `root`, no commit edits, deletes or moves
    a file that WAS a list of hashed files by content in the commit before: (problems, commits read).  One call reads the names
    each commit changed; a changed file of a listed suffix is then read as it stood in the parent."""
    def git(*a):
        return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, timeout=300)
    bad = _history_guards(git, root, "the first commit of the rule for lists under other names")
    if bad:
        return [bad], 0
    try: rows = changes_since(repo, root)
    except RuntimeError as why: return ["cannot verify: the history after %s cannot be read (%s)" % (root[:9], why)], 0
    verbs = {"M": "edits", "D": "deletes", "R": "moves", "T": "changes the type of", "C": "copies over"}
    problems, n = [], len({c for c, *_ in rows})
    for c, parents, kind, path in rows:
        base = os.path.basename(path)
        if kind == "A" or (c, path) in waived or fnmatch.fnmatch(base, ARTIFACT_HASH_GLOB) or os.path.splitext(base)[1].lower() not in HASH_LIST_SUFFIXES:
            continue                                                        # a new one is a seal; the named lists have their own rule and their own first commit
        for parent in parents:
            was = subprocess.run(["git", "-C", str(repo), "show", f"{parent}:{path}"], capture_output=True, timeout=120)
            text = was.stdout.decode("utf-8", "replace")                     # as bytes: a list whose bytes are not text raised an error
            if was.returncode == 0 and len(was.stdout) <= HASH_LIST_MAX_BYTES and is_hash_list(path, text):
                problems.append(f"{c[:9]} {verbs.get(kind, 'changes')} the list of hashed files {path}"); break
    return problems[:limit], n


def gate_artifact_hashes(_repo=None, _frozen=None, _root=None, _waived=None, _amended=None, _resolved=None, _root2=None):
    """What a seal hashed still has the hash the seal recorded, and the record of the hashes does not change (see the notes above).
    `_frozen` is a test's own allowance: a set of keys (the entry may be in any state) or a table key -> signature (the entry must
    still be in that state).  On main it is the tracked table, and each frozen entry is held to the state it was found in."""
    repo = _repo or ROOT
    amended = ARTIFACT_HASHES_AMENDED if _amended is None else _amended
    waived = ARTIFACT_HASHES_WAIVED if _waived is None else _waived
    frozen = hash_lists_frozen(repo) if _frozen is None else _frozen
    if frozen is None:
        return False, f"cannot verify: {HASH_LISTS_FROZEN_FILE} is missing or is not the table this gate pins by hash"
    state = hash_list_state(repo, _resolved)
    if state is None:
        return False, "cannot verify: the tracked files cannot be listed (not a git repository)"
    broken = [e for e in state if e[3] != "VERIFIES"]
    twice = [e for e in broken if e[3] == "AMBIGUOUS"]
    if twice:
        return False, "; ".join(f"{name} in {lst} could be read as more than one tracked file ({sig[2:]})" for (k, lst, name, st, sig) in twice[:3]) + (
            f" (+{len(twice) - 3} more)" if len(twice) > 3 else "") + " -- a copy must not stand in for the file a seal hashed: remove it, or declare which file is meant"
    new = [e for e in broken if e[0] not in frozen and e[0] not in amended]
    if new:
        return False, "; ".join(f"{name or '(no name)'}: {st} against {lst}" for (k, lst, name, st, sig) in new[:5]) + (
            f" (+{len(new) - 5} more)" if len(new) > 5 else "") + " -- a file a seal hashed has changed, or a list names what is not there"
    if isinstance(frozen, dict):
        again = [e for e in broken if e[0] in frozen and e[0] not in amended and frozen[e[0]] != e[4]]
        if again:
            return False, "; ".join(f"{name or '(no name)'} against {lst}: frozen as {frozen[k]}, now {sig}" for (k, lst, name, st, sig) in again[:5]) + (
                f" (+{len(again) - 5} more)" if len(again) > 5 else "") + " -- an entry frozen as it was found has changed again"
    problems, n = hash_lists_immutable_problems(repo, _root or ARTIFACT_HASHES_IMMUTABLE_FROM, waived)
    if problems:
        return False, "; ".join(problems)
    problems2, n2 = hash_lists_by_content_problems(repo, _root2 or _root or HASH_LISTS_BY_CONTENT_FROM, waived)
    if problems2:
        return False, "; ".join(problems2)
    lists = len({e[1] for e in state})
    other = len({e[1] for e in state if not fnmatch.fnmatch(os.path.basename(e[1]), ARTIFACT_HASH_GLOB)})
    distinct = len({e[0] for e in broken})
    healed = len(set(frozen) - {e[0] for e in broken}) if _frozen is None else 0
    return True, (f"ok ({len(state)} entries in {lists} lists: {len(state) - len(broken)} verify, {len(broken)} do not ({distinct} distinct, each frozen "
                  f"in the state it was found in, or amended by name; the table holds {len(frozen)}"
                  + (f", of which {healed} now verify or are gone: shorten the table" if healed else "") + f"); {other} of the lists are under another name than "
                  f"{ARTIFACT_HASH_GLOB}, found by content; {n} commit(s) since {(_root or ARTIFACT_HASHES_IMMUTABLE_FROM)[:9]} touch a named list, each only adding one; "
                  f"{n2} commit(s) since {(_root2 or _root or HASH_LISTS_BY_CONTENT_FROM)[:9]} read for a change to a list under another name; "
                  f"amended by name: {len(amended)}" + ("".join(f" [{k}: {why}]" for k, why in sorted(amended.items()))) + f"; waived: {len(waived)}"
                  + ("".join(f" [{c[:9]} {p}: {why}]" for (c, p), why in sorted(waived.items()))) + ")")


# THE CLOSURE MAP AND THE CLOSURE PROGRAMME ARE GENERATED FILES (Review 77's R77-7, P-754; made a gate at Review 78).  Each quotes
# the register, the scoreboard, the foundation and the record's pages, so each goes stale whenever one of those moves.  Their
# locks fail when a committed file is not its builder's output -- but the push gate does not run the suite, and for twenty
# landings both were rebuilt by hand, from memory.  This gate runs both builders on every push and compares.
CLOSURE_GENERATED = (
    ("frontier/B1858_the_closure_map", "build_map.py", "the closure map"),
    ("frontier/B1861_the_closure_programme", "build_programme.py", "the closure programme"),
    ("frontier/B1883_where_we_stand", "build_where_we_stand.py", "the status page"),       # reads the two above and the scoreboard's data: built last (B1883)
)


def closure_generated_problems(root=None, _read=None):
    """(problems, skipped) for the two generated pages: a builder that refuses, or a committed file that is not its builder's
    output.  The programme quotes two seats at pinned revisions; in a clone that does not hold them its page differs by a
    line saying so, and it is reported as skipped, visibly, not as passed."""
    import importlib.util
    import pathlib as _pl
    root = _pl.Path(root or ROOT)
    read = _read or (lambda f: f.read_text(encoding="utf-8"))
    problems, skipped = [], []
    for arc, script, what in CLOSURE_GENERATED:
        f = root / arc / "verification" / script
        if not f.is_file():
            problems.append(f"{what}'s builder is not there: {arc}/verification/{script}")
            continue
        spec = importlib.util.spec_from_file_location("_gate_" + script[:-3], f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        if script == "build_map.py":
            nodes, edges, stats, fails, notes, rows = mod.build()
            files = None if fails else mod.generated(nodes, edges, stats, rows)
            missing = []
        else:
            B = mod.build()
            fails, missing = B["fails"], B["stats"]["not_checked_in_this_clone"]
            files = None if fails else mod.generated(B)
        if fails:
            problems.append(f"{what}'s builder refuses: {fails[0]}" + (f" (+{len(fails) - 1} more)" if len(fails) > 1 else ""))
            continue
        # The page is compared in EVERY clone.  As first written, a clone that did not hold a seat's branch skipped the whole
        # comparison, because the builder wrote "not checked" into the page; a count changed by hand on the page then passed in a
        # fresh clone (the advisor seat's fifth re-audit, its case g1).  The page no longer depends on the clone (B1886); what a
        # clone cannot check is the seats' quoted words, and that is said here and nothing else is skipped.
        for name, text in files.items():
            g = root / arc / name
            if not g.is_file() or read(g) != text:
                problems.append(f"{arc}/{name} is not its builder's output (run verification/{script} --write)")
        if missing:
            skipped.append(f"{what}'s quotes of other seats, not its page (this clone does not hold: {', '.join(missing)})")
    return problems, skipped


def gate_closure_generated(_read=None):
    """The closure map and the closure programme, as committed, are what their builders generate (see the note above)."""
    problems, skipped = closure_generated_problems(_read=_read)
    if problems:
        return False, "; ".join(problems[:4]) + (f" (+{len(problems) - 4} more)" if len(problems) > 4 else "")
    if skipped:
        return True, "every generated page compared with its builder; skipped in part: " + "; ".join(skipped)
    return True, "ok"


# R76-2 (P-601; Review 74's R74-9): the sealed tests whose order git cannot show -- the rule (PREREGISTRATION.md) and the
# record (FINDINGS.md) first committed in one commit, the early practice -- frozen as a CEILING that may only shrink.
# docs/SEAL_ORDER_UNSHOWN.md lists them with each one's commit; the gate recomputes the class from git on every run.
# B1670 is in the class on main, but its order is shown on the kept referee branch: its seal ad3dd5d44 is a strict
# ancestor of its record fecdd63bd (Review 74, P-535). The class is the Lab panel's 'rule-before-record: same commit'.
SEAL_ORDER_UNSHOWN_CEILING = frozenset((
    "P3", "B425", "B435", "B480", "B496", "B497", "B498", "B507", "B508", "B531", "B533", "B535", "B539",
    "B540", "B548", "B549", "B575", "B584", "B585", "B586", "B587", "B588", "B592", "B593", "B594", "B595",
    "B596", "B632", "B640", "B641", "B642", "B643", "B644", "B649", "B654", "B655", "B658", "B709", "B742",
    "B746", "B747", "B748", "B749", "B750", "B751", "B752", "B753", "B754", "B755", "B757", "B758", "B759",
    "B760", "B761", "B762", "B764", "B765", "B766", "B767", "B768", "B769", "B771", "B780", "B781", "B782",
    "B790", "B821", "B822", "B824", "B825", "B830", "B839", "B849", "B850", "B936", "B1065", "B1066", "B1102",
    "B1104",
))
# Added once, 2026-11-10 (B1864; the advisor seat's audit, G4): the same class read under every seal name. These thirty were in
# it all along and outside the gate's sight. The ceiling still may only shrink from here.
SEAL_ORDER_UNSHOWN_CEILING = SEAL_ORDER_UNSHOWN_CEILING | frozenset((
    "B597", "B609", "B629", "B633", "B669", "B675", "B698", "B699", "B700", "B706", "B708", "B743", "B756", "B933", "B1137",
    "B1244", "B1297", "B1298", "B1299", "B1302", "B1303", "B1304", "B1305", "B1307", "B1320", "B1321", "B1322", "B1323",
    "B1324", "B1798",
))
SEAL_ORDER_SHOWN_OFF_MAIN = {"B1670": ("ad3dd5d44", "fecdd63bd")}
SEAL_ORDER_DOC = "docs/SEAL_ORDER_UNSHOWN.md"


def seal_order_class(rev="HEAD"):
    """every sealed test on `rev` whose rule and record were first committed in one commit: arc id -> that commit. A sealed
    test is an arc folder under frontier/ holding a sealed-style file, and its record is the folder's FINDINGS.md. A rename
    keeps the file's first commit (the panel's rule in export_panel_data.frontier_events); --full-history keeps a side
    branch's commits where they were made.

    The advisor seat's audit, G4 (2026-11-10; its PV8, reproduced on main): this read one file name, PREREGISTRATION.md.
    A test sealed as PREREG.md, DESIGN.md or SEALED_*.md and first committed with its results was not in the class and not
    on the list. It now reads every seal name the ledger's generator knows (SEAL_PATTERNS)."""
    import fnmatch
    specs = ["frontier/*/" + pat for pat in SEAL_PATTERNS] + ["frontier/*/FINDINGS.md"]
    rc, raw = _git("log", "--full-history", "--no-merges", "--topo-order", "--reverse", "-M", "--name-status",
                   "--diff-filter=AR", "--format=%x1e%H", rev, "--", *specs)
    rc2, tree = _git("ls-tree", "-r", "--name-only", rev, "frontier/")
    if rc != 0 or rc2 != 0:
        return None
    origin = {}
    for chunk in raw.split("\x1e"):
        if not chunk.strip():
            continue
        head, _, body = chunk.partition("\n")
        sha = head.strip()
        for ln in body.splitlines():
            f = ln.split("\t")
            if f[0].startswith("R") and len(f) == 3:
                origin[f[2]] = origin.get(f[1], sha)
            elif f[0] == "A" and len(f) == 2:
                origin.setdefault(f[1], sha)
    out = {}
    for path in sorted(tree.splitlines()):
        m = re.fullmatch(r"frontier/([^/]+)/([^/]+)", path)
        if not m or not any(fnmatch.fnmatch(m.group(2), pat) for pat in SEAL_PATTERNS):
            continue
        rule, record = origin.get(path), origin.get("frontier/%s/FINDINGS.md" % m.group(1))
        if rule and record and rule == record:
            aid = m.group(1).split("_")[0]
            if aid not in out or m.group(2) == "PREREGISTRATION.md":
                out[aid] = rule
    return out


RULE_AFTER_RECORD_AS_FOUND = {      # an arc's folder -> why its first rule may be younger than its record; as found on 2026-12-27, each read
    "B647_core_mechanism": "the first cell had no rule and says so by having none; the rule is that of cell 2 and came before cell 2 ran",
    "B650_typed_functor": "the first wave was held to the campaign's own seal and a frozen TYPES.md; the rule is that of wave 2",
    "B674_generation_leg": "the first route had no rule here; the first of the later ones is a design note that calls itself one, before PREREG_W2",
}


def sealed_after_the_record(rev="HEAD"):
    """[(the arc's folder, the commit of its first rule, the commit of its record)]: arcs that were given a rule only after their record (P-772, the seat's s4).  The class above
    reads the two in ONE commit; a rule that came a commit later was in no class.  A second stage is let be: 28 rules on main are younger than their arc's record, and all but
    three of those arcs had been sealed before it; the three are held by name.  None where git cannot say"""
    rc, raw = _git("log", "--full-history", "--no-merges", "--topo-order", "--reverse", "-M", "--name-status", "--diff-filter=AR", "--format=%x1e%H", rev, "--",
                   *["frontier/*/" + pat for pat in (*SEAL_PATTERNS, "CARD.md", "EXPECTATIONS*")], "frontier/*/FINDINGS.md")
    rc2, tree = _git("ls-tree", "-r", "--name-only", rev, "frontier/")
    if rc != 0 or rc2 != 0: return None
    here, first = set(tree.split("\n")), {}
    for at, chunk in enumerate(raw.split("\x1e")):
        sha, _, body = chunk.partition("\n")
        for f in (l.split("\t") for l in body.splitlines()):
            if len(f) == 3: first[f[2]] = first.get(f[1], (at, sha.strip()))
            elif len(f) == 2: first.setdefault(f[1], (at, sha.strip()))
    rules = {}
    for path, seen in first.items():
        m = re.fullmatch(r"frontier/([^/]+)/([^/]+)", path)
        if m and path in here and m.group(2) != "FINDINGS.md": rules[m.group(1)] = min(seen, rules.get(m.group(1), seen))
    late = [(arc, sha, first["frontier/%s/FINDINGS.md" % arc][1]) for arc, (_, sha) in sorted(rules.items()) if "frontier/%s/FINDINGS.md" % arc in first]
    return [x for x in late if first["frontier/%s/FINDINGS.md" % x[0]] < rules[x[0]] and x[1] != x[2]]


def seal_order_listed(text):
    """the list's rows: arc id -> the short commit it names"""
    return {m.group(1): m.group(2) for m in re.finditer(r"^\| (B\d+|P\d+) \| [^|\n]* \| `([0-9a-f]{7,40})` \|", text, re.M)}


def _strict_ancestor(a, b):
    if a == b:
        return False
    try:
        r = subprocess.run(["git", "-C", ROOT, "merge-base", "--is-ancestor", a, b], capture_output=True, timeout=30)
        return r.returncode == 0
    except Exception:
        return False


def seal_order_problems(computed, listed, ceiling=SEAL_ORDER_UNSHOWN_CEILING, off_main=SEAL_ORDER_SHOWN_OFF_MAIN,
                        strict_ancestor=_strict_ancestor):
    problems = []
    for a in sorted(set(computed) - set(listed) - set(off_main)):
        problems.append("%s: rule and record first committed together (%s) and not on the list -- seal the rule in its "
                        "own commit before the results" % (a, computed[a][:9]))
    for a in sorted(set(listed) - set(ceiling)):
        problems.append("%s: added to the list, which may only shrink" % a)
    for a in sorted(set(listed) - set(computed)):
        problems.append("%s: listed, but its order now shows on main -- remove its row" % a)
    for a in sorted(set(listed) & set(computed)):
        if not computed[a].startswith(listed[a]):
            problems.append("%s: the list names %s, git %s" % (a, listed[a], computed[a][:9]))
    for a, (seal, record) in sorted(off_main.items()):
        if a in computed and not strict_ancestor(seal, record):
            problems.append("%s: its off-main order (%s before %s) is not shown in this clone" % (a, seal, record))
    return problems


def gate_seal_order_unshown():
    """R76-2 (P-601): the sealed tests whose rule and record git shows only as one commit are a frozen list that may only
    shrink. A new test sealed with its results fails, an entry added beyond the ceiling fails, a listed test whose order
    now shows must leave the list, and B1670's off-main order must still be shown."""
    computed = seal_order_class()
    if computed is None:
        return False, "git log failed -- the class cannot be recomputed"
    if not os.path.isfile(os.path.join(ROOT, SEAL_ORDER_DOC)):
        return False, SEAL_ORDER_DOC + " missing -- the list is gone"
    listed = seal_order_listed(_read(SEAL_ORDER_DOC))
    bad = seal_order_problems(computed, listed)
    after = sealed_after_the_record()
    if after is None:
        return False, "git log failed -- the order of the rules and the records cannot be read"
    bad += ["%s: its first rule came in %s, after its record in %s -- a rule that is written after the results seals nothing. If it is the rule of a later stage, name the arc in RULE_AFTER_RECORD_AS_FOUND with why" % (a, r[:9], f[:9]) for a, r, f in after if a not in RULE_AFTER_RECORD_AS_FOUND]
    if bad:
        return False, "; ".join(bad[:4])
    return True, "ok (%d listed, at most %d; B1670's order shown off main)" % (len(listed), len(SEAL_ORDER_UNSHOWN_CEILING))


def gate_seal_digests():
    """Two digest-corruption routes in two days (E47: retyped at seal; E48: a bulk
    identifier remap rewriting hex inside a digest — see docs/ERROR_LEDGER.md for both
    classes), both invisible to the gate layer while seal-provenance stayed green. The route-agnostic fix, proposed by
    the audit seat and adopted 2026-08-20: RECOMPUTE every recorded digest from the file
    it claims to certify. Append-only semantics: the LAST ledger row per path governs
    (corrected-by-append rows supersede the wrong cells above them). Rows whose path is
    absent from this tree (branch-side seals; path-as-prose supersession notes) are
    skipped. Catches mistyping, remapping, and every route not yet hit, because it does
    not care how a digest got wrong. Recomputes every digest the ledger records for a file present on main, in both
    of the ledger's row shapes (B1464: 46 of 46; before, 19 of 50 -- the arc-first rows were never read, R55-15)."""
    import hashlib
    ledger = _read("docs/SEAL_LEDGER.md")
    latest = {}
    for _date, rel, digest in _seal_ledger_rows(ledger):
        if digest:
            latest[rel] = digest
    bad = []
    for rel, want in latest.items():
        p = os.path.join(ROOT, rel)
        if not os.path.isfile(p):
            continue
        got = hashlib.sha256(open(p, "rb").read()).hexdigest()
        if got != want:
            bad.append(f"{rel}: ledger {want[:12]}… != file {got[:12]}…")
    return not bad, bad[:5] or f"ok ({len(latest)} sealed digests recomputed and matching)"



# L140 (B965): every fix in the LAW_MAP scope audit was a QUALIFIER LOST when an arc's
# verdict was compressed into a one-line row -- in each case the arc's own verdict was
# correct and properly scoped. The arcs are honest; the summaries leaked. This gate closes
# exactly that step, and it is the first gate here aimed at claim SCOPE rather than at
# numbers, hashes or file presence.
SCOPE_MARKERS = [r"only for\b", r"\bscope\b", r"assumes\b", r"not established",
                 r"conditional", r"\bup to\b", r"one-prime", r"not certified",
                 r"not claimed", r"post-hoc", r"inferred", r"cited not", r"screened",
                 r"necessary, not sufficient", r"\blimits\b", r"does not\b", r"NB \(",
                 r"standard, cited"]
_SCOPE_RX = [re.compile(x, re.I) for x in SCOPE_MARKERS]
SCOPE_HEAVY = 4     # a verdict with >= this many markers is "heavily scoped"


def _scope_count(text):
    return sum(1 for rx in _SCOPE_RX if rx.search(text))


def gate_lawmap_scope():
    """A LAW_MAP row citing a HEAVILY-SCOPED arc verdict must carry a scope marker of its
    own. Calibrated on the B965 audit: it flags all three fixes that audit forced, and
    passes the row that audit adjudicated as already correctly scoped."""
    verdicts = {}
    for path in glob.glob(os.path.join(ROOT, "frontier", "*", "arc_verdict.json")):
        try:
            d = json.load(open(path, encoding="utf-8"))
            verdicts[d["id"]] = d.get("claim_one_line", "")
        except Exception:
            continue
    bad = []
    for line in _read("docs/LAW_MAP.md").splitlines():
        if not line.startswith("| **"):
            continue
        ids = set(re.findall(r"\bB\d{2,4}\b", line))
        worst = max((_scope_count(verdicts[i]) for i in ids if i in verdicts), default=0)
        if worst >= SCOPE_HEAVY and _scope_count(line) == 0:
            bad.append(line.split("**")[1][:48] if "**" in line else line[:48])
    return not bad, bad[:5] or "ok"



# L139 (B965 -> B967): retracting a claim does not retract its INSTANCES. B964 retracted a
# phrasing and wrote a rule; an hour later the LAW_MAP audit found that exact error still
# live in a row written the same day. This gate sweeps every tracked .md for registered
# retracted phrases used as LIVE CLAIMS, allowing them as MENTIONS inside retraction
# records, correction banners and quotations of former claims.
def gate_retraction_sweep(_anchor=None):
    """Registered retracted phrases must not appear as live claims in any tracked .md."""
    sys.path.insert(0, os.path.join(ROOT, "scripts", "checks"))
    try:
        import retraction_sweep as rs
    except Exception as exc:
        # FAIL-CLOSED: a missing sweeper is exactly the state in which the corpus rots
        # quietly, which is the failure this gate exists to prevent.
        return False, f"retraction_sweep unimportable: {exc}"
    # PV11 (WP-0.7): with the registry deleted the sweep read no phrase, swept for nothing and passed.  The registry must be
    # there, and no phrase leaves it without a record.
    rel = os.path.relpath(rs.REGISTRY, ROOT).replace(os.sep, "/")
    if not os.path.isfile(rs.REGISTRY):
        return False, f"{rel} missing -- with no registry the sweep reads no phrase and would sweep for nothing"
    text = _read(rel)
    # PV17 (WP-0.7; main's P-154): the reader knew two shapes of row and passed over the rest in silence.  Every row is now
    # accounted for, and one that is in no shape the reader knows is refused, not skipped.
    rows = rs.rows_in(text)
    unread = [cell for kind, _phrase, cell in rows if kind == "unread"]
    if unread:
        return False, (f"{len(unread)} row(s) of {rel} are in no shape the sweep reads: " + "; ".join(repr(c[:60]) for c in unread[:4])
                       + ". A row the sweep cannot read is a phrase nobody sweeps: put the phrase in quotes or in backticks, or "
                         "alone in the first cell; a row that retracts only a reading is named in NOT_SWEPT_BY_NAME")
    # a line that carries a mention cue ("withdrawn", "corrected", ...) is a mention and never a violation.  So a phrase that
    # itself holds such a word can never fire: it is registered, and swept by nothing.  (Found by the seat's own test.)
    mute = [phrase for kind, phrase, _cell in rows if kind == "swept" and rs.MENTION_CUES.search(rs._flatten(phrase))]
    if mute:
        return False, (f"{len(mute)} registered phrase(s) hold a word the sweep reads as a mention, so no line that carries one can "
                       "ever be a violation: " + "; ".join(repr(m[:60]) for m in mute[:4]) + ". Register the phrase without that word")
    gone, note = left_the_ledger(rel, rs.phrases_in, text, "retracted phrase", _anchor)
    if gone:
        return False, gone
    v, met = rs.sweep_all()
    if v:
        return False, [f"{r}:{n} {p!r}" for r, n, p in v[:5]]
    kinds = [kind for kind, _phrase, _cell in rows]
    named = [cell for _kind, _phrase, cell in rows if cell in rs.NOT_SWEPT_BY_NAME]
    idle = len(rs.NOT_SWEPT_BY_NAME) - len(named) + len(set(rs.STANDS_AS_FOUND) - met)
    return True, (f"ok ({len(rows)} rows of the registry read: {kinds.count('swept')} swept, {kinds.count('reading')} that retract a reading "
                  f"and are not swept" + (f", {len(named)} of them by name" if named else "")
                  + (f"; {len(met)} standing instance(s) of a phrase held by name as found" if met else "")
                  + (f"; {idle} name(s) in the sweep's tables meet nothing now: shorten the table" if idle else "") + ")" + note)



# L143 (B976 -> B977): the third gate. `lawmap-scope` and `retraction-sweep` police the
# CONTENT of rows that exist; neither notices a row that was NEVER WRITTEN. B976 found
# eleven banked cascade arcs cited zero times on any synthesis surface -- including B864,
# which DERIVES hypercharge, while a ledger row written five days later called hypercharge
# "OPEN, the sharpest available target". The repo lost nothing; the summaries forgot.
def gate_relay_debt():
    """B999 -- branch protection preserves FILES; nothing preserved FINDINGS (design: cc3)."""
    rc, out = _debt_checker("relay_debt.py")
    if rc != 0:
        return False, out.replace("\n", " | ")[:400]
    return True, "ok"


# B921-9b (2026-09-14): the SAME gap as L143, on a second surface. `retraction-sweep` is green
# on a corpus where SEVEN of the twelve RETRACTED arcs have no row in docs/RETRACTIONS.md -- and
# it is right to be: its rule is about the CONTENT of rows that exist. The comment above built
# `relay-debt` for "a row that was never written" -- for RELAYS. Nothing did it for retractions,
# and the lead row that had been sitting on it (B921-9) was itself four weeks old when it was read.
def gate_retraction_debt():
    """B921-9b -- every RETRACTED arc is NAMED in docs/RETRACTIONS.md, or its retraction is invisible."""
    import subprocess
    r = subprocess.run([sys.executable, os.path.join(str(ROOT), "scripts", "checks", "retraction_debt.py")],
                       capture_output=True, text=True, timeout=120)
    out = (r.stdout + r.stderr).strip()
    if r.returncode != 0:
        return False, out.replace("\n", " | ")[:500]
    return True, "ok"


def gate_harvest_debt():
    """B1307 -- every seat branch is READ within 21 days of a push; the harvest ledger is reconciled against each seat's own index
    (MASTERPLAN v3.1 section 1a rule 3). Plain mode = instrument integrity + ageing; `review-due` runs it --strict."""
    rc, out = _debt_checker("harvest_debt.py", "--quiet")
    if rc != 0:
        # CHANGED 2026-12-24 (main's M156): the tool says why in its last lines, and a refusal showed its first 500 characters
        return False, out.replace("\n", " | ")[-500:]
    if not re.search(r"^\s+\S+\s+head \S+ pin \S+", out, re.M):         # it found nothing wrong among none (P-812; main's M10: refused, as a shallow clone is)
        why = _seats_not_read(out)
        return False, ("refused: no seat's branch is in this clone (%d not read: %s%s). This gate reads each seat's branch against the harvest ledger, and it "
                       "could read none. Fetch the seats' branches" % (len(why), "; ".join("%s, %s" % u for u in why[:3]), " ..." if len(why) > 3 else ""))
    # A seat whose branch has moved past its pin is not a failure for 21 days, and the gate said a bare "ok" meanwhile: on
    # 2026-11-11 the advisor seat's third re-audit sat fetched and unread for eight hours while main landed twice (B1880).  The
    # sentence now names every seat past its pin, and the runner prints it at every push.
    why = _seats_not_read(out)
    return True, harvest_sentence(out) + ("; %d seat(s) not read in this clone: " % len(why) + ", ".join("%s (%s)" % u for u in why[:3])
                                          + (" and %d more" % (len(why) - 3) if len(why) > 3 else "") if why else "")


def _seats_not_read(tool_output):
    """(seat, why) for every seat the tool did not read and that is not retired"""
    return [(seat, why.strip()) for seat, why in re.findall(r"^\s+(\S+)\s+SKIPPED: (.*)$", tool_output, re.M) if not why.startswith("retired")]


def harvest_sentence(tool_output):
    """the harvest gate's sentence from the tool's own lines: which seats have commits past their pin, and how many"""
    past = re.findall(r"^\s+(\S+)\s+head \S+ pin \S+ \(\+(\d+) commits?\)", tool_output, re.M)
    past = [(seat, int(n)) for seat, n in past if int(n) > 0]
    # CHANGED 2026-12-24 (main's M156): "smbank +68 commit(s) past its pin" was printed at every landing and passed, with four
    # notes to main among the banking files. A banking seat's files that are not the queue's are named; a banking branch that
    # moved by the queue's files alone is not UNREAD, since the queue's runner reads those
    named = {seat: (int(n), files.split(", ")) for seat, n, files in
             re.findall(r"^\s+(\S+) NOT THE QUEUE'S \((\d+)\): (.+)$", tool_output, re.M)}
    routine = set(re.findall(r"^\s+(\S+) BANKING FILES ONLY$", tool_output, re.M))
    quiet = [seat for seat, _ in past if seat in routine]
    past = [p for p in past if p[0] not in routine]
    tail = "; banking files only, which the queue's runner reads: %s" % ", ".join(quiet) if quiet else ""
    if not past:
        return "ok (no seat's branch is past its pin in this clone%s)" % (" with anything to read" + tail if quiet else "")

    def words(seat, n):
        if seat not in named:
            return "%s +%d commit(s) past its pin" % (seat, n)
        k, files = named[seat]
        return "%s: %d file(s) that are not the queue's: %s%s" % (
            seat, k, ", ".join(files[:12]), " and %d more" % (k - 12) if k > 12 else "")
    return "ok within the 21 days -- UNREAD: " + ", ".join(words(*p) for p in past) + " (read them at this landing%s)" % tail


def gate_lead_debt():
    """2026-10-01 -- a deferral lands as a LEAD or as an arc left at verdict OPEN, and nothing aged either (the relay and
    harvest gates age the other two kinds of debt). A ratchet: the stale counts may only shrink. Also fails on a lead number
    carried by two open leads (the E71 class, twice on 2026-09-18)."""
    rc, out = _debt_checker("lead_debt.py")
    if rc != 0:
        return False, out.replace("\n", " | ")[:500]
    return True, "ok"


def gate_inputs_scoreboard():
    """2026-10-29, the owner's ruling (P-418): a total-inputs scoreboard beside '0 of 19' -- each frame's borrowed joints
    counted, the identification price, progress = the totals falling; 2026-11-04 (P-661): a complete picture with its
    borrowed joints named. Fails if the data is malformed (an earned joint without an existing basis) or the page is stale."""
    import subprocess
    r = subprocess.run([sys.executable, os.path.join(str(ROOT), "scripts", "checks", "inputs_scoreboard.py"), "--check"],
                       capture_output=True, text=True, timeout=120)
    out = (r.stdout + r.stderr).strip()
    return r.returncode == 0, (out.splitlines()[-1] if out else "no output")


def gate_point_debt():
    """2026-10-13 -- the owner: "we clarify the picture, but fail to address all the points we made, and get lost to one
    of the multiple things we have to deal with." Every point a review raises has a row in docs/POINT_REGISTER.md with a
    disposition and a queue slot; no row may be deleted; a queued point unmoved for 21 days fails unless escalated."""
    rc, out = _debt_checker("point_debt.py")
    if rc != 0:
        return False, out.replace("\n", " | ")[:500]
    return True, out.splitlines()[0] if out else "ok"


SEEN_FIRST_FROM = 1454


def seen_first_missing(root=None, start=SEEN_FIRST_FROM):
    """arcs numbered `start` and above whose FINDINGS.md lacks a "Seen first" section naming both the repo sweep and the literature"""
    import glob
    root = str(root or ROOT); bad = []
    for d in sorted(glob.glob(os.path.join(root, "frontier", "B*"))):
        m = re.match(r"B(\d+)_", os.path.basename(d))
        if not m or int(m.group(1)) < start: continue
        ff = os.path.join(d, "FINDINGS.md")
        if not os.path.exists(ff): continue
        text = open(ff, errors="replace").read()
        sec = re.search(r"(?ms)^##[^\n]*Seen first[^\n]*\n(.*?)(?=^## |\Z)", text)
        if not sec: bad.append(os.path.basename(d) + " (no 'Seen first' section)"); continue
        body = sec.group(1).lower()
        if "⟦" in body: bad.append(os.path.basename(d) + " (an unfilled placeholder: the sweep's result was never entered)")    # R70 (B1743, B1746)
        elif "topic-sweep" not in body and "absence-sweep" not in body and "sweep" not in body: bad.append(os.path.basename(d) + " (no repo sweep cited)")
        elif "literature" not in body: bad.append(os.path.basename(d) + " (the literature is not addressed)")
    return bad


# ADDED 2026-12-02 (main's M118): an arc in a numbered line (its title "Listening 32: ...", "Review 77 — ...") is read
# against the line's earlier arcs. B2025 (Listening 32) cited B2017, B2011 and B2005 as seen first; main had not read
# B2004 or B2009, the same line's earlier arcs, which already held its reduction and its clean case. The check lists, for
# the newest arc of each line, the line's earlier arcs that its "Seen first" section and its arc_verdict.json's
# depends_on do not name. It is advisory: said in the gate's passing sentence, never a refusal.
LINE_TITLE = re.compile(r"^#\s*(B\d+)[a-zA-Z]?\s*[\u2014\u2013:-]+\s*([A-Za-z][A-Za-z' -]{1,40}?)\s+(\d+)(?![\d.])\s*[:\u2014\u2013(,]")


def _seen_first_section(text):
    sec = re.search(r"(?ms)^##[^\n]*Seen first[^\n]*\n(.*?)(?=^## |\Z)", text or "")
    return sec.group(1) if sec else ""


def numbered_lines(root=None):
    """{line name, lower case: [(number in the line, arc id, its folder)]}: the arcs whose FINDINGS title names a numbered
    line, for every line two arcs or more name"""
    import glob
    root = str(root or ROOT)
    lines = {}
    for d in sorted(glob.glob(os.path.join(root, "frontier", "B*"))):
        f = next((os.path.join(d, n) for n in ("FINDINGS.md", "VERDICT.md") if os.path.isfile(os.path.join(d, n))), None)
        if not f:
            continue
        with open(f, errors="replace") as fh:
            m = LINE_TITLE.match(fh.readline())
        if m and m.group(1) == os.path.basename(d).split("_")[0].rstrip("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"):
            lines.setdefault(" ".join(m.group(2).lower().split()), []).append((int(m.group(3)), m.group(1), d))
    return {k: sorted(v) for k, v in lines.items() if len({n for n, _, _ in v}) > 1}


def line_gaps(arc_dir, line, findings_text=None, depends_on=None):
    """the arc ids of `line`'s arcs numbered below this arc's that its "Seen first" section and its depends_on do not name;
    `findings_text` and `depends_on` stand in for the arc's own (the check of a past version)"""
    me = next(((n, a) for n, a, d in line if os.path.normpath(d) == os.path.normpath(arc_dir)), None)
    if me is None:
        return []
    if findings_text is None:
        f = next((os.path.join(arc_dir, n) for n in ("FINDINGS.md", "VERDICT.md") if os.path.isfile(os.path.join(arc_dir, n))), None)
        findings_text = open(f, errors="replace").read() if f else ""
    if depends_on is None:
        try:
            depends_on = json.loads(open(os.path.join(arc_dir, "arc_verdict.json"), encoding="utf-8").read()).get("depends_on") or []
        except (OSError, ValueError, AttributeError):
            depends_on = []
    named = set(re.findall(r"\bB\d+\b", _seen_first_section(findings_text))) | {str(x) for x in depends_on}
    return [a for n, a, _ in line if n < me[0] and a != me[1] and a not in named]


def seen_first_line_advisory(root=None):
    """(main's M118) one clause per numbered line, for its newest arc: the line's earlier arcs it does not name"""
    out = []
    for name, line in sorted(numbered_lines(root).items()):
        n, arc, d = line[-1]
        if int(arc[1:]) < SEEN_FIRST_FROM:              # before the rule, no arc carries a Seen first section
            continue
        gaps = line_gaps(d, line)
        if gaps:
            earlier = sum(1 for m, a, _ in line if m < n and a != arc)
            out.append("%s %d (%s) names %d of its line's %d earlier arcs in its Seen first or depends_on; not named: %s"
                       % (name, n, arc, earlier - len(gaps), earlier, ", ".join(gaps)))
    return out


# ADDED 2026-12-02 (main's M122): the ledger of heard behaviour, docs/HEARD_LEDGER.md. Every behaviour heard in listening
# gets a line (H1, H2, ...); a cold reader fills its wall reading, and its "followed" column says whether anyone listened
# further. The advisory names the lines whose wall reading is empty more than a day after the line was entered (the first
# commit of the ledger that holds the line; "now" is the checkout's HEAD commit, so the answer for a commit does not move
# with the clock), and counts the lines no one has followed. It is said in seen-first's passing sentence, never a refusal.
# ADDED 2026-12-23 (main's M135): the dates are the history's, so the gate is listed in READS_HISTORY below and is refused where
# the history is absent or cut. It passed there and left the unread lines out, or, on a shallow clone, dated them too late.
HEARD_LEDGER = "docs/HEARD_LEDGER.md"
HEARD_ROW = re.compile(r"^\| (H\d+) \|")
HEARD_EMPTY = ("", "\u2014", "\u2013", "-")
HEARD_DAY = 86400


def heard_rows(text):
    """{line id: (followed, wall reading)} of the ledger's rows. The rows carry an empty cell before the wall reading
    ("| \u2014 || silent |"), so the wall reading is read as the row's last cell and "followed" as its fourth"""
    out = {}
    for line in (text or "").splitlines():
        m = HEARD_ROW.match(line)
        if m:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            out[m.group(1)] = (cells[3] if len(cells) > 3 else "", cells[-1] if len(cells) > 4 else "")
    return out


def heard_entered(root=None, rel=HEARD_LEDGER):
    """{line id: the time (seconds) of the first commit of the ledger that holds the line}"""
    root = str(root or ROOT)
    r = subprocess.run(["git", "log", "--reverse", "--format=%H %ct", "--", rel], cwd=root, capture_output=True, text=True)
    out = {}
    for row in r.stdout.split("\n"):
        if not row.strip():
            continue
        commit, when = row.split()
        s = subprocess.run(["git", "show", "%s:%s" % (commit, rel)], cwd=root, capture_output=True, text=True)
        for h in heard_rows(s.stdout if s.returncode == 0 else ""):
            out.setdefault(h, int(when))
    return out


def heard_ledger_advisory(root=None, now=None):
    """(main's M122) the clauses of the heard ledger's advisory: the lines unread more than a day after entry, and how
    many lines no one has followed"""
    root = str(root or ROOT)
    p = os.path.join(root, HEARD_LEDGER)
    if not os.path.isfile(p):
        return []
    rows = heard_rows(open(p, encoding="utf-8", errors="replace").read())
    if now is None:
        r = subprocess.run(["git", "log", "-1", "--format=%ct", "HEAD"], cwd=root, capture_output=True, text=True)
        now = int(r.stdout.strip()) if r.returncode == 0 and r.stdout.strip() else None
    entered = heard_entered(root)
    out = []
    unread = [h for h, (_, wall) in rows.items()
              if wall in HEARD_EMPTY and now is not None and h in entered and now - entered[h] > HEARD_DAY]
    if unread:
        out.append("the heard ledger has %d line(s) with no wall reading more than a day after entry: %s"
                   % (len(unread), ", ".join(unread)))
    unfollowed = [h for h, (followed, _) in rows.items() if followed in HEARD_EMPTY]
    if unfollowed:
        out.append("the heard ledger: %d of its %d lines not followed" % (len(unfollowed), len(rows)))
    return out


def gate_seen_first():
    """2026-10-02, the owner: "make a rule to see the repo first and literature". From B1454 on, an arc's FINDINGS carries a
    section "Seen first" citing the repo sweep it ran and what of the literature it searched and read (WORKING_RULES)."""
    bad = seen_first_missing()
    if bad:
        return False, "arcs without a complete 'Seen first' section: " + "; ".join(bad[:8])
    # CHANGED 2026-12-02 (main's M118): the advisory of the numbered lines in the passing sentence. It returned "ok"
    try:
        notes = seen_first_line_advisory()
    except Exception as exc:                        # advisory: it never turns the gate red
        notes = ["the check of the numbered lines did not run: %s" % exc]
    # ADDED 2026-12-02 (main's M122): the heard ledger's advisory, in the same sentence
    try:
        notes += heard_ledger_advisory()
    except Exception as exc:
        notes += ["the check of the heard ledger did not run: %s" % exc]
    return True, "ok" + "".join("; advisory: " + n for n in notes)


GENESIS_POINTERS = ("README.md", "docs/UNIQUENESS_THEOREM.md", "docs/THEOREM_LEDGER.md", "docs/THE_FRAMEWORK.md", "docs/THE_CLAIM.md",
                    "docs/THE_END_TO_END_CHAIN.md", "docs/archive/philosophy/P019_the_genesis_axiom_chain.md",
                    "docs/archive/philosophy/P000_what_is_not_nothing.md")  # 2026-11-13: the historical folders moved under docs/archive/ (docs/REORGANIZATIONS.md, its third entry)
GENESIS_ID_RE = re.compile(r"\b(?:PF\d|GM\d[a-d]?|SE\d|T-ROOT|F-[A-Z]{2}|FK\d+|GAP\d)\b")
GENESIS_USERS = ("README.md", "docs/THE_PROGRAMME_SO_FAR.md", "WORKING_RULES.md", "docs/OPEN_LEADS.md", "docs/THE_FOUNDATION_LOCK_PLAN.md", "docs/THE_CLAIM.md",
                 "docs/THE_FRAMEWORK.md", "docs/UNIQUENESS_THEOREM.md", "docs/THEOREM_LEDGER.md", "docs/LAW_MAP.md")


def genesis_problems(root=None):
    """what is wrong with the canonical statement of the foundations and its use: the page missing or without a version
    log entry for its version; a page that used to state the genesis without its pointer; a GENESIS ID used on a living
    surface or in an arc from B1454 on that the page does not define"""
    import glob
    import importlib.util
    root = str(root or ROOT); bad = []
    gp = os.path.join(root, "GENESIS.md")
    if not os.path.exists(gp): return ["GENESIS.md is missing"]
    g = open(gp, errors="replace").read()
    m = re.search(r"\*\*Version (\d+\.\d+) ·", g)
    if not m: bad.append("GENESIS.md has no version header")
    elif not re.search(r"(?m)^- \*\*v%s · " % re.escape(m.group(1)), g): bad.append("GENESIS.md v%s has no entry in its version log" % m.group(1))
    # ADDED 2026-12-25 (main's M158): a version without its lock. 1.70 came without one, and four older locks stood red unseen
    spec = importlib.util.spec_from_file_location("foundation_versions_for_the_gate", os.path.join(str(ROOT), "scripts", "checks", "foundation_versions.py"))
    fv = importlib.util.module_from_spec(spec); spec.loader.exec_module(fv)
    bad += fv.problems(root)
    defined = set(GENESIS_ID_RE.findall(g))
    for rel in GENESIS_POINTERS:
        f = os.path.join(root, rel)
        if not os.path.exists(f) or "GENESIS.md" not in open(f, errors="replace").read(): bad.append(rel + " does not point to GENESIS.md")
    users = [os.path.join(root, r) for r in GENESIS_USERS]
    for d in sorted(glob.glob(os.path.join(root, "frontier", "B*"))):
        mm = re.match(r"B(\d+)_", os.path.basename(d))
        if mm and int(mm.group(1)) >= SEEN_FIRST_FROM: users.append(os.path.join(d, "FINDINGS.md"))
    for f in users:
        if not os.path.exists(f): continue
        undefined = sorted(set(GENESIS_ID_RE.findall(open(f, errors="replace").read())) - defined)
        if undefined: bad.append("%s uses %s, which GENESIS.md does not define" % (os.path.relpath(f, root), ", ".join(undefined)))
    return bad


def gate_genesis_cited():
    """2026-10-02, the owner: lock the genesis once and make every document reflect it. GENESIS.md is the one statement
    of the foundations (WORKING_RULES); the pages that used to state it point to it, and its IDs are used as defined."""
    bad = genesis_problems()
    if bad:
        return False, "; ".join(bad[:6])
    return True, "ok"


def gate_doc_currency():
    """B984 -- a living document that no longer reflects the corpus is a silent misinformer."""
    import subprocess
    r = subprocess.run([sys.executable, os.path.join(str(ROOT), "scripts", "checks", "doc_currency.py")],
                       capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip()
    if r.returncode != 0:
        return False, out.replace("\n", " | ")[:400]
    debts = re.search(r"(\d+) DECLARED DEBTS", out)          # R101-8: a debt is no exemption, and the green line did not show it
    return True, "ok" + ("; %s declared debt(s): %s" % (debts.group(1), ", ".join(re.findall(r"^\s+(\S+\.md): B\d+ vs", out, re.M))) if debts else "")


def gate_doc_facts():
    """P-417 (the owner's question of 2026-10-28) -- a front page must not state a current fact its source contradicts;
    doc-currency measures recency and cannot see a stale banner beside a fresh citation."""
    import subprocess
    r = subprocess.run([sys.executable, os.path.join(str(ROOT), "scripts", "checks", "doc_facts.py")],
                       capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip()
    if r.returncode != 0:
        return False, out.replace("\n", " | ")[:400]
    return True, "ok"


def gate_representation_sweep():
    """Every SUBSTANTIAL banked arc cited on no synthesis surface must carry a disposition
    in docs/REPRESENTATION_TRIAGE.md (PENDING / PROCESS / SURFACE)."""
    sys.path.insert(0, os.path.join(ROOT, "scripts", "checks"))
    try:
        import representation_sweep as rsw
    except Exception as exc:
        # FAIL-CLOSED: a missing sweeper is the state in which arcs go quietly unrepresented,
        # which is the failure this gate exists to prevent.
        return False, f"representation_sweep unimportable: {exc}"
    missing = rsw.sweep()
    return not missing, [f"{i} ({v}, claim {n})" for i, v, n in missing[:5]] or "ok"



def gate_theorem_registry():
    """R48-F1's mechanization (2026-08-21). THEOREM_REGISTRY's standing rule -- every
    theorem/law-creating bank adds its row SAME-PR -- went unenforced for 179 arcs
    because no gate read it (the audit seat's verified finding). The naive fix (gate on
    verdict PROVED) would flood the registry with ~600 audit/census rows -- the audit
    seat's sharpening, adopted verbatim: gate on the DECLARED field creates_law in
    arc_verdict.json (a self-declaration a gate reads beats a standing rule nobody
    reads; the field is schema-locked by tests/test_arc_verdict_schema.py, required
    from B1103 on). Rule: every arc declaring creates_law true must appear in
    docs/THEOREM_REGISTRY.md."""
    import glob as _glob
    import json as _json
    reg = open(os.path.join(ROOT, "docs", "THEOREM_REGISTRY.md"), encoding="utf-8").read()
    missing = []
    for f in sorted(_glob.glob(os.path.join(ROOT, "frontier", "*", "arc_verdict.json"))):
        try:
            d = _json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        if d.get("creates_law") is True and d.get("id") not in reg:
            missing.append(d.get("id"))
    ok = not missing
    return ok, ("ok" if ok else f"creates_law arcs missing registry rows: {missing}")

def _identification_rows(text):
    """the rows the identification ledger holds, by their ids"""
    return re.findall(r"^\|\s*(I-\d+)\s*\|", text, re.M)


def baseline_rise(now, then, since="the anchor", between=()):
    """the ratchet's own file, as it is now and as it was at the anchor (None where it was not there then).  The gate's stated
    rule is that the baseline is raised "DELIBERATELY with a dated reason", and the file keeps those raises in a list.  So:
    no raise recorded at the anchor has left the list or changed; each raise recorded since has a date, a reason and goes up;
    and the baseline is no higher than the lowest it has stood at, then or in a version `between` the two (P-816), with the
    raises recorded after that.  It may fall freely.  Returns (problem, note)."""
    if then is None:
        return None, ""
    b0, b1 = then.get("unearned"), now.get("unearned")
    r0, r1 = then.get("_baseline_raises") or [], now.get("_baseline_raises") or []
    if not isinstance(b0, int) or isinstance(b0, bool):
        return None, ""                                                   # what stood at the anchor is not re-judged
    if not isinstance(r1, list) or r1[:len(r0)] != r0:
        return f"a raise of the baseline that was recorded at {since} has been removed or changed: a record does not leave the list", ""
    new = r1[len(r0):]
    for e in new:
        if not (isinstance(e, dict) and str(e.get("date", "")).strip() and str(e.get("reason", "")).strip()
                and isinstance(e.get("from"), int) and isinstance(e.get("to"), int) and e["to"] > e["from"]):
            return f"a raise of the baseline recorded since {since} has no date, no reason, or does not go up: {str(e)[:120]}", ""
    allowed = b0 + sum(e["to"] - e["from"] for e in new)
    for v in between:
        b, r = v.get("unearned"), v.get("_baseline_raises") or []
        if not isinstance(b, int) or isinstance(b, bool) or not isinstance(r, list) or r1[:len(r)] != r:
            continue
        if b + sum(e["to"] - e["from"] for e in r1[len(r):]) < b1 <= allowed:
            return (f"the baseline fell and rose again since {since}: it stood at {b}, stands at {b1}, and the raises recorded after that account for "
                    f"{sum(e['to'] - e['from'] for e in r1[len(r):])}. A ceiling that was lowered is the ceiling: lower it again, or add the raise to "
                    f"_baseline_raises with its date and its reason"), ""
    if b1 > allowed:
        return (f"the baseline rose {b0} -> {b1} since {since}, and the raises recorded since then account for {allowed - b0}. "
                f"A ceiling does not rise without a recorded act: add the raise to _baseline_raises with its date and its reason"), ""
    note = (f"; the baseline was raised {len(new)} time(s) by name since {since}: "
            + "; ".join(f"{e['from']} -> {e['to']} ({e['date']})" for e in new[:4])) if new else ""
    return None, note


def gate_identification_register(_anchor=None):
    """B1231. The programme's dominant error mode is IDENTIFICATION -- gluing two structures whose
    labels match, in different places, without a map. B813, B1223, and TWO of this bench's own in a
    single session (B1228's pi_1-2T-vs-ALE-Gamma; B1230/C-5b's Z/3-vs-module-group, one cell later).
    By B1225 the object CANNOT identify, so an unearned identification is an UNPRICED OBSERVER
    INPUT and the parameter count is a lower bound until it is earned.

    This gate enforces COMPLETENESS, NEVER JUDGMENT. It cannot tell whether a map acts; it only
    enforces that the question was asked and answered somewhere a reader can find it:
      (a) every identification an arc DECLARES has a row in docs/IDENTIFICATION_LEDGER.md;
      (b) the UNEARNED count may not INCREASE against docs/IDENTIFICATION_BASELINE.json.

    A RATCHET, not a blocker -- deliberately. A hard block while anything is UNEARNED would make the
    fastest path to green MARKING THINGS EARNED, pressuring exactly the judgment the gate protects
    (the B1222 shape, turned on ourselves), and would deadlock unrelated work behind a research
    question. UNEARNED is the correct resting state for honest open work; ~300 NEGATIVE arcs red
    nothing. But a NEW unearned identification reds the suite at creation -- which is precisely when
    2026-08-31's two would have been caught.
    """
    import glob as _glob
    import json as _json
    led = os.path.join(ROOT, "docs", "IDENTIFICATION_LEDGER.md")
    base = os.path.join(ROOT, "docs", "IDENTIFICATION_BASELINE.json")
    if not os.path.exists(led):
        return False, "docs/IDENTIFICATION_LEDGER.md missing (B1231 register)"
    text = _read("docs/IDENTIFICATION_LEDGER.md")
    rows, unearned = [], 0
    for line in text.splitlines():
        m = re.match(r"\|\s*(I-\d+)\s*\|(.*)", line)
        if not m:
            continue
        cells = [c.strip().replace("*", "") for c in m.group(2).split("|")]
        st = next((c for c in cells if c in ("EARNED", "REFUTED", "UNEARNED")), "?")
        rows.append(m.group(1))
        unearned += (st == "UNEARNED")
    problems = []
    # (a) declared-but-unregistered
    for f in sorted(_glob.glob(os.path.join(ROOT, "frontier", "*", "arc_verdict.json"))):
        try:
            d = _json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        for ident in (d.get("identifications") or []):
            ref = ident.get("row") if isinstance(ident, dict) else str(ident)
            if ref not in rows:
                problems.append(f"{d.get('id')}: declares {ref!r}, no ledger row")
    # (b) the ratchet.  PV10 (WP-0.7): it ran only if its baseline was there, so with the file deleted three unearned rows went
    # in unseen.  The baseline must be there and readable; it rises only by a raise recorded in its own list; and no row
    # leaves the ledger without a record.
    anchor = _anchor or NOTHING_LEAVES_FROM
    notes = ""
    try:
        now = _json.load(open(base, encoding="utf-8"))
        b = now.get("unearned") if isinstance(now, dict) else None
    except Exception as exc:
        now, b = None, None
        problems.append(f"docs/IDENTIFICATION_BASELINE.json missing or unreadable ({type(exc).__name__}): the ratchet cannot be read")
    if now is not None and (not isinstance(b, int) or isinstance(b, bool)):
        problems.append(f"docs/IDENTIFICATION_BASELINE.json holds no count under 'unearned' ({b!r}): the ratchet cannot be read")
        b = None
    if b is not None and unearned > b:
        problems.append(f"UNEARNED increased {b} -> {unearned}: a new identification was made "
                        f"without being earned. Earn it, or register what would earn it and "
                        f"raise the baseline DELIBERATELY with a dated reason.")
    if b is not None:
        git, why = _since_the_anchor(anchor)
        if why:
            problems.append(why)
        else:
            was = git("show", f"{anchor}:docs/IDENTIFICATION_BASELINE.json")
            try:
                then = _json.loads(was.stdout) if was.returncode == 0 else None
            except Exception:
                then = None                                               # unreadable at the anchor: not re-judged
            rise, note = baseline_rise(now, then if isinstance(then, dict) else None, anchor[:9],
                                       versions_since("docs/IDENTIFICATION_BASELINE.json", git, anchor, now)[:-1])
            if rise:
                problems.append(rise)
            notes += note
    gone, note = left_the_ledger("docs/IDENTIFICATION_LEDGER.md", _identification_rows, text, "identification", _anchor)
    if gone:
        problems.append(gone)
    notes += note
    ok = not problems
    return ok, ("ok" + notes if ok else problems[:5])


def gate_supersession_backlinks():
    """B1290's follow-through (2026-09-06). E53 is 'the correction never reached the verdict
    file'. The same shape exists one level up, at SUPERSESSION: 43 arcs were claimed superseded
    by a later arc and only ONE said so in its own arc_verdict.json -- so a reader landing on
    B154 from the atlas saw PROVED with no marker that a later arc had replaced it.

    The back-link is DERIVABLE, not a judgement: `supersedes` already carries the forward edge.
    This gate enforces that every forward claim has its back-link, so the corpus cannot silently
    re-accumulate 36 unmarked supersessions. It NEVER touches a verdict -- superseding an arc is
    not retracting it, and the 12 RETRACTED arcs are a separate, deliberate act."""
    import glob as _glob
    import json as _json
    claims, seen = {}, {}
    for f in sorted(_glob.glob(os.path.join(ROOT, "frontier", "*", "arc_verdict.json"))):
        try:
            d = _json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        i = d.get("id")
        if not i:
            continue
        seen[i] = d
        s = d.get("supersedes")
        if s:
            # A forward edge may be a list, a single id, or -- B239 -- ONE STRING HOLDING TWO IDS
            # ("B234, B235"). Review 55 found the gate silently skipping that row: it looked for an
            # arc literally named "B234, B235", found none, and took the not-in-corpus branch,
            # leaving two arcs unmarked. Split on commas/whitespace so a malformed edge is still
            # enforced rather than silently exempted -- a gate that skips what it cannot parse is
            # E66's shape, and this gate was minted the same day E66 was.
            raw = [s] if isinstance(s, str) else list(s)
            for chunk in raw:
                for tgt in re.split(r"[,\s]+", str(chunk).strip()):
                    if tgt:
                        claims.setdefault(tgt, []).append(i)
    silent = []
    for tgt, by in sorted(claims.items()):
        if tgt not in seen:          # forward edge points outside the corpus -- not this gate's business
            continue
        back = seen[tgt].get("superseded_by")
        if not back:
            silent.append(f"{tgt} (superseded by {sorted(set(by))}, says nothing)")
    ok = not silent
    return ok, ("ok" if ok else silent[:5])



# --- B1461: Review 58's governance delta (R58-1; the owner: "yes on all", 2026-10-02) -----------------------------
# Three things the review process could not do to itself: fire, age its carried items, and prove its own checks can
# fail.  GOVERNANCE §15 carries the rule; these gates carry the enforcement.
REVIEW_HARD = 2 * REVIEW_EVERY                      # past twice its period the review fires: the push fails
REVIEW_WAIVER = "docs/progress/REVIEW_WAIVER.md"    # unless the owner has waived it by date, in that file


def review_waiver_covers(n, text, since=None, anchor=None, granted=None):
    """a waiver is one line '- waived <YYYY-MM-DD> by the owner through <N> merges: <reason>'; it covers while n < N.
    Review 75 (B1844): a waiver covers only the window it was granted in -- with `since` (the last anchor's date,
    YYYY-MM-DD), a waiver dated before it has expired; without it every line is read (the old behaviour).
    2026-11-13 (M23; the building session): a date does not tell two windows of one day apart. With `anchor` (the last
    review's anchor-commit), a line covers only if it was granted in that anchor's window: the anchor the line names
    ('..., in the window after anchor <commit>: ...'), or else the anchor `granted(line)` reads from git's history (the
    one that stood when the line was written). Where neither is known, the date rule above is read."""
    best = 0
    for m in re.finditer(r"^- waived (\d{4}-\d{2}-\d{2}) by the owner through (\d+) merges(?:[^:\n]*?anchor `?([0-9a-f]{7,40})`?)?[^\n]*", text or "", re.M):
        named = m.group(3) or (granted(m.group(0)) if granted else None)
        if anchor and named:
            if not (anchor.startswith(named) or named.startswith(anchor)):
                continue
        elif since and m.group(1) < since:
            continue
        best = max(best, int(m.group(2)))
    return n < best


def review_anchor(text=None):
    """the last review's anchor-commit as REVIEWS.md writes it, or None"""
    if text is None:
        text = _read(REVIEWS) if os.path.exists(os.path.join(ROOT, REVIEWS)) else ""
    anchors = [sha for sha, _ in review_anchors(text)]
    return anchors[-1] if anchors else None


def waiver_granted_under(line):
    """the last review's anchor when a waiver line was written: REVIEWS.md read at the first commit whose
    REVIEW_WAIVER holds the line (git's history), or None where git does not have it"""
    rc, out = _git("log", "--format=%H", "--reverse", "-S", line, "--", REVIEW_WAIVER)
    first = out.split()[0] if rc == 0 and out.split() else None
    if not first:
        return None
    rc, text = _git("show", "%s:%s" % (first, REVIEWS))
    return review_anchor(text) if rc == 0 else None


def review_anchor_date():
    """the commit date (YYYY-MM-DD) of the last review's anchor-commit, or None"""
    text = _read(REVIEWS) if os.path.exists(os.path.join(ROOT, REVIEWS)) else ""
    anchors = [sha for sha, _ in review_anchors(text)]
    if not anchors:
        return None
    rc, out = _git("log", "-1", "--format=%cs", anchors[-1])
    return out.strip() if rc == 0 and out.strip() else None


def gate_review_fires():
    """GOVERNANCE §15 (amendment 2026-10-03, R58-1 item 1): past twice its period (REVIEW_HARD merges on main's
    first-parent line since the last anchor) the decadal review is not a report but a block, unless the owner has
    waived it by date in REVIEW_WAIVER.  OA_REVIEW_MERGES overrides the count for the failing-path test."""
    n, _due = review_status()
    asked, refused = stand_in("OA_REVIEW_MERGES")
    if refused:
        return False, refused
    if asked:
        n = int(asked)
    elif review_anchor_unresolved():              # Review 91, reader B: fail closed when the count cannot be made
        return False, ("the last review's anchor %s does not resolve on this clone: the merges since it cannot be counted"
                       % review_anchor_unresolved())
    if n is None:
        return True, "no review anchor yet"
    if n >= REVIEW_HARD:
        wpath = os.path.join(ROOT, REVIEW_WAIVER)
        if review_waiver_covers(n, _read(REVIEW_WAIVER) if os.path.isfile(wpath) else "", since=review_anchor_date(),
                                anchor=review_anchor(), granted=waiver_granted_under):
            return True, f"{n} merges since the last review; waived by the owner ({REVIEW_WAIVER})"
        return False, (f"{n} merges since the last review (>= {REVIEW_HARD}): the review FIRES -- run it "
                       f"(scripts/review/review_tools.py), or the owner waives it by date in {REVIEW_WAIVER}")
    return True, f"{n} merges since the last review (fires at {REVIEW_HARD})"


# ADDED 2026-11-29 (main's M93; R90-5): a review opened in time, by the gate. Reviews 81, 84, 85, 87 and 90 were opened
# late, each at the gate's refusal of the 40th or 41st landing since the anchor, though a review is to open by the 34th;
# the count was printed and not read. From the 34th merge on main's first-parent line since the last anchor, a push is
# refused unless docs/progress/REVIEWS.md, after that anchor, holds the next review's block, opened:
#     ## Review <n> (opened YYYY-MM-DD)
#     - held head: `<the commit the readers' copy is cut at>`
#     - plants, SHA-256: `<the SHA-256 of the sealed plant list>`
# with no anchor-commit after it (a block with its anchor is a review entered, not one open). The commit that writes the
# block passes, since the block is in its tree, and so do the review's own commits until its entry writes its anchor.
# The 40 of review-fires stands as it is.
REVIEW_OPEN = 34
_OPENED = re.compile(r"^## Review ([0-9]+) \(opened ([0-9]{4}-[0-9]{2}-[0-9]{2})\)[ \t]*$", re.M)
_HELD = re.compile(r"held head:\**\s*`([0-9a-f]{7,40})`")
_PLANTS = re.compile(r"plants, SHA-256:\**\s*`([0-9a-f]{64})`")


def review_opened(text, is_commit=None):
    """(the open review's number, problems): the next review's opened block after the last anchor-commit of REVIEWS.md's
    text, or (None, why not). `is_commit(sha)` says whether the held head is a commit HEAD descends from"""
    text = text or ""
    last = (review_anchors(text) or [None])[-1]
    after = text[last[1]:] if last else text
    entered = [int(n) for n in re.findall(r"^## Review ([0-9]+) \(entered", text[:last[1]] if last else "", re.M)]
    want = (max(entered) + 1) if entered else None
    blocks = list(_OPENED.finditer(after))
    if not blocks:
        return None, ["REVIEWS.md holds no opened block after the last anchor (## Review <n> (opened YYYY-MM-DD))"]
    b = blocks[-1]
    n = int(b.group(1))
    body = after[b.end():]
    nxt = re.search(r"^## ", body, re.M)
    body = body[:nxt.start()] if nxt else body
    bad = []
    if want is not None and n != want:
        bad.append("the opened block is for Review %d, not the next one, Review %d" % (n, want))
    held, plants = _HELD.search(body), _PLANTS.search(body)
    if not held:
        bad.append("Review %d's opened block names no held head (held head: `<commit>`)" % n)
    elif is_commit is not None and not is_commit(held.group(1)):
        bad.append("Review %d's held head %s is not a commit this one descends from" % (n, held.group(1)))
    if not plants:
        bad.append("Review %d's opened block names no SHA-256 of its plant list (plants, SHA-256: `<64 hex>`)" % n)
    return (None if bad else n), bad


def gate_review_opened():
    """M93 (R90-5): from REVIEW_OPEN merges since the last anchor, a review is open in REVIEWS.md, or the push fails.
    OA_REVIEW_MERGES overrides the count for the failing-path test, as review-fires reads it"""
    n, _due = review_status()
    asked, refused = stand_in("OA_REVIEW_MERGES")
    if refused:
        return False, refused
    if asked:
        n = int(asked)
    elif review_anchor_unresolved():              # Review 91, reader B: fail closed when the count cannot be made
        return False, ("the last review's anchor %s does not resolve on this clone: the merges since it cannot be counted"
                       % review_anchor_unresolved())
    if n is None:
        return True, "no review anchor yet"
    if n < REVIEW_OPEN:
        return True, f"{n} merges since the last review (a review is opened by {REVIEW_OPEN})"
    text = _read(REVIEWS) if os.path.exists(os.path.join(ROOT, REVIEWS)) else ""
    is_commit = lambda sha: _git("merge-base", "--is-ancestor", sha, "HEAD")[0] == 0
    num, bad = review_opened(text, is_commit)
    if bad:
        return False, (f"{n} merges since the last review (>= {REVIEW_OPEN}): open the review before this push -- "
                       + "; ".join(bad))
    return True, f"{n} merges since the last review; Review {num} is open"


# ADDED 2026-12-03 (main's M132): a warning before the gate refuses. Reviews 96 and 97 were opened only at the gate's
# refusal, at the 34th and the 38th landing since the anchor, in nights of many small landings; nothing warned before 34.
# From REVIEW_WARN merges since the last anchor, while no review is open, the runner prints one line, a warning and never
# a failure, at every push and in gates.py's own run. The threshold is read from REVIEW_OPEN, so the two cannot drift.
REVIEW_WARN = REVIEW_OPEN - 4
OPEN_REVIEW_COMMAND = "python3 -B scripts/review/open_review.py ..."


def review_warning():
    """the line that warns a review is due within REVIEW_OPEN - REVIEW_WARN landings, or None: below REVIEW_WARN, at or past
    REVIEW_OPEN (the gate review-opened speaks there), with no anchor or one that does not resolve, or with the next review
    already open in REVIEWS.md. OA_REVIEW_MERGES overrides the count, as the review gates read it"""
    n, _due = review_status()
    asked, _ = stand_in("OA_REVIEW_MERGES")
    if asked:
        n = int(asked)
    elif review_anchor_unresolved():
        return None
    if n is None or not REVIEW_WARN <= n < REVIEW_OPEN:
        return None
    text = _read(REVIEWS) if os.path.exists(os.path.join(ROOT, REVIEWS)) else ""
    if review_opened(text)[0] is not None:
        return None
    return "review due in %d landings: open it now (%s)" % (REVIEW_OPEN - n, OPEN_REVIEW_COMMAND)


# The gate runner's advisory list (main's M132): each returns a line or None. The runner prints each line as a warning
# after the gates, at every push (scripts/gates/prepush.py runs this file) and in this file's own run. Never a failure.
ADVISORIES = (review_warning,)


def advisory_lines():
    """the advisory list's lines, in order; one that crashes says so, as a warning too"""
    out = []
    for fn in ADVISORIES:
        try:
            line = fn()
        except Exception as exc:                  # advisory: it never fails the run
            line = "%s did not run: %s" % (fn.__name__, exc)
        if line:
            out.append(line)
    return out


def gate_asked_and_in():
    """main's M169 (Review 100, R100-8; P-885): no row of the law map, the open leads or the point register, no arc's page and no
    verdict file says that a reading is asked under a card's number when the harvest ledger has the row that answers the card.
    Four rows of the law map said so for a day (scripts/checks/asked_and_in.py, which says what counts as asked, as answered,
    and what it cannot see)"""
    import importlib.util
    spec = importlib.util.spec_from_file_location("asked_and_in_for_gate", os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "checks", "asked_and_in.py"))   # read at ROOT
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    found = m.problems(ROOT)
    if found:
        return False, "; ".join(found[:4]) + (" (+%d)" % (len(found) - 4) if len(found) > 4 else "") + ". Say there that it is in, with the row"
    return True, "no line says that a reading is asked whose answer has its harvest row"


def gate_lock_own_modules():
    """main's M96 (P-885): no arc's lock imports, by bare name, a module of its own folder that another arc also defines.
    In the full suite such an import took the other arc's module: B1968's `import reach` ran B2003's reach, and every
    landing was refused. The lock loads its own module by its path, under its arc's name
    (scripts/checks/bare_imports.py)"""
    import importlib.util
    spec = importlib.util.spec_from_file_location("bare_imports_for_gate", os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "checks", "bare_imports.py"))   # read at ROOT
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    found = m.collisions(ROOT)
    if found:
        return False, "; ".join("%s:%d imports %s bare, which %s define(s) too" % (lock, line, name, ", ".join(o[:2]))
                                for lock, line, name, o in found[:4]) + (" (+%d)" % (len(found) - 4) if len(found) > 4 else "")
    # ADDED 2026-12-25 (main's M163): the same among all the suite's files, and those they load in its process
    two = m.clashes(ROOT)
    if two:
        return False, "; ".join("`import %s` means %s" % (n, " and ".join("%s to %s" % (f, w[0]) for f, w in list(by.items())[:2])) for n, by in two[:4]) + \
            ": in one run the first of them answers both; load it by its path"
    # ADDED 2026-12-26 (main's M198)
    hid = m.hiding(ROOT)
    if hid:
        return False, "%d program(s) with the name of an installed module, which every test after them would be given in its place: %s; give it another name" % (len(hid), ", ".join(hid[:4]))
    return True, "no lock imports its own module bare where another arc defines one of its name"


CARRY_LIMIT = 3                 # at its third carry an item is resolved, declined with its reason, or waived by the owner
CARRY_BASELINE_REVIEW = 58      # the items already past the limit when the rule was switched on (B1461); due at Review 59
CARRY_BASELINE = frozenset(("R55-1", "R55-2", "R55-4", "R55-6", "R55-7", "R55-9", "R55-12", "R55-13", "R55-14", "R55-15",
                            "R56-1", "R56-3", "R54-1", "R54-2", "R54-4"))


def _review_tools():
    import importlib.util
    p = os.path.join(ROOT, "scripts", "review", "review_tools.py")
    spec = importlib.util.spec_from_file_location("review_tools_for_gates", p); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m); return m


def carry_age_problems(text, limit=CARRY_LIMIT, baseline_review=CARRY_BASELINE_REVIEW, baseline=CARRY_BASELINE):
    """the carried items of the LATEST action block that have been carried `limit` times or more and carry no
    disposition on their line ('declined' with a reason, or 'waived by the owner').  The baseline items are exempt
    only while the latest review is the one the rule was switched on at; at the next review they are due."""
    loop = _review_tools().action_loop(text)
    latest = loop["review"]
    if latest is None:
        return []
    start = text.rfind("### Action items (Review %d)" % latest)
    block = text[start:] if start >= 0 else ""
    problems = []
    for key, n in loop["carried"]:
        if n < limit:
            continue
        line = next((l for l in block.splitlines() if l.startswith("- [>]") and re.search(r"\b%s\b" % re.escape(key), l)), "")
        low = line.lower()
        if "declined" in low or "waived by the owner" in low:
            continue
        if latest == baseline_review and key in baseline:
            continue
        problems.append(f"{key} carried {n} times with no disposition (resolve it, decline it with a reason, or the owner waives it)")
    return problems


def gate_carry_age():
    """GOVERNANCE §15 (amendment 2026-10-03, R58-1 item 2): carried action items age.  Review 58 found ten items
    carried a fourth time unmoved; a loop that only checks continuity cannot see that."""
    if not os.path.isfile(os.path.join(ROOT, REVIEWS)):
        return True, "no review register yet"
    bad = carry_age_problems(_read(REVIEWS))
    if bad:
        return False, "; ".join(bad[:6])
    return True, "ok"


GATE_CONTROLS = "tests/GATE_CONTROLS.json"      # gate -> 'tests/<file>.py::<test function that makes it FAIL>'


# WP-0.7 (PV16): the gate checked that the named function is defined in the named file, and nothing of the function.  With
# every gate's control pointed at a skipped test whose only line was `assert True is not False`, it passed.  Three things are
# now read, none of them by running a test (that is the suite's):
#   (1) the control is not skipped: no skip or xfail mark on it or on its module, and no call that skips in its body;
#   (2) the control can fail: it is not a test with no assert, nor one in which no assert can fail (the vacuity checker's classes);
#   (3) a control does not leave the register without a recorded act (the rule of series 2): a gate pointed at another test is a
#       row that left and a row that came, and the one that left is named in LEFT_BY_NAME with its date and why.
# What this does not show is that the control turns ITS gate red.  That takes a run with the gate made unable to fail.
_SKIPS = re.compile(r"\b(skip|skipif|xfail|importorskip)\b")


def control_cannot_control(src, fn_name):
    """why the test function `fn_name` of the source `src` cannot stand as a gate's control, or None.  Read, not run."""
    import ast
    try:
        tree = ast.parse(src)
    except SyntaxError as exc:
        return f"is in a file that does not parse ({exc.msg}, line {exc.lineno})"
    fn = next((n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == fn_name), None)
    if fn is None:
        return "is not a test function at the top level of its file"
    for d in fn.decorator_list:
        if _SKIPS.search(ast.unparse(d)):
            return f"is skipped or expected to fail by its mark ({ast.unparse(d)[:60]})"
    for n in tree.body:                                   # the module's own mark, or a skip at import
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "pytestmark" for t in n.targets) and _SKIPS.search(ast.unparse(n.value)):
            return f"is in a module marked {ast.unparse(n.value)[:60]}"
        if isinstance(n, ast.Expr) and isinstance(n.value, ast.Call) and _SKIPS.search(ast.unparse(n.value.func)):
            return f"is in a module that may skip itself at import ({ast.unparse(n.value)[:60]})"
    for n in ast.walk(fn):
        if isinstance(n, ast.Call) and _SKIPS.search(ast.unparse(n.func)):
            return f"may skip itself ({ast.unparse(n)[:60]})"
    sys.path.insert(0, os.path.join(ROOT, "scripts", "checks"))
    try:
        import check_test_vacuity as ctv
    except Exception as exc:
        return f"cannot be read: the vacuity checker is missing or unimportable ({exc})"
    finally:
        sys.path.pop(0)
    asserts = [n for n in ast.walk(fn) if isinstance(n, ast.Assert)]
    calls = {getattr(getattr(n, "func", None), "attr", None) for n in ast.walk(fn) if isinstance(n, ast.Call)}
    if not asserts and not (ctv._OK_CALLS & calls):
        return "asserts nothing"
    if ctv.cannot_fail(fn):
        return "holds no assert that can fail"
    return None


def _control_rows(text):
    """the rows of the register of controls, 'gate -> its control', read line by line"""
    return {f"{g} -> {ref}" for g, ref in re.findall(r'^\s*"([^"]+)"\s*:\s*"([^"]+)"', text, flags=re.M)}


def gate_gate_controls(_anchor=None):
    """GOVERNANCE §15 (amendment 2026-10-03, R58-1 item 3a): every gate has a test that makes it fail, named in
    tests/GATE_CONTROLS.json; the named function must exist.  Review 58 counted 15 of 34 gates named by no test and
    twelve whose checker had no failing-path test at all (R58-2); a gate nobody has seen fail may be inert."""
    p = os.path.join(ROOT, GATE_CONTROLS)
    if not os.path.isfile(p):
        return False, f"{GATE_CONTROLS} missing -- the register of failing-path tests is gone"
    try:
        reg = json.loads(_read(GATE_CONTROLS))
    except Exception as exc:
        return False, f"{GATE_CONTROLS} unreadable: {exc}"
    problems = []
    missing = sorted(g for g in GATES if g not in reg)
    if missing:
        problems.append("gates with no registered failing-path test: " + ", ".join(missing))
    for g, ref in sorted(reg.items()):
        if "::" not in ref:
            problems.append(f"{g}: malformed reference {ref!r}"); continue
        f, fn = ref.split("::", 1)
        fp = os.path.join(ROOT, f)
        if not os.path.isfile(fp):
            problems.append(f"{g}: {f} does not exist"); continue
        src = open(fp, encoding="utf-8", errors="replace").read()
        if not re.search(r"^def %s\(" % re.escape(fn), src, re.M):
            problems.append(f"{g}: {fn} not defined in {f}"); continue
        why = control_cannot_control(src, fn)             # PV16: the control itself is read
        if why:
            problems.append(f"{g}: its control {fn} {why}")
    if problems:
        return False, "; ".join(problems)[:600]
    gone, note = left_the_ledger(GATE_CONTROLS, _control_rows, _read(GATE_CONTROLS), "control", _anchor)
    if gone:
        return False, gone
    grew, by_act = held_tables_growth(_anchor)            # P-820: what a gate excuses by name grows only by a recorded act
    if grew:
        return False, grew
    note += by_act
    return True, (f"ok ({len(reg)} gates with a registered failing-path test, each read: none is kept from running by a mark or a call, "
                  "none is unable to fail)") + note


REVIEW_CORE_UNSEEN = range(82, 101)                      # [2026-12-25] entered under "## Review", which this check did not read; none has the three lines
REVIEW_CORE_FROM = 59                                   # binds the first review written after the rule
REVIEW_CORE_LINES = ("fresh-clone:", "sample seed:", "gate controls:")
REVIEW_CORE_LINES_LATER = (101, ("slow-lane:", "looks:"))   # 2026-12-26 (main's M177): two steps that were kept once (Reviews 93 and 70) and then forgotten


def review_core_missing(text, start=REVIEW_CORE_FROM, lines=REVIEW_CORE_LINES):
    """for the latest review entry numbered `start` or above: which of the three core lines it lacks. [2026-12-25: it read "# Review"
    alone. From Review 82 on (2026-11-14) an entry stands under "## Review <n> (entered ...", so it went on reading Review 81 and said ok
    of nineteen reviews it had not seen. Those are named in REVIEW_CORE_UNSEEN and are not asked now.]"""
    heads = [(int(m.group(1)), m.start()) for m in re.finditer(r"^#{1,2} Review (\d+) (?!\(opened)", text, re.M)]
    if not heads:
        return []
    n, pos = max(heads)
    if lines is REVIEW_CORE_LINES and n >= REVIEW_CORE_LINES_LATER[0]:
        lines = lines + REVIEW_CORE_LINES_LATER[1]
    if n < start or n in REVIEW_CORE_UNSEEN:
        return []
    entry = text[pos:]
    return [l for l in lines if l not in entry]


def gate_review_core():
    """GOVERNANCE §15 (amendment 2026-10-03, R58-1 item 3): from Review 59 every review entry states its three core
    checks -- 'fresh-clone: PASS @ <commit>' (gates and the reproduction belt run in a fresh clone,
    review_tools.fresh_clone), 'sample seed: <anchor>' (the arcs read in full are drawn, not chosen), and
    'gate controls: <n> registered' (every gate has a failing-path test)."""
    if not os.path.isfile(os.path.join(ROOT, REVIEWS)):
        return True, "no review register yet"
    missing = review_core_missing(_read(REVIEWS))
    if missing:
        return False, "the latest review entry lacks its core lines: " + ", ".join(missing)
    return True, "ok (Reviews %d to %d were entered without the core lines, unseen by this check)" % (REVIEW_CORE_UNSEEN[0], REVIEW_CORE_UNSEEN[-1])


def gate_documents_read():
    """step 7 of the review's protocol, by the author's ruling of 2026-12-25 (P-885): all documents are read, room by room, for Review 100 and
    for every tenth review after it, and from Review 101 each review names every declared debt older than two reviews. That review
    is not entered without it (R102-7; scripts/review/documents.py, which says what the check cannot see)"""
    import importlib.util
    spec = importlib.util.spec_from_file_location("documents_for_gate", os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "review", "documents.py"))       # read at ROOT
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    gone = m.missing(ROOT)
    if gone:
        return False, "a room of the documents names what is not there: " + ", ".join(gone[:6])
    found = m.problems(ROOT)
    if found:
        return False, "; ".join(found[:5]) + (" (+%d)" % (len(found) - 5) if len(found) > 5 else "")
    path = os.path.join(ROOT, m.READINGS)
    if m.reading_problems(_read(m.READINGS) if os.path.isfile(path) else "", m.FROM):
        return True, "OWED: the documents read for Review %d; Review %d is not entered without it" % (m.FROM, m.FROM + 1)
    return True, "the documents are read when it is due"



# --- B1464 (R55-9): the pretense phrases, on a ratchet ------------------------------------------------------------
# PROVENANCE §0: all verification is internal. The strong phrases that would say otherwise are banned from living pages;
# "independently verified" is this project's cross-seat language and is grounded by §0, so it is not in the list.
PRETENSE_PHRASES = ("externally verified", "peer-reviewed", "peer reviewed", "third-party verif", "third party verif",
                    "confirmed by experts", "verified by an external", "an external reviewer", "an external audit",
                    "by an external audit")                                 # claimed verification by an outsider; a reader is not a verifier
PRETENSE_NEGATION = ("nothing here is", "nothing is", " not ", " no ", "never", "without", "has not", "have not", "is not", "are not")
PRETENSE_EXEMPT = ("docs/ERROR_LEDGER.md", "docs/RELAY_LEDGER.md", "docs/HARVEST_LEDGER.md", "docs/SEAL_LEDGER.md",
                   "docs/RETRACTED_PHRASES.md", "docs/EARLY_RECORD_INDEX.md", "PROVENANCE.md", "docs/CAMPAIGN_STATUS.md",
                   "CHANGELOG.md", "PROGRESS_LOG.md", "docs/PRACTICES.md")   # ledgers, dated history, and the register that names the rule
PRETENSE_BASELINE = 0                                                   # measured 2026-10-03 after B1464's two fixes


def pretense_hits(root=None):
    import glob
    root = str(root or ROOT); hits = []
    files = sorted(glob.glob(os.path.join(root, "docs", "*.md")) + glob.glob(os.path.join(root, "*.md")))
    for f in files:
        rel = os.path.relpath(f, root)
        if rel in PRETENSE_EXEMPT: continue
        low = open(f, errors="replace").read().lower()
        for p in PRETENSE_PHRASES:
            n = 0
            for m in re.finditer(re.escape(p), low):
                window = low[max(0, m.start() - 48):m.start()]
                if any(neg in window for neg in PRETENSE_NEGATION): continue        # a disclaimer is not a pretense
                n += 1
            if n: hits.append((rel, p, n))
    return hits


def gate_pretense_phrases():
    """R55-9 (B1464): the strong pretense phrases on living pages, held to a frozen baseline that may only shrink
    (Review 55 counted eleven ungrounded "an external reviewer/reader/audit"; two live misnomers fixed in B1464)."""
    hits = pretense_hits(); n = sum(c for _, _, c in hits)
    if n > PRETENSE_BASELINE:
        return False, "%d pretense phrase(s) on living pages (baseline %d): " % (n, PRETENSE_BASELINE) + "; ".join("%s: %s x%d" % h for h in hits[:5])
    return True, "ok (%d on living pages, baseline %d%s)" % (n, PRETENSE_BASELINE, "; lower the baseline" if n < PRETENSE_BASELINE else "")

# --- the goal may be stated; arrival may not (the owner's ruling R1, confirmed to main 2026-11-10; B1878) --------------------
# GOVERNANCE.md § 1, as amended: the programme's only goal is a parameter-free theory of everything.  A goal says what is sought.
# The framing lock's ceiling is unchanged: no page says or implies that a value, or the Standard Model, HAS BEEN derived.  This
# gate reads the living pages for a sentence of arrival, with a negation window ("no value of the Standard Model is derived" is
# the record's own sentence and passes), held to a frozen baseline of old lines that may only shrink.
ARRIVAL_PHRASES = ("the standard model is derived", "the standard model has been derived", "derives the standard model", "derived the standard model",
                   "we derive the standard model", "is a theory of everything", "the theory of everything is", "a theory of everything has been",
                   "all nineteen are derived", "all nineteen derived", "19 of 19 derived", "19 of 19 earned", "nineteen of nineteen",
                   "the values are derived", "the masses are derived", "the couplings are derived")
ARRIVAL_NEGATION = PRETENSE_NEGATION + ("none", "nothing", "0 of 19", "neither", "nor ", "cannot", "would", "whether", "if ", "until", "goal", "aim", "seek", "sought", "to be ")
# The list above is the rule as first written (B1878) and is kept for the record.  The advisor seat's fourth re-audit planted
# "We claim that the Standard Model is derived." and it passed: the excusing words were matched as PIECES of words, and "claim"
# contains "aim" ("minor" contains "nor", "nonetheless" contains "none").  From B1880 the excusing words are whole words, and they
# excuse only inside the sentence that carries the phrase (its case r3: "Nothing stands in the way now. The Standard Model is
# derived." passed on the word of the sentence before).
# Joined with the advisor seat's own mend of the same day (its patches_for_main/ @ 7726eeed, read after main's was pushed).  The
# two differed in one place each: the seat's lets a word of aim run on ("seeking", "aiming", "goals"), which main's refused in an
# honest sentence; main's lets any "...n't" excuse ("doesn't say that ..."), which the seat's refused.  Both hold now: the words
# of denial and condition are whole words, the words of aim are matched from their start and may run on.
_ARRIVAL_NEG_RE = re.compile(r"(?<![a-z0-9])(?:(?:not|no|never|without|none|nothing|neither|nor|cannot|whether|if|until|unless|sought|0 of 19|to be)(?![a-z0-9])"
                             r"|(?:aim|goal|seek|would)[a-z']*)|n't(?![a-z0-9])")
_ARRIVAL_SENTENCE_END = re.compile(r"[.!?](?=[\s\"'*_)\]])|\n\s*\n|\n\s*(?:[-*+>]|\d+[.)])\s|\n\s*#+\s|\|")
# Built 2026-11-12 (WP-0.7, series 5), set aside with it, on main 2026-12-26 (P-812): a sentence of arrival is read as a reader reads it.  Review 79's two readers planted nine sentences, and
# all nine passed (R79-SM-44, R79-SM-45, row 25 of main's table).  Four things let them through, each kept above as it stood:
#   - a phrase was looked for as one run of characters on one line: "the Standard Model is now derived" and "the Standard Model"
#     with "is derived" on the next line were not found;
#   - a word of denial anywhere in the phrase's sentence excused it: "Without a single free parameter, the Standard Model is
#     derived." passed on "without", "There is no doubt: all nineteen are derived." on "no";
#   - a word of aim was matched from its start and could run on: "aimless" excused;
#   - the sentence's own part was cut to its last 160 characters before it was read, and the cut could make "claim" into "aim".
# The rule, as main settled it (its M10 and M11, each the stricter option):
#   - a word of DENIAL excuses a phrase only in the clause that carries the phrase, and only when it stands before the phrase
#     or inside it.  A clause ends at a comma, a semicolon, a colon, a bracket or a dash.  A clause that begins with "that" is
#     read with the clause before it ("Among its goals: that the values are derived.");
#   - a word of CONDITION excuses across its sentence;
#   - whole words only, and nothing cut: the words of aim are the whole forms below, and the sentence's own part is read whole.
# A word of AIM is read as a word of denial is, in its own clause and before the phrase.  Main's two messages name denial and
# condition and not aim; this is the stricter of the two readings, taken by the session that built it, and main's to change.
# What this reader cannot see, said here: it reads a form of English.  With no comma the first of the nine still passes
# ("Without a single free parameter the Standard Model is derived."), and so does a denial about something else that stands in
# the phrase's own clause.  A sentence of arrival in other words than the listed phrases is not looked for, as before.
_ARRIVAL_JOIN = r"[*_`]*(?:[ \t]+|[ \t]*\n[ \t>]*)[*_`]*"      # between two words: white space, or ONE line break (a quotation's mark with it), and marks of emphasis
_ARRIVAL_WORD = r"[a-z0-9][a-z0-9'\u2019-]*"
ARRIVAL_WORDS_INSIDE = 2                                       # at most this many words may stand between two words of a phrase
_ARRIVAL_CLAUSE_END = re.compile(r"[,;:()]|\s-+\s|[\u2013\u2014]")
_ARRIVAL_DENIAL = re.compile(r"(?<![a-z0-9])(?:not|no|never|without|none|nothing|neither|nor|cannot|0 of 19|to be)(?![a-z0-9])|(?<=[a-z])n['\u2019]t(?![a-z0-9])")
_ARRIVAL_AIM = re.compile(r"(?<![a-z0-9])(?:aim|aims|aimed|aiming|goal|goals|seek|seeks|seeking|sought)(?![a-z0-9])")
_ARRIVAL_CONDITION = re.compile(r"(?<![a-z0-9])(?:whether|if|until|unless|would)(?![a-z0-9])")
_ARRIVAL_THAT = re.compile(r"[\s\"'\u201c\u201d\u2018\u2019*_`]*that(?![a-z0-9])")


def _arrival_pattern(phrase, inside):
    """the phrase with any white space or one line break between its words, and at most `inside` other words at each joint"""
    gap = r"(?:%s%s){0,%d}" % (_ARRIVAL_JOIN, _ARRIVAL_WORD, inside)
    return re.compile((gap + _ARRIVAL_JOIN).join(re.escape(w) for w in phrase.split(" ")))


def _arrival_flat(text):
    return re.sub(r"\s+", " ", text)


def arrival_excuse(before, phrase, after=""):
    """(the word that excuses, its kind) for a phrase of arrival, or None.  `before` and `after` are the parts of the phrase's own
    sentence on either side of it, each whole; `phrase` is the phrase as it stands, with any word that stands inside it."""
    before, phrase, after = (_arrival_flat(t.lower()) for t in (before, phrase, after))
    m = _ARRIVAL_CONDITION.search(before + " " + phrase + " " + after)
    if m: return m.group(0), "condition"
    parts = []; at = 0
    for c in _ARRIVAL_CLAUSE_END.finditer(before):
        parts.append(before[at:c.start()]); at = c.end()
    own = before[at:]
    while parts and _ARRIVAL_THAT.match(own):          # "Among its goals: that the values are derived."
        own = parts.pop() + " " + own
    for rx, kind in ((_ARRIVAL_DENIAL, "denial"), (_ARRIVAL_AIM, "aim")):
        m = rx.search(own + " " + phrase)
        if m: return m.group(0), kind
    return None


def _arrival_unquoted(low):
    """the text with the marks of a quotation blanked on every line of it but the first, at the same length: a new line of a quotation is no end of a sentence, a
    blank line or a list inside it is one (R102-4, 2026-12-26: an honest denial that ran over two quoted lines was refused)"""
    out, inside = [], False
    for line in low.split("\n"):
        m = re.match(r"[ \t]*>[ \t>]*", line)
        out.append(line if not (m and inside) else " " * m.end() + line[m.end():]); inside = bool(m)
    return "\n".join(out)


def arrival_places(low, phrases=None, inside=None):
    """every place a phrase of arrival stands in the lower-cased text `low`: (start, end, the phrase, the words inside it, the
    sentence's part before it, the phrase as it stands, the sentence's part after it).  A place that two phrases fit is given
    once, to the phrase that fits it with the fewest words inside."""
    phrases = ARRIVAL_PHRASES if phrases is None else phrases
    inside = ARRIVAL_WORDS_INSIDE if inside is None else inside
    low = _arrival_unquoted(low); marks = list(_ARRIVAL_SENTENCE_END.finditer(low))
    ends = [0] + [e.end() for e in marks]; starts = [e.start() for e in marks] + [len(low)]
    taken = []; out = []
    for n in range(inside + 1):
        for p in phrases:
            for m in _arrival_pattern(p, n).finditer(low):
                s, e = m.span()
                if any(s < b and a < e for a, b in taken): continue
                taken.append((s, e))
                extra = len(re.findall(_ARRIVAL_WORD, re.sub(r"[*_`]", "", low[s:e]))) - len(re.findall(_ARRIVAL_WORD, p))
                out.append((s, e, p, extra, low[ends[bisect.bisect_right(ends, s) - 1]:s], low[s:e], low[e:starts[bisect.bisect_left(starts, e)]]))
    return sorted(out)


ARRIVAL_EXEMPT = PRETENSE_EXEMPT + ("GOVERNANCE.md", "docs/README_HISTORY.md", "docs/MAIN_GOAL_HISTORY.md", "docs/POINT_REGISTER.md", "docs/LEAD_REGISTER.md", "docs/OPEN_LEADS.md",
                                    "docs/LOOK_LEDGER.md", "docs/FAILURE_ATLAS.md")      # the page that states the rule; dated history; registers that quote what was said
ARRIVAL_BASELINE = 3      # frozen at B1878 (2026-11-11), may only shrink: a plan of 2026-07-24 ("the program derived the Standard Model's
                          # grammar"), a dated state page ("derives the Standard Model's gauge skeleton ... and derives none of its numbers"),
                          # and the owner's question of 2026-08-09, quoted ("... that our program is a theory of everything ...")
# From B1880 the old lines are frozen by KEY, not by count (a count lets one old line be traded for a new sentence), and the reach
# is every tracked page under docs/ at any depth and every tracked .tex or .md under papers/ (the seat's r5 and r6: the papers are
# where a sentence of arrival would do most harm, and they were not read).  ARRIVAL_FROZEN is filled by measurement at the rule's
# commit; a key in it that no longer matches anything is reported, so the list can only be shortened.
ARRIVAL_REACH = (("", ".md", False), ("docs", ".md", True), ("papers", ".md", True), ("papers", ".tex", True))     # (folder, suffix, any depth)
ARRIVAL_OUT_OF_REACH = tuple("docs/archive/%s/" % d for d in ("legacy", "story", "paths", "speculations", "philosophy"))   # 2026-11-13: the historical folders moved under docs/archive/ (docs/REORGANIZATIONS.md, its third entry): they were not read before it
ARRIVAL_FROZEN = frozenset(("704ca4704908",      # docs/CLOSURE_MASTERPLAN.md, a plan of 2026-07-24: "the program derived the Standard Model's *grammar*"
                            "86b7eaa2768f",      # docs/THE_STATE_2026-09-06.md, a dated state page: "derives the Standard Model's gauge skeleton ... and derives none of"
                            "518c8ca26d3b"))     # docs/WHAT_WOULD_COUNT.md, the owner's question of 2026-08-09, quoted


def _arrival_files(root):
    """the pages the rule reads under `root`: tracked files where `root` is a git checkout (a gate is a function of the commit, and an
    untracked draft is not a page), every file on disk where it is not (a test's small tree)"""
    r = subprocess.run(["git", "-C", root, "ls-files"], capture_output=True, text=True, timeout=120) if os.path.isdir(os.path.join(root, ".git")) or os.path.isfile(os.path.join(root, ".git")) else None
    if r is not None and r.returncode == 0:
        names = [f for f in r.stdout.split("\n") if f]
    elif r is not None:                                                     # P-812: it walked the disk in their place, and read drafts for pages
        raise OSError("cannot verify: git does not list the tracked files here (%s)" % r.stderr.strip()[:80])
    else:
        names = [os.path.relpath(os.path.join(d, f), root) for d, _, fs in os.walk(root) for f in fs]
    out = []
    for rel in sorted(names):
        rel = rel.replace(os.sep, "/")
        if rel.startswith(ARRIVAL_OUT_OF_REACH): continue
        for folder, suffix, deep in ARRIVAL_REACH:
            if not rel.endswith(suffix): continue
            head = os.path.dirname(rel)
            if (head == folder) or (deep and folder and head.startswith(folder + "/")):
                out.append(rel); break
    return out


def arrival_sentences(root=None):
    """every sentence of arrival on a page the rule reads that no word of its own sentence excuses: (key, page, phrase, sentence)"""
    root = str(root or ROOT); out = []
    for rel in _arrival_files(root):
        if rel in ARRIVAL_EXEMPT: continue
        try:
            low = open(os.path.join(root, rel), errors="replace").read().lower()
        except FileNotFoundError:
            continue                                                        # taken away and not committed yet
        except OSError as why:
            raise OSError("cannot verify: the page %s cannot be read (%s)" % (rel, type(why).__name__))      # P-812: it was passed over
        # until 2026-12-26: `for m in re.finditer(re.escape(p), low)`, and `if _ARRIVAL_NEG_RE.search(" " + own[-160:] + " "): continue`
        for start, end, p, extra, whole_before, as_it_stands, whole_after in arrival_places(low):
            if arrival_excuse(whole_before, as_it_stands, whole_after): continue      # a denial or an aim in its own clause, or a condition in its sentence
            # the key is made as it was made before series 5, so that a line frozen by key keeps its key: from the 160 characters
            # before the phrase and what follows it to the sentence's end.  A phrase with a word inside it is keyed as it stands.
            before = low[max(0, start - 400):start]
            ends = [e.end() for e in _ARRIVAL_SENTENCE_END.finditer(before)]
            own = re.sub(r"\s+", " ", before[ends[-1]:] if ends else before[-64:])
            after = low[end:end + 200]
            stop = _ARRIVAL_SENTENCE_END.search(after)
            sentence = (own[-160:] + (p if not extra else _arrival_flat(as_it_stands)) + re.sub(r"\s+", " ", after[:stop.start()] if stop else after[:64])).strip()
            key = hashlib.sha256(("%s|%s|%s" % (rel, p, sentence)).encode("utf-8")).hexdigest()[:12]
            out.append((key, rel, p, sentence))
    return out


def arrival_hits(root=None):
    """(page, phrase, count) for the sentences of arrival that are not frozen by key"""
    c = collections.Counter((rel, p) for key, rel, p, _ in arrival_sentences(root) if key not in ARRIVAL_FROZEN)
    return [(rel, p, n) for (rel, p), n in sorted(c.items())]


def gate_arrival_phrases(_root=None, _baseline=None):
    """The aim may be stated and arrival may not (GOVERNANCE.md § 1 and § 2 as amended at the owner's ruling).  `_baseline` is a
    test's own allowance of unfrozen sentences; on main it is 0, the old lines being frozen by key."""
    base = 0 if _baseline is None else _baseline
    try: sents = arrival_sentences(_root)
    except OSError as why: return False, str(why)
    hits = arrival_hits(_root); n = sum(c for _, _, c in hits)
    if n > base:
        return False, "%d sentence(s) of arrival on the pages read (allowed %d): " % (n, base) + "; ".join("%s: %s x%d" % h for h in hits[:5])
    present = {k for k, *_ in sents}
    gone = len(ARRIVAL_FROZEN - present) if _root is None else 0
    return True, "ok (0 new on the pages read; %d old line(s) frozen by key%s)" % (len(ARRIVAL_FROZEN & present) if _root is None else 0, "; %d frozen key(s) match nothing now: shorten the list" % gone if gone else "")


# --- gate: a negative about one member may not call it "the object" (the owner's rule, 2026-10-04) ------------------
# Held BY NAME since 2026-12-27, each by its arc's folder.  As a count of eight they let a ninth in when one of the eight was reworded in the same commit (the seat's PV23).
MEMBER_SCOPE_AS_FOUND = frozenset()       # frozen 2026-10-04 (B1476's landing) at eight -- may only shrink; empty since 2026-12-29, every one named its member (P-589)
_MS_WIDE = re.compile(r"\b(family|commensurability class|every member|112|siblings?|all members|members of|the thirteen|m003|t12835|t12839|s958|v2873)\b", re.I)
_MS_OBJ = re.compile(r"(the object (cannot|can not|does not|has no|carries no|makes no|supplies no|never|is not|has none)|impossible on the object|not in the (amphichiral )?object|the object'?s own (impossib|cannot|lacks)|nothing in the object|no [a-z\- ]{0,40} (in|on|of) the object)", re.I)


def member_scope_hits(reader=None):
    """NEGATIVE verdict lines that say 'the object cannot' (or kin) without naming the family or a member: (the arc's folder, phrase)."""
    reader = reader or (lambda rel: _read(rel))
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, "frontier", "B*", "arc_verdict.json"))):
        try:
            d = json.loads(reader(os.path.relpath(p, ROOT)))
        except Exception:
            continue
        if d.get("verdict") != "NEGATIVE":
            continue
        claim = str(d.get("claim_one_line", ""))
        m = _MS_OBJ.search(claim)
        if m and not _MS_WIDE.search(claim):
            out.append((os.path.basename(os.path.dirname(p)), m.group(0)[:50]))
    return out


def gate_member_scope(reader=None):
    """The owner's rule (2026-10-04, GENESIS v1.11): the object is the family; a negative computed on one member says the
    member's name, not "the object". The old verdict lines are held by name and may only become fewer; a NEGATIVE arc that
    is not one of them and writes 'the object cannot' without naming the family fails."""
    hits = member_scope_hits(reader)
    new = [h for h in hits if h[0] not in MEMBER_SCOPE_AS_FOUND]
    if new:
        return False, "%d NEGATIVE verdict line(s) say 'the object' for one member's result, and are not among the %d held by name: " % (len(new), len(MEMBER_SCOPE_AS_FOUND)) + "; ".join("%s: %s" % h for h in new[:5])
    return True, "ok (%d on the record, each held as found%s)" % (len(hits), "; the table names %d: shorten it" % len(MEMBER_SCOPE_AS_FOUND) if len(hits) < len(MEMBER_SCOPE_AS_FOUND) else "")

# ---------------------------------------------------------------------------------------------------------------------------
# A VERDICT LINE THAT CLAIMS A SELECTION NAMES ITS FAMILY (2026-11-12; main's card C13, item 5; WORKING_RULES, the rule
# "BEFORE A SELECTION OR A HAND IS CLAIMED", step 3, after B1204 and B1905).  A selection is claimed only by a criterion that
# can fail, and the page says which of the two families that have ever forced anything here it belongs to: a finite
# classification with a test of membership, or a consistency condition that a candidate can violate.
#
# What is a claim (the building session's reading of main's words, which are main's to change): a word of selection
# ("selects", "picks", "singles out", "is forced", "forces") in a clause of the verdict line, with no word of denial or of
# condition before it IN ITS OWN CLAUSE, and a value or a member as its object: a number, an equation, a code in backticks,
# or a word that names one of several ("one", "unique", "exactly", "only", "the root", "the hand", ...).  A clause ends at a
# full stop, a semicolon, a colon, a dash between spaces, or a bracket.  An arc number in brackets is a citation and is no
# value.  The family is read on the arc's page: one of the two phrases "finite classification" and "consistency condition".
#
# THE GATE READS ARCS FROM B1905 ON, the arc with which the rule came in.  Measured on 2026-11-12 over every older verdict line:
# 115 read as claims by this reading and 1 of their pages names a family.  Most are deductions ("m^2+4 = k^2 forces m = 0")
# that the rule is not about, and none was written under it.  They are not read, and their count is printed, so that a
# change in the reading shows.
SELECTION_FAMILY_FROM = 1905
_SEL_VERB = re.compile(r"\b(selects|selected|select|picks|picked|singles out|singled out|single out|is forced|are forced|was forced|forced to be|forces)\b", re.I)
_SEL_CLAUSE_END = re.compile(r"(?:[.;:!?](?:\s|$)|\s--\s|\s—\s|\s–\s|\(|\)|\[|\])")
_SEL_DENY = re.compile(r"\b(no|not|never|cannot|nothing|none|neither|nor|without|fails? to|whether|if|would|could|might|unless)\b|\b\w+n't\b", re.I)
_SEL_OBJECT = re.compile(r"\d|=|`|\b(one|a single|the single|unique|uniquely|exactly|only|the value|a value|the member|a member|the root|the hand|"
                         r"the orientation|the sign|the level|the lift|the branch|the thread|the state|m00\d)\b", re.I)
_SEL_CITATION = re.compile(r"\(?\b(?:B|P-|E|R|L|T|X|W)\d+[a-z]?\b\)?|\b0 of 19\b")
SELECTION_FAMILIES = re.compile(r"finite classification|consistency condition", re.I)
# Held by name (2026-11-14, the builder's reading, for main to check; built again on main's a0bfa2ff4): an arc from B1905
# on whose page names its family and its condition in other words than the two above. Each is held only while the page
# keeps the words given, so a page that loses them is reported again.
SELECTION_FAMILY_NAMED_OTHERWISE = {
    "B1927": ("There are two\n  conventions: the maximal embedded horoball (L_max) and the horocycle of length 2 (L_2).",
              "Requiring the end to be real-analytic in τ, as every other part of the frame is,\n  selects the horocycle of length 2."),
}


def selection_claims_in(line):
    """the clauses of a verdict line that claim a selection with a value or a member as its object"""
    out = []
    for m in _SEL_VERB.finditer(line):
        start = 0
        for e in _SEL_CLAUSE_END.finditer(line, 0, m.start()):
            start = e.end()
        nxt = _SEL_CLAUSE_END.search(line, m.end())
        end = nxt.start() if nxt else len(line)
        before, after = line[start:m.start()], line[m.end():end]
        if _SEL_DENY.search(before):
            continue
        if not _SEL_OBJECT.search(_SEL_CITATION.sub(" ", before + " " + after)):
            continue
        out.append(" ".join(line[start:end].split()))
    return out


def selection_family_hits(reader=None, first=None):
    """(arc id, the clause) for each arc from `first` on whose verdict line claims a selection and whose page names neither
    family; and the count of older arcs that the same reading would report."""
    reader = reader or (lambda rel: _read(rel))
    first = SELECTION_FAMILY_FROM if first is None else first
    hits, older = [], 0
    for p in sorted(glob.glob(os.path.join(ROOT, "frontier", "B*", "arc_verdict.json"))):
        rel = os.path.relpath(p, ROOT)
        try:
            d = json.loads(reader(rel))
        except Exception:
            continue
        aid = str(d.get("id") or os.path.basename(os.path.dirname(p)).split("_")[0])
        num = int(re.sub(r"\D", "", aid) or 0)
        claims = selection_claims_in(str(d.get("claim_one_line", "")))
        if not claims:
            continue
        try:
            page = reader(os.path.join(os.path.dirname(rel), "FINDINGS.md"))
        except Exception:
            page = ""
        if SELECTION_FAMILIES.search(page or ""):
            continue
        if aid in SELECTION_FAMILY_NAMED_OTHERWISE and all(w in (page or "") for w in SELECTION_FAMILY_NAMED_OTHERWISE[aid]):
            continue
        if num < first:
            older += 1
        else:
            hits.append((aid, claims[0][:120]))
    return hits, older


SELECTION_FAMILY_OLDER = "frontier/B1905_selection_and_chirality_across_the_record/verification/older_verdict_lines_classified.json"
SELECTION_CLASSES = ("deduction", "no claim", "family named", "neither")


def older_selection_lines(reader=None):
    """2026-11-13 (main's M23, item 5; C13's follow-ups, patch 3): every verdict line before SELECTION_FAMILY_FROM that the
    reading reports as a claim is held by name with its class, classified once with its clauses (SELECTION_FAMILY_OLDER).
    Returns (problems, the count by class): an older line read as a claim and not in the table, a row whose line no longer
    reads so or reads other clauses, a class not of the four, a row of a family named whose words are not on its page."""
    import collections as _c
    reader = reader or (lambda rel: _read(rel))
    try:
        table = {r["arc"]: r for r in json.loads(reader(SELECTION_FAMILY_OLDER))["rows"]}
    except Exception:
        return ["the table of older verdict lines cannot be read: " + SELECTION_FAMILY_OLDER], {}
    seen, bad = set(), []
    for p in sorted(glob.glob(os.path.join(ROOT, "frontier", "B*", "arc_verdict.json"))):
        rel = os.path.relpath(p, ROOT)
        try:
            d = json.loads(reader(rel))
        except Exception:
            continue
        aid = str(d.get("id") or os.path.basename(os.path.dirname(p)).split("_")[0])
        if int(re.sub(r"\D", "", aid) or 0) >= SELECTION_FAMILY_FROM:
            continue
        claims = selection_claims_in(str(d.get("claim_one_line", "")))
        if not claims:
            if aid in table:
                bad.append("%s: classified, and its verdict line no longer reads as a claim" % aid)
            continue
        seen.add(aid)
        r = table.get(aid)
        if r is None:
            bad.append("%s: an older verdict line read as a claim and not classified" % aid)
        elif r.get("clauses") != claims:
            bad.append("%s: its verdict line reads other clauses than the table holds" % aid)
        elif r.get("class") not in SELECTION_CLASSES:
            bad.append("%s: the class %r is not one of %s" % (aid, r.get("class"), ", ".join(SELECTION_CLASSES)))
        elif r["class"] == "family named":
            try:
                page = " ".join(reader(os.path.join(os.path.dirname(rel), "FINDINGS.md")).replace("**", "").split())
            except Exception:
                page = ""
            if not r.get("on the page") or r["on the page"] not in page:
                bad.append("%s: the words the table gives for its family are not on its page" % aid)
    bad += ["%s: in the table and not an older arc whose line reads as a claim" % a for a in sorted(set(table) - seen)
            if not any(x.startswith(a + ":") for x in bad)]
    return bad, dict(_c.Counter(r.get("class") for a, r in table.items() if a in seen))


def gate_selection_family(reader=None):
    """WORKING_RULES, the rule of 2026-11-12, step 3: an arc from B1905 on whose verdict line claims a selection, with a value
    or a member as its object, names on its page which of the two families its criterion belongs to (B1204)."""
    hits, older = selection_family_hits(reader)
    held, by_class = older_selection_lines() if reader is None else ([], {})
    if held:
        return False, ("%d older verdict line(s) not held by name with their class (%s): " % (len(held), SELECTION_FAMILY_OLDER)) + "; ".join(held[:5])
    if hits:
        return False, ("%d verdict line(s) from B%d on claim a selection and the page names neither family (a finite classification with a test "
                       "of membership, or a consistency condition): " % (len(hits), SELECTION_FAMILY_FROM)) + "; ".join("%s: %s" % h for h in hits[:5])
    if not by_class:
        return True, "ok (verdict lines from B%d on read; %d older line(s) that the same reading reports are not read)" % (SELECTION_FAMILY_FROM, older)
    return True, "ok (verdict lines from B%d on read; %d older line(s) that the same reading reports, and %d older line(s) read as claims held by name with their class: %s)" % (
        SELECTION_FAMILY_FROM, older, sum(by_class.values()), ", ".join("%d %s" % (n, c) for c, n in sorted(by_class.items())))


# ---------------------------------------------------------------------------------------------------------------------------
# THE PUBLIC FACE SPEAKS NO INNER LANGUAGE (2026-11-13; main's card C14, at the owner's point of 2026-11-12 entered by main in
# plain words).  The pages a reader outside the project opens use none of the record's inner words: `owner`, `main` as a
# person, `cc`, `seat`, `lane`, `relay`, `ruling` or `ruled`, `card`, a session's name.  The working record (the logs, the
# register, the seats' pages, the arcs) keeps its words, and the verdict ledger and the spine are labelled working indices.
#
# THE LIST OF THE PUBLIC FACE is the builder's reading of main's M20 and is main's to change: the README, the main goal, the
# knowledge index, the pages the README's "start here" sends a newcomer to that are not the working record, the two front
# pages of the plan, the generated views a newcomer is sent to, the workdesk's README, and of `papers/` the paper itself and
# the README of its verification package (which of `papers/` is the public face is asked of main on the card).
#
# HELD BY PAGE AND BY WORD, AS FOUND ON 2026-11-13, and a count may only fall: so the gate lands green and each later patch
# of the series lowers a page to zero.  A word that is new on a page fails even if another word left it in the same commit.
# "Main" is a word of English: it is not counted in the phrases of _PF_MAIN_PLAIN.  Nor is `card` as the atlas query's subcommand.
# TERMINOLOGY.md left this list on 2026-11-13 (main's M29, at the builder's proposal): it is the working record's glossary, kept
# byte for byte where it stands, and the public face's glossary is docs/THE_TERMS_IN_SHORT.md, held by its own lock.
PUBLIC_FACE = ("README.md", "docs/MAIN_GOAL.md", "knowledge/INDEX.md", "docs/THE_PROGRAMME_SO_FAR.md",
               "GENESIS.md", "ROADMAP.md", "docs/MASTERPLAN.md",
               "docs/views/COVERAGE.md", "docs/views/LEDGER_OF_WALLS.md", "docs/workdesk/README.md",
               "papers/P3_THE_PAPER/main.tex", "papers/P3_THE_PAPER/verification_package/README.md")
# labelled as working indices where the README points to them, and not read here.  The verdict ledger and the spine by main's
# word (M20); the context recovery, the closed doors and the reviewer's view since C14's fourth patch, by the same reason: each
# quotes the record's own lines (register rows, kill records, verdict lines, log entries) word for word, and their inner
# words are in those quotations, not in their generator's text.
WORKING_INDICES = ("docs/views/VERDICT_LEDGER.md", "docs/views/THE_SPINE.md", "docs/views/CONTEXT_RECOVERY.md", "docs/views/CLOSED_DOORS.md",
                   "docs/views/REVIEWER.md")
_PF_WORD = re.compile(r"(?<![\w-])(owner's|owners|owner|main's|main|cc\d*|seats|seat's|seat|lanes|lane's|lane|relays|relayed|relay|rulings|ruling|ruled|"
                      r"cards|card|agy-[\w]+|agy|codex|cld-[\w-]+)(?![\w-])", re.I)
_PF_MAIN_PLAIN = re.compile(r"\bmain(?=[ _](?:goal|result|results|theorem|text|point|body|question|idea|claim|line of argument)\b)", re.I)
_PF_COMMAND = re.compile(r"(?<=query\.py )card\b")             # the atlas query's subcommand is a command, not the word
_PF_FILENAME = re.compile(r"\bmain(?=\.(?:tex|py|md|json)\b)")   # a file named main (main.tex) is a name, not the word (C14, patch 10)
PUBLIC_FACE_FROZEN = ("papers/P3_THE_PAPER/main.tex", "papers/P3_THE_PAPER/verification_package/README.md")   # frozen: errata only
PUBLIC_FACE_ERRATA = "papers/P3_THE_PAPER/ERRATA.md"


def public_face_words(text):
    """the inner words of a text, counted by word (in lower case; a possessive or plural counted as its word)"""
    import collections as _c
    plain = {m.start() for m in _PF_MAIN_PLAIN.finditer(text)} | {m.start() for m in _PF_COMMAND.finditer(text)} | \
            {m.start() for m in _PF_FILENAME.finditer(text)}
    out = _c.Counter()
    for m in _PF_WORD.finditer(text):
        if m.start() in plain:
            continue
        w = m.group(1).lower()
        w = {"owner's": "owner", "owners": "owner", "main's": "main", "seats": "seat", "seat's": "seat", "lanes": "lane", "lane's": "lane",
             "relays": "relay", "relayed": "relay", "rulings": "ruling", "cards": "card"}.get(w, w)
        w = "cc" if re.fullmatch(r"cc\d*", w) else ("a session's name" if w.startswith(("agy", "codex", "cld-")) else w)
        out[w] += 1
    return out



def working_index_own_words():
    """C14, patch 9 (main's M25, answer 4): the inner words each working index's generator writes itself. Each view is
    built again with every quotation of the record emptied (the generators' `quoted`), and what is left is counted."""
    import importlib.util as _u
    out = {}
    sys.dont_write_bytecode, was = True, sys.dont_write_bytecode
    try:
        spec = _u.spec_from_file_location("views_generate_for_the_public_face", os.path.join(ROOT, "scripts", "views", "generate.py"))
        gen = _u.module_from_spec(spec); spec.loader.exec_module(gen)
        gen.quoted = lambda s: "\u201c\u201d"
        arcs, kills = gen.collect()
        out["docs/views/VERDICT_LEDGER.md"] = gen.view_claims(arcs)
        out["docs/views/CLOSED_DOORS.md"] = gen.view_closed_doors(arcs, kills)
        out["docs/views/REVIEWER.md"] = gen.view_reviewer(arcs, kills)
        out["docs/views/CONTEXT_RECOVERY.md"] = gen.view_context_recovery(arcs, kills)
        spec = _u.spec_from_file_location("views_spine_for_the_public_face", os.path.join(ROOT, "scripts", "views", "spine.py"))
        sp = _u.module_from_spec(spec); spec.loader.exec_module(sp)
        sp.quoted = lambda s: "\u201c\u201d"
        out["docs/views/THE_SPINE.md"] = sp.main(write=False)
    finally:
        sys.dont_write_bytecode = was
    return {p: dict(public_face_words(t)) for p, t in out.items()}



def public_face_unentered(reader=None):
    """C14, patch 10 (main's M25, answer 5): the paper is frozen after its ninth draft, so its inner words are entered as
    errata and not rewritten. Each line of a frozen page that carries an inner word must have its row in the errata: the
    file, the line's number, and words as printed that stand in that line. Returns what is not entered."""
    reader = reader or (lambda rel: _read(rel))
    rows = []
    for l in reader(PUBLIC_FACE_ERRATA).split("\n"):
        c = [x.strip() for x in l.strip().strip("|").split(" | ")]
        if len(c) == 4 and c[0].startswith("`") and c[1].isdigit():
            rows.append((c[0].strip("`"), int(c[1]), c[2]))
    missing = []
    for rel in PUBLIC_FACE_FROZEN:
        for n, line in enumerate(reader(rel).split("\n"), 1):
            if public_face_words(line) and not any(f == rel and k == n and w in line for f, k, w in rows):
                missing.append("%s, line %d: not entered in %s" % (rel, n, PUBLIC_FACE_ERRATA))
    return missing


def public_face_counts(reader=None, pages=None):
    reader = reader or (lambda rel: _read(rel))
    out = {}
    for rel in (PUBLIC_FACE if pages is None else pages):
        try:
            out[rel] = dict(public_face_words(reader(rel)))
        except Exception:
            out[rel] = None
    return out


def public_face_problems(counts, held=None):
    """the pages and words above what is held, and the pages that are missing"""
    held = PUBLIC_FACE_HELD if held is None else held
    bad = []
    for rel, c in counts.items():
        if c is None:
            bad.append("%s: the page is not there" % rel)
            continue
        for w, n in sorted(c.items()):
            h = held.get(rel, {}).get(w, 0)
            if n > h:
                bad.append("%s: '%s' %d times, held at %d" % (rel, w, n, h))
    return bad


def gate_public_face(reader=None, own_words=None):
    """main's card C14: the public face uses none of the record's inner words.  Held by page and word as found; may only fall.
    2026-11-13 (C14, patch 9; main's M25, answer 4): a working index may quote the record's own words, marked as
    quotations, but what its generator writes itself uses none of them (working_index_own_words)."""
    counts = public_face_counts(reader)
    bad = public_face_problems(counts)
    own = working_index_own_words() if own_words is None else own_words
    bad += public_face_unentered(reader)
    bad += ["%s: its generator writes %r %d times itself" % (rel, w, n) for rel, c in sorted(own.items()) for w, n in sorted(c.items())]
    if bad:
        return False, "%d inner word(s) on the public face above what is held: " % len(bad) + "; ".join(bad[:6])
    total = sum(sum(c.values()) for c in counts.values() if c)
    zero = sum(1 for c in counts.values() if c == {})
    fell = [rel for rel, c in counts.items() if c is not None and sum(c.values()) < sum(PUBLIC_FACE_HELD.get(rel, {}).values())]
    return True, "ok (%d page(s) of the public face read: %d at zero; %d inner word(s) held by page and word as found on 2026-11-13%s; the %d working indices' generators write none themselves)" % (
        len(counts), zero, total, ("; lower the count of " + ", ".join(fell)) if fell else "", len(own))


PUBLIC_FACE_HELD = {      # the counts of 2026-11-13, page by page and word by word; a count may only fall
    # README.md: at zero since C14's second patch, which main landed (2026-11-13)
    # docs/MAIN_GOAL.md: at zero since C14's seventh patch (2026-11-13)
    # knowledge/INDEX.md: at zero since C14's third patch (2026-11-13)
    'docs/THE_PROGRAMME_SO_FAR.md': {'card': 6, 'lane': 7, 'main': 38, 'owner': 26, 'relay': 1, 'ruled': 8, 'ruling': 10, 'seat': 27},
    'GENESIS.md': {"a session's name": 1, 'card': 7, 'lane': 37, 'main': 339, 'owner': 86, 'relay': 15, 'ruled': 27, 'ruling': 39, 'seat': 201},      # lowered 2026-12-26, version 1.71
    'ROADMAP.md': {"a session's name": 1, 'card': 5, 'cc': 3, 'lane': 12, 'main': 35, 'owner': 38, 'relay': 2, 'ruled': 5, 'ruling': 7, 'seat': 44},
    'docs/MASTERPLAN.md': {"a session's name": 1, 'card': 4, 'cc': 5, 'lane': 12, 'main': 37, 'owner': 41, 'relay': 1, 'ruled': 5, 'ruling': 6, 'seat': 44},
    'docs/workdesk/README.md': {'main': 13, 'relay': 3, 'ruling': 1, 'seat': 16},
    'papers/P3_THE_PAPER/main.tex': {'lane': 1, 'owner': 1, 'seat': 2},
    'papers/P3_THE_PAPER/verification_package/README.md': {'main': 1},
}


_SEAT_ID_RE = re.compile(r"^(sm:B\d{4}|sm:W\d{1,3}|xB\d{3}|LP\d{2}|R\d{3}[A-Z]?|memo \d+|B8\d{3})$")   # sm:W<n>: a dossier item (R61-3)


def seat_positive_rests(reader=None):
    """every `rests_on_seat` entry of a main arc's verdict file: (arc id, seat item id, has a VERIFIED row, why)."""
    reader = reader or (lambda rel: _read(rel))
    rows = [l for l in reader("docs/HARVEST_LEDGER.md").split("\n") if l.startswith("| ") and not l.startswith("|---")]
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, "frontier", "B*", "arc_verdict.json"))):
        try:
            d = json.loads(reader(os.path.relpath(p, ROOT)))
        except Exception:
            continue
        for sid in d.get("rests_on_seat", []) or []:
            sid = str(sid)
            if not _SEAT_ID_RE.match(sid):
                out.append((d.get("id", "?"), sid, False, "not a seat item id"))
                continue
            if sid.startswith("sm:W"):
                # a dossier item is rowed by its bare name in the item column of an SM-derivation seat row (R61-3, R62-3)
                w = sid[3:]
                def _is_row(l, w=w):
                    cells = [c.strip() for c in l.split("|")]
                    return len(cells) > 3 and cells[2] == "SM-derivation seat" and re.match(r"^" + re.escape(w) + r"(?![0-9])", cells[3])
                verified = any(_is_row(l) and ("**VERIFIED" in l or "**REPRODUCED" in l) for l in rows)   # REPRODUCED: Review 66, P-125
            else:
                pat = re.compile(r"(?<![A-Za-z0-9:])" + re.escape(sid) + r"(?![0-9])")
                verified = any(pat.search(l) and ("**VERIFIED" in l or "**REPRODUCED" in l) for l in rows)
            out.append((d.get("id", "?"), sid, verified, "ok" if verified else "no VERIFIED row in docs/HARVEST_LEDGER.md"))
    return out


# Review 66 (R65-7, P-124): declaring was manual, and a sealed arc used W59 undeclared (B1656). From this arc on every
# seat id named in a verdict's claim line or scope is declared: in `rests_on_seat` (built on; must be VERIFIED) or in
# `cites_seat` (cited only: credit, a pointer, a comparison, an open question)
SEAT_DECLARED_FROM_ARC = 1685
_SEAT_MENTION_RE = re.compile(r"(?<![A-Za-z0-9:])(sm:B\d{4}|xB\d{3}|LP\d{2}|W\d{1,3})(?![0-9])")


def seat_undeclared(reader=None, start=SEAT_DECLARED_FROM_ARC):
    """(arc id, seat id) for every seat id named in a verdict's claim line or scope but in neither `rests_on_seat` nor
    `cites_seat`, for arcs numbered `start` and above; a bare W<n> is the SM seat's dossier item sm:W<n>"""
    reader = reader or (lambda rel: _read(rel)); out = []
    for p in sorted(glob.glob(os.path.join(ROOT, "frontier", "B*", "arc_verdict.json"))):
        m = re.match(r"B(\d+)_", os.path.basename(os.path.dirname(p)))
        if not m or int(m.group(1)) < start: continue
        try:
            d = json.loads(reader(os.path.relpath(p, ROOT)))
        except Exception:
            continue
        text = (d.get("claim_one_line") or "") + " " + json.dumps(d.get("scope") or {}, ensure_ascii=False)
        declared = {str(x) for x in (d.get("rests_on_seat") or []) + (d.get("cites_seat") or [])}
        for sid in sorted(set(_SEAT_MENTION_RE.findall(text))):
            full = "sm:" + sid if sid.startswith("W") else sid
            if full not in declared and sid not in declared:
                out.append((d.get("id", "?"), full))
    return out


def gate_seat_positive_verified(reader=None):
    """The rule of proper computing for counts (B1487, 2026-10-07): a main arc that BUILDS on another seat's result
    declares it in its verdict file as `rests_on_seat: [...]`, and every such item must have a row in
    docs/HARVEST_LEDGER.md whose disposition is VERIFIED (re-run or re-derived on main). A result read by one seat
    only may be cited; it may not be built on. Declaring is MANUAL; the check is this gate."""
    rests = seat_positive_rests(reader)
    bad = [r for r in rests if not r[2]]
    if bad:
        return False, "%d arc(s) rest on a seat item without a VERIFIED row: " % len(bad) + "; ".join("%s rests on %s (%s)" % (a, s, why) for a, s, _, why in bad[:6])
    und = seat_undeclared(reader)
    if und:
        return False, "%d seat id(s) named in a verdict but declared in neither rests_on_seat nor cites_seat: " % len(und) + "; ".join("%s names %s" % u for u in und[:6])
    return True, "ok (%d declared seat dependencies, all VERIFIED or REPRODUCED on main)" % len(rests)


def gate_arc_data():
    """P-420 phase 0 (the owner's GO, 2026-10-29): the arcs' machine-readable data a generated desk reads must not
    contradict itself. scripts/checks/arc_data.py's defect classes D1-D6 must be empty: a duplicated id (beyond the
    grandfathered), a folder whose number is not its id, a dependency on nothing, on a folder with FINDINGS but no verdict,
    on a non-arc id (a seat id belongs in rests_on_seat or cites_seat), or a one-sided supersession. The resolved cases
    (R1-R5) and the prose-only candidates (D7) are reported, not gated."""
    import importlib.util as _ilu
    sp = _ilu.spec_from_file_location("arc_data", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "checks", "arc_data.py"))
    m = _ilu.module_from_spec(sp); sp.loader.exec_module(m)
    out = m.check(root=ROOT)
    # A verdict file that cannot be read was dropped from the count without a word, and every check after it passed on the files
    # that were left (the advisor seat's planted case PV14: one file cut to invalid JSON, the gate green and its count one lower;
    # its third re-audit, 2026-11-11, planted it on a file nothing depends on).  An unreadable verdict file fails the gate.
    if out.get("unreadable verdict files"):
        return False, "%d verdict file(s) cannot be read as JSON: " % len(out["unreadable verdict files"]) + "; ".join(
            "%s (%s)" % (folder, why) for folder, why in out["unreadable verdict files"][:4])
    bad = {k: v for k, v in out.items() if k[:2] in ("D1", "D2", "D3", "D4", "D5", "D6") and v}
    if bad:
        return False, "; ".join("%s: %s" % (k, (list(v)[:4] if isinstance(v, dict) else v[:4])) for k, v in bad.items())[:600]
    return True, "ok (%d verdict files; D1-D6 empty; %d prose-only candidates reported)" % (out["verdict files"], len(out["D7 relation in prose only (candidates)"]))


# Card C19 (2026-11-13, main's M29; WORKING_RULES' rule of 2026-11-13, the author's instruction after B1918, register row
# P-842): a NEGATIVE verdict is banked only after an independent second computation, which its verdict file names in
# `cites_seat` by the words "second computation"; until then its verdict line says PROVISIONAL. After every wall, the arc's
# page carries a section "What the wall teaches". The rule binds from B1923 on; the arcs before it are not read here.
NEGATIVE_SECOND_FROM_ARC = 1923
_SECOND_COMPUTATION_RE = re.compile(r"second computation", re.I)
# an entry that names the second computation only as not yet made does not count as naming one made
_SECOND_NOT_YET_RE = re.compile(r"\b(owed|assigned|pending|not yet|awaited|awaiting|to come|to be made|outstanding)\b"
                                # Review 82 (agy-exp's F-R82-15): a negation before the words, as in "no second computation"
                                # or "without an independent second computation", names none made
                                r"|\b(no|without|never|lacks?|lacking)\b(\s+[\w-]+){0,3}\s+second computation", re.I)
_PROVISIONAL_RE = re.compile(r"\bPROVISIONAL\b")
_WALL_TEACHES_RE = re.compile(r"^#{1,6}[ \t][^\n]*?what the wall teaches", re.I | re.M)   # a heading that holds the words


def negative_without_second(reader=None, start=NEGATIVE_SECOND_FROM_ARC):
    """(arc id, what is missing) for every NEGATIVE verdict file of an arc numbered `start` or above: no entry of
    `cites_seat` names a second computation made and the verdict line (`claim_one_line`) does not say PROVISIONAL; or the
    arc's FINDINGS.md has no heading "What the wall teaches" (a missing or unreadable page counts as one without it)"""
    reader = reader or (lambda rel: _read(rel)); out = []
    for p in sorted(glob.glob(os.path.join(ROOT, "frontier", "B*", "arc_verdict.json"))):
        m = re.match(r"B(\d+)_", os.path.basename(os.path.dirname(p)))
        if not m or int(m.group(1)) < start:
            continue
        rel = os.path.relpath(p, ROOT)
        try:
            d = json.loads(reader(rel))
        except Exception:
            continue                                      # an unreadable verdict file is the arc-data gate's to refuse
        if d.get("verdict") != "NEGATIVE":
            continue
        arc = d.get("id", "B" + m.group(1))
        made = [str(c) for c in (d.get("cites_seat") or [])
                if _SECOND_COMPUTATION_RE.search(str(c)) and not _SECOND_NOT_YET_RE.search(str(c))]
        if not made and not _PROVISIONAL_RE.search(str(d.get("claim_one_line") or "")):
            out.append((arc, "no second computation named in cites_seat, and the verdict line does not say PROVISIONAL"))
        try:
            page = reader(os.path.join(os.path.dirname(rel), "FINDINGS.md"))
        except Exception:
            page = ""
        if not _WALL_TEACHES_RE.search(page or ""):
            out.append((arc, "its FINDINGS has no section 'What the wall teaches'"))
    return out


def gate_negative_second_computation(reader=None):
    """WORKING_RULES' rule of 2026-11-13 (the author's instruction after B1918; P-842; card C19): from B1923 on, a NEGATIVE
    verdict names an independent second computation in `cites_seat`, or its verdict line says PROVISIONAL; and its arc's
    page carries "What the wall teaches". Whether the second computation is independent is main's to judge; the gate reads
    what is written."""
    bad = negative_without_second(reader)
    if bad:
        return False, "%d NEGATIVE verdict(s) from B%d on break the rule of 2026-11-13: " % (len(bad), NEGATIVE_SECOND_FROM_ARC) + \
            "; ".join("%s: %s" % b for b in bad[:6])
    return True, "ok (every NEGATIVE verdict from B%d on names a second computation or says PROVISIONAL, and its page says what the wall teaches)" % NEGATIVE_SECOND_FROM_ARC


# R81-3 (Review 81's item, carried from R80-13 and R79-13; register rows P-810 and P-881; main's M48 to the building
# session, 2026-11-24): the schema's test of the verdict files, made a gate. P-810 found eleven verdict files pushed that
# break the schema, because the test was not a gate and a landing ran only the locks it touched. The gate runs the test's
# own checks (tests/test_arc_verdict_schema.py: test_schema on every verdict file, the census floor, and the kill graph's
# scope tags), so the rule stands in one place and the gate cannot drift from it.
VERDICT_SCHEMA_TEST = "tests/test_arc_verdict_schema.py"


def _verdict_schema_test():
    import importlib.util as _ilu
    spec = _ilu.spec_from_file_location("arc_verdict_schema_for_the_gate", os.path.join(ROOT, VERDICT_SCHEMA_TEST))
    m = _ilu.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def verdict_schema_problems(files=None, kill_graph=True):
    """what the schema's test refuses: a line per verdict file that fails test_schema, the census below its floor, and
    the kill graph's entries without a scope tag"""
    m = _verdict_schema_test()
    files = m.FILES if files is None else files
    bad = []
    if files is m.FILES:
        try:
            m.test_verdict_files_exist()
        except AssertionError as exc:
            bad.append(str(exc) or "the census of verdict files is below its floor")
    for p in files:
        try:
            m.test_schema(p)
        except AssertionError as exc:
            bad.append(str(exc).split("\n")[0][:160] or os.path.basename(os.path.dirname(str(p))))
        except Exception as exc:                          # unreadable JSON is a schema failure too
            bad.append("%s: unreadable (%s)" % (os.path.basename(os.path.dirname(str(p))), type(exc).__name__))
    if kill_graph:
        try:
            m.test_kill_graph_entries_carry_a_scope_from_b1454()
        except AssertionError as exc:
            bad.append(str(exc).split("\n")[0][:160])
    return bad


def gate_verdict_schema(_files=None):
    """R81-3: every verdict file passes the schema's test, read by the test's own code"""
    try:
        bad = verdict_schema_problems(_files, kill_graph=_files is None)
    except Exception as exc:                              # FAIL-CLOSED: a test that cannot be loaded checks nothing
        return False, "the schema's test cannot be loaded: %s" % exc
    if bad:
        return False, "%d verdict file(s) break the schema: " % len(bad) + "; ".join(bad[:5])
    return True, "ok (every verdict file passes %s's checks)" % VERDICT_SCHEMA_TEST


def gate_spent_stamps(root=None, ceiling=None):
    """rows of the register and of the relay ledger held by a stamp for a review that is over: their number may only fall, and the day on which they
    all run out is said beforehand (scripts/checks/spent_stamps.py)"""
    import importlib.util
    spec = importlib.util.spec_from_file_location("spent_stamps_for_the_gate", os.path.join(ROOT, "scripts", "checks", "spent_stamps.py"))
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    bad, said, _ = m.report(root or ROOT, ceiling)
    return (False, "; ".join(bad)) if bad else (True, "ok (%s)" % said)


def gate_claim_labels(root=None, since=None):
    """the author's ruling of 2026-10-29, items 1 and 4: each claim says whether it is FORCED, ADMITTED, CHOSEN or FITTED, and an arc that opens a
    frame had its card first. By hand for eight weeks it was kept by 2 of the last 89 arcs (scripts/checks/claim_labels.py)"""
    import importlib.util
    spec = importlib.util.spec_from_file_location("claim_labels_for_the_gate", os.path.join(ROOT, "scripts", "checks", "claim_labels.py"))
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    since = since or m.FROM
    bad, n, count = m.problems(root or ROOT, since)
    if bad:
        return False, "%d fault(s): " % len(bad) + "; ".join(bad[:5])
    return True, "ok (%d arc(s) from B%d on, labels: %s)" % (n, since, ", ".join("%s %d" % kv for kv in count.most_common()) or "none yet")


QUEUE_SCHEMA = "scripts/queue/queue_schema.py"


def _queue_schema():
    import importlib.util
    spec = importlib.util.spec_from_file_location("queue_schema_for_the_gate", os.path.join(ROOT, QUEUE_SCHEMA))
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


def _queue_custody():
    import importlib.util
    spec = importlib.util.spec_from_file_location("queue_custody_for_the_gate", os.path.join(ROOT, "scripts/queue/custody.py"))
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


def scope_problems(root=ROOT):
    """(main's M130) (problems, read): queue/SCOPES.json on main, each entry in its form and with its source, and for a
    card that is VERIFIED at the queue's commit the banked view names. `read` is False where that commit cannot be read
    here (a shallow clone, a pruned ref): the form alone is checked then, and the gate's sentence says so"""
    import importlib.util
    spec = importlib.util.spec_from_file_location("banked_for_scopes", os.path.join(ROOT, "scripts", "queue", "banked.py"))
    BQ = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(BQ)
    view = pathlib.Path(root, "docs", "views", BQ.VIEW)
    pin = BQ.pinned(view.read_text(encoding="utf-8")) if view.is_file() else None
    got = BQ.read_ref(root, pin) if pin else None
    statuses = {c: r.get("status") for c, r in got[1].items()} if got else None
    scopes, bad = BQ.read_scopes(root, statuses)
    return ["%s: %s" % (BQ.SCOPES_REL, b) for b in bad], statuses is not None, len(scopes)


def gate_queue_schema(_cards=None, _log=None, _ref="HEAD", _root=None):
    """the framework's thin path, T1 (P-885): every card file of the queue holds the queue's schema: its fields, its seat
    code (never a name, never a scoreboard code), and a history of allowed moves, the intake's made by the runner alone.
    T4: the sighting log holds its form, and along the checkout's history the log is only appended to and no card's fixed
    fields or past history change. M130: main's queue/SCOPES.json holds its form, each entry with its source and for a
    card VERIFIED at the queue's commit the banked view names"""
    try:
        qs = _queue_schema()
        cards = qs.read_dir(os.path.join(ROOT, qs.CARDS)) if _cards is None else _cards
        bad = qs.queue_problems(cards, _VENDOR_RE)
        cu = _queue_custody()
        log_path = os.path.join(ROOT, cu.LOG)
        log = _log if _log is not None else (open(log_path, encoding="utf-8").read() if os.path.isfile(log_path) else "")
        bad += ["%s: %s" % (cu.LOG, b) for b in cu.read_log(log)[1]]
        if _cards is None:
            bad += cu.history_problems(ROOT, _ref)
        # ADDED 2026-12-03 (main's M130): main's scopes as verified, beside the banked view's cards; read on the checkout,
        # as the history is, or on the tree a test gives (_root), not when a test hands in cards of its own
        scope_bad, statuses_read, n_scopes = scope_problems(_root or ROOT) if (_cards is None or _root) else ([], None, None)
        bad += scope_bad
    except Exception as exc:                              # FAIL-CLOSED: a schema that cannot be loaded checks nothing
        return False, "the queue's schema cannot be loaded: %s" % exc
    if bad:
        return False, "%d problem(s) in the queue: " % len(bad) + "; ".join(bad[:5])
    held = "%d card(s) in the queue hold its schema" % len([n for n in cards if n != "(strays)"])
    if n_scopes is None:
        return True, "ok (%s)" % held
    return True, "ok (%s; %d scope(s) in queue/SCOPES.json hold theirs%s)" % (
        held, n_scopes, ", each on a VERIFIED card" if statuses_read else ", their cards' status not read: the queue's "
        "commit the banked view names cannot be read here")


def gate_known_failures(_d=None, _root=None):
    """the framework's thin path, T10 (P-885): queue/KNOWN_FAILURES.json holds its form, every entry names a row of the
    register, and along the history, and against its last committed version, the list only shrinks"""
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("baseline_for_the_gate", os.path.join(ROOT, "scripts/queue/baseline.py"))
        m = importlib.util.module_from_spec(spec)
        sys.dont_write_bytecode = True
        spec.loader.exec_module(m)
        root = _root or ROOT
        d = m.load(root) if _d is None else _d
        bad = m.form_problems(d, m.rows(ROOT)) + m.shrink_problems(root) + m.working_problems(d, root)
    except Exception as exc:                              # FAIL-CLOSED
        return False, "the known-failures baseline cannot be read: %s" % exc
    if bad:
        return False, "%d problem(s): " % len(bad) + "; ".join(bad[:5])
    return True, "ok (%d test(s) and %d gate(s) on the list, each with its row; the list has only shrunk, in its history and in the working tree)" % (
        len(d["tests"]), len(d["gates"]))


def gate_plant_ledger(_root=None):
    """the framework's thin path, T12 (P-885): queue/PLANT_SEALS.jsonl holds its form and is only appended to along the
    history; every opened ledger under queue/plants/ holds its form, hashes to its round's seal, was opened in a commit
    after the seal's, and has not changed since"""
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("plants_for_the_gate", os.path.join(ROOT, "scripts/queue/plants.py"))
        m = importlib.util.module_from_spec(spec)
        sys.dont_write_bytecode = True
        spec.loader.exec_module(m)
        root = _root or ROOT
        bad = m.problems(root)
        seals = m.read_seals(open(os.path.join(root, m.SEALS), encoding="utf-8").read()
                             if os.path.isfile(os.path.join(root, m.SEALS)) else "")[0]
        opened = len([f for f in os.listdir(os.path.join(root, m.LEDGERS))]) if os.path.isdir(os.path.join(root, m.LEDGERS)) else 0
    except Exception as exc:                              # FAIL-CLOSED
        return False, "the plant ledger cannot be read: %s" % exc
    if bad:
        return False, "%d problem(s): " % len(bad) + "; ".join(bad[:5])
    return True, "ok (%d round(s) sealed, %d ledger(s) opened, each hashing to its seal and opened after it)" % (
        len(seals), opened)


# ---------------------------------------------------------------------------------------------------------------------------
# TWO CHECKS OF MATHEMATICS, NOT OF FORM (agy-exp's card X-C3, specified 2026-11-11 with twelve planted cases; built by the
# builder on 2026-12-30, M234, harvest row 1719).  The agy lane's first fault with the record was that its gates test the
# form of pages and not the mathematics.  These two read the syntax of the record's programs (scripts/checks/math_checks.py):
# ONE, a claim that is typed and not computed; TWO, a lock that runs its producer instead of checking it.  What they found
# when they came in is held by name in scripts/checks/math_checks_held.py, and may only shrink.

def _math_check(which, held_name, root=None, held=None):
    sys.path.insert(0, os.path.join(ROOT, "scripts", "checks"))
    try:
        import math_checks as _mc
        import math_checks_held as _mh
    finally:
        sys.path.pop(0)
    root = root or ROOT
    held = getattr(_mh, held_name) if held is None else held
    files = _mc.files_one(root) if which == "one" else _mc.files_two(root)
    found = _mc.scan(which, files, root)
    bad = sorted({v[0] for v in found})
    new = [f for f in bad if f not in held]
    if new:
        first = [v for v in found if v[0] in new][:4]
        return False, "%d file(s) not held by name: " % len(new) + "; ".join("%s:%d %s" % (a, b, d) for a, b, _, d in first)
    gone = len(held) - len(set(bad) & set(held))
    return True, "ok (%d file(s) held as found, %d now clean%s)" % (len(set(bad) & set(held)), gone,
                                                                     ": shorten the table" if gone else "")


def gate_literal_proof(root=None, held=None):
    """X-C3, check one: no claim typed and not computed (a claim key whose value is only literals and is True or nought,
    in a returned or a json-written dict), and no assert of a value that is only literals."""
    return _math_check("one", "LITERAL_PROOF_AS_FOUND", root, held)


def gate_producer_in_lock(root=None, held=None):
    """X-C3, check two: a lock checks its claim; it does not run the producer (an import after a path into frontier/,
    a dynamic load or a subprocess of a frontier/ script), nor read frontier/ files and compute nothing."""
    return _math_check("two", "PRODUCER_IN_LOCK_AS_FOUND", root, held)


GATES = {
    "identification-register": gate_identification_register,
    "framing": gate_framing,
    "claims": gate_claims,
    "firewall-oneway": gate_firewall_oneway,
    "append-only": gate_append_only,
    "atlas-fresh": gate_atlas_fresh,
    "arc-verdicts": gate_arc_verdicts,
    "attribution": gate_attribution,
    "tracked-forbidden": gate_tracked_forbidden,
    "review-actions": gate_review_actions,
    "views-fresh": gate_views_fresh,
    "id-collisions": gate_id_collisions,
    "arc-data": gate_arc_data,
    "knowledge-index": gate_knowledge_index,
    "path-refs": gate_path_refs,
    "tracked-deps": gate_tracked_deps,
    "test-vacuity": gate_test_vacuity,
    "views-generated": gate_views_generated,
    "practices-register": gate_practices_register,
    "seal-provenance": gate_seal_provenance,
    "seal-digests": gate_seal_digests,
    "theorem-registry": gate_theorem_registry,
    "lawmap-scope": gate_lawmap_scope,
    "retraction-sweep": gate_retraction_sweep,
    "representation-sweep": gate_representation_sweep,
    "doc-currency": gate_doc_currency,
    "doc-facts": gate_doc_facts,
    "relay-debt": gate_relay_debt,
    "retraction-debt": gate_retraction_debt,
    "harvest-debt": gate_harvest_debt,
    "lead-debt": gate_lead_debt,
    "point-debt": gate_point_debt,
    "inputs-scoreboard": gate_inputs_scoreboard,
    "seen-first": gate_seen_first,
    "genesis-cited": gate_genesis_cited,
    "log-changelog-paired": gate_log_changelog_paired,
    "chain-locks": gate_chain_locks,
    "law-map-provenance": gate_law_map_provenance,
    "atlas-lexicon-current": gate_atlas_lexicon_current,
    "supersession-backlinks": gate_supersession_backlinks,
    "review-fires": gate_review_fires,
    "review-opened": gate_review_opened,
    "lock-own-modules": gate_lock_own_modules,       # M96: a lock's own module, never another arc's of its name             # M93 (R90-5): a review opened by the 34th merge
    "carry-age": gate_carry_age,
    "gate-controls": gate_gate_controls,
    "review-core": gate_review_core,
    "seal-ledger-current": gate_seal_ledger_current,
    "seal-immutable": gate_seal_immutable,
    "artifact-hashes": gate_artifact_hashes,
    "closure-generated": gate_closure_generated,
    "arrival-phrases": gate_arrival_phrases,
    "seal-order-unshown": gate_seal_order_unshown,
    "pretense-phrases": gate_pretense_phrases,
    "member-scope": gate_member_scope,
    "literal-proof": gate_literal_proof,
    "producer-in-lock": gate_producer_in_lock,
    "seat-positive-verified": gate_seat_positive_verified,
    "negative-second-computation": gate_negative_second_computation,
    "verdict-schema": gate_verdict_schema,
    "queue-schema": gate_queue_schema,
    "known-failures": gate_known_failures,
    "plant-ledger": gate_plant_ledger,
    "selection-family": gate_selection_family,
    "public-face": gate_public_face,
    "seal-published": gate_seal_published,           # 2026-12-25: the hash of a sealed text stands on main before the text
    "spent-stamps": gate_spent_stamps,               # 2026-12-26: a stamp for a review that is over holds no new row
    "claim-labels": gate_claim_labels,               # the author's ruling of 2026-10-29, items 1 and 4, by a gate since 2026-12-25
    "documents-read": gate_documents_read,           # the author's ruling of 2026-12-25: step 7, for Review 100 and every tenth after it
    "asked-and-in": gate_asked_and_in,               # M169 (R100-8): a reading said to be asked, when its answer is in
}


# Which gates reach git, and for what.  The table is held to the code by a lock (tests/test_gates_are_a_function_of_the_commit.py):
# every gate NOT listed here must give the same answer with git as without it, so a new gate that calls git and is not listed
# fails that lock; and a gate listed as reading the tracked files only may not call a git command that reads the past.
READS_TRACKED = frozenset({                       # asks git which files are tracked, and nothing of the past
    "arrival-phrases", "tracked-deps", "tracked-forbidden"})
READS_HISTORY = frozenset({                       # reads commits before HEAD, or other seats' branches
    "append-only", "artifact-hashes", "attribution", "closure-generated", "harvest-debt", "lead-debt",
    "log-changelog-paired", "point-debt", "relay-debt", "review-fires", "review-opened", "claim-labels", "seal-immutable", "seal-published", "seal-order-unshown", "views-fresh",
    "views-generated",                            # the four debt gates: the commit's day, and that time has not run backwards
    "chain-locks", "identification-register", "law-map-provenance", "retraction-sweep", "test-vacuity",      # nothing leaves a ledger: what a page has held since NOTHING_LEAVES_FROM
    "gate-controls",                              # the same rule for the register of controls (series 3, PV16)
    "path-refs",                                  # 2026-11-13: a removed file resolves at the commit the move log names (git ls-tree)
    "queue-schema",                               # 2026-11-26 (T4): the sighting log and the cards, along the checkout's history
    "known-failures",                             # 2026-11-26 (T10): the baseline only shrinks, along the history
    "seen-first",                                 # 2026-12-23 (main's M135): since M122 its sentence dates the heard ledger's lines
    "plant-ledger"})                              # 2026-11-28 (T12): the seals only appended to; a ledger opened after its seal
READS_GIT = READS_TRACKED | READS_HISTORY


def _refusing(name, fn):
    """the gate `fn` of the table READS_GIT, refused in plain words where it cannot look.  Called with arguments (a test
    driving the gate on a tree of its own) it is the gate itself."""
    def gate(*args, **kwargs):
        if not args and not kwargs:
            state = checkout_state()
            if state == "redirected":
                return False, REFUSED_REDIRECTED % ", ".join(v for v in _GIT_REDIRECTS if os.environ.get(v))
            if state == "export":
                return False, REFUSED_EXPORT % ("the history" if name in READS_HISTORY else "which files are tracked")
            if state == "empty":
                return False, REFUSED_EMPTY % ("the history" if name in READS_HISTORY else "which files are tracked")
            if state == "untracked":
                return False, REFUSED_UNTRACKED % ("the history" if name in READS_HISTORY else "which files are tracked")
            if state == "shallow" and name in READS_HISTORY:
                return False, REFUSED_SHALLOW
        return fn(*args, **kwargs)
    gate.__name__, gate.__doc__, gate.__wrapped__ = fn.__name__, fn.__doc__, fn
    return gate


# Each gate of the table is replaced by the gate that asks first whether it can look -- in GATES and under its own name, so
# that it is one thing whichever way it is reached (`GATES["path-refs"] is gate_path_refs` holds as before) and a gate called
# by its own name is refused as well.  A gate that is not in the table is left exactly as it was.
for _name in sorted(READS_GIT):
    GATES[_name] = globals()[GATES[_name].__name__] = _refusing(_name, GATES[_name])



def run_all():
    results = {}
    for name, fn in GATES.items():
        try:
            ok, detail = fn()
        except Exception as exc:
            ok, detail = False, f"gate crashed: {exc}"
        results[name] = (ok, detail)
    return results


# Gates whose passing sentence carries a count the reader must see on every run: waivers and amendments made by name. The
# advisor seat's second re-audit (its cases a2 and s5): a waiver made its violation vanish from the gate's own sentence. Main
# found one thing more when mending it (B1874): the runner printed a bare "ok" for every pass, so a gate's sentence, waivers
# and all, never reached the reader.
# CHANGED 2026-12-02 (main's M116): views-generated prints its sentence, which carries the advisory check of the banked
# cards. It read: ("append-only", "seal-immutable", "artifact-hashes", "arrival-phrases", "harvest-debt")
# CHANGED 2026-12-02 (main's M118): seen-first too, for its advisory of the numbered lines. It ended at "views-generated"
PRINTS_ITS_SENTENCE = ("append-only", "seal-immutable", "artifact-hashes", "arrival-phrases", "harvest-debt", "views-generated",
                       "seen-first")


def result_line(name, ok, detail):
    """the one line the runner prints for a gate. A gate that passed by checking nothing is printed SKIP with its own words,
    never a bare "ok" (the advisor seat's audit, G5; main's planted run found five gates that skip without git and print ok).
    A gate that holds waivers or amendments by name prints its whole sentence when it passes."""
    # 2026-12-27 (P-808, P-812's A24): the words were looked for anywhere, so a gate that had read all and spoke of a skip was printed SKIP. They have to be what it says of itself
    skipped = ok and isinstance(detail, str) and bool(re.match(r"\W*(?:git (?:is )?unavailable|skipped\b|no review anchor)", detail) or re.search(r"(?:--|;|—) skipped\b", detail))
    if skipped:
        return f"  SKIP  {name}: {detail}"
    if ok and isinstance(detail, str) and detail and (name in PRINTS_ITS_SENTENCE or "by name" in detail):
        return f"  PASS  {name}: {detail}"         # "by name": something left a ledger, or a ceiling rose, with a record (WP-0.7)
    return f"  {'PASS' if ok else 'FAIL'}  {name}: {detail if not ok else 'ok'}"


def warn_line(line):
    """how the runner prints a line of the advisory list, after the gates' own lines: a warning, never a failure
    (main's M132)"""
    return "  WARN  " + line


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "review-due":
        n, due = review_status()
        print(f"merges since last review: {n}; due (>= {REVIEW_EVERY}): {due}")
        # B1307: a review opens with the harvest debt and cannot close with unread seat results (--strict)
        r = subprocess.run([sys.executable, os.path.join(str(ROOT), "scripts", "checks", "harvest_debt.py"), "--strict", *_today_args()],
                           capture_output=True, text=True, timeout=300)
        print((r.stdout + r.stderr).rstrip())
        # Review 66 (R65-8, P-126): the rule "a review cannot close with unread seat results" is enforced, not advisory
        sys.exit(r.returncode)
    res = run_all()
    worst = 0
    for name, (ok, detail) in res.items():
        print(result_line(name, ok, detail))
        worst = max(worst, 0 if ok else 1)
    for line in advisory_lines():                 # ADDED 2026-12-03 (main's M132): warnings, never a failure
        print(warn_line(line))
    n, due = review_status()
    print(f"  review-due: {n} merges since last review "
          f"({'DUE — run the decadal review' if due else 'not due'})")
    # the owner, 2026-10-13: the open points and the next queue slot are shown on every push, so none is lost
    import subprocess
    pr = subprocess.run([sys.executable, os.path.join(str(ROOT), "scripts", "checks", "point_debt.py"), *_today_args()],
                        capture_output=True, text=True, timeout=300)
    if pr.stdout.strip():
        print("  " + pr.stdout.strip().splitlines()[0] + " (docs/POINT_REGISTER.md)")
    # the owner's ruling of 2026-10-29 (P-418): the total-inputs scoreboard is printed beside '0 of 19' on every run
    sb = subprocess.run([sys.executable, os.path.join(str(ROOT), "scripts", "checks", "inputs_scoreboard.py")],
                        capture_output=True, text=True, timeout=120)
    if sb.stdout.strip():
        print("  " + sb.stdout.strip().splitlines()[-1] + " (docs/TOTAL_INPUTS_SCOREBOARD.md)")
    sys.exit(worst)
