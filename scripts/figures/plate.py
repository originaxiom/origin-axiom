#!/usr/bin/env python3
"""A plate: one figure from one committed output file (main's M123 point 2; WORKING_RULES "A RESULT THAT VARIES CARRIES
A FIGURE", 2026-12-02; register row P-887).

THE SPEC, a small declarative file `<name>.plate.json` beside the output it draws:

    {"plate": "<id: lower case, digits, dashes>", "title": "...", "caption": "<plain words: what is shown>",
     "line": "<the gallery's group: the Markoff tower, the weave, the census, ...>",
     "data": "<the output file, relative to the spec>" | "<branch>:<path>" (a file committed on a seat's branch)
             | {"<key>": "<a file, either way>", ...}       (several files: each series or value names its key, "data"),
     "kind": "line" | "scatter" | "bar" | "categories",
     "x": {"label": "...", "scale": "linear" | "log"}, "y": {...},
     "series": [{"name": "...", "list": "<a list in the JSON, by its path>", "x": "<path in each item>",
                 "y": "<path in each item>"}
                | {"name": "...", "pattern": "<a regular expression with groups x and y, one point per match>"}],
                (a list may be a table: its values are the items; "absent": "skip" leaves out an item that lacks x or
                 y, a thread not yet in the weave, and without it such an item is refused)
     "reference_lines": [{"axis": "x" | "y", "value": <number> | "<its path in the JSON>", "name": "<its name>",
                          "named_in": "<where the record names it: an arc B<n> whose own Markdown holds the line's
                                      name, a register row P-<n>, a heard line H<n>, or a file inside the repository>"}],
     "heard": ["H38", ...]}           (optional: the heard ledger's lines the plate draws)

KIND "categories" [main's M124]: one bar per category and series, its count printed on it, for a count by modulus or by
reading. The spec adds "categories": ["<label>", ...], and each series is {"name": "...", "values": [<one per category>]}.
A value is a read, or a list of reads summed:
    {"data": "<key>", "path": "<path in a JSON file>"}     ("absent": 0 when the file leaves a zero count out)
    {"data": "<key>", "pattern": "<regular expression with group y>"}   the sum of y over every match; no match refuses
    {"data": "<key>", "count": "<regular expression>"}                  the number of matches, none being 0
Its x axis is the categories' label, with no scale.

A path is dot-separated keys and list indices ("H_a_top3.0.0"). A JSON file is read by `list`; any file by `pattern`.

THE SEATS' DATA FORM [main's M123 point 5]: a seat attaches its numbers to a listening report as one JSON file of this
form, and the generator draws it; no seat styles its own plate.

    {"format": "plate-data/1",
     "x": {"label": "..."}, "y": {"label": "..."},
     "series": [{"name": "...", "points": [[x, y], ...]}, ...],          (numbers only; at most six series)
     "source": {"seat": "<its seat code>", "script": "<the script that printed it>", "report": "<its report's path>"},
     "note": "<optional, plain words>"}

Nothing else: no colour, no style, no title of its own. A spec draws every series of such a file with "series": "all".

WHAT A PLATE CARRIES (the rule): its caption in plain words; its stamp, naming the arc or relay, the file, the file's
SHA-256 and the commit that holds it; and "Nothing compared with data". Its reference lines are only those the record
names: each says where, and the place must exist. No annotation, no colour of its own: the shared style draws it.

WHAT IS WRITTEN, and nothing else: `figures/<plate>.svg` and `figures/<plate>.data.json` (the points drawn, with the
stamp) in the arc's folder (for a spec under frontier/B<n>_*/) or beside the spec; and `docs/figures/MANIFEST.json`, every
plate in one list. The author's panel and the phone gallery read these; they are main's to build (M123, amended).

The data must be committed: a file of this repository whose working copy differs from HEAD's is refused, so a plate is
never stamped with a commit that does not hold what it drew. The same spec and the same committed file give the same
bytes (style.py draws without a plotting library).

    python3 scripts/figures/plate.py [SPEC ...]      # every spec under frontier/, relays/ and docs/figures/ if none given;
                                                     # named specs redraw those plates, and the manifest keeps the rest;
                                                     # a refusal leaves the manifest as it stands
    python3 scripts/figures/plate.py --check         # writes nothing; exit 1 if a plate or the manifest is not current
Exit 0 when every plate holds, 1 when one does not, 2 when a spec does not hold its form or its data cannot be drawn
(a path not in the file, a value that is not a finite number): a refusal, never a traceback."""
import hashlib
import importlib.util
import json
import math
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
_spec = importlib.util.spec_from_file_location("figures_style", HERE / "style.py")
STYLE = importlib.util.module_from_spec(_spec)
sys.dont_write_bytecode = True
_spec.loader.exec_module(STYLE)

