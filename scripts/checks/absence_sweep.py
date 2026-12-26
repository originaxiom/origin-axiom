#!/usr/bin/env python3
"""ABSENCE SWEEP -- the instrument behind THE ABSENCE RULE (WORKING_RULES, 2026-09-02; the owner's rule: before
concluding that the record lacks something, sweep the repository first).
[In plain words since 2026-11-12 (register rows P-796 and P-825): this docstring quoted him.]

THE FAILURE CLASS (ERROR_LEDGER E54, ABSENCE-WITHOUT-SWEEP). "We don't have X" is a universal statement
over a population -- every branch head, filenames AND file contents, files deleted in history, and the
working tree's untracked files. It was being asserted after a search of a SAMPLE: prose grep on main, a
filename glance, one branch. Six instances in one window, two of them this bench's own:
  * the nine "unrecoverable" 2026-08-09 relays were at the root of audit/b775-braver-questions (E51 FINAL);
  * "the 17 atoms are enumerated on no branch" -- they were on main, as DATA inside a shell heredoc
    (frontier/B1203_two_probes/verification/reproduce.sh:10-12), since 2026-08-28.

WHAT THIS DOES. For a term, enumerate the population and report where it IS. The sentence "X does not
exist on any branch" may be written only with this tool's output beside it.

    python3 scripts/checks/absence_sweep.py "<term>"            # sweep every ref for a literal term
    python3 scripts/checks/absence_sweep.py "<term>" --regex    # term is a regex (git grep -E)
    python3 scripts/checks/absence_sweep.py --selftest          # planted controls, both directions

THIS INSTRUMENT REPORTS PRESENCE; IT NEVER DECIDES RELEVANCE. A hit is a place to look, not a bank.
Run `git fetch --all` first: an un-fetched remote is a population you have not enumerated.
"""
import concurrent.futures
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]


def _git(*args, check=False):
    # core.quotepath=off: a name with other letters comes as it is written, and not in quotes with its letters as numbers (R100-1)
    r = subprocess.run(["git", "-c", "core.quotepath=off", *args], cwd=str(ROOT), capture_output=True, text=True)
    if check and r.returncode not in (0, 1):
        raise RuntimeError(r.stderr.strip())
    return r.stdout


def heads():
    # the tags too, by the commit they name (R101-3; 2026-12-26: archived branches live on as tags alone, and no tag was read)
    out = _git("for-each-ref", "--format=%(refname:short) %(if)%(*objectname)%(then)%(*objectname:short)%(else)%(objectname:short)%(end)", "refs/heads", "refs/remotes", "refs/tags")
    seen, res = set(), []
    for line in out.splitlines():
        name, sha = line.split()
        if name.endswith("/HEAD"):
            continue
        res.append((name, sha))
    return res


# CHANGED 2026-12-25 (main's M162): the sweep ran `git grep` over the whole tree of every head, and most heads hold the same
# files, so each file was read once for every head that holds it. Now each different file is read once, by the same `git grep`, and
# every head that holds it is given the answer. The answers are the same, line for line: tests/test_absence_sweep_m162.py holds the
# two ways side by side, and a run of both on all heads is kept with the builder's hand-over of that day.
_TREES = {}                                                # a head's commit -> [(blob, or "" for what git grep does not read; path)]
CHUNK, JOBS = 6000, 4                                      # files asked about in one command; commands at a time


def _tree(sha):
    if sha not in _TREES:
        out = []
        for line in filter(None, _git("ls-tree", "-r", "-z", sha).split("\0")):       # -z: no name is ever quoted
            meta, path = line.split("\t", 1)
            mode, _, blob = meta.split(" ")
            out.append((blob if mode.startswith("100") else "", path))      # a link or a submodule has a name and no text of its own
        _TREES[sha] = out
    return _TREES[sha]


