"""The program that compares (M229, tool 3; mended by M232's seven faults): it reads a sealed form and a file of
values, and says YES, NO or NEITHER by the rule written on the form, and by nothing else.

    python3 scripts/look/compare_one_look.py FORM.json VALUES.json --seal SHA256 [--rehearsal]

The folder of records is the one the form names, in this repository; it is not chosen when the program is run
(M232, fault 6). A changed form has another seal, and so another record: the seal of the one look belongs in
docs/LOOK_LEDGER.md beside it.

In order; the first thing that fails makes the answer NEITHER, with its reason:
  1. the form's bytes have the SHA-256 given as --seal: the form is the sealed one;
  2. the form is READY (form.py): no blank, nothing of the wrong kind, every entry on the list, one symbol one thing,
     nothing marked "for the error only" or "test only" in the prediction;
  3. the form names this program and form.py by their SHA-256, and they are these files;
  4. outside a rehearsal, the form's one folder of records holds no record for this seal: once begun, never again.
     A record "begun" is written now, before the values are opened, and it is completed whatever happens next;
  5. the file of values is of the form's edition, made up exactly when this is a rehearsal, and holds every value
     the form needs as a finite number;
  6. the reckoning: observables of their entries and carried by their factors; the residual; S summed as the form
     says; the measurement's own error and the spread between the hands in S only if the form says so. A number that
     is not a finite real (a power of a negative to a broken exponent, the logarithm of a negative) is NEITHER;
  7. the assumptions, and the inputs that are not measured, are searched over their bounds: a grid of 21 points on
     each, every step at which the residual changes its sign is bisected to its root, and the best and the worst
     points are refined in their cells. How the cases combine is the form's choice, and each choice says whose risk
     it carries (form.py: COMBINE_LARGEST, COMBINE_ANY, COMBINE_EVERY);
  8. a YES found at a point is a witness. A NO over a walked bound (and a YES that needs every case) is said only if
     the form's rate bound, how fast |residual| - k S can change per unit of each walked symbol, shows that nothing
     between two steps of the walk could turn it; without a rate bound it is NEITHER (M236, 2). A measured input's own
     error goes into S with the entries' when the form says the measurement's error is in S (M236, 1). A rehearsal
     takes no name of the list of what is measured, so that a look cannot be dressed as one (M236, 3).
  9. M240, sm2's fourteen ways (relays/sm2_M103_cheat/ANSWER.md): the file of values sealed by its SHA-256 on the form
     or first in the record, and the values used recorded; luck, 41 made-up numbers over the form's range for each
     measured name, and NEITHER if the form says NO in fewer than two of three; the measurement's error at both ends;
     the rate bound on k S too, S near s_max, and a rate that the walk itself breaks; a name twice, a remark, letters
     that are not plain, a number taken twice, an unmeasured input without a way of combining; and the two words of the
     statement beside the answer.
"""
import argparse, ast, hashlib, itertools, json, math, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import form as FORM                                                     # noqa: E402

FUNCS = {"abs": abs, "ln": math.log, "exp": math.exp, "sqrt": math.sqrt}
GRID = 21


class Neither(Exception):
    pass


def real(x, what):
    if isinstance(x, complex) or not isinstance(x, (int, float)) or not math.isfinite(x):
        raise Neither(f"{what} is not a finite real number")
    return float(x)


PARSED = {}


def parsed(expr):
    """an expression checked and parsed once (M240: luck reckons each walk 41 times over, and parsing was most of it)"""
    e = str(expr)
    if e not in PARSED:
        FORM.symbols_in(e)
        PARSED[e] = ast.parse(e, mode="eval")
    return PARSED[e]


