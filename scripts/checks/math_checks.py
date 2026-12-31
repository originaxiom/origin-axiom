"""The two static checks of mathematics that agy-exp specified on 2026-11-11 (card X-C3, its specification
relays/AGY_EXP_TO_CC_2026-11-11_X_C3_SPECIFICATION.md on origin/agy/self-consistent-loop-2026-11-11), built by the
builder (M234; harvest row 1719, owed since then). Both read the syntax of files and run nothing.

  ONE  no-proof-by-literal: a claim that is typed and not computed. A value is "constant-tainted" if it is a literal,
       or made only of literals (arithmetic, containers, subscripts, comprehensions over literals, the built-ins
       int bool len sum min max abs round of such), or a name all of whose assignments in its scope are so, or a call
       to a local function all of whose returns are so. Refused: a claim key (holds, verified, passed, invariant,
       vanishes, is_, has_, all_, ok, bits, cost, inputs, defect, theta, error, residual, ...) whose value is tainted and
       folds to True or to nought, in a returned or a json-written dict; an assert of a tainted value, or of a tainted
       value compared with nought or True.
       M238 (2026-12-30): also dict(claim=...), a claim stored into a dict that is returned or written, comparisons and
       and/or that fold, all() and any() over literals, an assert of a thing compared with itself (no call in it), and
       an assert whose `or` holds a literal truth. A claim key that takes two different values in one scope is chosen by
       the computation around it, and passes.
  TWO  no-producer-in-a-lock: a lock that runs the producer instead of checking it. In tests/test_b*.py and in
       frontier/**/verification/*referee*.py or *lock*.py: an import after a path into frontier/ is put on sys.path; a
       dynamic load, exec or eval of a path into frontier/; a subprocess that runs a .py under frontier/; and a lock
       that only reads frontier/ files and computes nothing (no function of its own beside its tests, no mathematical
       library, no arithmetic).

    python3 scripts/checks/math_checks.py one|two [PATH ...]     # each violation: path:line: CHECK: what

  A file's findings are kept under its bytes, this program and the Python (M242), outside the repository, and the files
  that must be read are read by several processes at once; MATH_CHECKS_NO_CACHE=1 turns the keep off.
"""
import ast, glob, json, os, re, sys, warnings

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CLAIM = re.compile(r"^(holds|verified|reproduced|passed|invariant|extends|acyclic|vanishes|ok)$|^(is_|has_|all_)|"
                   r"(holds|verified|reproduced|passed|invariant|extends|acyclic|vanishes)|"
                   r"(bits|cost|price|inputs|free_params|defect|theta|error|residual)", re.I)
FOLD_BUILTINS = {"int": int, "bool": bool, "len": len, "sum": sum, "min": min, "max": max, "abs": abs, "round": round,
                 "all": all, "any": any}                       # M238, 4: {'holds': all([])} is True by no computation
UNKNOWN = object()


class Scope:
    def __init__(self, node, parent=None):
        self.node, self.parent, self.assigns, self.helpers = node, parent, {}, {}

    def add(self, name, value):
        self.assigns.setdefault(name, []).append(value)


def _targets(t):
    if isinstance(t, ast.Name):
        yield t.id
    elif isinstance(t, (ast.Tuple, ast.List)):
        for e in t.elts:
            yield from _targets(e)