MANIFEST = "docs/figures/MANIFEST.json"
SPEC_GLOB = ("frontier/**/*.plate.json", "relays/**/*.plate.json", "docs/figures/**/*.plate.json")
ID = re.compile(r"[a-z0-9][a-z0-9-]{1,60}")
KINDS = ("line", "scatter", "bar", "categories")
KEYS = {"plate", "title", "caption", "line", "data", "kind", "x", "y", "series"}
OPTIONAL = {"reference_lines", "heard", "categories"}
HEARD_ID = re.compile(r"H\d+")
NOTHING_COMPARED = "Nothing compared with data."


def _git(root, *args, text=True):
    r = subprocess.run(["git", *args], cwd=root, capture_output=True, text=text)
    return r.returncode, r.stdout


def walk(obj, path):
    """the value at a dot-separated path of keys and list indices"""
    for part in [p for p in str(path).split(".") if p != ""]:
        if isinstance(obj, list):
            obj = obj[int(part)]
        else:
            obj = obj[part]
    return obj


def spec_problems(spec):
    if not isinstance(spec, dict):
        return ["the spec is not a table"]
    bad = []
    missing, extra = sorted(KEYS - set(spec)), sorted(set(spec) - KEYS - OPTIONAL)
    if missing:
        bad.append("fields missing: " + ", ".join(missing))
    if extra:
        bad.append("fields not in the form: " + ", ".join(extra))
    if missing:
        return bad
    if not isinstance(spec["plate"], str) or not ID.fullmatch(spec["plate"]):
        bad.append("its plate id is not lower case letters, digits and dashes")
    if spec["kind"] not in KINDS:
        bad.append("its kind is not one of " + ", ".join(KINDS))
    if not isinstance(spec["caption"], str) or len(spec["caption"].split()) < 5:
        bad.append("its caption does not say in plain words what is shown")
    for ax in ("x", "y"):
        a = spec[ax]
        if not isinstance(a, dict) or not isinstance(a.get("label"), str) or a.get("scale", "linear") not in ("linear", "log"):
            bad.append("its %s axis needs a label and a scale, linear or log" % ax)
    keys = _data_keys(spec["data"])
    if keys is None:
        bad.append("its data is a file, or a table of files by key")
        keys = set()
    if "categories" in spec and spec["kind"] != "categories":
        bad.append("it names categories but its kind is %s" % spec["kind"])
    if spec["kind"] == "categories":
        bad += _category_problems(spec, keys)
    elif spec["series"] == "all":
        if keys != {""}:
            bad.append("a seat's file is drawn from one file")    # a seat's file in the form plate-data/1
    elif not isinstance(spec["series"], list) or not spec["series"]:
        bad.append("it draws no series")
    elif len(spec["series"]) > len(STYLE.SERIES):
        bad.append("it draws more than %d series" % len(STYLE.SERIES))
    else:
        for i, s in enumerate(spec["series"], 1):
            if not isinstance(s, dict) or not isinstance(s.get("name"), str) or not (
                    ("list" in s and "x" in s and "y" in s) or isinstance(s.get("pattern"), str)):
                bad.append("series %d names neither a list with x and y nor a pattern" % i)
            elif isinstance(s, dict) and s.get("data", "") not in keys:
                bad.append("series %d names a file the data does not hold: %r" % (i, s.get("data", "")))
            elif isinstance(s, dict) and s.get("absent", "skip") != "skip":
                bad.append("series %d: absent is \"skip\" or not given" % i)
            elif isinstance(s, dict) and "pattern" in s and not _groups(s["pattern"], ("x", "y")):
                bad.append("series %d: its pattern does not compile with groups x and y" % i)
    heard = spec.get("heard", [])
    if not isinstance(heard, list) or not all(isinstance(h, str) and HEARD_ID.fullmatch(h) for h in heard):
        bad.append("its heard lines are a list of the ledger's ids (H<n>)")
    for i, r in enumerate(spec.get("reference_lines") or [], 1):
        if not isinstance(r, dict) or r.get("axis") not in ("x", "y") or not isinstance(r.get("name"), str) \
                or "value" not in r or not isinstance(r.get("named_in"), str):
            bad.append("reference line %d holds axis, value, name and named_in" % i)
    return bad