def ev(expr, env):
    """An expression of the form's kind; every step must stay a finite real number (M232, fault 2)."""
    tree = parsed(expr)
    def go(n):
        if isinstance(n, ast.Expression):
            return go(n.body)
        if isinstance(n, ast.Constant):
            return float(n.value)
        if isinstance(n, ast.Name):
            if n.id not in env:
                raise Neither(f"no value for {n.id}")
            return real(env[n.id], n.id)
        if isinstance(n, ast.UnaryOp):
            return -go(n.operand) if isinstance(n.op, ast.USub) else go(n.operand)
        if isinstance(n, ast.BinOp):
            a, b = go(n.left), go(n.right)
            if isinstance(n.op, ast.Pow) and a < 0 and b != int(b):
                raise Neither(f"{expr!r}: a power of a negative number to a broken exponent")
            r = {ast.Add: lambda: a + b, ast.Sub: lambda: a - b, ast.Mult: lambda: a * b,
                 ast.Div: lambda: a / b, ast.Pow: lambda: a ** b}[type(n.op)]()
            return real(r, repr(expr))
        if isinstance(n, ast.Call):
            return real(FUNCS[n.func.id](go(n.args[0])), repr(expr))
        raise Neither("cannot reckon " + type(n).__name__)
    try:
        return go(tree)
    except (ValueError, ZeroDivisionError, OverflowError, TypeError) as e:
        raise Neither(f"{expr!r} cannot be reckoned: {e}")


def combine(xs, how):
    return sum(abs(x) for x in xs) if how == "linear, each piece by its size" else math.sqrt(sum(x * x for x in xs))


class Reckoning:
    def __init__(self, form, values):
        self.form, vals = form, values["values"]
        self.entries, self.errors = {}, {}
        for o in form["observables"]:
            for k in o["entries"]:
                v = vals.get(k)
                if not isinstance(v, dict) or not FORM.is_number(v.get("value")) or not FORM.is_number(v.get("error")):
                    raise Neither(f"the file of values has no finite value and error for {k}")
                self.entries[k], self.errors[k] = float(v["value"]), float(v["error"])
        self.env = {p["symbol"]: float(p["value"]) for p in form["prediction"]["parameters"]}
        self.input_errors = {}                       # M236, 1: a measured input's own error, for S
        for i in FORM.listed(form, "inputs"):
            if i["measured"] is True:
                v = vals.get(i["key"])
                if not isinstance(v, dict) or not FORM.is_number(v.get("value")):
                    raise Neither(f"the file of values has no finite value for {i['key']}")
                self.env[i["symbol"]] = float(v["value"])
                if form["error"]["measurement_error"] == "in S":
                    if not FORM.is_number(v.get("error")):
                        raise Neither(f"the measurement's error is in S, and {i['key']} has no finite error")
                    self.input_errors[i["symbol"]] = float(v["error"])

    def residual(self, entries, env):
        e = dict(env)
        for o in self.form["observables"]:
            e[o["symbol"]] = ev(o["from_entries"], entries) * ev(o["carry_factor"], env)
        return ev(self.form["prediction"]["residual"], e), e

    def at(self, y):
        """The residual and S at one point y of the bounds."""
        form, env = self.form, {**self.env, **y}
        r, full = self.residual(self.entries, env)
        pieces = [ev(p["expression"], full) for p in form["error"]["pieces"]]
        if form["error"]["measurement_error"] == "in S":
            # CHANGED 2026-12-31 (M240, sm2's ways 11 and 14): the slope at one point was taken for the whole error,
            # so that a residual flat where the value stands, or a step lost by rounding beside a large number, had
            # no error at all. Each measured number is moved now to both ends of its error, and the larger change is
            # its piece; if the slope says otherwise by more than a factor of two, the reckoning cannot be trusted.
            dev = []
            moves = [(k, v, self.errors[k], lambda k, x: self.residual({**self.entries, k: x}, env)[0]) for k, v in self.entries.items()] + \
                    [(s, env[s], e, lambda s, x: self.residual(self.entries, {**env, s: x})[0]) for s, e in self.input_errors.items()]
            for name, v, e, move in moves:
                if e == 0:
                    continue
                h = 1e-6 * (abs(v) or 1.0)
                slope = abs((move(name, v + h) - r) / h * e)
                ends = max(abs(move(name, v + e) - r), abs(move(name, v - e) - r))
                if min(slope, ends) < 0.5 * max(slope, ends) and max(slope, ends) > 1e-12 * (1 + abs(r)):
                    raise Neither(f"the error of {name} at its two ends ({ends:.3g}) and by the slope ({slope:.3g}) disagree; "
                                  "the residual is not straight enough over the error to say")
                dev.append(ends)
            # CHANGED 2026-12-31 (Review 105, R105-2): the measured errors were added by squares whatever the form said;
            # they are summed as the form says the pieces are. The line as it stood:
            #     pieces.append(math.sqrt(sum(d * d for d in dev)))
            pieces.append(combine(dev, form["error"]["summed"]))
        if form["error"]["spread_between_hands"] == "in S":
            spread = 0.0
            for p in form["prediction"]["parameters"]:
                others = p["other_hands_and_their_values"]
                if not isinstance(others, list):
                    raise Neither(f"the spread between the hands is in S, and {p['symbol']} has no list of other hands")
                for o in others:
                    r2, _ = self.residual(self.entries, {**env, p["symbol"]: float(o["value"])})
                    spread = max(spread, abs(r2 - r))
            pieces.append(spread)
        return r, combine(pieces, form["error"]["summed"])


