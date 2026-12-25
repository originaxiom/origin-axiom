#!/usr/bin/env python3
"""ignored_reach.py -- a lock may not reach into a folder git ignores, however the path is put together (main's M162, 2026-12-25;
register row P-885).

THE INSTANCE. From 2026-11-18 a lock of B1957 read a helper by `V.parents[2] / "audit" / "claims"` put on sys.path. The folder
audit/ is ignored, so the lock could pass on one machine only, and the gate `tracked-deps` did not see it: it reads paths that are
written out in one of three shapes, by pattern.

WHAT THIS DOES. It works the paths of a file out from its syntax: __file__, .parent, .parents[n], `/`, joinpath, os.path.join and
dirname, strings added, joined, formatted or looped over, names assigned from any of these, a function of the file called with them, a
line of shell. A part it cannot know (a value read at run time) is left open, and the part before it still counts: `ROOT / "audit" / name` is in audit/ whatever the name. It does so
for each lock (a tracked test_*.py under tests/ or frontier/) and for every tracked Python file the lock runs, loads or imports, and
the ones those run. A path is refused when one of its FOLDERS
is ignored by git and holds no tracked file. Two cases are let through: the script makes that folder itself; or its lock makes one of
that name in a folder of its own and runs the script there. An ignored FILE in a tracked folder is a cache's business, and for a
lock's own directory `tracked-deps` refuses that already.

WHAT IT CANNOT SEE: a path that comes whole from outside the code (a file's contents, the command line, the environment); one handed
through a call it does not follow (`map`, a method, a function of another file); and what a program that is not Python does. Nor, of
the ways main tried on 2026-12-25 (M165), these, which the record does not use: `__file__` cut or replaced as a string; a path split
into its parts and joined again; string.Template; a line of shell that goes into the folder first.

    python3 scripts/checks/ignored_reach.py             # every lock; exit 1 if one reaches into an ignored folder
    python3 scripts/checks/ignored_reach.py --scripts   # the other scripts that reach into one, for information
"""
import ast
import os
import pathlib
import re
import subprocess
import sys
import warnings

ROOT = pathlib.Path(__file__).resolve().parents[2]
_READ = {}                                                 # what each file, as it stands, was read to name
OPEN = "\0"                                                # a part that cannot be known from the code
MOST = 40                                                  # values kept for one expression
SAME = {"resolve", "absolute", "as_posix", "expanduser", "strip", "abspath", "realpath", "normpath", "fspath", "str", "Path", "PurePath",
        "PosixPath", "with_suffix", "relpath"}
# calls whose text argument is a path from the folder the lock is run in, the repository's root
READS = {"open", "Path", "PurePath", "glob", "iglob", "rglob", "listdir", "scandir", "walk", "copy", "copyfile", "copytree", "copy2", "move", "load",
         "loadtxt", "genfromtxt", "read_csv", "read_json", "insert", "append", "chdir", "run", "check_output", "check_call", "call", "Popen",
         "spec_from_file_location", "SourceFileLoader", "run_path", "system", "exists", "isfile", "isdir", "connect", "ZipFile", "join"}
BARE = {"listdir", "scandir", "walk", "chdir", "isdir", "Path", "PurePath"}      # and these take a folder's name alone
SHELL = {"run", "check_output", "check_call", "call", "Popen", "system"}         # a line of shell is read word by word
LOADS = {"spec_from_file_location", "SourceFileLoader", "run_path", "load_source", "exec", "compile"}      # load a file in the same process
THROUGH = {"sorted", "list", "tuple", "set", "reversed", "enumerate", "iter", "next", "filter", "min", "max", "chain"}      # what goes in comes out


def _name(f):
    return f.attr if isinstance(f, ast.Attribute) else f.id if isinstance(f, ast.Name) else ""


def _join(a, b):
    return b if b.startswith("/") else (a.rstrip("/") + "/" + b if a else b)