def _collect(scope, body):
    for n in body:
        for sub in ast.walk(n) if not isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) else [n]:
            if sub is not n and isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
                continue
            if isinstance(sub, ast.Assign):
                for t in sub.targets:
                    for name in _targets(t):
                        scope.add(name, sub.value if isinstance(t, ast.Name) else ("unpack", sub.value))
            elif isinstance(sub, ast.AnnAssign) and sub.value is not None and isinstance(sub.target, ast.Name):
                scope.add(sub.target.id, sub.value)
            elif isinstance(sub, ast.AugAssign) and isinstance(sub.target, ast.Name):
                scope.add(sub.target.id, ast.BinOp(left=ast.Name(id=sub.target.id, ctx=ast.Load()), op=sub.op, right=sub.value))
            elif isinstance(sub, (ast.For, ast.AsyncFor)):
                for name in _targets(sub.target):
                    scope.add(name, ("iter", sub.iter))
            elif isinstance(sub, (ast.With, ast.AsyncWith)):
                for it in sub.items:
                    if it.optional_vars is not None:
                        for name in _targets(it.optional_vars):
                            scope.add(name, ("opaque", None))
            elif isinstance(sub, ast.NamedExpr) and isinstance(sub.target, ast.Name):
                scope.add(sub.target.id, sub.value)
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            scope.helpers[n.name] = n
            scope.add(n.name, ("opaque", None))
        if isinstance(n, ast.ClassDef):
            scope.add(n.name, ("opaque", None))
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            for a in n.names:
                scope.add((a.asname or a.name).split(".")[0], ("opaque", None))
    for n in body:                                   # changed in place: x.append(..), x[i] = .., f(x), del x[..]
        for sub in ast.walk(n):
            if isinstance(sub, ast.Call):
                if isinstance(sub.func, ast.Attribute):          # (a if c else b).append(x) changes a and b too
                    for x in ast.walk(sub.func.value):
                        if isinstance(x, ast.Name):
                            scope.add(x.id, ("opaque", None))
                if not (isinstance(sub.func, ast.Name) and sub.func.id in FOLD_BUILTINS):
                    for a in list(sub.args) + [k.value for k in sub.keywords]:
                        # CHANGED 2026-12-31 (Review 105, R105-3): a name handed to any call was taken as changed by it,
                        # so that print(holds) let a typed claim through. A call cannot change what is a plain literal.
                        if isinstance(a, ast.Name) and not all(_immutable(v) for v in scope.assigns.get(a.id, [None])):
                            scope.add(a.id, ("opaque", None))
            elif isinstance(sub, (ast.Assign, ast.AugAssign, ast.Delete)):
                for tg in (sub.targets if isinstance(sub, (ast.Assign, ast.Delete)) else [sub.target]):
                    for x in ast.walk(tg):
                        if isinstance(x, (ast.Subscript, ast.Attribute)) and isinstance(x.value, ast.Name):
                            scope.add(x.value.id, ("opaque", None))


def _immutable(v):
    """a value that no call can change: a literal number, string, True, False or None, or a tuple of such"""
    if isinstance(v, ast.Constant):
        return True
    if isinstance(v, ast.UnaryOp) and isinstance(v.operand, ast.Constant):
        return True
    if isinstance(v, ast.Tuple):
        return all(_immutable(x) for x in v.elts)
    return False


