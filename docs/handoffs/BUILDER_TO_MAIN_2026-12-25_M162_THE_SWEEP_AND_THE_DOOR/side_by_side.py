"""The absence sweep's old way and its new one, side by side, on every head this clone holds (main's M162, 2026-12-25).
The old way is the script as it stood at 715692493, read from git; the new one is the script beside the repository's root.

    python3 side_by_side.py ROOT > side_by_side_out.txt        # on a checkout nobody writes to: both ways read the working tree as well"""
import hashlib
import json
import pathlib
import subprocess
import sys
import time
import types

ROOT = pathlib.Path(sys.argv[1]).resolve()
OLD = subprocess.run(["git", "-C", str(ROOT), "show", "715692493:scripts/checks/absence_sweep.py"], capture_output=True, text=True, check=True).stdout


def load(name, text):
    m = types.ModuleType(name)
    m.__file__ = str(ROOT / "scripts" / "checks" / "absence_sweep.py")
    exec(compile(text, name, "exec"), m.__dict__)
    return m


old, new = load("old", OLD), load("new", (ROOT / "scripts" / "checks" / "absence_sweep.py").read_text())
# the self-test's own four; a common word; a term with letters outside ASCII; two regular expressions; one that only names hold
TERMS = [("B1203_two_probes", 0), ('"553/64":mp.mpf(553)/64', 0), ("absence_sweep", 0), ("ZQX_no_such_word_9f2c", 0), ("golden", 0), ("Müller", 0),
         (r"B20[67][0-9]_", 1), (r"trace.{0,20}(one|1) *(mod|\(mod)", 1)]
H = new.heads()
old.heads = new.heads = lambda: list(H)                    # one list of heads for both: a push in the middle of the first run moved two of them
trees = {s for _, s in H}
files = [b for s in trees for b, _ in new._tree(s) if b]
print("heads %d, different commits among them %d; files on them %d, different files %d" % (len(H), len(trees), sum(len(new._tree(s)) for _, s in H), len(set(files))))
same = True
for term, rx in TERMS:
    t0 = time.time(); a = old.sweep(term, bool(rx)); t1 = time.time(); b = new.sweep(term, bool(rx)); t2 = time.time()
    same &= a == b
    print("%-42s %-5s the reports are equal: %s | hits in contents %6d, in names %5d | sha256 of the report %s = %s | old %6.1f s, new %5.1f s" % (
        term, "regex" if rx else "text", a == b, sum(len(h["content"]) for h in a["heads"]), sum(len(h["filenames"]) for h in a["heads"]),
        *(hashlib.sha256(json.dumps(x, sort_keys=True).encode()).hexdigest()[:12] for x in (a, b)), t1 - t0, t2 - t1), flush=True)
print("ALL EQUAL:", same)