class Reader(ast.NodeVisitor):
    """the paths one file names. Paths from __file__ are kept from the repository's root with a leading "/"; `texts` are the
    plain strings that stand where a call takes a path"""

    def __init__(self, rel, tree):
        self.rel, self.names, self.found, self.texts, self.modules, self.made = "/" + rel, {}, set(), set(), set(), set()
        self.loads = set()                                 # the files it loads in its own process (bare_imports.py asks)
        self.scope, self.outer = {}, {None: None}          # the function each name stands in, and the one around that
        self.returns, self.busy = {}, set()
        self.functions, self.words, self.known = {}, set(), None               # the plain strings; each expression's values, once the names are settled
        paths, calls, binds = self.walk(tree)
        for _ in range(3):                                 # names are assigned from names: three rounds settle what the record writes
            for n in binds:
                self.bind(n)
        self.known = {}
        for n in paths:
            vs = self.values(n)
            self.found |= {v for v in vs if v[:1] == "/"}
            if type(n) is ast.BinOp and type(n.op) is ast.Div or type(n) is ast.Call and _name(n.func) in ("Path", "PurePath", "joinpath"):
                self.texts |= {v for v in vs if v[:1] not in ("/", OPEN)}
        for n in calls:
            f = _name(n.func)
            if f in READS:
                for a in [*n.args, *(k.value for k in n.keywords)]:
                    for x in (a.elts if isinstance(a, (ast.List, ast.Tuple)) else [a]):
                        vs = self.values(x)
                        self.texts |= {v for v in vs if v[:1] != "/" and ("/" in v or f in BARE)}
                        if f in SHELL:
                            words = {w for v in vs if re.search(r"\s", v) and len(v) < 5000 for w in re.split(r"[\s'\"`;|&<>()=]+", v) if "/" in w}
                            self.texts |= {w for w in words if w[0] != "/"}
            if f in LOADS:
                for x in ast.walk(n):
                    if isinstance(x, (ast.BinOp, ast.Call, ast.Name, ast.JoinedStr, ast.Constant, ast.Attribute)):
                        self.loads |= {v for v in self.values(x) if v.endswith(".py")}
            if f in ("mkdir", "makedirs"):
                self.made |= self.values(n.args[0]) if n.args and f == "makedirs" else self.values(n.func.value) if isinstance(n.func, ast.Attribute) else set()
            if f in ("import_module", "__import__") and n.args:
                self.modules |= {v for v in self.values(n.args[0]) if v.isidentifier()}

    def walk(self, tree):
        """one walk: (the expressions that can be a path, the calls, what binds a name), with the function each name stands in"""
        paths, calls, binds, todo = [], [], [], [(tree, None)]
        while todo:
            n, inside = todo.pop()
            k = type(n)
            if k is ast.Constant:
                if type(n.value) is str:
                    self.words.add(n.value)
                continue
            if k is ast.Name:
                self.scope[id(n)] = inside
                paths.append(n)
                continue
            if k in (ast.BinOp, ast.Attribute, ast.Subscript, ast.JoinedStr):
                paths.append(n)
            elif k is ast.Call:
                paths.append(n)
                calls.append(n)
                if type(n.func) is ast.Name:
                    binds.append(n)
            elif k in (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr, ast.For, ast.comprehension, ast.withitem):
                binds.append(n)
            elif k is ast.Import:
                self.modules |= {a.name.split(".")[0] for a in n.names}
            elif k is ast.ImportFrom and n.module and not n.level:
                self.modules.add(n.module.split(".")[0])
            elif k is ast.Return and n.value is not None and inside is not None:
                self.returns.setdefault(inside, []).append(n.value)
            elif k in (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda):
                self.outer[id(n)] = inside
                if k is not ast.Lambda:
                    self.functions[n.name] = n
                a = n.args
                for x in [*a.posonlyargs, *a.args, *a.kwonlyargs, *filter(None, (a.vararg, a.kwarg))]:
                    self.names[id(n), x.arg] = set()       # an argument is not the name of the same spelling outside
                inside = id(n)
            for f in n._fields:
                v = getattr(n, f, None)
                if type(v) is list:
                    todo += [(c, inside) for c in reversed(v) if isinstance(c, ast.AST)]
                elif isinstance(v, ast.AST) and not isinstance(v, (ast.expr_context, ast.operator, ast.unaryop, ast.cmpop, ast.boolop)):
                    todo.append((v, inside))
        return paths, calls, binds

    def look(self, n):
        at = self.scope.get(id(n))
        while True:
            if (at, n.id) in self.names:
                return self.names[at, n.id]
            if at is None:
                return set()
            at = self.outer[at]

    def bind(self, n):
        pairs = []
        if isinstance(n, ast.Assign):
            pairs = [(t, n.value) for t in n.targets]
        elif isinstance(n, (ast.AnnAssign, ast.NamedExpr)) and n.value is not None:
            pairs = [(n.target, n.value)]
        elif isinstance(n, ast.AugAssign) and isinstance(n.op, (ast.Add, ast.Div)) and isinstance(n.target, ast.Name):
            had, b = self.look(n.target), self.values(n.value) or {OPEN}
            self.keep(self.scope.get(id(n.target)), n.target.id, {x + y if isinstance(n.op, ast.Add) else _join(x, y) for x in had for y in b})
        elif isinstance(n, (ast.For, ast.comprehension)):
            pairs = [(n.target, e) for e in n.iter.elts] if isinstance(n.iter, (ast.Tuple, ast.List, ast.Set)) else [(n.target, n.iter)]
        elif isinstance(n, ast.withitem) and n.optional_vars is not None:
            pairs = [(n.optional_vars, n.context_expr)]
        elif isinstance(n, ast.Call) and n.func.id in self.functions:       # a function of this file, called with what is known
            f = self.functions[n.func.id]
            names = [a.arg for a in [*f.args.posonlyargs, *f.args.args]]
            for name, v in [*zip(names, n.args), *((k.arg, k.value) for k in n.keywords if k.arg)]:
                if (id(f), name) in self.names:
                    self.keep(id(f), name, self.values(v))
        for t, v in pairs:
            if isinstance(t, (ast.Tuple, ast.List)) and isinstance(v, (ast.Tuple, ast.List)) and len(t.elts) == len(v.elts):
                both = zip(t.elts, v.elts)
            else:
                both = [(t, v)]
            for a, b in both:
                for a in ([a] if isinstance(a, ast.Name) else a.elts if isinstance(a, (ast.Tuple, ast.List)) else ()):
                    if isinstance(a, ast.Name):
                        self.keep(self.scope.get(id(a)), a.id, self.values(b))

    def keep(self, scope, name, values):
        self.names[scope, name] = set(sorted(self.names.get((scope, name), set()) | values)[:MOST])

    def values(self, n):
        """what the expression can be, as text; an empty set when nothing of it is known"""
        if self.known is None:
            return self._values(n)
        if id(n) not in self.known:
            self.known[id(n)] = self._values(n)
        return self.known[id(n)]

    @staticmethod
    def filled(texts, hole, args, named):
        """the texts with what is known put into their holes, and the rest left open"""
        out = set()
        for x in texts:
            whole, at, i = {""}, 0, 0
            for m in re.finditer(hole, x):
                k = m.group(1) or ""
                got = named.get(k) or (args[int(k)] if k.isdigit() and int(k) < len(args) else args[i] if not k and i < len(args) else None) or {OPEN}
                i += not k
                whole = set(sorted(a + x[at:m.start()] + b for a in whole for b in got)[:MOST])
                at = m.end()
            out |= {a + x[at:] for a in whole}
        return out

    @staticmethod
    def above(paths):
        """every folder above these paths"""
        return {"/" + "/".join(q[:i]) for v in paths if v[:1] == "/" for q in (v.strip("/").split("/"),) for i in range(len(q))}

    def chosen(self, n):
        """what `x for x in SEVERAL if ...` gives. Four hundred files find the repository's root so, `next(p for p in HERE.parents if (p /
        "GENESIS.md").is_file())`: where the condition asks for a file or a folder by name, or for the name itself, those are taken for
        which it holds in this checkout; all of them where it holds for none"""
        out, g = self.values(n.elt), n.generators[0]
        if not (isinstance(g.target, ast.Name) and isinstance(n.elt, ast.Name) and n.elt.id == g.target.id):
            return out
        for c in (c for i in g.ifs for c in ast.walk(i)):
            keep = out
            if isinstance(c, ast.Call) and _name(c.func) in ("is_file", "is_dir", "exists") and isinstance(c.func, ast.Attribute):
                x, parts = c.func.value, []
                while isinstance(x, ast.BinOp) and isinstance(x.op, ast.Div) and isinstance(x.right, ast.Constant) and isinstance(x.right.value, str):
                    parts.insert(0, x.right.value)
                    x = x.left
                if parts and isinstance(x, ast.Name) and x.id == g.target.id:
                    keep = {v for v in out if v[:1] == "/" and OPEN not in v and ROOT.joinpath(v.lstrip("/"), *parts).exists()}
            elif isinstance(c, ast.Compare) and isinstance(c.left, ast.Attribute) and c.left.attr == "name" and len(c.ops) == 1 and isinstance(c.ops[0], ast.Eq):
                keep = {v for v in out if os.path.basename(v) in self.values(c.comparators[0])}
            out = keep or out
        return out

    def _values(self, n):
        if isinstance(n, ast.Constant):
            return {n.value} if isinstance(n.value, str) else set()
        if isinstance(n, ast.Name):
            return {self.rel} if n.id == "__file__" else self.look(n)
        if isinstance(n, ast.JoinedStr):
            out = {""}
            for p in n.values:
                vs = self.values(p.value if isinstance(p, ast.FormattedValue) else p) or {OPEN}
                out = {a + b for a in out for b in vs}
                if len(out) > MOST:
                    out = {a.split(OPEN)[0] + OPEN for a in out}
            return set(sorted(out)[:MOST])
        if isinstance(n, ast.BinOp):
            a, b = self.values(n.left), self.values(n.right) or {OPEN}
            if not a and (isinstance(n.op, ast.Div) or isinstance(n.op, ast.Add) and b != {OPEN}):
                a = {OPEN}                                 # a folder that is not known and a name in it; a name with ".py" put after it
            if not a:
                return set()
            if isinstance(n.op, ast.Div):
                return set(sorted(_join(x, y) for x in a for y in b)[:MOST])
            if isinstance(n.op, ast.Add):
                if any(isinstance(x, (ast.List, ast.Tuple, ast.ListComp)) or isinstance(x, ast.Call) and _name(x.func) in THROUGH for x in (n.left, n.right)):
                    return set(sorted(a | self.values(n.right))[:MOST])          # two lists put together, and not two names
                return set(sorted(x + y for x in a for y in b)[:MOST])
            if isinstance(n.op, ast.Mod):
                into = n.right.elts if isinstance(n.right, ast.Tuple) else [n.right]
                return self.filled(a, r"%(?:\((\w+)\))?[-#0-9.]*[sdrifgx]", [self.values(x) for x in into], {})
            return set()
        if isinstance(n, (ast.List, ast.Tuple, ast.Set)):      # any one of what it holds
            return set(sorted(set().union(*(self.values(e) for e in n.elts)))[:MOST]) if len(n.elts) <= 4 * MOST else set()
        if isinstance(n, ast.Starred):
            return self.values(n.value)
        if isinstance(n, (ast.GeneratorExp, ast.ListComp, ast.SetComp)):
            return self.chosen(n)
        if isinstance(n, ast.IfExp):
            return self.values(n.body) | self.values(n.orelse)
        if isinstance(n, ast.BoolOp):
            return set().union(*(self.values(v) for v in n.values))
        if isinstance(n, ast.Attribute) and n.attr in ("sep", "pardir"):
            return {"/" if n.attr == "sep" else ".."}
        if isinstance(n, ast.Attribute) and n.attr == "parents":
            return self.above(self.values(n.value))
        if isinstance(n, ast.Attribute):
            return {os.path.dirname(v) or "/" for v in self.values(n.value) if v.startswith("/")} if n.attr == "parent" else set()
        if isinstance(n, ast.Subscript):
            if isinstance(n.value, ast.Attribute) and n.value.attr == "parents":
                out = self.values(n.value.value)
                if not (isinstance(n.slice, ast.Constant) and isinstance(n.slice.value, int)):      # one of them, not known which
                    return self.above(out)
                for _ in range(n.slice.value + 1):
                    out = {os.path.dirname(v) or "/" for v in out if v.startswith("/")}
                return out
            if isinstance(n.value, (ast.List, ast.Tuple, ast.ListComp)) or isinstance(n.value, ast.Call) and _name(n.value.func) in THROUGH:
                return self.values(n.value)                # one of a list
            return set()
        if isinstance(n, ast.Call):
            f = _name(n.func)
            on = self.values(n.func.value) if isinstance(n.func, ast.Attribute) else set()
            args = [self.values(a) for a in n.args]
            if f in THROUGH and args and not on:
                return set(sorted(set().union(*args))[:MOST])
            if isinstance(n.func, ast.Name) and f in self.functions and f not in self.busy:         # what a function of this file gives back
                self.busy.add(f)
                out = set().union(*(self.values(v) for v in self.returns.get(id(self.functions[f]), ())))
                self.busy.discard(f)
                return set(sorted(out)[:MOST])
            if f == "join" and "/" in on and n.args and isinstance(n.args[0], (ast.List, ast.Tuple)):
                out = {""}
                for e in n.args[0].elts:
                    out = set(sorted(_join(x, y) for x in out for y in self.values(e) or {OPEN})[:MOST])
                return out
            if f == "joinpath" or (f == "join" and not on) or (f in ("Path", "PurePath") and len(args) > 1):
                parts = ([on] if f == "joinpath" else []) + [a or {OPEN} for a in args]
                out = parts[0] if parts else set()
                for p in parts[1:]:
                    out = set(sorted(_join(x, y) for x in out for y in p)[:MOST])
                return out
            if f == "dirname" and args:
                return {os.path.dirname(v) or "/" for v in args[0] if v.startswith("/")}
            if f == "format" and on:
                return self.filled(on, r"\{(\w*)[^{}]*\}", args, {k.arg: self.values(k.value) for k in n.keywords})
            if f in ("cwd", "getcwd"):
                return {"/"}
            if f == "with_name" and on:
                return {_join(os.path.dirname(v), b) for v in on for b in (args[0] if args else set()) or {OPEN}}
            if f in ("glob", "rglob", "iterdir") and on:
                return {_join(v, b) for v in on for b in (args[0] if args else set()) or {OPEN}}
            if f in SAME:
                return on or (args[0] if args else set())
        return set()


