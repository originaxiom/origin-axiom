#!/usr/bin/env python3
"""sm2: what is at banking and not answered by me, and which of my sealed verdicts may be opened. Reads the queue's records only, no verdict and no seat's branch.
git fetch origin queue ; python3 relays/sm2_tools/due.py"""
import json, subprocess
# [2026-12-30] it read one sentence of the notices and missed the other ("both seals first sighted"), so that three verdicts lay closed for up to three days; it reads the sightings now.
git = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True).stdout
mine = set(git("ls-tree", "-r", "--name-only", "HEAD", "relays/claims/banking/").split()); names = [n for n in git("ls-tree", "--name-only", "origin/queue", "queue/cards/").split() if n.endswith(".json")]
last = {}; sight = {}
for l in git("show", "origin/queue:queue/SIGHTINGS.jsonl").splitlines():
    d = json.loads(l)
    if d.get("what") == "seal": sight.setdefault(d["path"].split("SEAL_")[1][:5], set()).add(d["branch"])
for l in git("show", "origin/queue:queue/NOTICES.jsonl").splitlines():
    n = json.loads(l)
    if n.get("card") and "at banking: seals sighted" in n.get("text", ""): last[n["card"]] = n["text"]
for n in names:
    c = json.loads(git("show", "origin/queue:" + n)); i = c["id"]
    if c["status"] != "AT_BANKING": continue
    seal, ver = "relays/claims/banking/SEAL_%s.txt" % i in mine, "relays/claims/banking/VERDICT_%s.json" % i in mine; t = last.get(i, "")
    print(i, "DUE: not sealed by me" if not seal else "verdict open, not settled" if ver else "OPEN NOW" if len(sight.get(i, ())) >= 2 else "sealed, waits for the round", "| seals seen:", sorted(sight.get(i, ())))