def _groups(rx, names):
    """true when the expression compiles and holds every named group"""
    try:
        return set(names) <= set(re.compile(rx).groupindex)
    except (re.error, TypeError):
        return False


def _data_keys(data):
    """the keys a spec's data gives ("" for one file), or None when it is neither a file nor a table of files"""
    if isinstance(data, str) and data:
        return {""}
    if isinstance(data, dict) and data and all(isinstance(k, str) and k and isinstance(v, str) and v
                                               for k, v in data.items()):
        return set(data)
    return None


def _read_problems(r, keys):
    if isinstance(r, list):
        return [] if r and all(not _read_problems(x, keys) for x in r) else ["a list of reads holds reads"]
    if not isinstance(r, dict) or r.get("data") not in keys:
        return ["a read names a file of the data"]
    ways = [w for w in ("path", "pattern", "count") if isinstance(r.get(w), str)]
    if len(ways) != 1:
        return ["a read holds one of path, pattern or count"]
    if set(r) - {"data", ways[0], "absent"} or ("absent" in r and (ways[0] != "path" or r["absent"] != 0)):
        return ["a read holds data, its way and, for a path, \"absent\": 0, and nothing else"]
    if ways[0] != "path":
        try:
            rx = re.compile(r[ways[0]])
        except re.error:
            return ["a read's expression does not compile"]
        if ways[0] == "pattern" and "y" not in rx.groupindex:
            return ["a read's pattern has no group y"]
    return []


def _category_problems(spec, keys):
    bad = []
    cats = spec.get("categories")
    if not isinstance(cats, list) or not cats or not all(isinstance(c, str) and c for c in cats):
        return ["its categories are a list of labels"]
    if spec["series"] == "all" or not isinstance(spec["series"], list) or not spec["series"]:
        return ["it draws no series"]
    if len(spec["series"]) > len(STYLE.SERIES):
        return ["it draws more than %d series" % len(STYLE.SERIES)]
    for i, s in enumerate(spec["series"], 1):
        if not isinstance(s, dict) or not isinstance(s.get("name"), str) or not isinstance(s.get("values"), list):
            bad.append("series %d holds a name and values" % i)
        elif len(s["values"]) != len(cats):
            bad.append("series %d holds %d values for %d categories" % (i, len(s["values"]), len(cats)))
        else:
            for j, v in enumerate(s["values"]):
                for b in _read_problems(v, keys)[:1]:
                    bad.append("series %d, %s: %s" % (i, cats[j], b))
    return bad


def _words(text):
    return " ".join(str(text).lower().split())


def named_in_record(where, root=ROOT, name=None):
    """true when the record has the place a reference line cites. An arc B<n> must also name the line: with the line's
    name given, the text of the arc's own Markdown files (its folder's top level) holds that name, case and spacing
    aside (Review 96, R96-3). A file is one inside the repository: an absolute path, one that climbs out with ../,
    or a link that leads out is not the record's"""
    root = pathlib.Path(root)
    m = re.fullmatch(r"B(\d+)", where)
    if m:
        arcs = [a for a in root.glob("frontier/B%s_*" % m.group(1)) if a.is_dir()]
        if name is None:
            return bool(arcs)
        return any(_words(name) in _words(f.read_text(encoding="utf-8", errors="replace"))
                   for a in arcs for f in sorted(a.glob("*.md")) if f.is_file())
    if re.fullmatch(r"P-\d+", where):
        reg = root / "docs" / "POINT_REGISTER.md"
        return reg.is_file() and ("| %s |" % where) in reg.read_text(encoding="utf-8", errors="replace")
    if re.fullmatch(r"H\d+", where):
        led = root / "docs" / "HEARD_LEDGER.md"
        return led.is_file() and ("| %s |" % where) in led.read_text(encoding="utf-8", errors="replace")
    f = (root / where).resolve()                     # an absolute path, ../ or a link out all resolve outside the root
    return f.is_file() and root.resolve() in f.parents