def folders(path):
    """the folders of a path from the root whose names are known, outermost first; none for a path that leaves the repository. The
    last name counts as a folder when nothing says otherwise: it has no dot in it, or something is put after it"""
    known = path.split(OPEN)[0]
    whole = OPEN not in path
    p = os.path.normpath("/" + known.lstrip("/")).lstrip("/")
    parts = [x for x in p.split("/") if x]
    if any(re.search(r"[*?\[\]\n\x01-\x1f]", x) for x in parts):
        parts = parts[:next(i for i, x in enumerate(parts) if re.search(r"[*?\[\]\n\x01-\x1f]", x))]
    elif parts and (not known.endswith("/") if not whole else "." in parts[-1][1:] and not known.endswith("/")):
        parts = parts[:-1]                                 # `"a/b" + x`: b is the beginning of a name; `a/b.txt`: a file
    return ["/".join(parts[:i]) for i in range(1, len(parts) + 1)]


def ignored(dirs, root=ROOT):
    """which of these folders git ignores, there or not (a trailing slash makes git take the name for a folder)"""
    dirs = sorted(d for d in dirs if d and not d.startswith("..") and len(d) < 400)
    if not dirs:
        return set()
    r = subprocess.run(["git", "-C", str(root), "check-ignore", "--no-index", "--stdin", "-z"], input="\0".join(d + "/" for d in dirs) + "\0",
                       capture_output=True, text=True)
    return {x.rstrip("/") for x in r.stdout.split("\0") if x}


