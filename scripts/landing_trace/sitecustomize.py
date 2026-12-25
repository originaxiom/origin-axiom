"""The recorder of scripts/landing_tests.py --build (main's M158, 2026-12-25). Python loads a module of this name at its start,
in every child process too, when this folder is on PYTHONPATH. Without LANDING_TRACE and LANDING_ROOT it does nothing.
It writes one line for each thing asked for the first time: R a file read, W written, D a folder listed, X a command run."""
import os, sys
_d, _r = os.environ.get("LANDING_TRACE"), os.environ.get("LANDING_ROOT")
if _d and _r:
    _r = os.path.realpath(_r) + os.sep; _seen = set(); _busy = [False]
    def _say(kind, what):
        k = (kind, what)
        if k in _seen: return
        _seen.add(k); _busy[0] = True
        try:
            fd = os.open(os.path.join(_d, "%d.txt" % os.getpid()), os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644); os.write(fd, ("%s\t%s\n" % (kind, what.replace("\n", " ")[:600])).encode("utf-8", "replace")); os.close(fd)
        finally: _busy[0] = False
    def _in(p):
        try:
            if isinstance(p, int): return None
            p = os.path.abspath(os.fsdecode(p)); return p[len(_r):] if p.startswith(_r) else ("." if p + os.sep == _r else None)
        except Exception: return None
    def _hook(ev, a):
        if _busy[0]: return
        if ev == "open":
            p = _in(a[0])
            if p and not p.startswith(".git/") and "__pycache__" not in p and not p.endswith(".pyc"): _say("W" if isinstance(a[1], str) and a[1][:1] in "wax" else "R", p)
        elif ev in ("os.listdir", "os.scandir"):
            p = _in(a[0] if a[0] is not None else ".")
            if p is not None and "__pycache__" not in p: _say("D", p)
        elif ev == "subprocess.Popen":
            try: v = " ".join(map(os.fsdecode, a[1])) if not isinstance(a[1], (str, bytes)) else os.fsdecode(a[1])
            except Exception: v = repr(a[1])
            _say("X", (_in(a[2]) or str(a[2]) if a[2] else ".") + " :: " + v)
    sys.addaudithook(_hook)
