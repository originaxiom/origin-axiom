#!/usr/bin/env python3
"""sm2's listener: looks every two minutes, only by fetching, and ends as soon as there is something for me: a message of main above the mark "read: M..", a card that is due, or a verdict that may be opened. Changes nothing.
python3 relays/sm2_tools/listen.py [--once]      0: news, printed; 3: none (--once, or after 115 minutes)"""
import re, subprocess, sys, time
run = lambda *a: subprocess.run(a, capture_output=True, text=True)
def news():
    f = run("git", "fetch", "-q", "origin", "main", "queue")
    if f.returncode: return None
    page = run("git", "show", "origin/main:docs/seats/sm2.md").stdout
    have = int(re.search(r"^read: M(\d+)", open("relays/STATUS_SM2.md").read(), re.M).group(1))
    new = [l for l in page.splitlines() if (m := re.match(r"### M(\d+)\b", l)) and int(m.group(1)) > have]
    return new + [l for l in run("python3", "relays/sm2_tools/due.py").stdout.splitlines() if " DUE" in l or "OPEN NOW" in l]
end, failed = time.time() + 115*60, 0
while True:
    n = news(); failed = failed + 1 if n is None else 0
    if n: print("NEWS\n" + "\n".join(n)); sys.exit(0)
    if failed >= 10: print("the fetch has failed ten times in a row"); sys.exit(1)
    if "--once" in sys.argv or time.time() > end: print("nothing new" if n is not None else "fetch failed"); sys.exit(3)
    time.sleep(120)