def rates_of(form):
    """the form's bound on how fast |residual| - k S can change per unit of each walked symbol; None where it says none"""
    items = list(FORM.listed(form, "assumptions")) + [i for i in FORM.listed(form, "inputs") if i["measured"] is False]
    return [None if x.get("rate_bound") in (None, "none") else float(x["rate_bound"]) for x in items]


def margin(form, axes):
    """how far |residual| - k S can fall between the points of the walk: the sum over the bounds of rate times half a
    step; None if one bound has no rate (then a NO, or a yes for every case, cannot be made sure)"""
    rates = rates_of(form)
    if not axes:
        return 0.0
    if any(r is None for r in rates):
        return None
    return sum(r * (hi - lo) / (GRID - 1) / 2 for r, (_, (lo, hi)) in zip(rates, axes))


def axes_of(form):
    axes = [(a["symbol"], a["bound"]) for a in FORM.listed(form, "assumptions")]
    axes += [(i["symbol"], i["bound_if_not_measured"]) for i in FORM.listed(form, "inputs") if i["measured"] is False]
    if len(axes) > 3:
        raise Neither("more than three bounds to search; the form must say how they are searched")
    return axes


def points(axes):
    grids = [[lo + (hi - lo) * j / (GRID - 1) for j in range(GRID)] for _, (lo, hi) in axes]
    return [tuple(p) for p in itertools.product(*grids)] if grids else [()]


def neighbours(axes):
    """every pair of neighbouring points of the walk, (p, q, i) with q one step past p along axis i, found by counting
    the steps in whole numbers. CHANGED 2026-12-31 (Review 105, R105-1, both readers of the code): the next step was
    looked for as p[i] + step, a sum of broken numbers that differs in its last digit from the point of the grid, so that
    6 of 20 pairs were missed on [0, 1], 14 on [-1, 1] and 16 on [-0.5, 0.9]. The line as it stood, in roots and in
    walk_keeps_its_rate:
        q = list(p); q[i] = p[i] + step; q = tuple(q)
        if q not in index:
            continue"""
    grids = [[lo + (hi - lo) * j / (GRID - 1) for j in range(GRID)] for _, (lo, hi) in axes]
    out = []
    for idx in itertools.product(range(GRID), repeat=len(axes)):
        p = tuple(g[j] for g, j in zip(grids, idx))
        for i in range(len(axes)):
            if idx[i] + 1 < GRID:
                q = p[:i] + (grids[i][idx[i] + 1],) + p[i + 1:]
                out.append((p, q, i))
    return out