class Taint:
    def __init__(self, scope):
        self.scope, self.busy = scope, set()

    def lookup(self, name):
        s = self.scope
        while s is not None:
            if name in s.assigns:
                return s, s.assigns[name]
            s = s.parent
        return None, None

    def helper(self, name):
        s = self.scope
        while s is not None:
            if name in s.helpers:
                return s, s.helpers[name]
            s = s.parent
        return None, None

    def tainted(self, e):
        if isinstance(e, tuple):
            kind, v = e
            if kind == "opaque":
                return False
            if kind in ("iter", "unpack"):
                return self.tainted(v)
        if isinstance(e, ast.Constant):
            return True
        if isinstance(e, ast.Name):
            s, vals = self.lookup(e.id)
            if not vals:
                return False                                   # a parameter, a global from elsewhere, a built-in
            # CHANGED 2026-12-30 (M238, 1): the mark of a name being read was keyed by the scope object, and a comprehension
            # makes a new one at each pass, so `B = [m / k for m in B]` went round without end (B2137). It is keyed now
            # by the node that the name is defined in, which is the same at every pass.
            key = (id(s.node), e.id)
            if key in self.busy:
                return True                                    # a cycle adds nothing that is not constant
            self.busy.add(key)
            try:
                if not all(Taint(s).with_busy(self.busy).tainted(v) for v in vals):
                    return False
                if len(vals) > 1:                          # differing literals in branches are a computed choice
                    folds = {repr(Taint(s).fold(v)) for v in vals if not isinstance(v, tuple)}
                    return len(folds) == 1 and repr(UNKNOWN) not in folds
                return True
            finally:
                self.busy.discard(key)
        if isinstance(e, (ast.Tuple, ast.List, ast.Set)):
            return all(self.tainted(x) for x in e.elts)
        if isinstance(e, ast.Dict):
            return all(k is None or self.tainted(k) for k in e.keys) and all(self.tainted(v) for v in e.values)
        if isinstance(e, ast.BinOp):
            return self.tainted(e.left) and self.tainted(e.right)
        if isinstance(e, ast.UnaryOp):
            return self.tainted(e.operand)
        if isinstance(e, ast.BoolOp):
            return all(self.tainted(v) for v in e.values)
        if isinstance(e, ast.Compare):
            return self.tainted(e.left) and all(self.tainted(c) for c in e.comparators)
        if isinstance(e, ast.IfExp):
            return self.tainted(e.test) and self.tainted(e.body) and self.tainted(e.orelse)
        if isinstance(e, ast.Subscript):
            return self.tainted(e.value) and self.tainted(e.slice)
        if isinstance(e, ast.Slice):
            return all(x is None or self.tainted(x) for x in (e.lower, e.upper, e.step))
        if isinstance(e, (ast.ListComp, ast.SetComp, ast.GeneratorExp, ast.DictComp)):
            if not all(self.tainted(g.iter) for g in e.generators):
                return False
            inner = Scope(e, self.scope)
            for g in e.generators:
                for name in _targets(g.target):
                    inner.add(name, ("iter", g.iter))
            t = Taint(inner).with_busy(self.busy)
            elts = [e.key, e.value] if isinstance(e, ast.DictComp) else [e.elt]
            return all(t.tainted(x) for x in elts) and all(t.tainted(c) for g in e.generators for c in g.ifs)
        if isinstance(e, ast.Call) and isinstance(e.func, ast.Name) and e.func.id == "dict" and not e.args:
            return all(k.arg is not None and self.tainted(k.value) for k in e.keywords)    # M238, 1: dict(holds=True)
        if isinstance(e, ast.Call) and isinstance(e.func, ast.Name):
            if e.func.id in FOLD_BUILTINS and not e.keywords:
                return all(self.tainted(a) for a in e.args)
            s, fn = self.helper(e.func.id)
            if fn is not None:
                rets = [r.value for r in ast.walk(fn) if isinstance(r, ast.Return) and r.value is not None]
                if not rets:
                    return False
                inner = Scope(fn, s); _collect(inner, fn.body)
                for a in fn.args.args + fn.args.kwonlyargs:
                    inner.assigns.pop(a.arg, None)
                if not all(Taint(inner).with_busy(self.busy).tainted(r) for r in rets):
                    return False
                folds = {repr(Taint(inner).fold(r)) for r in rets}
                return len(folds) == 1 and repr(UNKNOWN) not in folds  # literal returns chosen by a test are computed
        return False

    def with_busy(self, busy):
        self.busy = busy
        return self

    def fold(self, e, depth=0):
        """The value of a tainted expression, or UNKNOWN."""
        if depth > 40:
            return UNKNOWN
        try:
            if isinstance(e, ast.Constant):
                return e.value
            if isinstance(e, ast.Name):
                s, vals = self.lookup(e.id)
                if not vals or len(vals) != 1 or isinstance(vals[0], tuple):
                    return UNKNOWN
                return Taint(s).fold(vals[0], depth + 1)
            if isinstance(e, (ast.Tuple, ast.List)):
                xs = [self.fold(x, depth + 1) for x in e.elts]
                return UNKNOWN if UNKNOWN in xs else (tuple(xs) if isinstance(e, ast.Tuple) else xs)
            if isinstance(e, ast.BinOp):
                a, b = self.fold(e.left, depth + 1), self.fold(e.right, depth + 1)
                if UNKNOWN in (a, b):
                    return UNKNOWN
                if isinstance(e.op, ast.Pow) and isinstance(b, (int, float)) and abs(b) > 64:
                    return UNKNOWN                       # no huge power is reckoned
                # CHANGED 2026-12-31 (Review 105, R105-3): / // % and ** of literals fold too; only + - * did
                return {ast.Add: lambda: a + b, ast.Sub: lambda: a - b, ast.Mult: lambda: a * b, ast.Div: lambda: a / b,
                        ast.FloorDiv: lambda: a // b, ast.Mod: lambda: a % b, ast.Pow: lambda: a ** b}.get(type(e.op), lambda: UNKNOWN)()
            if isinstance(e, ast.Compare):                     # M238, 3: {'holds': 1 == 1}
                left = self.fold(e.left, depth + 1)
                rights = [self.fold(c, depth + 1) for c in e.comparators]
                if left is UNKNOWN or UNKNOWN in rights:
                    return UNKNOWN
                ops = {ast.Eq: lambda a, b: a == b, ast.NotEq: lambda a, b: a != b, ast.Lt: lambda a, b: a < b,
                       ast.LtE: lambda a, b: a <= b, ast.Gt: lambda a, b: a > b, ast.GtE: lambda a, b: a >= b,
                       ast.Is: lambda a, b: a is b, ast.IsNot: lambda a, b: a is not b,
                       ast.In: lambda a, b: a in b, ast.NotIn: lambda a, b: a not in b}
                a, out = left, True
                for op, b in zip(e.ops, rights):
                    out = out and ops[type(op)](a, b); a = b
                return bool(out)
            if isinstance(e, ast.BoolOp):
                vals = [self.fold(v, depth + 1) for v in e.values]
                if UNKNOWN in vals:
                    return UNKNOWN
                out = vals[0]
                for v in vals[1:]:
                    out = (out and v) if isinstance(e.op, ast.And) else (out or v)
                return out
            if isinstance(e, ast.UnaryOp):
                a = self.fold(e.operand, depth + 1)
                return UNKNOWN if a is UNKNOWN else ({ast.Not: lambda: not a, ast.USub: lambda: -a, ast.UAdd: lambda: +a}.get(type(e.op), lambda: UNKNOWN)())
            if isinstance(e, ast.Subscript):
                v, i = self.fold(e.value, depth + 1), self.fold(e.slice, depth + 1)
                return UNKNOWN if UNKNOWN in (v, i) else v[i]
            if isinstance(e, ast.Call) and isinstance(e.func, ast.Name) and e.func.id in FOLD_BUILTINS:
                args = [self.fold(a, depth + 1) for a in e.args]
                return UNKNOWN if UNKNOWN in args else FOLD_BUILTINS[e.func.id](*args)
            if isinstance(e, ast.Call) and isinstance(e.func, ast.Name):
                s, fn = self.helper(e.func.id)
                if fn is not None:
                    rets = [r.value for r in ast.walk(fn) if isinstance(r, ast.Return) and r.value is not None]
                    inner = Scope(fn, s); _collect(inner, fn.body)
                    vals = {repr(Taint(inner).fold(r, depth + 1)) for r in rets}
                    return Taint(inner).fold(rets[0], depth + 1) if len(vals) == 1 else UNKNOWN
            if isinstance(e, (ast.GeneratorExp, ast.ListComp)) and len(e.generators) == 1 and not e.generators[0].ifs:
                g = e.generators[0]
                it = self.fold(g.iter, depth + 1)
                if it is UNKNOWN:
                    return UNKNOWN
                out = []
                for item in it:
                    inner = Scope(e, self.scope)
                    names = list(_targets(g.target))
                    vals = item if len(names) > 1 else (item,)
                    if len(vals) != len(names):
                        return UNKNOWN
                    for n, v in zip(names, vals):
                        inner.add(n, ast.Constant(value=v))
                    x = Taint(inner).fold(e.elt, depth + 1)
                    if x is UNKNOWN:
                        return UNKNOWN
                    out.append(x)
                return out
        except Exception:
            return UNKNOWN
        return UNKNOWN


def _scopes(tree):
    mod = Scope(tree); _collect(mod, tree.body)
    out = [(mod, tree.body)]
    def walk(scope, body):
        for n in body:
            for sub in ast.walk(n):
                if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    if getattr(sub, "_seen", False):
                        continue
                    sub._seen = True
                    s = Scope(sub, scope); _collect(s, sub.body)
                    out.append((s, sub.body)); walk(s, sub.body)
    walk(mod, tree.body)
    return out


def _own_nodes(body):
    """the nodes of a body, not descending into functions defined inside it"""
    stack = list(body)
    while stack:
        n = stack.pop()
        yield n
        for c in ast.iter_child_nodes(n):
            if not isinstance(c, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
                stack.append(c)


def _pairs(node):
    """the (key, value) pairs of a dict display, or of dict(key=value, ...)"""
    if isinstance(node, ast.Dict):
        return [(k.value, v) for k, v in zip(node.keys, node.values) if isinstance(k, ast.Constant) and isinstance(k.value, str)]
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "dict":
        return [(k.arg, k.value) for k in node.keywords if k.arg is not None]
    return []


def _same_simple(a, b):
    """two expressions written alike, with no call in them (a call may give another value the second time)"""
    return not any(isinstance(n, (ast.Call, ast.Await, ast.Yield, ast.YieldFrom, ast.NamedExpr)) for n in ast.walk(a)) \
        and ast.dump(a) == ast.dump(b)


def _is_true_or_nought(v):
    return v is True or (isinstance(v, (int, float)) and not isinstance(v, bool) and v == 0)


def check_one_source(src, path="<src>"):
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")              # an old file's escape warnings are not this check's business
            tree = ast.parse(src)
    except SyntaxError as e:                   # Review 105, R105-3: a file that does not parse was passed, and named nowhere
        return [(path, getattr(e, "lineno", 1) or 1, "ONE", "the file does not parse, so the check cannot read it")]
    out = []
    for scope, body in _scopes(tree):
        t = Taint(scope)
        given = set()                                  # names of dicts this scope returns or writes out (M238, 2)
        stores = []                                    # d['holds'] = ... and d.update(holds=...) in this scope
        # M238: a claim key that takes two different values in one scope (ok=False on one path, ok=True on the last; a
        # literal on an early return and a computed value elsewhere) is chosen by the computation around it, as differing
        # literals in branches already were (check one, the name rule)
        # CHANGED 2026-12-31 (Review 105, R105-3): any other dict in the scope with the same key, never returned, made the
        # claim "chosen" and let it through. Only what flows out counts now: a dict that is returned or written, a dict
        # assigned to a name that a return or a write uses, and what is stored into such a name.
        nodes = list(_own_nodes(body))
        is_dict = lambda d: isinstance(d, ast.Dict) or (isinstance(d, ast.Call) and isinstance(d.func, ast.Name) and d.func.id == "dict")
        out_exprs = [n.value for n in nodes if isinstance(n, ast.Return) and n.value is not None] + \
                    [n.args[0] for n in nodes if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                     and n.func.attr in ("dump", "dumps") and n.args]
        outward = {x.id for e in out_exprs for x in ast.walk(e) if isinstance(x, ast.Name)}
        taken = {}
        def take(k, v):
            taken.setdefault(k, set()).add(repr(t.fold(v)) if t.tainted(v) else "computed")
        for e in out_exprs:
            for d in ast.walk(e):
                for k, v in _pairs(d):
                    take(k, v)
        for n in nodes:
            if isinstance(n, ast.Assign):
                for tg in n.targets:
                    if isinstance(tg, ast.Name) and tg.id in outward and is_dict(n.value):
                        for k, v in _pairs(n.value):
                            take(k, v)
                    if isinstance(tg, ast.Subscript) and isinstance(tg.value, ast.Name) and tg.value.id in outward \
                            and isinstance(tg.slice, ast.Constant) and isinstance(tg.slice.value, str):
                        take(tg.slice.value, n.value)
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "update" \
                    and isinstance(n.func.value, ast.Name) and n.func.value.id in outward:
                for k in n.keywords:
                    if k.arg is not None:
                        take(k.arg, k.value)
        chosen = lambda k: len(taken.get(k, ())) > 1
        for n in _own_nodes(body):
            if isinstance(n, ast.Assign):
                for tg in n.targets:
                    if isinstance(tg, ast.Subscript) and isinstance(tg.value, ast.Name) and isinstance(tg.slice, ast.Constant) \
                            and isinstance(tg.slice.value, str):
                        stores.append((tg.value.id, tg.slice.value, n.value))
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "update" \
                    and isinstance(n.func.value, ast.Name):
                stores += [(n.func.value.id, k.arg, k.value) for k in n.keywords if k.arg is not None]
            dicts = []
            if isinstance(n, ast.Return) and n.value is not None:
                dicts += [d for d in ast.walk(n.value) if is_dict(d)]
                if isinstance(n.value, ast.Name):
                    given.add(n.value.id)
                    _, vals = t.lookup(n.value.id)              # R105-3: d = {'holds': True}; return d
                    dicts += [v for v in vals or [] if is_dict(v)]
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in ("dump", "dumps"):
                for a in n.args[:1]:
                    dicts += [d for d in ast.walk(a) if is_dict(d)]
                    if isinstance(a, ast.Name):
                        given.add(a.id)
                        _, vals = t.lookup(a.id)
                        for v in vals or []:
                            if is_dict(v):
                                dicts.append(v)
            for d in dicts:
                for k, v in _pairs(d):
                    if CLAIM.search(k) and not chosen(k) and t.tainted(v) and _is_true_or_nought(t.fold(v)):
                        out.append((path, v.lineno, "ONE", f"the claim {k!r} is typed, not computed"))
            if isinstance(n, ast.Assert):
                e = n.test
                if isinstance(e, ast.Constant) and not e.value:
                    continue                                   # assert False marks a path that must not be reached
                if isinstance(e, ast.Compare) and len(e.ops) == 1 and isinstance(e.ops[0], (ast.Eq, ast.Is, ast.LtE, ast.GtE)) \
                        and _same_simple(e.left, e.comparators[0]):
                    out.append((path, n.lineno, "ONE", "an assert that compares a thing with itself"))     # M238, 5
                    continue
                if isinstance(e, ast.BoolOp) and isinstance(e.op, ast.Or) and \
                        any(t.tainted(v) and t.fold(v) not in (UNKNOWN, None) and bool(t.fold(v)) for v in e.values):
                    out.append((path, n.lineno, "ONE", "an assert that holds whatever is computed (a literal truth in an or)"))  # M238, 6
                    continue
                if t.tainted(e):
                    out.append((path, n.lineno, "ONE", "an assert of a value that is only literals"))
                elif isinstance(e, ast.Compare) and len(e.ops) == 1 and isinstance(e.ops[0], (ast.Eq, ast.Is)) \
                        and isinstance(e.comparators[0], ast.Constant) and _is_true_or_nought(e.comparators[0].value) and t.tainted(e.left):
                    out.append((path, n.lineno, "ONE", "an assert that a literal value is nought or True"))
        for name, k, v in stores:                      # M238, 2: d['holds'] = True on a dict that is returned or written
            if name in given and CLAIM.search(k) and not chosen(k) and t.tainted(v) and _is_true_or_nought(t.fold(v)):
                out.append((path, v.lineno, "ONE", f"the claim {k!r} is typed, not computed"))
    seen, uniq = set(), []
    for x in out:
        if x not in seen:
            seen.add(x); uniq.append(x)
    return uniq


MATH_LIBS = {"math", "cmath", "fractions", "decimal", "itertools", "numpy", "scipy", "sympy", "mpmath", "snappy", "networkx",
             "statistics", "random", "functools", "collections"}


def _mentions_frontier(e, t=None, depth=0):
    if depth > 20 or e is None:
        return False
    for x in ast.walk(e):
        if isinstance(x, ast.Constant) and isinstance(x.value, str) and "frontier" in x.value:
            return True
        if t is not None and isinstance(x, ast.Name):
            _, vals = t.lookup(x.id)
            for v in vals or []:
                if not isinstance(v, tuple) and _mentions_frontier(v, t, depth + 1):
                    return True
    return False


def check_two_source(src, path="<src>"):
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")              # an old file's escape warnings are not this check's business
            tree = ast.parse(src)
    except SyntaxError as e:                   # Review 105, R105-3
        return [(path, getattr(e, "lineno", 1) or 1, "TWO", "the file does not parse, so the check cannot read it")]
    out = []
    # CHANGED 2026-12-31 (Review 105, R105-3): names were looked up in the module alone, so that a path made inside a
    # test function was not followed; and only subprocess.run written out was seen, not `from subprocess import run`
    # nor `import subprocess as sp`. Each call is read now in the scope it stands in, with the names it was imported by.
    alias = {}                                          # a local name -> "subprocess", "os", "sys", "subprocess.run", ...
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names:
                alias[a.asname or a.name.split(".")[0]] = a.name if a.asname else a.name.split(".")[0]
        elif isinstance(n, ast.ImportFrom) and n.module in ("subprocess", "os", "sys", "runpy", "importlib", "importlib.util"):
            for a in n.names:
                alias[a.asname or a.name] = "%s.%s" % (n.module, a.name)
    path_into_frontier = False
    calls = []
    for scope, body in _scopes(tree):
        st = Taint(scope)
        calls += [(n, st) for n in _own_nodes(body) if isinstance(n, ast.Call)]
    for n, t in calls:
        if isinstance(n.func, ast.Name) and alias.get(n.func.id, "").count(".") == 1:
            mod_, attr_ = alias[n.func.id].split(".")
            if (mod_ == "subprocess" and attr_ in ("run", "check_output", "check_call", "call", "Popen")) or \
                    (mod_ == "os" and attr_ == "system"):
                if any(_mentions_frontier(a, t) for a in n.args):
                    out.append((path, n.lineno, "TWO", "a frontier/ script is run as the lock"))
            if attr_ in ("spec_from_file_location", "run_path", "run_module", "import_module") and any(_mentions_frontier(a, t) for a in n.args):
                out.append((path, n.lineno, "TWO", f"a frontier/ producer is loaded by {attr_}"))
        if isinstance(n.func, ast.Attribute):
            f = n.func
            owner = ast.unparse(f.value) if hasattr(ast, "unparse") else ""
            head = owner.split(".")[0]
            owner = (alias.get(head, head) + owner[len(head):]) if head in alias and "." not in alias.get(head, "") else owner
            if owner == "sys.path" and f.attr in ("insert", "append") and any(_mentions_frontier(a, t) for a in n.args):
                path_into_frontier = True
                out.append((path, n.lineno, "TWO", "a path into frontier/ is put on sys.path"))
            if f.attr in ("spec_from_file_location", "run_path", "run_module", "import_module") and any(_mentions_frontier(a, t) for a in n.args):
                out.append((path, n.lineno, "TWO", f"a frontier/ producer is loaded by {f.attr}"))
            if owner in ("subprocess",) and f.attr in ("run", "check_output", "check_call", "call", "Popen") and \
                    any(_mentions_frontier(a, t) for a in n.args):
                out.append((path, n.lineno, "TWO", "a frontier/ script is run as the lock"))
            if owner == "os" and f.attr == "system" and any(_mentions_frontier(a, t) for a in n.args):
                out.append((path, n.lineno, "TWO", "a frontier/ script is run as the lock"))
        if isinstance(n.func, ast.Name) and n.func.id in ("exec", "eval", "__import__") and \
                any(_mentions_frontier(a, t) for a in n.args):
            out.append((path, n.lineno, "TWO", f"{n.func.id} of a frontier/ file"))
    if path_into_frontier:
        for n in ast.walk(tree):
            if isinstance(n, (ast.Import, ast.ImportFrom)):
                names = [a.name for a in n.names] if isinstance(n, ast.Import) else [n.module or ""]
                for name in names:
                    top = name.split(".")[0]
                    if top and top not in sys.stdlib_module_names and top not in MATH_LIBS | {"pytest", "json"}:
                        out.append((path, n.lineno, "TWO", f"{top} is imported after a path into frontier/"))
    reads_frontier = _mentions_frontier(tree)
    if reads_frontier and not out:
        imports = {(a.name if isinstance(n, ast.Import) else (n.module or "")).split(".")[0]
                   for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom)) for a in n.names}
        helpers = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and not n.name.startswith("test")]
        arith = [n for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Mult, ast.Pow, ast.Sub, ast.MatMult, ast.FloorDiv, ast.Mod))
                 and not (isinstance(n.op, ast.Mod) and isinstance(n.left, ast.Constant) and isinstance(n.left.value, str))]
        if not (imports & MATH_LIBS) and not helpers and not arith:
            out.append((path, 1, "TWO", "the lock reads frontier/ files and computes nothing of its own"))
    return out