def _on_branch(spec_path, data):
    """true when a spec's data names a file on a seat's branch ("<branch>:<path>"), not one of this tree"""
    return bool(re.fullmatch(r"[A-Za-z0-9._/-]+:[^:]+", data)) and not (pathlib.Path(spec_path).parent / data).exists()


def unfetched(spec_path, root=ROOT):
    """the seats' branches a spec reads that this clone has not fetched (no origin/<branch>): the only reason a plate
    on main may go undrawn here (Review 96, R96-5). Every other source is on main and must draw"""
    try:
        data = json.loads(pathlib.Path(spec_path).read_text(encoding="utf-8"))["data"]
    except (OSError, ValueError, KeyError, TypeError):
        return []
    files = list(data.values()) if isinstance(data, dict) else [data]
    branches = sorted({d.split(":", 1)[0] for d in files if isinstance(d, str) and _on_branch(spec_path, d)})
    return [b for b in branches if _git(root, "rev-parse", "--verify", "-q", "origin/%s^{commit}" % b)[0] != 0]


def read_source(spec_path, data, root=ROOT):
    """(bytes, {"file", "sha256", "commit", "branch"?}) of the committed output, or raises ValueError"""
    root = pathlib.Path(root)
    if _on_branch(spec_path, data):
        branch, path = data.split(":", 1)
        ref = "origin/" + branch
        rc, raw = _git(root, "show", "%s:%s" % (ref, path), text=False)
        if rc != 0:
            raise ValueError("%s cannot be read on %s" % (path, ref))
        _, commit = _git(root, "log", "-1", "--format=%H", ref, "--", path)
        return raw, {"file": path, "branch": branch, "sha256": hashlib.sha256(raw).hexdigest(), "commit": commit.strip()}
    f = (spec_path.parent / data).resolve()
    rel = f.relative_to(root.resolve()).as_posix()
    rc, head = _git(root, "show", "HEAD:%s" % rel, text=False)
    if rc != 0:
        raise ValueError("%s is not committed" % rel)
    if not f.is_file() or f.read_bytes() != head:
        raise ValueError("%s differs from HEAD's: commit it before its plate" % rel)
    _, commit = _git(root, "log", "-1", "--format=%H", "--", rel)
    return head, {"file": rel, "sha256": hashlib.sha256(head).hexdigest(), "commit": commit.strip()}


SEAT_FORM = "plate-data/1"
SEAT_KEYS = {"format", "x", "y", "series", "source"}


def seat_data_problems(d):
    """what is wrong with a seat's data file (the form plate-data/1)"""
    if not isinstance(d, dict) or d.get("format") != SEAT_FORM:
        return ["it is not in the form %s" % SEAT_FORM]
    bad = []
    missing, extra = sorted(SEAT_KEYS - set(d)), sorted(set(d) - SEAT_KEYS - {"note"})
    if missing:
        bad.append("fields missing: " + ", ".join(missing))
    if extra:
        bad.append("fields not in the form (a seat does not style its own plate): " + ", ".join(extra))
    for ax in ("x", "y"):
        if ax in d and (not isinstance(d[ax], dict) or set(d[ax]) != {"label"} or not isinstance(d[ax]["label"], str)):
            bad.append("its %s holds a label and nothing else" % ax)
    series = d.get("series")
    if not isinstance(series, list) or not series or len(series) > len(STYLE.SERIES):
        bad.append("it holds one to %d series" % len(STYLE.SERIES))
    else:
        for i, s in enumerate(series, 1):
            ok = isinstance(s, dict) and set(s) == {"name", "points"} and isinstance(s["name"], str) and \
                isinstance(s["points"], list) and s["points"] and all(
                    isinstance(p, list) and len(p) == 2 and all(isinstance(v, (int, float)) and not isinstance(v, bool)
                                                                and math.isfinite(v) for v in p) for p in s["points"])
            if not ok:
                bad.append("series %d holds a name and points [[x, y], ...] of numbers, each finite, and nothing else" % i)
    src = d.get("source")
    if "source" in d and (not isinstance(src, dict) or not isinstance(src.get("seat"), str) or not src.get("seat")):
        bad.append("its source names the seat")
    return bad


