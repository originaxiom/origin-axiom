"""The empty form for one look: what it asks, and whether a filled form leaves anything blank (M229, tool 1).

The form is `form_template.json`; its page is docs/look/THE_EMPTY_FORM.md. A filled form is a copy with every null
answered. This program does not look at anything and holds no measured number. It says:
  - which fields are blank (null, an empty string or an empty list), each by its path;
  - which questions of the template are not on the form at all: they are blanks too, for what is not on the form
    counts as not there (Review 104: until then a form with nothing on it was READY);
  - which answers are of the wrong kind (a choice outside its list, a hash that is not 64 hex digits, a residual that
    names a symbol the form does not declare, or that uses anything but + - * / ** and abs, ln, exp, sqrt);
  - that every measured entry the form names is a key of the list of what is measured (`measured.json`, tool 2);
  - READY, if nothing is blank and nothing is of the wrong kind; otherwise BLANKS, which at the seal means NEITHER.

    python3 scripts/look/form.py FORM.json            # the report
    python3 scripts/look/form.py --template           # the template's own blanks (all of them)
"""
import ast, json, math, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
TEMPLATE = HERE / "form_template.json"
MEASURED = HERE / "measured.json"          # tool 2: the list of what is measured, with no value

CHOICES = {                                            # path suffix -> the answers it may take
    "error.summed": {"linear, each piece by its size", "in quadrature"},
    "error.measurement_error": {"in S", "not in S"},
    "error.spread_between_hands": {"in S", "not in S"},
    "assumptions[].used_to": {"move the prediction", "test only"},
    "assumptions[].combined_by": {"the worst case", "one band for each case, and their union"},
    "inputs[].used_for": {"the error only", "the prediction"},
    "inputs[].measured": {True, False},
    "statement.does_the_plain_theory_say_it_too": {"yes", "no"},
    "statement.do_we_know_the_answer_already": {"yes", "no"},
    "band.rule.written_before_the_number": {True},
}
A_LIST = {"observables[].entries", "assumptions[].bound", "ways_out_named"}      # nulls of the template that a list may answer
FUNCS = {"abs", "ln", "exp", "sqrt"}
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def blanks(node, path=""):
    """Every null, empty string or empty list, by its path."""
    if node is None or node == "" or node == []:
        yield path or "(the form)"
    elif isinstance(node, dict):
        for k, v in node.items():
            yield from blanks(v, f"{path}.{k}" if path else k)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from blanks(v, f"{path}[{i}]")


def missing(form, asked, path=""):
    """Every question of the template that the form does not hold, by its path."""
    if isinstance(asked, dict):
        if isinstance(form, dict):
            for k, v in asked.items():
                p = f"{path}.{k}" if path else k
                if k not in form:
                    yield p
                else:
                    yield from missing(form[k], v, p)
        elif form not in (None, "", []):
            yield path or "(the form)"
    elif isinstance(asked, list) and asked:
        if isinstance(form, list):
            for i, v in enumerate(form):
                yield from missing(v, asked[0], f"{path}[{i}]")
        elif form not in (None, ""):
            yield path


def misshapen(form, asked, path="", generic=""):
    """A single answer where the template asks for one, and the fixed words of the template unchanged."""
    if isinstance(asked, dict) and isinstance(form, dict):
        for k, v in asked.items():
            if k in form:
                yield from misshapen(form[k], v, f"{path}.{k}" if path else k, f"{generic}.{k}" if generic else k)
    elif isinstance(asked, list) and asked and isinstance(form, list):
        for i, v in enumerate(form):
            yield from misshapen(v, asked[0], f"{path}[{i}]", generic + "[]")
    elif asked is None and isinstance(form, (dict, list)) and form and not (isinstance(form, list) and generic in A_LIST):
        yield f"{path}: one answer is asked for, not several"
    elif asked is not None and not isinstance(asked, (dict, list)) and (type(form) is not type(asked) or form != asked):
        yield f"{path}: these words are fixed, and are not those of the template"