def files_one(root=ROOT):
    pats = ["frontier/*/verification/*.py", "frontier/*/verification/**/*.py", "scripts/**/*.py", "tests/test_*.py", "tests/**/test_*.py"]
    out = set()
    for p in pats:
        out.update(glob.glob(os.path.join(root, p), recursive=True))
    gate_tests = re.compile(r"tests/(test_gate|test_the_planted_faults|test_math_checks)")
    return sorted(f for f in out if not gate_tests.search(os.path.relpath(f, root).replace(os.sep, "/")))


def files_two(root=ROOT):
    out = set(glob.glob(os.path.join(root, "tests", "test_b*.py")))
    for pat in ("*referee*.py", "*lock*.py"):
        out.update(glob.glob(os.path.join(root, "frontier", "*", "verification", "**", pat), recursive=True))
    return sorted(out)


UNREAD = []                                   # files the check could not follow to the end (too deep); named, not passed


# ADDED 2026-12-31 (main's M242: check one took nearly two minutes on main's machine, the longest gate). What a file
# gives depends on its bytes, on this program and on the Python that parses it, and on nothing else; so it is kept
# under those three, and a file that has not changed is not read again. The files that must be read are read by
# several processes at once. Neither changes what is found (tests/test_math_checks.py compares the two ways). The keep
# is outside the repository; MATH_CHECKS_CACHE names another, and MATH_CHECKS_NO_CACHE=1 turns it off.
CACHE = os.environ.get("MATH_CHECKS_CACHE") or os.path.join(os.path.expanduser("~"), ".cache", "origin-axiom", "math_checks.json")
UNREAD_MARK = "the check could not follow this file to its end"