def _items(obj):
    """a list's items, or a table's values in its order"""
    return list(obj.values()) if isinstance(obj, dict) else list(obj)


def _read(r, raws, cache):
    """the number a read gives (a list of reads: their sum)"""
    if isinstance(r, list):
        return sum(_read(x, raws, cache) for x in r)
    raw = raws[r["data"]]
    if "path" in r:
        if r["data"] not in cache:
            cache[r["data"]] = json.loads(raw.decode("utf-8"))
        try:
            return float(walk(cache[r["data"]], r["path"]))
        except (KeyError, IndexError, ValueError, TypeError):
            if r.get("absent") == 0:
                return 0.0
            raise ValueError("%s is not in %s" % (r["path"], r["data"]))
    text = raw.decode("utf-8", "replace")
    found = list(re.finditer(r.get("pattern") or r["count"], text, re.M))
    if "count" in r:
        return float(len(found))
    if not found:
        raise ValueError("the pattern %r finds nothing in %s" % (r["pattern"], r["data"]))
    return sum(float(m.group("y")) for m in found)


def points(spec, raw):
    """[{name, points}] drawn from the file's bytes (several files: a table of bytes by the spec's keys)"""
    raws = raw if isinstance(raw, dict) else {"": raw}
    out, parsed = [], {}
    if spec["kind"] == "categories":
        for s in spec["series"]:
            out.append({"name": s["name"], "points": [[float(j), _read(v, raws, parsed)] for j, v in enumerate(s["values"])]})
        return out, _refs(spec, None, raws.get(""))
    if spec["series"] == "all":
        try:
            seat = json.loads(raws[""].decode("utf-8"))
        except ValueError:
            raise ValueError("the seat's data is not JSON")
        bad = seat_data_problems(seat)
        if bad:
            raise ValueError("the seat's data: " + "; ".join(bad))
        series = [{"name": s["name"], "points": [[float(x), float(y)] for x, y in s["points"]]} for s in seat["series"]]
        return series, _refs(spec, seat)
    for s in spec["series"]:
        key = s.get("data", "")
        if "pattern" in s:
            text = raws[key].decode("utf-8", "replace")
            pts = [[float(m.group("x")), float(m.group("y"))] for m in re.finditer(s["pattern"], text, re.M)]
        else:
            if key not in parsed:
                parsed[key] = json.loads(raws[key].decode("utf-8"))
            try:
                items = _items(walk(parsed[key], s["list"]))
            except (KeyError, IndexError, TypeError, ValueError, AttributeError):
                raise ValueError("series %r: its list %s is not in its file" % (s["name"], s["list"]))
            pts = []
            for item in items:
                try:
                    pts.append([float(walk(item, s["x"])), float(walk(item, s["y"]))])
                except (KeyError, IndexError, TypeError):
                    if s.get("absent") != "skip":
                        raise ValueError("series %r: an item lacks %s or %s" % (s["name"], s["x"], s["y"]))
        if not pts:
            raise ValueError("series %r draws no point from its file" % s["name"])
        out.append({"name": s["name"], "points": pts})
    return out, _refs(spec, parsed.get(""), raws.get(""))