def symbols_in(expr):
    """The names an expression uses, after checking that it uses nothing but arithmetic and the four functions."""
    tree = ast.parse(expr, mode="eval")
    names = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Call):
            if not (isinstance(n.func, ast.Name) and n.func.id in FUNCS) or n.keywords:
                raise ValueError("only abs, ln, exp and sqrt may be called")
        elif isinstance(n, ast.Name):
            if n.id not in FUNCS:
                names.add(n.id)
        elif not isinstance(n, (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Constant, ast.Load,
                                ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow, ast.USub, ast.UAdd)):
            raise ValueError("not allowed in an expression: " + type(n).__name__)
        if isinstance(n, ast.Constant) and not isinstance(n.value, (int, float)):
            raise ValueError("only numbers may stand in an expression")
    return names


def wrong_kinds(form):
    out = []
    def walk(node, path, generic):
        if isinstance(node, dict):
            for k, v in node.items():
                walk(v, f"{path}.{k}" if path else k, f"{generic}.{k}" if generic else k)
        elif isinstance(node, list):
            for i, v in enumerate(node):
                walk(v, f"{path}[{i}]", generic + "[]")
        elif node is not None and node != "" and generic in CHOICES and \
                not any(type(node) is type(c) and node == c for c in CHOICES[generic]):
            out.append(f"{path}: {node!r} is not one of {sorted(map(str, CHOICES[generic]))}")
    walk(form, "", "")
    for p in ("band.rule.sha256", "look.program.sha256"):
        v = form
        for k in p.split("."):
            v = v.get(k) if isinstance(v, dict) else None
        if v not in (None, "") and not HEX64.fullmatch(str(v)):
            out.append(f"{p}: not 64 hex digits")
    declared = {o.get("symbol") for o in form.get("observables", [])} | \
               {p.get("symbol") for p in form.get("prediction", {}).get("parameters", [])} | \
               {i.get("symbol") for i in form.get("inputs", [])} | \
               {a.get("symbol") for a in form.get("assumptions", [])}
    declared.discard(None)
    exprs = [("prediction.residual", form.get("prediction", {}).get("residual"))] + \
            [(f"error.pieces[{i}].expression", p.get("expression")) for i, p in enumerate(form.get("error", {}).get("pieces", []))]
    for path, e in exprs:
        if e in (None, ""):
            continue
        try:
            unknown = symbols_in(e) - declared
        except (SyntaxError, ValueError) as x:
            out.append(f"{path}: {x}")
            continue
        if unknown:
            out.append(f"{path}: names {sorted(unknown)}, which the form does not declare")
    for key in ("k", "s_max"):
        v = form.get("band", {}).get(key)
        if v is not None and (isinstance(v, bool) or not (isinstance(v, (int, float)) and math.isfinite(v) and v > 0)):
            out.append(f"band.{key}: must be a positive number")
    return out


def measured_keys():
    return {e["key"] for e in json.loads(MEASURED.read_text(encoding="utf-8"))["entries"]}


def unknown_entries(form, keys):
    out = []
    for i, o in enumerate(form.get("observables", [])):
        for k in (o.get("entries") or []):
            if k not in keys:
                out.append(f"observables[{i}].entries: {k!r} is not on the list of what is measured")
    for i, x in enumerate(form.get("inputs", [])):
        if x.get("measured") is True and x.get("key") not in (None, "") and x["key"] not in keys:
            out.append(f"inputs[{i}].key: {x['key']!r} is not on the list of what is measured")
    return out


def report(form, keys=None):
    """keys: the keys of the list of what is measured; by default measured.json's."""
    asked = json.loads(TEMPLATE.read_text(encoding="utf-8"))
    b = list(blanks(form)); b += [p for p in missing(form, asked) if p not in b]
    w = list(misshapen(form, asked)) + wrong_kinds(form) + unknown_entries(form, measured_keys() if keys is None else keys)
    state = "READY" if not b and not w else "BLANKS"
    return state, b, w


def main(argv):
    if argv[1:] == ["--template"]:
        form = json.loads(TEMPLATE.read_text(encoding="utf-8"))
    elif len(argv) == 2:
        form = json.loads(pathlib.Path(argv[1]).read_text(encoding="utf-8"))
    else:
        print(__doc__); return 2
    state, b, w = report(form)
    for x in b:
        print("blank:", x)
    for x in w:
        print("wrong kind:", x)
    print(f"{state}: {len(b)} blank(s), {len(w)} of the wrong kind" + ("" if state == "READY" else " -- at the seal this is NEITHER"))
    return 0 if state == "READY" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