def _keep_key(check):
    import hashlib, platform
    me = hashlib.sha256(open(__file__, "rb").read()).hexdigest()[:16]
    return "%s:%s:%s" % (check, me, ".".join(platform.python_version_tuple()[:2]))


def _one_file(args):
    """(sha of the bytes, [(line, CHECK, what)] or None if it could not be read): one file, in any process"""
    import hashlib
    check, path = args
    try:
        raw = open(path, "rb").read()
    except OSError:
        return None, None
    fn = check_one_source if check == "one" else check_two_source
    sys.setrecursionlimit(max(sys.getrecursionlimit(), 20000))
    try:
        found = [(line, c, what) for _, line, c, what in fn(raw.decode("utf-8", errors="replace"), "<f>")]
    except RecursionError:
        found = [(1, check.upper(), UNREAD_MARK)]
    return hashlib.sha256(raw).hexdigest(), found


def _read_many(check, todo, n):
    """_one_file for each, by n programs at once: this file started by itself with the names on its standard input.
    (main, 2026-12-31: a pool of processes starts the caller's own script again where processes are spawned, as on
    macOS, and a caller without a __main__ guard then breaks; so the caller is left out of it.)"""
    import subprocess
    lots = [todo[i::n] for i in range(n)]
    ps = [subprocess.Popen([sys.executable, "-B", os.path.abspath(__file__), "_read", check], stdin=subprocess.PIPE,
                           stdout=subprocess.PIPE, text=True, encoding="utf-8") for _ in lots]
    for p, lot in zip(ps, lots):
        p.stdin.write(json.dumps(lot))
        p.stdin.close()
    out = [None] * len(todo)
    for i, p in enumerate(ps):
        got = json.loads(p.stdout.read())
        if p.wait() != 0 or len(got) != len(lots[i]):
            raise RuntimeError("a reader of math_checks.py stopped before its end")
        out[i::n] = [(h, None if found is None else [tuple(v) for v in found]) for h, found in got]
    return out


