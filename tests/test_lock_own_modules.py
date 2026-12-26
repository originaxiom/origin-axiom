"""2026-11-29 (main's M96; register row P-885): the arcs' locks import their own modules as their own.

B1968's lock imported `reach` bare, inside its test; B2003 defines a `reach` too, and its lock, collected after B1968's,
put its folder first on sys.path, so in the full suite B1968's lock ran B2003's reach and failed, and every landing was
refused on it. The seven locks that imported, by bare name, a module of their own folder that another arc defines now
load it by its path under their arc's name. The checker (scripts/checks/bare_imports.py, the gate `lock-own-modules`)
finds none on the record; on a tree built here it finds each kind, and passes each twin."""
import importlib.util
import os
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("bare_imports_under_test", ROOT / "scripts" / "checks" / "bare_imports.py")
BI = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(BI)
sys.path.insert(0, str(ROOT / "scripts" / "gates"))
import gates  # noqa: E402

OWN = ("def _own(name):\n    import importlib.util\n    s = importlib.util.spec_from_file_location('b1__' + name, HERE / (name + '.py'))\n"
       "    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m\n")


def _tree(tmp_path, lock, extra=None):
    files = {"frontier/B1_a/verification/m.py": "X = 1\n", "frontier/B1_a/verification/solo.py": "X = 2\n",
             "frontier/B2_b/verification/m.py": "X = 3\n", "frontier/B1_a/verification/test_b1_a.py": lock, **(extra or {})}
    for rel, text in files.items():
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text(text, encoding="utf-8")
    return tmp_path


def test_no_lock_on_the_record_imports_its_own_module_bare_where_another_arc_defines_it():
    assert BI.collisions(ROOT) == []
    assert gates.GATES["lock-own-modules"]() [0] is True


def test_a_bare_import_of_an_own_module_another_arc_defines_is_found_and_its_twins_pass(tmp_path):
    head = "import sys, pathlib\nHERE = pathlib.Path(__file__).resolve().parent\nsys.path.insert(0, str(HERE))\n"
    found = {
        "at module level": head + "import m\n",
        "inside a test, as B1968's was": head + "def test_x():\n    import m as M\n    assert M.X\n",
        "as from-import": head + "from m import X\n",
        "dotted": head + "import m.sub\n",
        "another arc's copy in a subfolder": head + "import solo\n",
    }
    for i, (case, lock) in enumerate(found.items()):
        extra = {"frontier/B3_c/verification/referee/solo.py": "X = 4\n"} if "subfolder" in case else None
        got = BI.collisions(_tree(tmp_path / str(i), lock, extra))
        assert [(g[0], g[2], g[3]) for g in got] == [("frontier/B1_a/verification/test_b1_a.py", "solo" if extra else "m",
                                                     ["B3_c"] if extra else ["B2_b"])], (case, got)
    passes = {
        "loaded by its path under its arc's name": head + OWN + "M = _own('m')\n",
        "a name only this arc defines": head + "import solo\n",
        "a name not of its folder (another arc's, on purpose)": head + "import json, numpy\n",
    }
    for i, (case, lock) in enumerate(passes.items()):
        assert BI.collisions(_tree(tmp_path / ("p%d" % i), lock)) == [], case


def test_the_gate_and_the_command_fail_on_it(tmp_path, monkeypatch):
    root = _tree(tmp_path, "import sys, pathlib\nHERE = pathlib.Path(__file__).resolve().parent\nimport m\n")
    monkeypatch.setattr(gates, "ROOT", str(root))
    ok, why = gates.gate_lock_own_modules()
    assert ok is False and "test_b1_a.py:3 imports m bare" in why
    r = subprocess.run([sys.executable, "-B", str(ROOT / "scripts" / "checks" / "bare_imports.py"), "--root", str(root)],
                       capture_output=True, text=True)
    assert r.returncode == 1 and "1 bare import(s)" in r.stdout
    r = subprocess.run([sys.executable, "-B", str(ROOT / "scripts" / "checks" / "bare_imports.py"), "--root"],
                       capture_output=True, text=True)
    assert r.returncode == 2 and "needs a value" in r.stderr


def test_the_seven_mended_locks_load_their_own_module_under_their_arcs_name():
    for arc, name in (("B1916", "plants"), ("B1917", "hecke_s2"), ("B1918", "step3_norm"), ("B1919", "seat_formula"),
                      ("B1919", "step3_norm"), ("B1921", "step3_norm"), ("B1965", "scan"), ("B1968", "reach")):
        lock, = [p for p in ROOT.glob("frontier/%s_*/verification/test_b*.py" % arc) if "_own(" in p.read_text()]
        assert '_own("%s")' % name in lock.read_text(), (arc, name)


def _guard():
    spec = importlib.util.spec_from_file_location("root_conftest_under_test", ROOT / "conftest.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_the_guard_fails_a_test_that_leaves_shared_state_changed_and_restores_it(tmp_path, monkeypatch):
    import mpmath
    import pytest
    C = _guard()
    for change, words in ((lambda: sys.argv.append("--left"), "sys.argv was"),
                          (lambda: os.chdir(tmp_path), "the working directory was"),
                          (lambda: sys.modules.__setitem__("b1968_probe_mod", sys.modules["os"]), None)):
        argv, cwd = list(sys.argv), os.getcwd()
        g = C.guard()
        next(g)
        change()
        if words is None:                               # a new module, not of an arc, changes nothing the guard reads
            with pytest.raises(StopIteration):
                next(g)
            continue
        with pytest.raises(pytest.fail.Exception) as e:
            next(g)
        assert words in str(e.value) and "restored for the next test" in str(e.value)
        assert sys.argv == argv and os.getcwd() == cwd                # restored before it fails
    # an arc's module replaced under its name, as B2003's reach stood in for B1968's
    fake = type(sys)("reach")
    fake.__file__ = str(ROOT / "frontier" / "B1968_x" / "verification" / "reach.py")
    other = type(sys)("reach")
    other.__file__ = str(ROOT / "frontier" / "B2003_y" / "verification" / "reach.py")
    monkeypatch.setitem(sys.modules, "reach", fake)
    g = C.guard()
    next(g)
    sys.modules["reach"] = other
    with pytest.raises(pytest.fail.Exception) as e:
        next(g)
    assert "sys.modules[reach] was" in str(e.value) and "B2003_y" in str(e.value)
    # mpmath's precision is restored, not failed on
    g = C.guard()
    next(g)
    prec = mpmath.mp.prec
    mpmath.mp.dps = 300
    with pytest.raises(StopIteration):
        next(g)
    assert mpmath.mp.prec == prec


def test_no_program_has_the_name_of_an_installed_module(tmp_path):
    """main's M198: B2078's six.py was given to every test after it in the place of the library"""
    import importlib.metadata
    here = {n for n in importlib.metadata.packages_distributions() if n.isidentifier()}
    held = ['scripts/stepb/outcome.py']                       # B1825's preregistration holds it by its name; trio's `outcome` is installed on main's machine, and nothing here imports trio
    assert BI.hiding(ROOT) == [] and [p for p in BI.hiding(ROOT, here) if p not in held] == []
    _tree(tmp_path, "", {"frontier/B1_a/verification/six.py": "", "frontier/B2_b/verification/random.py": "", "scripts/in_six.py": "", "docs/numpy.py": ""})
    assert BI.hiding(tmp_path) == ["frontier/B1_a/verification/six.py", "frontier/B2_b/verification/random.py"]
