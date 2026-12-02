#!/usr/bin/env python3
"""A plate: one figure from one committed output file (main's M123 point 2; WORKING_RULES "A RESULT THAT VARIES CARRIES
A FIGURE", 2026-12-02; register row P-887).

THE SPEC, a small declarative file `<name>.plate.json` beside the output it draws:

    {"plate": "<id: lower case, digits, dashes>", "title": "...", "caption": "<plain words: what is shown>",
     "line": "<the gallery's group: the Markoff tower, the weave, the census, ...>",
     "data": "<the output file, relative to the spec>" | "<branch>:<path>" (a file committed on a seat's branch),
     "kind": "line" | "scatter" | "bar",
     "x": {"label": "...", "scale": "linear" | "log"}, "y": {...},
     "series": [{"name": "...", "list": "<a list in the JSON, by its path>", "x": "<path in each item>",
                 "y": "<path in each item>"}
                | {"name": "...", "pattern": "<a regular expression with groups x and y, one point per match>"}],
     "reference_lines": [{"axis": "x" | "y", "value": <number> | "<its path in the JSON>", "name": "<its name>",
                          "named_in": "<where the record names it: an arc B<n>, a register row P-<n>, a heard line
                                      H<n>, or a file of the repository>"}],
     "heard": ["H38", ...]}           (optional: the heard ledger's lines the plate draws)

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

    python3 scripts/figures/plate.py [SPEC ...]      # every spec under frontier/, relays/ and docs/figures/ if none given
    python3 scripts/figures/plate.py --check         # writes nothing; exit 1 if a plate or the manifest is not current
Exit 0 when every plate holds, 1 when one does not, 2 when a spec does not hold its form."""
import hashlib
import importlib.util
import json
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
KINDS = ("line", "scatter", "bar")
KEYS = {"plate", "title", "caption", "line", "data", "kind", "x", "y", "series"}
OPTIONAL = {"reference_lines", "heard"}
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
    if spec["series"] == "all":
        pass                                         # a seat's file in the form plate-data/1, every series it holds
    elif not isinstance(spec["series"], list) or not spec["series"]:
        bad.append("it draws no series")
    elif len(spec["series"]) > len(STYLE.SERIES):
        bad.append("it draws more than %d series" % len(STYLE.SERIES))
    else:
        for i, s in enumerate(spec["series"], 1):
            if not isinstance(s, dict) or not isinstance(s.get("name"), str) or not (
                    ("list" in s and "x" in s and "y" in s) or isinstance(s.get("pattern"), str)):
                bad.append("series %d names neither a list with x and y nor a pattern" % i)
    for i, r in enumerate(spec.get("reference_lines") or [], 1):
        if not isinstance(r, dict) or r.get("axis") not in ("x", "y") or not isinstance(r.get("name"), str) \
                or "value" not in r or not isinstance(r.get("named_in"), str):
            bad.append("reference line %d holds axis, value, name and named_in" % i)
    return bad


def named_in_record(where, root=ROOT):
    """true when the record has the place a reference line cites"""
    root = pathlib.Path(root)
    m = re.fullmatch(r"B(\d+)", where)
    if m:
        return any(root.glob("frontier/B%s_*" % m.group(1)))
    if re.fullmatch(r"P-\d+", where):
        reg = root / "docs" / "POINT_REGISTER.md"
        return reg.is_file() and ("| %s |" % where) in reg.read_text(encoding="utf-8", errors="replace")
    if re.fullmatch(r"H\d+", where):
        led = root / "docs" / "HEARD_LEDGER.md"
        return led.is_file() and ("| %s |" % where) in led.read_text(encoding="utf-8", errors="replace")
    return (root / where).is_file()


def read_source(spec_path, data, root=ROOT):
    """(bytes, {"file", "sha256", "commit", "branch"?}) of the committed output, or raises ValueError"""
    root = pathlib.Path(root)
    if re.fullmatch(r"[A-Za-z0-9._/-]+:[^:]+", data) and not (spec_path.parent / data).exists():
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
                                                                for v in p) for p in s["points"])
            if not ok:
                bad.append("series %d holds a name and points [[x, y], ...] of numbers, and nothing else" % i)
    src = d.get("source")
    if "source" in d and (not isinstance(src, dict) or not isinstance(src.get("seat"), str) or not src.get("seat")):
        bad.append("its source names the seat")
    return bad


