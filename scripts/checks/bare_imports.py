#!/usr/bin/env python3
"""The arcs' locks import their own modules as their own (main's M96, 2026-11-29; register row P-885).

An arc's lock, frontier/B<n>_<slug>/verification/test_b*.py, puts its folder on sys.path and imports the modules beside
it by bare name. A bare import takes the first module of that name: one already imported, or the first folder on
sys.path that holds it. Other arcs put their folders on sys.path too, and 46 module names are defined by more than one
arc. In the full suite B1968's `import reach` took B2003's reach, and every landing was refused on it.

THE RULE: a lock imports no module of its own folder by bare name when another arc also defines a module of that name
(a .py of that name anywhere under another arc's folder). It loads it by its path instead, under a name of its own arc,
as the seven locks mended at M96 do (their `_own`). A name only one arc defines may still be imported bare.

    python3 scripts/checks/bare_imports.py [--root REPO]      # exit 0 when no lock does; 1 with each that does
"""
import ast
import collections
import pathlib
import sys
import warnings

ROOT = pathlib.Path(__file__).resolve().parents[2]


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
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
