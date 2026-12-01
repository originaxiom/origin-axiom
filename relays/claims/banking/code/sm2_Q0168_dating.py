#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0168, the dating rule of A94 section 5, rerun on main's own history with my own code.
Standard library and git. NOT a decisive script: the rerun's tree holds no history, so this runs in a full clone of
main and its output is committed beside it (as for Q0119).

    python3 relays/claims/banking/code/sm2_Q0168_dating.py [REV]   # REV defaults to 150453c4d, A94's record

The record (A94 section 5): every non-merge commit reachable from REV, ordered by committer date, ties by topological
order; renames off; never opened: any path with a segment containing "mass", "target" or "data" (any case),
T8.targets, docs/THE_PRICE_OF_THE_NINETEEN.md, queue/, frontier/B2013* to frontier/B2017*, blind_predictions_*.json,
frontier/B1827_the_framing_ledger/verification/readers/A6_the_existential_question.md. Added lines are matched as they
stand in main's .py and .json outside relays/, and digit-masked ("#") everywhere else.
Computed: the root(s); the arc proxy (the first arc whose arc_verdict.json claim_one_line at REV matches
m004|figure[- ]eight|\b4_1\b, case-insensitive, or with no verdict file whose digit-masked FINDINGS.md first line
matches [Ff]igure[- ]eight, dated by the first commit adding a file under its directory); the code proxy (the first
commit adding a line matching \bm004\b to a .py or .json under frontier/ or scripts/); the deciding commit (the
earlier); and, for each of the five restrictions, its first match and whether it is strictly older than the deciding
commit (before) or not (after).
"""
import json, re, subprocess, sys

REV = sys.argv[1] if len(sys.argv) > 1 else "150453c4d"
def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, errors="replace", check=True).stdout

PAT = {
    "orientable": r"(?<![Nn]on-)(?<![Nn]on)\b[Oo]rientable\b|\bis_orientable\b|\bOrientable(Cusped|Closed)Census\b",
    "a knot complement in S^3": r"\b[Kk]not (complement|exterior)s?\b|\b[Cc]omplement of (a|the) knot\b|\bCensusKnots\b|\bknot_complement\b",
    "unimodular": r"\b[Uu]nimodular\b|\b[Dd]eterminant (one|minus one|plus or minus one)\b|\b[SG]L\([2#], ?Z\)",
    "two letters": r"\b[Tt]wo[- ]letters?\b|\b[Bb]inary (alphabet|substitution)s?\b|\b[Tt]wo symbols\b|\b[Aa]lphabet of two\b",
    "the sign": r"(?<![\w+\-−])\+RL\b|\b[Pp]ositive trace\b|\b[Tt]race is positive\b",
}
# git -G candidates (POSIX ERE, a superset of each pattern: the Python pattern decides)
CAND = {"orientable": "rientable", "a knot complement in S^3": "[Kk]not.(complement|exterior)|omplement of (a|the) knot|CensusKnots|knot_complement",
        "unimodular": "nimodular|eterminant (one|minus one|plus or minus one)|[SG]L\\([2-9#], ?Z\\)",
        "two letters": "wo.letter|inary (alphabet|substitution)|wo symbols|lphabet of two",
        "the sign": "\\+RL|ositive trace|race is positive"}

def excluded(path):
    segs = path.split("/")
    if any(w in s.lower() for s in segs for w in ("mass", "target", "data")): return True
    if path in ("T8.targets", "docs/THE_PRICE_OF_THE_NINETEEN.md",
                "frontier/B1827_the_framing_ledger/verification/readers/A6_the_existential_question.md"): return True
    if path.startswith("queue/"): return True
    if re.match(r"frontier/B201[3-7]", path): return True
    if re.match(r"blind_predictions_.*\.json$", segs[-1]): return True
    return False

def as_read(path, line):
    if path.endswith((".py", ".json")) and not path.startswith("relays/"): return line
    return re.sub(r"\d", "#", line)

# ---- the record: order and position
rows = git("log", "--no-merges", "--format=%H %ct", "--topo-order", "--reverse", REV).split("\n")
rows = [r.split() for r in rows if r]
topo = {h: i for i, (h, _) in enumerate(rows)}
when = {h: int(t) for h, t in rows}
order = sorted(when, key=lambda h: (when[h], topo[h]))
pos = {h: i for i, h in enumerate(order)}
roots = git("rev-list", "--max-parents=0", REV).split()
allc = int(git("rev-list", "--count", REV))
print("record %s: %d commits, %d not merges; roots %s; the oldest by committer date: %s" % (REV, allc, len(order), [r[:9] for r in roots], order[0][:9]))

def added_lines(h, paths=None):
    out = git("show", "--no-renames", "--format=", "-U0", "--no-color", h, *(["--"] + paths if paths else []))
    path = None
    for ln in out.split("\n"):
        if ln.startswith("+++ "):
            path = ln[6:] if ln.startswith("+++ b/") else None
        elif ln.startswith("+") and not ln.startswith("+++") and path is not None:
            yield path, ln[1:]

def first_match(rx, cand, path_ok=lambda p: True, plain=False, limit=None):
    hs = git("log", "--no-merges", "--no-renames", "--format=%H", "-G" + cand, REV).split()
    hs = sorted(set(hs), key=lambda h: pos[h])
    hits = []
    for h in hs:
        for p, ln in added_lines(h):
            if excluded(p) or not path_ok(p): continue
            s = ln if plain else as_read(p, ln)
            m = re.search(rx, s)
            if m:
                hits.append((h, p, s[max(0, m.start() - 40):m.end() + 40].strip()))
                break
        if hits and len(hits) >= (limit or 1): break
    return hits

# ---- the arc proxy
arcs = sorted({p.split("/")[1] for p in git("ls-tree", "-r", "--name-only", REV, "frontier/").split() if p.count("/") >= 2})
named = []
for a in arcs:
    try:
        v = json.loads(git("show", "%s:frontier/%s/arc_verdict.json" % (REV, a)))
        hit = bool(re.search(r"m004|figure[- ]eight|\b4_1\b", str(v.get("claim_one_line", "")), re.I))
    except Exception:
        try:
            first = git("show", "%s:frontier/%s/FINDINGS.md" % (REV, a)).split("\n")[0]
            hit = bool(re.search(r"[Ff]igure[- ]eight", re.sub(r"\d", "#", first)))
        except Exception:
            hit = False
    if hit: named.append(a)
def arc_date(a):
    hs = git("log", "--no-merges", "--no-renames", "--diff-filter=A", "--format=%H", REV, "--", "frontier/%s" % a).split()
    return min(hs, key=lambda h: pos[h])
arc_first = {a: arc_date(a) for a in named}
arc = min(named, key=lambda a: pos[arc_first[a]])
arc_c = arc_first[arc]
sharing = sorted(a for a in arcs if git("log", "--no-merges", "--diff-filter=A", "--format=%H", REV, "--", "frontier/%s" % a).split()[-1:] == [arc_c])
print("arc proxy: %d arcs name m004 / the figure-eight; the first is %s, its first file in %s (position %d, root: %s); arcs whose"
      " first file is in that commit: %s" % (len(named), arc, arc_c[:9], pos[arc_c], arc_c in roots, sharing))
# ---- the code proxy
code = first_match(r"\bm004\b", "m004", path_ok=lambda p: p.startswith(("frontier/", "scripts/")) and p.endswith((".py", ".json")), plain=True)
code_c = code[0][0]
print("code proxy: %s (position %d), %s" % (code_c[:9], pos[code_c], code[0][1]))
dec = min((arc_c, code_c), key=lambda h: pos[h])
days = (when[code_c] - when[arc_c]) / 86400
print("deciding commit: %s (%s), position %d, root: %s; the code proxy comes %.1f days after the arc proxy"
      % (dec[:9], "arc" if dec == arc_c else "code", pos[dec], dec in roots, days))
# ---- the five restrictions
marks = {}
for r, rx in PAT.items():
    hits = first_match(rx, CAND[r], limit=3)
    h0 = hits[0][0] if hits else None
    marks[r] = "before" if h0 is not None and pos[h0] < pos[dec] else "after"
    print("%s: first matches %s; first in the root: %s; %.1f days after the deciding commit; stated %s"
          % (r, [(h[:9], p) for h, p, _ in hits], h0 in roots, (when[h0] - when[dec]) / 86400 if h0 else float("nan"), marks[r]))
print("DATING: the deciding commit is the root, so no commit is older and the before-or-after test is empty: %s; every"
      " restriction stated after: %s" % (dec in roots and pos[dec] == 0, all(v == "after" for v in marks.values())))
