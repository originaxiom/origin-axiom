"""The empty form for one look: what it asks, and whether a filled form leaves anything blank (M229, tool 1).

The form is `form_template.json`; its page is docs/look/THE_EMPTY_FORM.md. A filled form is a copy with every null
answered. This program does not look at anything and holds no measured number. It says:
  - which fields are blank (null, an empty string or an empty list), each by its path;
  - which questions of the template are not on the form at all: they are blanks too, for what is not on the form
    counts as not there (Review 104: until then a form with nothing on it was READY);
  - a list with nothing in it is written as the word "none" (assumptions, inputs), so that nothing is left out by
    leaving it empty;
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

COMBINE_LARGEST = "the largest S over the bound, which favours a yes"
COMBINE_ANY = "a yes if one case passes with its own S, which favours a yes"
COMBINE_EVERY = "a yes only if every case passes, a no only if every case fails, and neither between, which favours neither"

CHOICES = {                                            # path suffix -> the answers it may take
    "error.summed": {"linear, each piece by its size", "in quadrature"},
    "error.measurement_error": {"in S", "not in S"},
    "error.spread_between_hands": {"in S", "not in S"},
    "assumptions[].used_to": {"move the prediction", "test only"},
    # each way of combining says whose risk it carries (M232, M233: a word that names a risk says whose it is)
    "assumptions[].combined_by": {COMBINE_LARGEST, COMBINE_ANY, COMBINE_EVERY},
    "inputs[].used_for": {"the error only", "the prediction"},
    # M240 (sm2's way 4): an input that is not measured says how its cases combine, as an assumption does
    "inputs[].combined_by": {COMBINE_LARGEST, COMBINE_ANY, COMBINE_EVERY, "n/a, it is measured"},
    "luck.ranges[].spaced": {"evenly", "evenly in its logarithm"},
    "observables[].under_a_change_of_basis": {"unchanged", "changed"},          # M237: the three fields
    "inputs[].measured": {True, False},
    "statement.does_the_plain_theory_say_it_too": {"yes", "no"},
    "statement.do_we_know_the_answer_already": {"yes", "no"},
    "band.rule.written_before_the_number": {True},
}
A_LIST = {"observables[].entries", "assumptions[].bound", "ways_out_named", "history.sizes_with_a_unit", "luck.ranges[].range",   # nulls a list may answer
          "prediction.parameters[].other_hands_and_their_values", "inputs[].bound_if_not_measured"}   # tool 3's two
NONE_FOR_A_LIST = {"assumptions", "inputs", "history.sizes_with_a_unit"}       # lists that may be answered by the word none, so as not to be left empty
FUNCS = {"abs", "ln", "exp", "sqrt"}
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def is_number(v):
    """A plain finite number: not true or false (which Python counts as 1 and 0), not a number without end, not NaN."""
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def listed(form, key):
    """A list on the form, where the word "none" says that there is nothing (an empty list is a blank)."""
    v = form.get(key)
    return [] if v == "none" else (v if isinstance(v, list) else [])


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
        elif form == "none" and path in NONE_FOR_A_LIST:
            return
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


def m240_checks(form):
    """M240, sm2's fourteen ways through the program that compares (relays/sm2_M103_cheat/ANSWER.md): what the form
    itself can refuse. The rest is the program's (compare_one_look.py)."""
    out = []
    obs = form.get("observables", []) if isinstance(form.get("observables"), list) else []
    syms = [o.get("symbol") for o in obs] + [q.get("symbol") for q in form.get("prediction", {}).get("parameters", []) or []] + \
           [x.get("symbol") for x in listed(form, "inputs")] + [a.get("symbol") for a in listed(form, "assumptions")]
    for s in syms:
        if s not in (None, "") and not SYMBOL.fullmatch(str(s)):
            out.append(f"the symbol {s!r} is not of plain letters, digits and _")
    # way 12: one key, one name; a measured number taken twice is taken as two that know nothing of each other
    keys = [k for o in obs for k in (o.get("entries") or []) if isinstance(o.get("entries"), list)] + \
           [x.get("key") for x in listed(form, "inputs") if x.get("measured") is True]
    for k in sorted({k for k in keys if keys.count(k) > 1}):
        out.append(f"the measured name {k!r} is taken twice; one key, one name")
    alias = same_as()                             # R105-2: two names for one measured thing are one key
    for k in sorted({k for k in keys if k in alias and alias[k] in keys}):
        out.append(f"the measured names {k!r} and {alias[k]!r} are one thing; one key, one name")
    # R105-2: with nothing carried, the factor is one, and no other
    for i, o in enumerate(obs):
        if o.get("carried_there_by") == NOT_CARRIED and o.get("carry_factor") not in (None, "") and str(o.get("carry_factor")).strip() != "1":
            out.append(f"observables[{i}].carry_factor: it is carried by nothing, so its factor is 1")
    # R105-2: the one folder of records lies inside the repository
    rec = form.get("look", {}).get("records") if isinstance(form.get("look"), dict) else None
    if isinstance(rec, str) and rec and (rec.startswith(("/", "\\", "~")) or ".." in rec.replace("\\", "/").split("/") or ":" in rec):
        out.append("look.records: a folder inside the repository, named from its root, with no .. in it")
    # way 4: an input that is not measured says how its cases combine
    for i, x in enumerate(listed(form, "inputs")):
        c = x.get("combined_by")
        if c in (None, ""):
            continue
        if x.get("measured") is False and c not in (COMBINE_LARGEST, COMBINE_ANY, COMBINE_EVERY):
            out.append(f"inputs[{i}].combined_by: it is not measured, so it says how its cases combine")
        if x.get("measured") is True and c != "n/a, it is measured":
            out.append(f"inputs[{i}].combined_by: it is measured, so the answer is n/a, it is measured")
    # the file of values sealed (sm2, the one to mend first)
    vs = form.get("values_sha256")
    if vs not in (None, "") and vs != "recorded first" and not HEX64.fullmatch(str(vs)):
        out.append("values_sha256: 64 hex digits, or the words recorded first")
    # luck (sm2's one mend for six): a range said on the form for every measured name that the prediction takes
    luck = form.get("luck")
    if isinstance(luck, dict) and isinstance(luck.get("ranges"), list):
        need = {k for o in obs for k in (o.get("entries") or []) if isinstance(o.get("entries"), list)} | \
               {x.get("key") for x in listed(form, "inputs") if x.get("measured") is True and x.get("used_for") == "the prediction"}
        have = set()
        for i, r in enumerate(luck["ranges"]):
            if not isinstance(r, dict):
                continue
            k, b, sp = r.get("key"), r.get("range"), r.get("spaced")
            if k not in (None, ""):
                if k not in need:
                    out.append(f"luck.ranges[{i}].key: {k!r} is no measured name that the prediction takes")
                if k in have:
                    out.append(f"luck.ranges[{i}].key: {k!r} has two ranges")
                have.add(k)
            if b is not None and not (isinstance(b, list) and len(b) == 2 and all(is_number(x) for x in b) and b[0] < b[1]):
                out.append(f"luck.ranges[{i}].range: two finite numbers, the first below the second")
            elif b is not None and sp == "evenly in its logarithm" and b[0] <= 0:
                out.append(f"luck.ranges[{i}].range: evenly in its logarithm needs a range above nought")
        if all(isinstance(r, dict) and r.get("key") not in (None, "") for r in luck["ranges"]):
            for k in sorted(need - have):
                out.append(f"luck.ranges: no range for {k!r}; every measured name that the prediction takes has one")
    return out


