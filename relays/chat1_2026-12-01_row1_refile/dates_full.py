#!/usr/bin/env python3
"""Row 1's census, refiled (M104): the dating scan of A94 section 5 rerun over main's full history at 150453c4d.

WHY. The first scans (relays/chat1_2026-11-29_row1_census/extract.py, part "dates") ran in a shallow clone of 349
commits, whose two cut-off boundary commits looked like roots. Main (M104) reports one root, 517783f2f, and this
clone, unshallowed on 2026-12-01, agrees: 150453c4d has one root and 4,687 commits. Every date in the old dates.json
(and in its frozen copy on main) was taken inside the shallow window.

WHAT IT DOES. A94 section 5's rule as written there, unchanged: the record, the paths left out, the digit masking, the
order (committer date, ties by topological order), the nine patterns, the two proxies for "m004 taken in hand" (the
arc: the first arc whose claim_one_line names m004, figure-eight or 4_1, or, without a verdict file, whose FINDINGS
first line names the figure-eight, dated by the first commit adding a file under it; the code: the first commit adding
a line matching m004 in a .py or .json under frontier/ or scripts/), and the report of each. The only change of
method is that each matched line is windowed to 120 characters on each side of its match at once, and its
neighbouring lines are not stored (redact_dates.py did this after the old scan; here no raw output is written).
One information line is added, not used by the rule: the first added line anywhere (same paths left out, same
masking) matching "figure-eight" (or m004 where digits are kept), as a check on what the two proxies miss.

THE CONDITION. This is an extraction, not a check: it has no pass or fail. Its output, dates_full.json, is committed
unread but for its counts, and its hash is pinned in the refiled census before that runs.

    python3 relays/chat1_2026-12-01_row1_refile/dates_full.py
"""
import json
import pathlib
import re
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent
PIN = "150453c4d"


def save(name, obj):
    (HERE / (name + ".json")).write_text(json.dumps(obj, indent=0, sort_keys=True) + "\n")


def window(line, m):
    i = line.find(m) if m else -1
    if i < 0:
        return line[:240]
    return ("..." if i > 120 else "") + line[max(0, i - 120):i + len(m) + 120] + \
        ("..." if i + len(m) + 120 < len(line) else "")


# ---------------------------------------------------------------- § 5, the dating scan
EXCLUDE = [":(exclude,icase,glob)**/*mass*", ":(exclude,icase,glob)**/*mass*/**",
           ":(exclude,icase,glob)**/*target*", ":(exclude,icase,glob)**/*target*/**",
           ":(exclude,icase,glob)**/*data*", ":(exclude,icase,glob)**/*data*/**",
           ":(exclude)T8.targets", ":(exclude)docs/THE_PRICE_OF_THE_NINETEEN.md", ":(exclude,glob)queue/**",
           ":(exclude,glob)**/blind_predictions_*.json",
           ":(exclude)frontier/B1827_the_framing_ledger/verification/readers/A6_the_existential_question.md"] + \
          [":(exclude,glob)frontier/B%d*/**" % k for k in range(2013, 2018)]

SEG = re.compile(r"(mass|target|data)", re.I)


def excluded(path):
    if any(SEG.search(seg) for seg in path.split("/")):
        return True
    if path in ("T8.targets", "docs/THE_PRICE_OF_THE_NINETEEN.md",
                "frontier/B1827_the_framing_ledger/verification/readers/A6_the_existential_question.md"):
        return True
    if path.startswith("queue/") or re.match(r"frontier/B201[3-7]", path):
        return True
    if re.search(r"blind_predictions_[^/]*\.json$", path):
        return True
    return False


def unmasked(path):
    return path.endswith((".py", ".json")) and not path.startswith("relays/")