def _hits(term, flag, blobs):
    """which of these files hold the term"""
    blobs = sorted(blobs)

    def ask(some):
        r = subprocess.run(["git", "grep", "-l", "-I", "-i", flag, "-e", term, *some, "--"], cwd=str(ROOT), capture_output=True, text=True)
        if r.returncode not in (0, 1):                     # 1: none holds it. Anything else is no answer, and must not read as ABSENT
            raise RuntimeError("git grep failed: " + r.stderr.strip()[:300])
        return r.stdout.split()
    with concurrent.futures.ThreadPoolExecutor(JOBS) as pool:
        return {b for got in pool.map(ask, [blobs[i:i + CHUNK] for i in range(0, len(blobs), CHUNK)]) for b in got}


def sweep(term, regex=False):
    """Returns a dict: per-head content/filename hits, deleted-in-history hits, working-tree hits."""
    flag = "-E" if regex else "-F"
    report = {"term": term, "heads": [], "deleted": [], "worktree": []}
    every = heads()
    hits = _hits(term, flag, {b for _, sha in every for b, _ in _tree(sha) if b})
    for name, sha in every:
        content = ["%s:%s" % (sha, p) for b, p in _tree(sha) if b in hits]
        names = [p for _, p in _tree(sha) if _match(term, p, regex)]
        report["heads"].append({"head": name, "sha": sha, "content": content, "filenames": names})
    # files whose PATH matches and that were deleted somewhere in history (any ref)
    report["deleted"] = sorted({d for d in _deleted_paths() if d and _match(term, d, regex)})
    # the working tree, untracked files included (relays live here by design)
    wt = _git("grep", "-l", "-I", "-i", flag, "-e", term, "--untracked", "--", ".").splitlines()
    report["worktree"] = wt
    # by name too, and what git ignores with it (R102-2, 2026-12-26: a file here was found by its text alone, and ignored files were not looked at, while the verdict said "in the working tree")
    here = _git("ls-files", "-z", "--cached", "--others", "--exclude-standard").split("\0"); ignored = _ignored()
    report["worktree_names"] = sorted({p for p in [*here, *ignored] if p and _match(term, p, regex)})
    report["ignored"] = len(ignored); report["ignored_hits"] = _ignored_hits(term, flag, ignored)
    return report


NOT_OURS = re.compile(r"(?:^|/)(?:\.?venv[^/]*|node_modules|__pycache__|\.pytest_cache|\.git)/|\.pyc$")     # what a machine makes for itself; said in the verdict


def _ignored():
    """the files here that git ignores, but for what a machine makes for itself"""
    return [p for p in _git("ls-files", "-z", "--others", "--ignored", "--exclude-standard").split("\0") if p and not NOT_OURS.search(p)]


def _ignored_hits(term, flag, paths):
    """which of them hold the term"""
    out = []
    for i in range(0, len(paths), 1000):
        r = subprocess.run(["git", "grep", "--no-index", "-l", "-I", "-i", flag, "-e", term, "--", *(":(literal)" + p for p in paths[i:i + 1000])], cwd=str(ROOT), capture_output=True, text=True)
        if r.returncode not in (0, 1): raise RuntimeError("git grep failed on the ignored files: " + r.stderr.strip()[:300])
        out += r.stdout.splitlines()
    return out


_DELETED = None


def _deleted_paths():
    global _DELETED
    if _DELETED is None:
        _DELETED = _git("log", "--all", "--diff-filter=D", "--name-only", "--format=").splitlines()
    return _DELETED


def _match(term, s, regex):
    if regex:
        import re
        return re.search(term, s, re.I) is not None
    return term.lower() in s.lower()


def present(report):
    return any(h["content"] or h["filenames"] for h in report["heads"]) or report["deleted"] or _here(report)


def _here(report):
    """what the working tree has: by text, by name, and among what git ignores"""
    return report["worktree"] or report.get("worktree_names") or report.get("ignored_hits")