def points(spec, raw):
    """[{name, points}] drawn from the file's bytes"""
    out, parsed = [], None
    if spec["series"] == "all":
        try:
            parsed = json.loads(raw.decode("utf-8"))
        except ValueError:
            raise ValueError("the seat's data is not JSON")
        bad = seat_data_problems(parsed)
        if bad:
            raise ValueError("the seat's data: " + "; ".join(bad))
        series = [{"name": s["name"], "points": [[float(x), float(y)] for x, y in s["points"]]} for s in parsed["series"]]
        return series, _refs(spec, parsed)
    for s in spec["series"]:
        if "pattern" in s:
            text = raw.decode("utf-8", "replace")
            pts = [[float(m.group("x")), float(m.group("y"))] for m in re.finditer(s["pattern"], text, re.M)]
        else:
            if parsed is None:
                parsed = json.loads(raw.decode("utf-8"))
            pts = [[float(walk(item, s["x"])), float(walk(item, s["y"]))] for item in walk(parsed, s["list"])]
        if not pts:
            raise ValueError("series %r draws no point from its file" % s["name"])
        out.append({"name": s["name"], "points": pts})
    return out, _refs(spec, parsed, raw)


def _refs(spec, parsed, raw=None):
    refs = []
    for r in spec.get("reference_lines") or []:
        v = r["value"]
        if isinstance(v, str):
            if parsed is None:
                parsed = json.loads(raw.decode("utf-8"))
            v = walk(parsed, v)
        refs.append({"axis": r["axis"], "value": float(v), "name": r["name"], "named_in": r["named_in"]})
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
        if not named_in_record(r["named_in"], root):
            raise ValueError("%s: reference line %r cites %s, which the record does not hold" % (
                spec_path.name, r["name"], r["named_in"]))
    raw, src = read_source(spec_path, spec["data"], root)
    series, refs = points(spec, raw)
    folder, owner = where(spec_path, src, root)
    stamp = ["%s; %s%s" % (owner, src["file"], (" on " + src["branch"]) if src.get("branch") else ""),
             "SHA-256 %s" % src["sha256"], "commit %s. %s" % (src["commit"][:12], NOTHING_COMPARED)]
    plate = {"title": spec["title"], "caption": spec["caption"], "stamp": stamp, "kind": spec["kind"], "x": spec["x"],
             "y": spec["y"], "series": series, "reference_lines": [{k: r[k] for k in ("axis", "value", "name")} for r in refs]}
    text = STYLE.svg(plate)
    rel_folder = folder.resolve().relative_to(pathlib.Path(root).resolve()).as_posix()
    data = {"plate": spec["plate"], "owner": owner, "source": src, "series": series, "reference_lines": refs,
            "x": spec["x"], "y": spec["y"], "kind": spec["kind"], "title": spec["title"], "caption": spec["caption"]}
    entry = {"plate": spec["plate"], "line": spec["line"], "title": spec["title"], "owner": owner,
             "svg": "%s/%s.svg" % (rel_folder, spec["plate"]), "data": "%s/%s.data.json" % (rel_folder, spec["plate"]),
             "spec": spec_path.resolve().relative_to(pathlib.Path(root).resolve()).as_posix(), "source": src,
             "heard": list(spec.get("heard") or [])}
    return text, data, entry, folder


def specs(root=ROOT):
    root = pathlib.Path(root)
    return sorted({p for g in SPEC_GLOB for p in root.glob(g)})


def _dump(obj):
    return json.dumps(obj, indent=1, sort_keys=True, ensure_ascii=False) + "\n"


def run(paths=None, root=ROOT, check=False, out=sys.stdout):
    root = pathlib.Path(root)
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
    manifest = _dump({"note": "every plate of the record (scripts/figures/plate.py; main's M123): its line, its owner, its "
                              "SVG and data, its spec and its committed source. Generated: do not edit by hand.",
                      "plates": sorted(entries, key=lambda e: (e["line"], e["plate"]))})
    mf = root / MANIFEST
    if check:
        if paths and (not mf.is_file() or mf.read_text(encoding="utf-8") != manifest):
            stale.append(MANIFEST)
    elif entries or mf.is_file():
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