def refine(f, start, axes, sense):
    """Coordinate search in the cell around a point of the grid; sense +1 finds a smaller f, -1 a larger one."""
    x = list(start)
    for _ in range(3):
        for i, (_, (lo, hi)) in enumerate(axes):
            step = (hi - lo) / (GRID - 1)
            a, b = max(lo, x[i] - step), min(hi, x[i] + step)
            g = (math.sqrt(5) - 1) / 2
            c, d = b - g * (b - a), a + g * (b - a)
            fc, fd = sense * f(x[:i] + [c] + x[i + 1:]), sense * f(x[:i] + [d] + x[i + 1:])
            for _ in range(40):
                if fc <= fd:
                    b, d, fd = d, c, fc; c = b - g * (b - a); fc = sense * f(x[:i] + [c] + x[i + 1:])
                else:
                    a, c, fc = c, d, fd; d = a + g * (b - a); fd = sense * f(x[:i] + [d] + x[i + 1:])
            best = min([(sense * f(x), x[i]), (fc, c), (fd, d)])
            x[i] = best[1]
    return tuple(x)


def roots(rk, axes, pts, cache):
    """Every step of the grid at which the residual changes sign, bisected to its root (M232, fault 1)."""
    out = []
    names = [s for s, _ in axes]
    for p, q, i in neighbours(axes):                     # R105-1: every pair, counted in whole steps
        ra, rb = cache[p][0], cache[q][0]
        if ra == 0 or ra * rb > 0:
            continue
        a, b = p[i], q[i]
        for _ in range(60):
            m = (a + b) / 2
            rm = rk.at(dict(zip(names, p[:i] + (m,) + p[i + 1:])))[0]
            if (rm > 0) == (ra > 0):
                a = m
            else:
                b = m
        out.append(p[:i] + ((a + b) / 2,) + p[i + 1:])
    return out


LUCK_POINTS = 41                 # M240: made-up numbers over each range said on the form
LUCK_NO = 2 / 3                  # a form that says NO less often than this, over its range, is no question


def luck(form, values):
    """sm2's one mend for six (M240): before the answer, every measured name that the prediction takes is replaced in
    turn by made-up numbers over the range that the form gives for it, the rest as in the file, and the answers are
    counted. A form that says NO in fewer than two cases of three is no question, and is not asked."""
    counts = {}
    for r in form["luck"]["ranges"]:
        lo, hi = float(r["range"][0]), float(r["range"][1])
        logs = r["spaced"] == "evenly in its logarithm"
        held = values["values"][r["key"]]["value"]
        if not lo <= held <= hi:                  # Review 105, R105-2: a range that does not hold the value asks nothing of it
            raise Neither(f"the range for luck of {r['key']} does not hold its measured value")
        c = {"YES": 0, "NO": 0, "NEITHER": 0}
        for j in range(LUCK_POINTS):
            t = (j + 0.5) / LUCK_POINTS
            x = math.exp(math.log(lo) + t * (math.log(hi) - math.log(lo))) if logs else lo + t * (hi - lo)
            # over a range in its logarithm the error keeps its share of the value; over an even range, its size
            true = values["values"][r["key"]]
            e = float(true.get("error", 0) or 0)
            e = e * abs(x / true["value"]) if logs and true["value"] else e
            v = {**values, "values": {**values["values"], r["key"]: {**true, "value": x, "error": e}}}
            try:
                c[verdict_at(form, v)[0]] += 1
            except Neither:
                c["NEITHER"] += 1
        counts[r["key"]] = c
        if c["NO"] < LUCK_NO * LUCK_POINTS:
            raise Neither(f"the form is no question: with {LUCK_POINTS} made-up numbers over its range for {r['key']} in the "
                          f"place of the measured one, it says NO in {c['NO']} only (YES {c['YES']}, NEITHER {c['NEITHER']})")
    return counts