def _refs(spec, parsed, raw=None):
    refs = []
    for r in spec.get("reference_lines") or []:
        v = r["value"]
        if isinstance(v, str):
            if raw is None and parsed is None:
                raise ValueError("reference line %r reads a path, which needs one file" % r["name"])
            if parsed is None:
                parsed = json.loads(raw.decode("utf-8"))
            try:
                v = walk(parsed, v)
            except (KeyError, IndexError, TypeError, ValueError, AttributeError):
                raise ValueError("reference line %r: %s is not in its file" % (r["name"], r["value"]))
        if isinstance(v, bool) or not isinstance(v, (int, float, str)):
            raise ValueError("reference line %r: its value is not a number" % r["name"])
        try:
            v = float(v)
        except ValueError:
            raise ValueError("reference line %r: its value %r is not a number" % (r["name"], v))
        refs.append({"axis": r["axis"], "value": v, "name": r["name"], "named_in": r["named_in"]})
    return refs


def where(spec_path, src, root=ROOT):
    """(the folder the plate is written in, the arc or relay it belongs to): an arc's own figures/ for a spec in its
    folder; a spec already in a folder named figures (docs/figures/, for a seat's file) writes beside itself"""
    rel = spec_path.resolve().relative_to(pathlib.Path(root).resolve())
    parts = rel.parts
    if src.get("branch"):
        owner = "%s on %s" % (pathlib.PurePosixPath(src["file"]).parent.as_posix(), src["branch"])
    else:
        owner = rel.parent.as_posix()
    if len(parts) > 1 and parts[0] == "frontier" and re.match(r"B\d+", parts[1]):
        return pathlib.Path(root) / parts[0] / parts[1] / "figures", parts[1].split("_")[0]
    if spec_path.parent.name == "figures":
        return spec_path.parent, owner
    return spec_path.parent / "figures", owner