PATTERNS = {
    "orientable": (r"(?<![Nn]on-)(?<![Nn]on)\b[Oo]rientable\b|\bis_orientable\b|\bOrientable(Cusped|Closed)Census\b",
                   r"rientable"),
    "knot complement": (r"\b[Kk]not (complement|exterior)s?\b|\b[Cc]omplement of (a|the) knot\b|\bCensusKnots\b|"
                        r"\bknot_complement\b", r"not (complement|exterior)|omplement of (a|the) knot|CensusKnots|"
                                                r"knot_complement"),
    "unimodular": (r"\b[Uu]nimodular\b|\b[Dd]eterminant (one|minus one|plus or minus one)\b|\b[SG]L\([2#], ?Z\)",
                   r"nimodular|eterminant (one|minus one|plus or minus one)|[SG]L\([0-9], ?Z\)"),
    "two letters": (r"\b[Tt]wo[- ]letters?\b|\b[Bb]inary (alphabet|substitution)s?\b|\b[Tt]wo symbols\b|"
                    r"\b[Aa]lphabet of two\b", r"wo[- ]letter|inary (alphabet|substitution)|wo symbols|lphabet of two"),
    "the sign": (r"(?<![\w+\-−])\+RL\b|\b[Pp]ositive trace\b|\b[Tt]race is positive\b",
                 r"\+RL|ositive trace|race is positive"),
    "cusped (information)": (r"\b[Cc]usped\b", r"usped"),
    "one cusp (information)": (r"\b[Oo]ne[- ]cusped\b|\b[Oo]ne cusp\b", r"ne[- ]cusp"),
    "hyperbolic (information)": (r"\b[Hh]yperbolic\b", r"yperbolic"),
    "arithmetic (information)": (r"\b[Aa]rithmetic\b", r"rithmetic"),
}


def git(*args, text=True):
    r = subprocess.run(["git", "-C", str(REPO)] + list(args), capture_output=True, text=text)
    if r.returncode != 0:
        raise RuntimeError("git %s: %s" % (args[0], r.stderr[:200]))
    return r.stdout


def candidates(gpat, paths):
    # --full-history (a fix after the first scan, on a referee's read): without it, git's history simplification of a
    # path-limited log drops a whole side of a merge whose tree on those paths equals the other side's
    out = git("log", "--no-merges", "--no-renames", "--full-history", "--format=%H %ct", "-E", "-G" + gpat, PIN, "--",
              *paths)
    rows = [l.split() for l in out.splitlines() if l.strip()]
    topo = {h: i for i, h in enumerate(git("rev-list", "--topo-order", "--reverse", PIN).split())}
    return sorted(((int(ct), topo.get(h, 0), h) for h, ct in rows))


def added_lines(h, paths):
    files = [f for f in git("show", "--no-renames", "--format=", "--name-only", h, "--", *paths).splitlines() if f]
    files = [f for f in files if not excluded(f)]
    out = []
    for f in files:
        diff = git("show", "--no-renames", "--format=", "-U0", h, "--", f)
        for line in diff.splitlines():
            if line.startswith("+") and not line.startswith("+++"):
                body = line[1:]
                out.append((f, body if unmasked(f) else re.sub(r"\d", "#", body)))
    return out


def first_matches(pat, gpat, paths, k=3):
    """the first k commits with a matching added line; each with its line windowed to 120 characters around the
    match (no neighbouring lines)"""
    rx = re.compile(pat)
    found = []
    for ct, _, h in candidates(gpat, paths):
        lines = added_lines(h, paths)
        for i, (f, body) in enumerate(lines):
            m = rx.search(body)
            if m:
                found.append({"commit": h, "date": ct, "path": f, "line": window(body.strip(), m.group(0)),
                              "match": m.group(0)})
                break
        if len(found) >= k:
            break
    return found