def render(report):
    t = report["term"]
    print(f"ABSENCE SWEEP for {t!r} -- {len(report['heads'])} heads enumerated (branches here and on the remotes, and tags)")
    hit_heads = 0
    for h in report["heads"]:
        c, f = len(h["content"]), len(h["filenames"])
        if c or f:
            hit_heads += 1
            print(f"  {h['head']:55s} {h['sha']}  content:{c:4d}  filenames:{f:3d}")
            for x in (h["content"][:3] + h["filenames"][:3]):
                print(f"      {x}")
    print(f"  deleted-in-history paths matching: {len(report['deleted'])}   (their NAMES; the text of a deleted file is not read)")
    for x in report["deleted"][:5]:
        print(f"      {x}")
    print(f"  working tree (untracked included): {len(report['worktree'])}")
    for x in report["worktree"][:5]:
        print(f"      {x}")
    print(f"  working tree by name: {len(report['worktree_names'])}; among the {report['ignored']} file(s) that git ignores, by text: {len(report['ignored_hits'])}"
          "   (not looked at: .venv, node_modules and caches)")
    for x in report["worktree_names"][:3] + report["ignored_hits"][:3]:
        print(f"      {x}")
    if present(report):
        print(f"VERDICT: PRESENT -- on {hit_heads} head(s)"
              f"{', deleted-history' if report['deleted'] else ''}{', working tree' if _here(report) else ''}."
              " 'We don't have it' may NOT be written.")
    else:
        print("VERDICT: ABSENT on every enumerated head and tag, among the names of deleted files, and in the working tree, by name and by text, ignored files with it."
              " This line is the citation the sentence needs. It does not say that no deleted file ever held the term in its text:"
              " for that, git log --all -S. (Fetched all remotes and tags first? If not, this is a sample.)")


def _named_only():
    """a file's name that no file of HEAD says, so that the search in the texts cannot stand in for the search by name (R100-2)"""
    sha = _git("rev-parse", "HEAD").strip()
    tree = _tree(sha)
    for _, path in [*tree[::-499], *tree]:                  # one file in three is named nowhere; taken from all over the tree, one is met soon
        name = path.rsplit("/", 1)[-1]
        if len(name) > 14 and not _git("grep", "-l", "-I", "-i", "-F", "-e", name, sha, "--"):
            return name, path
    raise RuntimeError("every file's name stands in some text: the control of the search by name has nothing to look for")


def selftest():
    """MB12: controls in both directions, plus the control that reproduces the class's own instance."""
    import uuid
    nonce = "ZQX" + uuid.uuid4().hex[:12]
    checks = []
    # (1) a term known to be on main
    r = sweep("B1203_two_probes"); checks.append(("finds a known arc name", present(r)))
    # (2) the heredoc-data control: the exact datum the 08-31 prose search missed (an atom inside reproduce.sh)
    r = sweep('"553/64":mp.mpf(553)/64')
    checks.append(("finds DATA inside a shell heredoc (the E54 instance's own datum)", present(r)))
    # (3) a filename-only hit: a file whose NAME matches but whose content does not mention the term
    # [2026-12-25, R100-2: it looked for "absence_sweep", which this very text holds, and took a hit in the working tree for an answer]
    name, path = _named_only()
    r = sweep(name); checks.append(("finds a file by its name alone", any(path in x for h in r["heads"] for x in h["filenames"])
                                    and not any(path in x for h in r["heads"] for x in h["content"])))
    # (4) a nonce that exists nowhere -> ABSENT
    r = sweep(nonce); checks.append(("reports ABSENT for a fresh nonce", not present(r)))
    # (5) the population is more than one head (a one-head sweep is a sample)
    checks.append(("enumerates more than one head", len(heads()) > 1))
    for name, ok in checks:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
    good = all(ok for _, ok in checks)
    print("CONTROLS PASS" if good else "CONTROLS FAIL")
    return 0 if good else 1


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args == ["--selftest"]:
        sys.exit(selftest() if args else (print(__doc__) or 2))
    regex = "--regex" in args
    term = next(a for a in args if not a.startswith("--"))
    rep = sweep(term, regex=regex)
    render(rep)
    sys.exit(0)