def build(spec_path, root=ROOT):
    """(svg text, data table, manifest entry, folder) of one spec; raises ValueError when it does not hold"""
    spec_path = pathlib.Path(spec_path)
    try:
        spec = json.loads(spec_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ValueError("%s: not a readable spec (%s)" % (spec_path.name, exc))
    bad = spec_problems(spec)
    if bad:
        raise ValueError("%s: %s" % (spec_path.name, "; ".join(bad)))
    for r in spec.get("reference_lines") or []:
        if not named_in_record(r["named_in"], root, r["name"]):
            raise ValueError("%s: reference line %r cites %s, which the record does not hold" % (
                spec_path.name, r["name"], r["named_in"]))
    several = isinstance(spec["data"], dict)
    raws, srcs = {}, {}
    for key, d in (sorted(spec["data"].items()) if several else [("", spec["data"])]):
        raws[key], srcs[key] = read_source(spec_path, d, root)
    try:
        series, refs = points(spec, raws)
    except ValueError as exc:                        # every refusal names its spec
        raise ValueError("%s: %s" % (spec_path.name, exc))
    if not all(math.isfinite(v) for s in series for p in s["points"] for v in p) or \
            not all(math.isfinite(r["value"]) for r in refs):
        raise ValueError("%s: a value drawn is not a finite number (NaN or Infinity)" % spec_path.name)
    folder, owner = where(spec_path, srcs[min(srcs)], root)
    if several:
        stamp = [owner] + ["%s: %s%s, SHA-256 %s, commit %s" % (k, s["file"], (" on " + s["branch"]) if s.get("branch")
                                                                else "", s["sha256"], s["commit"][:12])
                           for k, s in sorted(srcs.items())] + [NOTHING_COMPARED]
        where_from = {"sources": dict(sorted(srcs.items()))}
    else:
        src = srcs[""]
        stamp = ["%s; %s%s" % (owner, src["file"], (" on " + src["branch"]) if src.get("branch") else ""),
                 "SHA-256 %s" % src["sha256"], "commit %s. %s" % (src["commit"][:12], NOTHING_COMPARED)]
        where_from = {"source": src}
    plate = {"title": spec["title"], "caption": spec["caption"], "stamp": stamp, "kind": spec["kind"], "x": spec["x"],
             "y": spec["y"], "series": series, "reference_lines": [{k: r[k] for k in ("axis", "value", "name")} for r in refs]}
    if spec["kind"] == "categories":
        plate["categories"] = list(spec["categories"])
    text = STYLE.svg(plate)
    rel_folder = folder.resolve().relative_to(pathlib.Path(root).resolve()).as_posix()
    data = dict({"plate": spec["plate"], "owner": owner, "series": series, "reference_lines": refs, "x": spec["x"],
                 "y": spec["y"], "kind": spec["kind"], "title": spec["title"], "caption": spec["caption"]}, **where_from)
    if spec["kind"] == "categories":
        data["categories"] = list(spec["categories"])
    entry = dict({"plate": spec["plate"], "line": spec["line"], "title": spec["title"], "owner": owner,
                  "svg": "%s/%s.svg" % (rel_folder, spec["plate"]), "data": "%s/%s.data.json" % (rel_folder, spec["plate"]),
                  "spec": spec_path.resolve().relative_to(pathlib.Path(root).resolve()).as_posix(),
                  "heard": list(spec.get("heard") or [])}, **where_from)
    return text, data, entry, folder


def specs(root=ROOT):
    root = pathlib.Path(root)
    return sorted({p for g in SPEC_GLOB for p in root.glob(g)})


def _dump(obj):
    return json.dumps(obj, indent=1, sort_keys=True, ensure_ascii=False) + "\n"


def _kept(root, drawn):
    """the manifest's plates other than those just drawn, as they stand (main's M126: naming specs redraws those plates
    and keeps every other plate; it never shrinks the manifest to the named ones)"""
    try:
        old = json.loads((pathlib.Path(root) / MANIFEST).read_text(encoding="utf-8")).get("plates") or []
    except (OSError, ValueError):
        return []
    return [e for e in old if isinstance(e, dict) and e.get("spec") not in drawn]


def run(paths=None, root=ROOT, check=False, out=sys.stdout):
    root = pathlib.Path(root)
    named = bool(paths)
    paths = [pathlib.Path(p) for p in paths] if paths else specs(root)
    entries, problems, stale = [], [], []
    seen = {}
    for p in paths:
        try:
            text, data, entry, folder = build(p, root)
        except ValueError as exc:
            problems.append(str(exc))
            continue
        if entry["plate"] in seen:
            problems.append("%s: its plate id %s is %s's too" % (p.name, entry["plate"], seen[entry["plate"]]))
            continue
        seen[entry["plate"]] = p.name
        entries.append(entry)
        for name, body in ((entry["svg"], text), (entry["data"], _dump(data))):
            f = root / name
            if check:
                if not f.is_file() or f.read_text(encoding="utf-8") != body:
                    stale.append(name)
            else:
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(body, encoding="utf-8")
    listed = list(entries)
    if named:                                        # the plates not named stay in the manifest as they stand
        for e in _kept(root, {x["spec"] for x in entries}):
            if e.get("plate") in seen:
                problems.append("%s: its plate id %s is the manifest's plate from %s too" % (
                    seen[e["plate"]], e["plate"], e.get("spec")))
                continue
            listed.append(e)
    manifest = _dump({"note": "every plate of the record (scripts/figures/plate.py; main's M123): its line, its owner, its "
                              "SVG and data, its spec and its committed source. Generated: do not edit by hand.",
                      "plates": sorted(listed, key=lambda e: (e.get("line", ""), e.get("plate", "")))})
    mf = root / MANIFEST
    if check:
        if paths and (not mf.is_file() or mf.read_text(encoding="utf-8") != manifest):
            stale.append(MANIFEST)
    elif (entries or mf.is_file()) and not problems:      # a refusal leaves the manifest as it stands (R96-1)
        mf.parent.mkdir(parents=True, exist_ok=True)
        mf.write_text(manifest, encoding="utf-8")
    for b in problems:
        print("refused: " + b, file=out)
    for s in stale:
        print("not current: " + s, file=out)
    print("%d plate(s)%s" % (len(entries), " checked" if check else " written"), file=out)
    return 2 if problems else (1 if stale else 0)


def main(argv):
    check = "--check" in argv
    return run([a for a in argv if a != "--check"] or None, check=check)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