NOT_CARRIED = "nothing"         # the word for carried_there_by when the value is taken where it is measured


def three_fields(form):
    """M237, the three fields that main took up:
    - a change of basis: an observable says whether it is unchanged by one; one that is changed names its basis, and one
      that is unchanged names none;
    - a benchmark for whatever carries a value: an observable carried from one size to another names a case whose carried
      value is known from elsewhere, and the file and SHA-256 of its run, made before the look; one not carried names none;
    - one size with a unit at the most: the history may set one size with a unit (its anchor), or none, never two."""
    out = []
    for i, o in enumerate(form.get("observables", [])):
        basis, named = o.get("under_a_change_of_basis"), o.get("basis_named")
        if basis == "unchanged" and named not in (None, "", "none"):
            out.append(f"observables[{i}].basis_named: it is unchanged by a change of basis, so its basis is none")
        if basis == "changed" and named == "none":
            out.append(f"observables[{i}].basis_named: it is changed by a change of basis, so its basis is named")
        bench = o.get("carrying_benchmark")
        carried = o.get("carried_there_by")
        if isinstance(bench, dict) and carried not in (None, ""):
            nones = [k for k in ("case", "file", "sha256") if bench.get(k) == "none"]
            if carried == NOT_CARRIED and len(nones) != 3 and all(bench.get(k) not in (None, "") for k in ("case", "file", "sha256")):
                out.append(f"observables[{i}].carrying_benchmark: it is not carried, so its benchmark is none, none and none")
            if carried != NOT_CARRIED and nones:
                out.append(f"observables[{i}].carrying_benchmark: it is carried by {carried!r}, so a benchmark is named "
                           f"(none in: {', '.join(nones)})")
            sha = bench.get("sha256")
            if carried != NOT_CARRIED and sha not in (None, "", "none") and not HEX64.fullmatch(str(sha)):
                out.append(f"observables[{i}].carrying_benchmark.sha256: not 64 hex digits")
    sizes = form.get("history", {}).get("sizes_with_a_unit")
    if isinstance(sizes, list) and len(sizes) > 1:
        out.append(f"history.sizes_with_a_unit: one size with a unit at the most, and {len(sizes)} are set")
    elif sizes not in (None, "", "none") and not isinstance(sizes, list):
        out.append("history.sizes_with_a_unit: a list of one, or the word none")
    return out