def verdict(form, values):
    """the answer on the values, and then luck: a YES or a NO stands only if the form can say no (M240). What makes
    the answer NEITHER on the values themselves is said first, with its own reason."""
    answer, numbers = verdict_at(form, values)
    numbers["luck"] = luck(form, values)
    return answer, numbers


def walk_keeps_its_rate(form, axes, pts, cache, k):
    """sm2's way 13 (M240): where two steps of the walk differ by more than the form's rate bound allows, the bound is
    false. The bound covers |residual| - k S, and k S as well (M240, way 8)."""
    rates = rates_of(form)
    if not axes or any(r is None for r in rates):
        return
    for p, q, i in neighbours(axes):                     # R105-1: every pair, counted in whole steps
        (sym, (lo, hi)), rate = axes[i], rates[i]
        step = (hi - lo) / (GRID - 1)
        (ra, Sa), (rb, Sb) = cache[p], cache[q]
        room = rate * step * (1 + 1e-9) + 1e-12 * (1 + abs(ra) + abs(rb))
        if abs((abs(ra) - k * Sa) - (abs(rb) - k * Sb)) > room or abs(k * Sa - k * Sb) > room:
            raise Neither(f"the form's rate bound for {sym} is false: two steps of the walk differ by more than it allows")


def verdict_at(form, values):
    # CHANGED 2026-12-31 (M240, sm2's way 4): an input that is not measured is combined as the form says of it, and
    # no way of combining is taken without a word; the line as it stood read the assumptions alone:
    #     combos = {a["combined_by"] for a in FORM.listed(form, "assumptions")}
    combos = {a["combined_by"] for a in FORM.listed(form, "assumptions")} | \
             {i["combined_by"] for i in FORM.listed(form, "inputs") if i["measured"] is False}
    if len(combos) > 1:
        raise Neither("the bounds are combined in two ways")
    how = combos.pop() if combos else FORM.COMBINE_LARGEST
    k, s_max = float(form["band"]["k"]), float(form["band"]["s_max"])
    rk, axes = Reckoning(form, values), axes_of(form)
    names = [s for s, _ in axes]
    at = lambda p: rk.at(dict(zip(names, p)))
    pts = points(axes)
    cache = {p: at(p) for p in pts}
    walk_keeps_its_rate(form, axes, pts, cache, k)
    room_S = (margin(form, axes) / k) if axes and margin(form, axes) is not None else None
    S_of = lambda p: at(tuple(p))[1]

    def h(p, S_fixed=None):                       # |residual| - k S; below nought is a pass
        r, S = at(tuple(p))
        return abs(r) - k * (S_fixed if S_fixed is not None else S)

    if how == FORM.COMBINE_LARGEST:
        top = max(pts, key=lambda p: cache[p][1])
        S = max(cache[top][1], S_of(refine(S_of, top, axes, -1)) if axes else cache[top][1])
        if S > s_max:
            raise Neither(f"S reaches {S:.6g}, above s_max {s_max:g}")
        if axes and room_S is None:                # M240, way 8: S may pass s_max between two steps
            raise Neither("the bounds are walked, but the form gives no rate bound, so S could pass s_max between two steps")
        if axes and S + room_S > s_max:
            raise Neither(f"S reaches {S:.6g}, and between two steps it could pass s_max {s_max:g} by the form's rate bound")
        cand = sorted(pts, key=lambda p: abs(cache[p][0]))[:3]
        best = min([abs(cache[p][0]) for p in pts] + [abs(at(r)[0]) for r in roots(rk, axes, pts, cache)] +
                   ([abs(at(refine(lambda q: abs(at(tuple(q))[0]), c, axes, +1))[0]) for c in cand] if axes else []))
        if best <= k * S:
            return "YES", {"rule": how, "S": S, "least_abs_residual": best}
        m = margin(form, axes)                       # M236, 2: a NO only where nothing can pass between the steps
        if m is None:
            raise Neither("no case passes on the walk, but the form gives no rate bound, so a pass between two steps cannot be ruled out")
        if best - k * S <= 2 * m:                    # twice: the residual and the largest S can each move between the steps
            raise Neither("no case passes on the walk, but one could between two steps by the form's rate bound")
        return "NO", {"rule": how, "S": S, "least_abs_residual": best, "margin": m}

    usable = [p for p in pts if cache[p][1] <= s_max]
    if how == FORM.COMBINE_ANY:
        if not usable:
            raise Neither("in every case S is above s_max")
        rs = [r for r in roots(rk, axes, pts, cache) if at(r)[1] <= s_max]
        cand = sorted(usable, key=lambda p: abs(cache[p][0]) - k * cache[p][1])[:3]
        refined = [refine(h, c, axes, +1) for c in cand] if axes else []
        tries = [h(p) for p in usable] + [h(r) for r in rs] + [h(r) for r in refined if at(r)[1] <= s_max]
        best = min(tries)
        if best <= 0:
            return "YES", {"rule": how, "cases": len(pts), "usable": len(usable), "least": best}
        m = margin(form, axes)
        if m is None:
            raise Neither("no case passes on the walk, but the form gives no rate bound, so a pass between two steps cannot be ruled out")
        if best <= m or len(usable) < len(pts):
            raise Neither("no case passes on the walk, but one could between two steps by the form's rate bound, or where S was too large to judge")
        return "NO", {"rule": how, "cases": len(pts), "usable": len(usable), "least": best, "margin": m}

    # COMBINE_EVERY: every case must pass for a yes, every case must fail for a no
    if len(usable) < len(pts):
        raise Neither("in some case S is above s_max, so not every case can be judged")
    if axes and room_S is not None and max(cache[p][1] for p in pts) + room_S > s_max:
        raise Neither("between two steps S could pass s_max by the form's rate bound, so not every case can be judged")
    hs = {p: abs(cache[p][0]) - k * cache[p][1] for p in pts}
    hi = max(pts, key=lambda p: hs[p]); lo = min(pts, key=lambda p: hs[p])
    worst = max(hs[hi], h(refine(h, hi, axes, -1)) if axes else hs[hi])
    best = min([hs[lo]] + [h(r) for r in roots(rk, axes, pts, cache)] + ([h(refine(h, lo, axes, +1))] if axes else []))
    m = margin(form, axes)
    if m is None and axes and (worst <= 0 or best > 0):
        raise Neither("the walk's cases agree, but the form gives no rate bound, so a case between two steps could differ")
    m = m or 0.0
    if worst <= -m:
        answer = "YES"
    elif best > m:
        answer = "NO"
    else:
        raise Neither("some cases pass and some fail, or could between two steps")
    return answer, {"rule": how, "least": best, "most": worst, "margin": m}


