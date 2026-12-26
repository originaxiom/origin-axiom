"""The author's ruling of 2026-10-29 (WORKING_RULES, items 1 and 4; register rows P-407, P-885), asked of the verdict files from arc B%d on.

`labels`: a list; each entry is one thing the arc says, with its label, its scope and its evidence:
    {"label": "FORCED", "of": "the number of copies", "scope": "within frame E", "by": "B2085", "for": "any comparable object"}
  FORCED (with `for`: "any comparable object" or "this object"), ADMITTED, CHOSEN, FITTED; for a negative EXCLUDED (by an argument) or
  NOT FOUND (a declared search's null); RECORD for a review or a process arc that says nothing about the object.
  OTHER, with `why`, where none of these fits: a value measured and not derived, a question left open, a conjecture. It is accepted like the rest and is
  counted, so that a kind that comes back can be given its own word by the author. No arc is refused for being of a new kind; it is asked to say so.
`opens_frame`: true or false. An arc that opens a frame has a CARD.md with the five parts of the ruling, committed before its FINDINGS.md.

    python3 scripts/checks/claim_labels.py          the count of labels over the arcs that carry them
"""
import collections
import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
FROM = 2089
__doc__ = __doc__ % FROM
LABELS = ("FORCED", "ADMITTED", "CHOSEN", "FITTED", "EXCLUDED", "NOT FOUND", "RECORD", "OTHER")
FOR = ("any comparable object", "this object")
PARTS = {"the continuous configurations": r"continuous", "the discrete choices": r"discrete", "the outputs": r"outputs?",
         "the conditions": r"conditions?", "the null": r"null"}


def label_problems(d):
    """what is wrong with one verdict file's labels"""
    arc, got = d.get("id", "?"), d.get("labels")
    if not isinstance(got, list) or not got:
        return ["%s: no `labels`: each claim says FORCED, ADMITTED, CHOSEN or FITTED" % arc]
    bad, names = [], [x.get("label") if isinstance(x, dict) else None for x in got]
    for x, name in zip(got, names):
        if name not in LABELS:
            bad.append("%s: %r is none of the labels" % (arc, name))
            continue
        if name == "RECORD":
            continue
        missing = [k for k in ("of", "scope", "by") if not str(x.get(k) or "").strip()]
        if missing:
            bad.append("%s: %s without %s" % (arc, name, ", ".join(missing)))
        if name == "OTHER" and not str(x.get("why") or "").strip():
            bad.append("%s: OTHER does not say why none of the labels fits (`why`)" % arc)
        if name == "FORCED" and x.get("for") not in FOR:
            bad.append("%s: FORCED does not say for what (`for`: %s)" % (arc, " or ".join(FOR)))
    verdict = str(d.get("verdict", ""))
    if verdict.startswith("NEGATIVE") and not {"EXCLUDED", "NOT FOUND", "OTHER"} & set(names):
        bad.append("%s: a NEGATIVE says EXCLUDED or NOT FOUND, or OTHER and why" % arc)
    return bad


def _first(root, path):
    r = subprocess.run(["git", "-C", str(root), "log", "--diff-filter=A", "--format=%H", "--", path], capture_output=True, text=True, timeout=60)
    return (r.stdout.split() or [None])[-1]


def frame_problems(d, folder, root):
    """what is wrong with an arc's word on its frame"""
    arc, says = d.get("id", "?"), d.get("opens_frame")
    if says not in (True, False):
        return ["%s: `opens_frame` is not said (true or false)" % arc]
    if not says:
        return []
    card = folder / "CARD.md"
    if not card.is_file():
        return ["%s opens a frame and has no CARD.md" % arc]
    heads = "\n".join(re.findall(r"^#+ .*$", card.read_text(encoding="utf-8"), re.M))
    bad = ["%s: the frame's card has no heading for %s" % (arc, name) for name, pat in PARTS.items() if not re.search(r"\b%s\b" % pat, heads, re.I)]
    rel = folder.relative_to(root).as_posix()
    c, f = _first(root, rel + "/CARD.md"), _first(root, rel + "/FINDINGS.md")
    if f and (not c or c == f or subprocess.run(["git", "-C", str(root), "merge-base", "--is-ancestor", c, f], capture_output=True).returncode != 0):
        bad.append("%s: the frame's card was not committed before its FINDINGS.md" % arc)
    return bad


def read(root=ROOT, since=FROM):
    """[(verdict file's content, folder)] of the arcs from `since` on"""
    out = []
    for f in sorted(pathlib.Path(root).glob("frontier/B*/arc_verdict.json")):
        m = re.match(r"B(\d+)", f.parent.name)
        if m and int(m.group(1)) >= since:
            out.append((json.loads(f.read_text(encoding="utf-8")), f.parent))
    return out


def problems(root=ROOT, since=FROM):
    """(what is wrong, how many arcs were read, the count of labels)"""
    bad, count, arcs = [], collections.Counter(), read(root, since)
    for d, folder in arcs:
        bad += label_problems(d) + frame_problems(d, folder, pathlib.Path(root))
        count.update(x["label"] for x in d.get("labels") or [] if isinstance(x, dict) and x.get("label") in LABELS)
    return bad, len(arcs), count


if __name__ == "__main__":
    bad, n, count = problems()
    print("%d arc(s) from B%d on: %s" % (n, FROM, ", ".join("%s %d" % kv for kv in count.most_common()) or "no label yet"))
    print("\n".join(bad))
