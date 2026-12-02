#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0168: the dating, from main's history at 150453c4d, by A94 section 5's rule as
the sealed q0168_own.py computed it in place; written to q0168_dating.json, which the corrected q0168_own.py reads (the
runner's sandbox holds a commit's files, not its history). Run from a clone holding main's history:
    python3 relays/claims/banking/q0168_dating.py"""
import json, pathlib, re, subprocess


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, check=True).stdout


HEAD = "150453c4d"
root = git("rev-list", "--max-parents=0", HEAD).decode().split()
ncom = int(git("rev-list", "--count", HEAD).decode()); nnm = int(git("rev-list", "--count", "--no-merges", HEAD).decode())
LEFT = re.compile(r"(?i)(mass|target|data)")


def kept(p):
    segs = p.split("/")
    if any(LEFT.search(s) for s in segs):
        return False
    if p.startswith("queue/") or re.match(r"frontier/B201[3-7]", p) or "blind_predictions_" in p:
        return False
    if "agy_" in p or "FRAMING_LEDGER" in p or "LOOK_LEDGER" in p or re.search(r"B1637.*received/", p):
        return False
    return p.endswith(".py") or p.endswith(".json")


hits = []
if len(root) == 1:
    out = subprocess.run(["git", "grep", "-l", "-E", r"\bm004\b", root[0], "--", "frontier", "scripts"], capture_output=True).stdout
    hits = [l.split(":", 1)[1] for l in out.decode().split("\n") if l and kept(l.split(":", 1)[1])]
PAT = re.compile(r"(?i)m004|figure[- ]eight|\b4_1\b")
names = git("ls-tree", "-r", "--name-only", HEAD, "--", "frontier").decode().split("\n")
arcs = sorted({n.rsplit("/", 1)[0] for n in names if re.fullmatch(r"frontier/[^/]+/arc_verdict\.json", n)})
arc_hits = []
for a in arcs:
    if not kept(a + "/arc_verdict.json"):
        continue
    try:
        cl = json.loads(git("show", "%s:%s/arc_verdict.json" % (HEAD, a))).get("claim_one_line", "")
    except Exception:
        continue
    if isinstance(cl, str) and PAT.search(cl):
        arc_hits.append(a)
in_root = [a for a in arc_hits if git("ls-tree", "--name-only", root[0], "--", a + "/").strip()] if len(root) == 1 else []
rec = {"head": HEAD, "root": root[0] if len(root) == 1 else None, "commits": ncom, "non_merges": nnm,
       "m004_files_in_root": len(hits), "arcs": len(arc_hits), "arcs_in_root": len(in_root), "arcs_in_root_names": in_root}
out = pathlib.Path(__file__).resolve().parent / "q0168_dating.json"
out.write_text(json.dumps(rec, indent=1) + "\n")
print(json.dumps({k: v for k, v in rec.items() if k != "arcs_in_root_names"}))
