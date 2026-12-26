#!/usr/bin/env python3
"""The arcs' locks import their own modules as their own (main's M96, 2026-11-29; register row P-885).

An arc's lock, frontier/B<n>_<slug>/verification/test_b*.py, puts its folder on sys.path and imports the modules beside
it by bare name. A bare import takes the first module of that name: one already imported, or the first folder on
sys.path that holds it. Other arcs put their folders on sys.path too, and 46 module names are defined by more than one
arc. In the full suite B1968's `import reach` took B2003's reach, and every landing was refused on it.

THE RULE: a lock imports no module of its own folder by bare name when another arc also defines a module of that name
(a .py of that name anywhere under another arc's folder). It loads it by its path instead, under a name of its own arc,
as the seven locks mended at M96 do (their `_own`). A name only one arc defines may still be imported bare.

ADDED 2026-12-25 (main's M163): THE SAME AMONG ALL THE SUITE'S FILES. tests/test_b540.py puts its arc's folder on the path and imports
its `flow`; the wave tools, loaded by another test, imported their own `flow` bare and were given that one; the test failed when it was
loaded, and with it the run of every test. The rule above reads an arc's lock and its own folder, and saw nothing. `clashes` follows
every file of the suite (pyproject's testpaths) into the files it loads in its own process, and names each module two of them import
bare when the files they mean are not the same, byte for byte. Two copies of one file are let through: either answers alike.

ADDED 2026-12-26 (main's M198): NO PROGRAM HIDES AN INSTALLED MODULE. B2078 had a program called six.py; once its folder stood on sys.path, every
test after it that drew a figure was given it in the place of the library of that name. `hiding` names each program under frontier/, scripts/ and
tests/ that has the name of a module of Python's own or of one in INSTALLED. That list is written down and not asked of the machine, so that the
answer is the same everywhere; the test asks the machine besides.

    python3 scripts/checks/bare_imports.py [--root REPO]      # exit 0 when no lock does; 1 with each that does
"""
import ast
import collections
import hashlib
import importlib.util
import os
import pathlib
import sys
import warnings

ROOT = pathlib.Path(__file__).resolve().parents[2]
INSTALLED = frozenset("""numpy scipy sympy mpmath matplotlib pylab mpl_toolkits networkx pandas snappy snappy_manifolds spherogram knot_floer_homology plink low_index
    FXrays cypari regina sage flint gmpy2 numba joblib sklearn torch h5py tqdm tabulate pytest pluggy iniconfig packaging execnet xdist six yaml toml regex requests
    urllib3 certifi idna charset_normalizer PIL kiwisolver contourpy cycler dateutil pyparsing fontTools setuptools pip wheel pkg_resources attr attrs colorama click
    jinja2 markupsafe pygments psutil IPython traitlets decorator pypdf reportlab openpyxl lxml cffi pycparser cryptography typing_extensions""".split())


def _bare(tree):
    """(name, line) of each absolute import in the tree, at any depth: `import a.b` and `from a import b` give a"""
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                yield a.name.split(".")[0], node.lineno
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            yield node.module.split(".")[0], node.lineno


def collisions(root=ROOT):
    """[(lock, line, name, [the other arcs that define it])]: each bare import, by an arc's lock, of a module of its own
    folder that another arc also defines"""
    root = pathlib.Path(root)
    arcs = collections.defaultdict(set)                       # module name -> the arcs whose folder holds a .py of it
    for p in root.glob("frontier/*/**/*.py"):
        arcs[p.stem].add(p.relative_to(root).parts[1])
    out = []
    for lock in sorted(root.glob("frontier/B*/verification/test_b*.py")):
        arc, own = lock.relative_to(root).parts[1], {p.stem for p in lock.parent.glob("*.py")}
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                tree = ast.parse(lock.read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeDecodeError):
            continue
        for name, line in _bare(tree):
            others = sorted(arcs.get(name, set()) - {arc})
            if name in own and others:
                out.append((str(lock.relative_to(root)), line, name, others))
    return out