def is_lock(rel):
    return rel.startswith(("tests/", "frontier/")) and os.path.basename(rel).startswith("test_") and rel.endswith(".py")


def read(rel, text):
    """(paths from the root the file names, the texts it hands to calls that take a path, the modules it imports, the folders it
    makes, its plain strings, the files it loads in its own process), or None"""
    if (rel, text) not in _READ:
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")            # an old file's "\\d" is not this check's business
                r = Reader(rel, ast.parse(text))
            _READ[rel, text] = r.found, r.texts, r.modules, r.made, r.words, r.loads
        except (SyntaxError, ValueError, RecursionError):
            _READ[rel, text] = None
    return _READ[rel, text]


def scan(tracked, text_of, root=ROOT, starts=None):
    """{ignored folder: [the chain of files from a lock to the one that reaches into it]}"""
    tracked = set(tracked)
    seen, via = {}, {}
    todo = sorted(starts if starts is not None else (r for r in tracked if is_lock(r)))
    for r in todo:
        via[r] = None
    while todo:
        rel = todo.pop()
        if rel in seen:
            continue
        try:
            got = read(rel, text_of(rel))
        except OSError:
            got = None
        seen[rel] = got
        if not got:
            continue
        found, texts, modules, _, words, _ = got
        names = {os.path.normpath(p.lstrip("/")) for p in found | texts if OPEN not in p}
        here = os.path.dirname(rel)
        places = {here} | {os.path.normpath(p.lstrip("/")) for p in found | texts if OPEN not in p and not p.endswith(".py")}
        # a script whose name is handed on (`run("probe")`, `HERE / (name + ".py")`): the open part is one of the file's own strings
        for p in found | texts:
            if p.count(OPEN) == 1 and re.fullmatch(re.escape(OPEN) + r"(\.py)?", p.rsplit("/", 1)[-1]):
                names |= {os.path.normpath(p.lstrip("/").replace(OPEN, w)) for w in words if 0 < len(w) < 200 and "\n" not in w}
        nxt = {n for n in names if n in tracked and n.endswith(".py")} | {q for m in modules for d in places
                                                                         for q in (os.path.normpath(os.path.join(d, m + ".py")),) if q in tracked}
        for q in sorted(nxt):
            if q not in via:
                via[q] = rel
                todo.append(q)

    def makes(files, d, elsewhere):
        """whether one of these files makes the folder d of the repository, or, elsewhere, one of that name in a folder of its own"""
        for f in files:
            for m in (seen.get(f) or ((),) * 6)[3]:
                if (OPEN in m and "/%s/" % d in m.rsplit(OPEN, 1)[1] + "/") if elsewhere else d in folders(m):
                    return True
        return False
    where = {}
    for rel, got in seen.items():
        line = [rel]
        while via.get(line[-1]):
            line.append(via[line[-1]])
        for p in (got[0] | got[1] if got else ()):
            for d in folders(p):
                if os.path.basename(d) != "__pycache__":   # Python's own, made wherever a module is loaded
                    where.setdefault(d, {}).setdefault(rel, []).append(p.startswith("/") or line)
    out = {}
    held = {"/".join(p.split("/")[:i]) for p in tracked for i in range(1, p.count("/") + 1)}
    # a folder that holds a tracked file is there in every clone; and one whose own folder is not the repository's is not a folder
    # of it at all (`origin/audit/x` is a branch)
    for d in sorted(ignored({d for d in set(where) - held if "/" not in d or os.path.dirname(d) in held}, root)):
        if any(d.startswith(e + "/") for e in out):
            continue                                       # the outermost is enough
        chains = []
        for rel in sorted(where[d]):
            # a folder the script makes itself is there when it needs it; so is one its lock makes in a folder of its own, for a
            # script that names it from the folder it is run in
            if makes([rel], d, False) or all(x is not True and makes(x, d, True) for x in where[d][rel]):
                continue
            c = [rel]
            while via.get(c[-1]):
                c.append(via[c[-1]])
            chains.append(c[::-1])
        if chains:
            out[d] = chains
    return out


def problems(tracked, text_of, root=ROOT, starts=None):
    return ["%s/ is ignored by git, and %s reaches into it%s" % (d, c[-1], "" if len(c) == 1 else " (run by %s)" % " -> ".join(c[:-1]))
            for d, cs in scan(tracked, text_of, root, starts).items() for c in cs]


def main(argv):
    tracked = subprocess.run(["git", "-C", str(ROOT), "ls-files"], capture_output=True, text=True).stdout.splitlines()
    text = lambda rel: (ROOT / rel).read_text(encoding="utf-8", errors="replace")
    bad = problems(tracked, text)
    if "--scripts" in argv:
        run = {c[-1] for cs in scan(tracked, text).values() for c in cs}
        more = scan(tracked, text, starts=[r for r in tracked if r.endswith(".py") and not is_lock(r)])
        for d, cs in more.items():
            for c in cs:
                if c[-1] not in run:
                    print("%s/  <-  %s" % (d, c[-1]))
        return 0
    print("\n".join(bad) if bad else "no lock reaches into a folder git ignores")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