def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def records_dir(form, root):
    """the form's one folder of records, which must lie inside the repository (Review 105, R105-2)"""
    root = pathlib.Path(root).resolve()
    rec = (root / form["look"]["records"]).resolve()
    if rec != root and root not in rec.parents:
        raise Neither("the form's folder of records lies outside the repository")
    return rec


def already_looked(records, seal):
    return (pathlib.Path(records) / f"look_{seal}.json").exists()


def run(form_path, values_path, seal, rehearsal=False, root=None):
    """The answer, its reason and its numbers. It never raises: whatever fails is NEITHER, with why."""
    root = pathlib.Path(root) if root else HERE.parents[1]
    record, values_sha, values_used, beside = None, None, None, []
    try:
        raw = pathlib.Path(form_path).read_bytes()
        if hashlib.sha256(raw).hexdigest() != seal:
            raise Neither("the form is not the sealed one: its SHA-256 is not the seal")
        try:
            form = FORM.loads_strict(raw.decode("utf-8"))
        except ValueError as e:                    # M240, way 5
            raise Neither(f"the form cannot be read as one thing: {e}")
        if rehearsal:                                # M236, 3: a look may not be dressed as a rehearsal
            real = FORM.names_on(form) & FORM.the_lists_names()
            if real:
                raise Neither("a rehearsal takes no name of the list of what is measured, and this form takes " + ", ".join(sorted(real)[:4]))
            state, b, w = FORM.report(form, keys=FORM.names_on(form))
        else:
            state, b, w = FORM.report(form)
        if state != "READY":
            raise Neither(f"the form is not READY: {len(b)} blank(s), {len(w)} of the wrong kind")
        prog = form["look"]["program"]
        if prog["sha256"] != sha(__file__) or prog["checker_sha256"] != sha(FORM.__file__):
            raise Neither("the form names another program: its hashes are not this program's and form.py's")
        if not rehearsal:
            rec = records_dir(form, root)
            if already_looked(rec, seal):
                raise Neither("this form has been looked at, or a look was begun; a second look is refused")
            rec.mkdir(parents=True, exist_ok=True)
            record = rec / f"look_{seal}.json"
            record.write_text(json.dumps({"state": "begun", "seal": seal}) + "\n", encoding="utf-8")
        # M240, sm2's first mend: the file of values is sealed. Its SHA-256 stands on the form before the look, or,
        # where nobody may open the values before, it is the first thing that the record holds, before they are read
        vraw = pathlib.Path(values_path).read_bytes()
        values_sha = hashlib.sha256(vraw).hexdigest()
        said = form["values_sha256"]
        if said != "recorded first" and said != values_sha:
            raise Neither("the file of values is not the one sealed on the form: its SHA-256 is not the form's")
        if record is not None:
            record.write_text(json.dumps({"state": "begun", "seal": seal, "values_sha256": values_sha}) + "\n", encoding="utf-8")
        try:
            values = FORM.loads_strict(vraw.decode("utf-8"))
        except ValueError as e:
            raise Neither(f"the file of values cannot be read as one thing: {e}")
        if values.get("made_up") is not rehearsal:
            raise Neither("a rehearsal takes made-up values only, and a look takes no made-up values")
        if values.get("edition") != form["values_edition"]:
            raise Neither("the file of values is not of the edition the form names")
        taken = sorted({k for o in form["observables"] for k in o["entries"]} |
                       {i["key"] for i in FORM.listed(form, "inputs") if i["measured"] is True})
        values_used = {k: values.get("values", {}).get(k) for k in taken}
        answer, numbers = verdict(form, values)
        reason = "by the rule on the form"
        # M240, sm2's way 9: what the form says of the plain theory and of the answer known goes with the answer
        beside = [w for q, w in (("does_the_plain_theory_say_it_too", "the plain theory says it too"),
                                 ("do_we_know_the_answer_already", "the answer was known already")) if form["statement"][q] == "yes"]
    except Neither as e:
        answer, numbers, reason = "NEITHER", {}, str(e)
    except Exception as e:                                   # the program itself failed: still an ended run
        answer, numbers, reason = "NEITHER", {}, f"the program failed: {type(e).__name__}: {e}"
    out = {"answer": answer, "reason": reason, "numbers": numbers, "seal": seal, "rehearsal": rehearsal,
           "beside": beside, "values_sha256": values_sha, "values_used": values_used}
    if record is not None:
        record.write_text(json.dumps({"state": "ended", **out}, indent=1) + "\n", encoding="utf-8")
    return out


def main(argv):
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("form"); a.add_argument("values")
    a.add_argument("--seal", required=True); a.add_argument("--rehearsal", action="store_true")
    x = a.parse_args(argv[1:])
    out = run(x.form, x.values, x.seal, x.rehearsal)
    print(f"{out['answer']}: {out['reason']}" + "".join(f"; and {w}" for w in out["beside"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