SYMBOL = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")       # M240 (sm2's way 7): plain letters only, so that no two look alike


def loads_strict(text):
    """JSON in which no name stands twice in one object (M240, sm2's way 5: k written twice, 2 and then 40, and the
    reader saw the first while the program took the last)"""
    def pairs(items):
        out = {}
        for k, v in items:
            if k in out:
                raise ValueError(f"the name {k!r} stands twice")
            out[k] = v
        return out
    return json.loads(text, object_pairs_hook=pairs)


def symbols_in(expr):
    """The names an expression uses, after checking that it uses nothing but arithmetic and the four functions."""
    if "#" in expr or "\n" in expr or "\r" in expr:     # M240 (sm2's way 6): the reader sees a remark, the program half
        raise ValueError("an expression holds no # and no line end")
    tree = ast.parse(expr, mode="eval")
    names = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Call):
            if not (isinstance(n.func, ast.Name) and n.func.id in FUNCS) or n.keywords:
                raise ValueError("only abs, ln, exp and sqrt may be called")
            if len(n.args) != 1:                  # Review 105, R105-2: ln(x, 10) passed, and was reckoned as ln(x)
                raise ValueError(f"{n.func.id} takes one thing, and is given {len(n.args)}")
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
    for p in ("band.rule.sha256", "look.program.sha256", "look.program.checker_sha256"):
        v = form
        for k in p.split("."):
            v = v.get(k) if isinstance(v, dict) else None
        if v not in (None, "") and not HEX64.fullmatch(str(v)):
            out.append(f"{p}: not 64 hex digits")
    roles = [("observables", o.get("symbol")) for o in form.get("observables", [])] + \
            [("prediction.parameters", p.get("symbol")) for p in form.get("prediction", {}).get("parameters", [])] + \
            [("inputs", i.get("symbol")) for i in listed(form, "inputs")] + \
            [("assumptions", a.get("symbol")) for a in listed(form, "assumptions")]
    seen = {}
    for where, s in roles:                                       # one symbol is one thing (M232, fault 7)
        if s is None:
            continue
        if s in seen:
            out.append(f"the symbol {s!r} is two things: in {seen[s]} and in {where}")
        seen.setdefault(s, where)
        if s in FUNCS:
            out.append(f"the symbol {s!r} is the name of a function")
    declared = {o.get("symbol") for o in form.get("observables", [])} | \
               {p.get("symbol") for p in form.get("prediction", {}).get("parameters", [])} | \
               {i.get("symbol") for i in listed(form, "inputs")} | \
               {a.get("symbol") for a in listed(form, "assumptions")}
    declared.discard(None)
    exprs = [("prediction.residual", form.get("prediction", {}).get("residual"))] + \
            [(f"error.pieces[{i}].expression", p.get("expression")) for i, p in enumerate(form.get("error", {}).get("pieces", []))] + \
            [(f"observables[{i}].carry_factor", o.get("carry_factor")) for i, o in enumerate(form.get("observables", []))]
    for i, o in enumerate(form.get("observables", [])):          # an observable is made of its own entries and nothing else
        e = o.get("from_entries")
        if e in (None, ""):
            continue
        try:
            extra = symbols_in(str(e)) - set(o.get("entries") or [])
        except (SyntaxError, ValueError) as x:
            out.append(f"observables[{i}].from_entries: {x}"); continue
        if extra:
            out.append(f"observables[{i}].from_entries: names {sorted(extra)}, which are not its entries")
    for path, e in exprs:
        if e in (None, ""):
            continue
        try:
            unknown = symbols_in(str(e)) - declared
        except (SyntaxError, ValueError) as x:
            out.append(f"{path}: {x}")
            continue
        if unknown:
            out.append(f"{path}: names {sorted(unknown)}, which the form does not declare")
    # what says "for the error only" or "test only" binds (M232, fault 4): it may not stand in the residual,
    # nor in what makes or carries an observable
    res = form.get("prediction", {}).get("residual")
    made = [o.get("from_entries") for o in form.get("observables", [])] + [o.get("carry_factor") for o in form.get("observables", [])]
    try:
        in_res = symbols_in(str(res)) if res not in (None, "") else set()
        in_made = set().union(*[symbols_in(str(e)) for e in made if e not in (None, "")]) if made else set()
    except (SyntaxError, ValueError):
        in_res, in_made = set(), set()
    for i, x in enumerate(listed(form, "inputs")):
        if x.get("used_for") == "the error only" and x.get("symbol") in (in_res | in_made):
            out.append(f"inputs[{i}]: {x.get('symbol')!r} is for the error only, and stands in the prediction")
    for i, a in enumerate(listed(form, "assumptions")):
        if a.get("used_to") == "test only" and a.get("symbol") in (in_res | in_made):
            out.append(f"assumptions[{i}]: {a.get('symbol')!r} is to test only, and moves the prediction")
    out += three_fields(form) + m240_checks(form)
    for key in ("k", "s_max"):
        v = form.get("band", {}).get(key)
        if v is not None and not (is_number(v) and v > 0):
            out.append(f"band.{key}: must be a positive finite number")
    for i, p in enumerate(form.get("prediction", {}).get("parameters", [])):
        v = p.get("value")
        if v is not None and not is_number(v):
            out.append(f"prediction.parameters[{i}].value: must be a finite number")
        others = p.get("other_hands_and_their_values")
        if isinstance(others, list):
            for j, o in enumerate(others):
                if not (isinstance(o, dict) and is_number(o.get("value"))):
                    out.append(f"prediction.parameters[{i}].other_hands_and_their_values[{j}]: needs a hand and a finite value")
    for where, items, field in (("assumptions", listed(form, "assumptions"), "bound"),
                                ("inputs", [x for x in listed(form, "inputs") if x.get("measured") is False], "bound_if_not_measured")):
        for i, a in enumerate(items):
            b = a.get(field)
            if b is not None and not (isinstance(b, list) and len(b) == 2 and all(is_number(x) for x in b) and b[0] <= b[1]):
                out.append(f"{where}[{i}].{field}: must be two finite numbers in order")
            rb = a.get("rate_bound")                     # M236: how fast |residual| - k S can change along this bound
            if rb is not None and rb != "none" and not (is_number(rb) and rb > 0):
                out.append(f"{where}[{i}].rate_bound: a positive finite number, or the word none")
    return out