def _read_keep(key):
    if os.environ.get("MATH_CHECKS_NO_CACHE") == "1":
        return None
    try:
        with open(CACHE, encoding="utf-8") as fh:
            return json.load(fh).get(key, {})
    except (OSError, ValueError):
        return {}


def _write_keep(key, entries):
    if os.environ.get("MATH_CHECKS_NO_CACHE") == "1":
        return
    try:
        try:
            with open(CACHE, encoding="utf-8") as fh:
                whole = json.load(fh)
        except (OSError, ValueError):
            whole = {}
        whole = {k: v for k, v in whole.items() if k.split(":")[0] != key.split(":")[0]}    # only this program's keep
        whole[key] = entries
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        tmp = "%s.%d.tmp" % (CACHE, os.getpid())
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(whole, fh)
        os.replace(tmp, CACHE)
    except OSError:
        pass                                          # a keep that cannot be written is no fault of the record's


def scan(check, files, root=ROOT, workers=None):
    import hashlib
    out = []
    del UNREAD[:]
    key = _keep_key(check)
    keep = _read_keep(key)
    use = keep is not None
    keep = dict(keep or {})
    shas, todo = {}, []
    for f in files:
        try:
            raw = open(f, "rb").read()
        except OSError:
            continue
        h = hashlib.sha256(raw).hexdigest()
        shas[f] = h
        if not (use and h in keep):
            todo.append(f)
    if todo:
        n = workers if workers is not None else min(8, os.cpu_count() or 1)
        if n > 1 and len(todo) > 100:
            results = _read_many(check, todo, n)
        else:
            results = [_one_file((check, f)) for f in todo]
        for f, (h, found) in zip(todo, results):
            if h is not None:
                keep[h] = found
    for f, h in shas.items():
        rel = os.path.relpath(f, root).replace(os.sep, "/")
        for line, c, what in keep.get(h, []):
            out.append((rel, line, c, what))
            if what == UNREAD_MARK:
                UNREAD.append(rel)
    if use and todo:
        _write_keep(key, {h: keep[h] for h in set(shas.values()) if h in keep})
    return out


if __name__ == "__main__":
    if sys.argv[1:2] == ["_read"]:                    # a reader started by _read_many
        print(json.dumps([_one_file((sys.argv[2], f)) for f in json.loads(sys.stdin.read())]))
        sys.exit(0)
    which = sys.argv[1] if len(sys.argv) > 1 else "one"
    files = [os.path.abspath(p) for p in sys.argv[2:]] or (files_one() if which == "one" else files_two())
    v = scan(which, files)
    for p, line, c, what in v:
        print(f"{p}:{line}: {c}: {what}")
    print(f"{len(v)} violation(s) in {len(files)} file(s)")
    sys.exit(1 if v else 0)