def part_dates():
    allpaths = ["."] + EXCLUDE
    res = {"pin": git("rev-parse", PIN).strip(), "patterns": {}}
    root = git("rev-list", "--max-parents=0", PIN).split()
    res["roots"] = root
    bydate = sorted((int(ct), h) for h, ct in (l.split() for l in git("log", "--format=%H %ct", PIN).splitlines()))
    rank = {h: i + 1 for i, (ct, h) in enumerate(bydate)}
    res["commits"] = len(bydate)
    for name, (pat, gpat) in PATTERNS.items():
        t0 = time.time()
        res["patterns"][name] = first_matches(pat, gpat, allpaths)
        print(name, len(res["patterns"][name]), "%.0fs" % (time.time() - t0), flush=True)
    # the arc that took m004 in hand: claim_one_line at the pin; arcs without a verdict file by FINDINGS' first line
    arcs = sorted({p.split("/")[1] for p in git("ls-tree", "-r", "--name-only", PIN, "--", "frontier/").splitlines()
                   if p.count("/") >= 2 and re.match(r"B\d+", p.split("/")[1])})
    arcs = [a for a in arcs if not excluded("frontier/%s/arc_verdict.json" % a)]
    arx = re.compile(r"m004|figure[- ]eight|\b4_1\b", re.I)
    frx = re.compile(r"[Ff]igure[- ]eight")
    hits = []
    for a in arcs:
        try:
            v = json.loads(git("show", "%s:frontier/%s/arc_verdict.json" % (PIN, a)))
            line = str(v.get("claim_one_line", ""))
            if arx.search(line):
                hits.append([a, "claim_one_line"])
            continue
        except Exception:
            pass
        try:
            first = git("show", "%s:frontier/%s/FINDINGS.md" % (PIN, a)).splitlines()[0]
            if frx.search(re.sub(r"\d", "#", first)):
                hits.append([a, "FINDINGS first line"])
        except Exception:
            pass
    # each arc's first commit adding any file under it
    log = git("log", "--no-merges", "--no-renames", "--full-history", "--diff-filter=A", "--format=@@ %H %ct",
              "--name-only", PIN, "--", "frontier/", *EXCLUDE)
    first = {}
    cur = None
    for line in log.splitlines():
        if line.startswith("@@ "):
            _, h, ct = line.split()
            cur = (int(ct), h)
        elif line.strip() and cur:
            parts = line.split("/")
            if len(parts) >= 2:
                a = parts[1]
                if a not in first or cur < first[a]:
                    first[a] = cur
    share = {}
    for a, (ct, h) in first.items():
        share[h] = share.get(h, 0) + 1
    arc_dates = sorted([first[a][0], first[a][1], a, how] for a, how in hits if a in first)
    res["arc_hits"] = len(hits)
    res["arc"] = None
    if arc_dates:
        ct, h, a, how = arc_dates[0]
        res["arc"] = {"arc": a, "how": how, "commit": h, "date": ct, "arcs_sharing_commit": share.get(h, 0),
                      "position_by_date": rank.get(h), "is_root": h in root,
                      "m004_arcs_sharing_commit": sum(1 for x in arc_dates if x[1] == h)}
    code = first_matches(r"\bm004\b", "m004", [":(glob)frontier/**/*.py", ":(glob)frontier/**/*.json",
                                               ":(glob)scripts/**/*.py", ":(glob)scripts/**/*.json"] + EXCLUDE, k=1)
    res["code"] = None
    if code:
        h = code[0]["commit"]
        res["code"] = dict(code[0], position_by_date=rank.get(h), is_root=h in root,
                           arcs_sharing_commit=share.get(h, 0))
    info = first_matches(r"[Ff]igure[- ]eight|\bm004\b", "igure[- ]eight|m004", allpaths, k=3)
    res["figure_eight_anywhere (information)"] = [dict(e, position_by_date=rank.get(e["commit"]),
                                                       is_root=e["commit"] in root) for e in info]
    res["windowed"] = "each matched line windowed to 120 characters around its match; neighbouring lines not stored"
    save("dates_full", res)



if __name__ == "__main__":
    t0 = time.time()
    part_dates()
    print("done %.0fs" % (time.time() - t0), flush=True)