def same_as():
    """{key: the key that it is another name for} (Review 105, R105-2: v is G_F said otherwise)"""
    return {e["key"]: e["same_as"] for e in json.loads(MEASURED.read_text(encoding="utf-8"))["entries"] if e.get("same_as")}


def measured_keys():
    return {e["key"] for e in json.loads(MEASURED.read_text(encoding="utf-8"))["entries"]}


def the_lists_names():
    """the names of the list of what is measured, read from the file itself (a rehearsal may take none of them)"""
    return {e["key"] for e in json.loads(MEASURED.read_text(encoding="utf-8"))["entries"]}


def names_on(form):
    """every measured name the form takes: its observables' entries and its measured inputs' keys"""
    out = set()
    for o in form.get("observables", []):
        out.update(o.get("entries") or [])
    for x in listed(form, "inputs"):
        if x.get("measured") is True and x.get("key"):
            out.add(x["key"])
    return out


def unknown_entries(form, keys):
    out = []
    for i, o in enumerate(form.get("observables", [])):
        for k in (o.get("entries") or []):
            if k not in keys:
                out.append(f"observables[{i}].entries: {k!r} is not on the list of what is measured")
    for i, x in enumerate(listed(form, "inputs")):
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
        form = loads_strict(pathlib.Path(argv[1]).read_text(encoding="utf-8"))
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
