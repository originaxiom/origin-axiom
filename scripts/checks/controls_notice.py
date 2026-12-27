#!/usr/bin/env python3
"""Does each gate's control notice when its gate is dead? (P-808, 2026-12-27; the count was first made on 2026-11-11.)

    python3 scripts/checks/controls_notice.py [gate ...]          some minutes for all, three at a time; HEAD is read, in a copy of its own

tests/GATE_CONTROLS.json names for every gate a test that makes it fail.  Such a test can ask the gate's helper and never the gate, and then it passes whatever the gate does.  So one gate
after the other is made to answer "ok" to everything, in a clone that is thrown away, and its control is run.  Listed are the controls that pass all the same, and those that are red with
their gate alive.  Exit 1 if there is one of either."""
import concurrent.futures as cf, json, os, pathlib, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[2]
DEAD = '''

_DEAD = os.environ.get("DEAD_GATE")
if _DEAD in GATES:
    _was = GATES[_DEAD]
    def _dead(*a, **k): return True, "ok"
    for _n in [n for n, f in list(globals().items()) if f is _was or f is getattr(_was, "__wrapped__", None)]: globals()[_n] = _dead
    GATES[_DEAD] = _dead
'''
def main(names):
    with tempfile.TemporaryDirectory() as tmp:
        copy = pathlib.Path(tmp) / "copy"; subprocess.run(["git", "clone", "-q", "--shared", str(ROOT), str(copy)], check=True)
        subprocess.run(["git", "-C", str(copy), "checkout", "-q", "--detach", subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()], check=True)
        p = copy / "scripts" / "gates" / "gates.py"; t = p.read_text(encoding="utf-8"); i = t.rindex('\nif __name__ == "__main__"'); p.write_text(t[:i] + DEAD + t[i:], encoding="utf-8")
        reg = json.loads((copy / "tests" / "GATE_CONTROLS.json").read_text(encoding="utf-8")); reg = {g: r for g, r in reg.items() if not names or g in names}
        def run(g, dead):
            env = {k: v for k, v in os.environ.items() if k != "DEAD_GATE"}; env.update({"DEAD_GATE": g} if dead else {})
            return subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "-x", reg[g]], cwd=copy, capture_output=True, text=True, env=env, timeout=1200).returncode
        with cf.ThreadPoolExecutor(3) as ex: off = dict(zip(reg, ex.map(lambda g: run(g, True), reg))); on = dict(zip(reg, ex.map(lambda g: run(g, False), reg)))
    blind, red = [g for g in reg if off[g] == 0], [g for g in reg if on[g] != 0]
    print("%d controls; %d notice that their gate is dead; %d do not; %d are red with their gate alive" % (len(reg), sum(off[g] == 1 for g in reg), len(blind), len(red)))
    for g in blind: print("   passes with its gate dead: %s, %s" % (g, reg[g]))
    for g in red: print("   red with its gate alive: %s, %s" % (g, reg[g]))
    return 1 if blind or red else 0
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