def hiding(root=ROOT, names=None):
    """the programs under frontier/, scripts/ and tests/ that have the name of an installed module: once their folder is on the path they are taken for it"""
    names = (INSTALLED | set(sys.stdlib_module_names)) if names is None else set(names)
    return sorted(p.relative_to(root).as_posix() for top in ("frontier", "scripts", "tests") for p in (pathlib.Path(root) / top).rglob("*.py") if p.stem in names)


def suite_files(root=ROOT):
    """the files a full run collects, by pyproject's testpaths: tests/test_*.py, and the arcs' locks"""
    root = pathlib.Path(root)
    return sorted(str(p.relative_to(root)) for g in ("tests/**/test_*.py", "frontier/B*/verification/test_b*.py") for p in root.glob(g))


def _loaded(rel, text, root, ir):
    """({name imported bare: the files of that name this file points at}, {Python files it loads in its own process})"""
    got = ir.read(rel, text)
    if not got:
        return {}, set()
    found, _, modules, _, _, loads = got
    norm = lambda p: os.path.normpath(p.lstrip("/"))
    known = {norm(p) for p in found if ir.OPEN not in p and not p.endswith(".py")}
    dirs = [os.path.dirname(rel), *sorted(p for p in known if (root / p).is_dir())]
    names = {}
    for name in modules - set(sys.stdlib_module_names):
        means = {f for d in dirs for f in (os.path.normpath(os.path.join(d, name + ".py")),) if (root / f).is_file()}
        if means:
            names[name] = means
    files = {p for p in map(norm, loads) if p != rel and ir.OPEN not in p and (root / p).is_file()}
    return names, files | {f for fs in names.values() for f in fs}


def _reader():
    """scripts/checks/ignored_reach.py, which works a file's paths out from its syntax; one for all who ask in a process, since it
    remembers how each file reads"""
    ir = sys.modules.get("ignored_reach_for_the_gate")
    if ir is None:
        spec = importlib.util.spec_from_file_location("ignored_reach_for_the_gate", pathlib.Path(__file__).resolve().parent / "ignored_reach.py")
        ir = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ir)
        sys.modules["ignored_reach_for_the_gate"] = ir
    return ir


def clashes(root=ROOT, starts=None):
    """[(name, {file it can mean: [who imports it so]})]: the names two files of the suite's process import bare and mean differently"""
    root = pathlib.Path(root)
    ir = _reader()
    todo, seen, means = list(suite_files(root) if starts is None else starts), set(), collections.defaultdict(lambda: collections.defaultdict(set))
    sha = lambda f: hashlib.sha256((root / f).read_bytes()).hexdigest()
    while todo:
        rel = todo.pop()
        if rel in seen:
            continue
        seen.add(rel)
        names, files = _loaded(rel, (root / rel).read_text(encoding="utf-8", errors="replace"), root, ir)
        for name, fs in names.items():
            for f in fs:
                means[name][f].add(rel)
        todo += sorted(files - seen)
    out = []
    for name, by in sorted(means.items()):
        if len(by) > 1 and len({sha(f) for f in by}) > 1:
            out.append((name, {f: sorted(w) for f, w in sorted(by.items())}))
    return out


def main(argv):
    root = pathlib.Path(argv[argv.index("--root") + 1]) if "--root" in argv and argv.index("--root") + 1 < len(argv) else ROOT
    if "--root" in argv and argv.index("--root") + 1 >= len(argv):
        print("refused: --root needs a value", file=sys.stderr)
        return 2
    found = collisions(root)
    for lock, line, name, others in found:
        print("%s:%d imports %s bare, which %d other arc(s) define too (%s): load it by its path, under its arc's name"
              % (lock, line, name, len(others), ", ".join(others[:3]) + (" ..." if len(others) > 3 else "")))
    print("%d bare import(s) of a lock's own module that another arc defines" % len(found))
    two = clashes(root)
    for name, by in two:
        print("`import %s` means %s" % (name, "; and ".join("%s to %s" % (f, ", ".join(w[:2])) for f, w in by.items())))
    print("%d name(s) that two files of the suite import bare and mean differently" % len(two))
    hid = hiding(root)
    print("%d program(s) with the name of an installed module%s" % (len(hid), ": " + ", ".join(hid) if hid else ""))
    return 1 if found or two or hid else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
