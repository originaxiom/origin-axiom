#!/usr/bin/env python3
"""The claim card's form check (the framework's thin path, patch T2; draft 1 § 9, main's M54; register row P-885).

The intake's first check on a card: the form of docs/CLAIM_CARD.md, read as the card's author wrote it. A field may run
over several lines; a line that does not open a field continues the one above. Every field is there and filled; a
field that does not apply says "none", and only the fields in MAY_BE_NONE may. Four fields are new with the framework
(§ 9): the card's id, the seat's code, the failing control as a command, and the decisive output lines.

What the form check does not do: it runs nothing and reads nothing of the record but the scoreboard's joint codes
(docs/total_inputs_scoreboard.json; main's M103). Custody (T4), the rerun and the failing control (T5) and the record
check (T6) are the intake's later steps.

The roadmap's rule 4 (docs/THE_ROADMAP_2026-12-01.md, locked by the author on 2026-12-01; main's M103 point 1): a card
names the joint or row it bears on, or says none. `touches` is "none" or names at least one code: a joint of the
scoreboard, an identification row I-<n>, a register row P-<n>, a law-map row, or one of the 19 by name. The intake asks it
of cards filed after the rule landed on main (rule4_required_from); the command asks it of every card it reads.

    python3 scripts/queue/card_form.py CARD.md [CARD.md ...]
Exit 0 when every card's form holds, 1 when one does not."""
import importlib.util
import json
import pathlib
import re
import shlex
import sys

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("queue_schema_for_the_form", HERE / "queue_schema.py")
QS = importlib.util.module_from_spec(_spec)
sys.dont_write_bytecode = True
_spec.loader.exec_module(QS)

TITLE = re.compile(r"# CLAIM CARD — (\S.*)")
# CHANGED 2026-11-26 (T1b, main's M56): `scope` and `identifications` added, so door rule D1 is checked; `touches` may be
# none (such a card decides nothing and goes to the peers only), and then `effect` may be none too.
# 2026-11-26 (main's M60): `definitions` added: the definitions of the objects the claim uses, in words or formulas, so
# that a banking seat can check the claim from the card alone (the first banking seat could not, for want of them)
FIELDS = ("card id", "seat code", "seat, branch, commit", "kind", "touches", "effect", "scope", "identifications",
          "definitions", "imports", "premises on main", "decisive script", "decisive lines", "failing control",
          "second computation", "already on main?", "what would make it fail")
MAY_BE_NONE = ("touches", "identifications", "definitions", "imports", "premises on main", "second computation")
SCOPE_PARTS = ("frame", "object", "reach", "hypotheses")
REACH = ("single", "class", "general")
KINDS = ("theorem", "computation", "prediction", "identification", "negative")
# CHANGED 2026-12-01 (the roadmap's rule 4, the exit gate; main's M103 point 1): "irreducible" added, for a card that
# proves a named joint or row irreducible, the gate's second way out beside "removes". The tuple as it stood:
#     EFFECTS = ("removes", "conditions", "adds", "supports", "refutes")
EFFECTS = ("removes", "irreducible", "conditions", "adds", "supports", "refutes")
# the packages a decisive script may depend on: the card's list, and python-flint, sage and GAP (main's change, § 9);
# their pinned versions are the rerun's (T5)
# T7b (Review 88's A3): read from ALLOWED_PACKAGES.json, the rerun's own list, so that the two cannot drift apart
_PINS = __import__("json").loads((HERE / "ALLOWED_PACKAGES.json").read_text(encoding="utf-8"))
ALLOWED = ("the standard library",) + tuple(_PINS["packages"]) + tuple(_PINS["heavy"])


def package(name):
    """a stated dependency as the allowed list reads it (main's M129): the name stripped of spaces at either end, and
    "standard library" read as "the standard library". Nothing else is mended: a near-miss spelling, another case or an
    empty name is still not on the list. Every reader of a stated dependency (this form, peer_note.py, and so a banking
    verdict) reads it through here"""
    n = name.strip() if isinstance(name, str) else name
    return "the standard library" if n == "standard library" else n


def not_allowed(names):
    """the stated names that are not on the allowed list, as stated"""
    return [n for n in names if package(n) not in ALLOWED]
# what a card can touch, read the same way by the form and by the record check (T7b; Review 88's B10, B11, B18, A14 and
# main's M61): the scoreboard's codes in any case, identification rows, register rows, the law map's rows (named in
# capitals with their number, "LISTENING 26"), and the 19 by name, plural and common names among them
SCOREBOARD = re.compile(r"\b(A0[1-9]|A1[0-2]|F[1-4]|S0[1-3]|LAMBDA)\b", re.I)
IDENT = re.compile(r"\bI-\d+\b")
ROW = re.compile(r"\bP-\d+\b")
LAW_ROW = re.compile(r"\b[A-Z][A-Z-]{3,} \d{1,4}\b")
# ADDED 2026-12-01 (main's M103 point 1): the joints the roadmap counts, read from the scoreboard's own data, so that a
# joint the scoreboard adds is read with no edit here: the shared block (S01 to S03) and frames A, C and E (C01 to C09, which
# the hand list above did not read, so a card touching C04 alone decided nothing and its effect named no code). Frame B's
# codes are left out: B01 to B48 are spelled as the arcs B1 to B48 are named ("B12"), and the roadmap counts no frame B.
# A scoreboard that cannot be read leaves the hand list as it stood.
SCOREBOARD_FILE = HERE.parents[1] / "docs" / "total_inputs_scoreboard.json"
# ADDED 2026-12-25 (main's M164, M166): and frame E, the closed histories (E01 to E14). E10 to E12 are error classes of docs/ERROR_LEDGER.md
# as well; no card has named one when this was written
JOINT_FRAMES = ("A", "C", "E")


def joint_ranges(joints=None):
    """"A01 to A12, C01 to C10, ...": the codes as the refusal names them, read from the board, so that a new frame needs no edit here"""
    by = {}
    for j in sorted(joints if joints is not None else scoreboard_joints()):
        by.setdefault(j.rstrip("0123456789"), []).append(j)
    return ", ".join("%s to %s" % (v[0], v[-1]) if len(v) > 1 else v[0] for _, v in sorted(by.items())) or "S01 to S03, A01 to A12"


def scoreboard_joints(path=SCOREBOARD_FILE):
    """the joint codes of the scoreboard's shared block and of frames A, C and E, the joints at one point included (main's
    M110: C10), sorted; () if the file cannot be read"""
    try:
        d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ()
    if not isinstance(d, dict):
        return ()
    rows = list(d.get("shared_block") or [])
    for name in JOINT_FRAMES:
        frame = (d.get("frames") or {}).get(name)
        rows += list(frame.get("joints") or []) if isinstance(frame, dict) else []
        # ADDED 2026-12-01 (main's M110): a frame's joints at one point (frame C's C10, the cusp depth) are codes too
        point = frame.get("at_one_point") if isinstance(frame, dict) else None
        rows += list(point.get("joints") or []) if isinstance(point, dict) else []
    ids = {r.get("id") for r in rows if isinstance(r, dict)}
    return tuple(sorted(i for i in ids if isinstance(i, str) and re.fullmatch(r"[A-Z]{1,2}[0-9]{2}", i)))


def joint_pattern(joints):
    return re.compile(r"\b(%s)\b" % "|".join(map(re.escape, joints)), re.I) if joints else None


JOINT = joint_pattern(scoreboard_joints())
NINETEEN = re.compile(r"\b(masse?s?|mixings?|CKM|PMNS|thetas?|couplings?|Higgs|(weak|Weinberg|mixing|Cabibbo) angles?|"
                      r"Yukawas?|lepton factors?|CP phases?|fine[- ]structure|strong coupling)\b", re.I)


def codes(text):
    """the codes a text names, as one set of normalised names"""
    out = {c.upper() for c in SCOREBOARD.findall(text)} | set(IDENT.findall(text)) | set(ROW.findall(text)) \
        | set(LAW_ROW.findall(text))
    out |= {c.upper() for c in JOINT.findall(text)} if JOINT else set()          # main's M103 point 1
    out |= {"the 19: " + _singular(m.group(0)) for m in NINETEEN.finditer(text)}
    return out


def _singular(name):
    w = " ".join(name.lower().split())
    if w.endswith("masses"):
        return w[:-2]
    if w.endswith("s") and not w.endswith(("higgs", "mass")):
        return w[:-1]
    return w


FIELD_LINE = re.compile(r"- ([a-z ,?]+):(.*)$")
CARD_ID = re.compile(r"new|refiles (Q\d{4,})")
HEX16 = re.compile(r"SHA-256 ([0-9a-f]{16})\b")
DECISIVE = re.compile(r"(\d+) lines? marked \"DECISIVE:\", SHA-256 ([0-9a-f]{16})")
# a card may declare its script heavy (main's M58): ", heavy" after the output's hash. It only adds work: the checks stand
SCRIPT = re.compile(r"(\S+\.(?:py|sage|g|gap)), SHA-256 [0-9a-f]{16}, depends on (.+?), run as (.+?), output SHA-256 "
                    r"[0-9a-f]{16}(, heavy)?\s*$")


def _argv(cmd):
    try:
        return shlex.split(cmd)
    except ValueError:
        return None


def declared_heavy(fields):
    m = SCRIPT.match(fields.get("decisive script", ""))
    return bool(m and m.group(4))


def scope_problems(scope):
    """the scope: 'frame: ...; object: ...; reach: single | class | general; hypotheses: ...', each part filled"""
    parts = [p.strip() for p in scope.split(";", 3)]            # the hypotheses may themselves hold ";" (A21)
    keys = [p.split(":", 1)[0].strip() for p in parts]
    if tuple(keys) != SCOPE_PARTS or any(":" not in p or not p.split(":", 1)[1].strip() for p in parts):
        return ["scope is not 'frame: <...>; object: <...>; reach: <single, class or general>; hypotheses: <...>'"]
    reach = parts[2].split(":", 1)[1].strip()
    return [] if reach in REACH else ["scope's reach %r is not one of %s" % (reach, ", ".join(REACH))]


def read(text):
    """(title, {field: value}, [problems of layout]) from a card's text; the card's block may stand in a fenced block"""
    lines = [l for l in text.splitlines() if l.strip() != "```"]
    bad = []
    if not lines or not TITLE.fullmatch(lines[0].strip()):
        return None, {}, ["the first line is not '# CLAIM CARD — <the result in one line>'"]
    title = TITLE.fullmatch(lines[0].strip()).group(1).strip()
    fields, current = {}, None
    for line in lines[1:]:
        m = FIELD_LINE.match(line)
        if m and m.group(1).strip() in FIELDS:
            current = m.group(1).strip()
            if current in fields:
                bad.append("the field '%s' stands twice" % current)
            fields[current] = m.group(2).strip()
        elif m:
            bad.append("'%s' is not a field of the card" % m.group(1).strip())
            current = None
        elif line.strip() and current:
            fields[current] = (fields[current] + " " + line.strip()).strip()
        elif line.strip():                                # A21: a line outside any field is said, not dropped
            bad.append("a line stands outside any field: %r" % line.strip()[:80])
        else:
            current = None
    return title, fields, bad


def touches_problems(fields):
    """(the roadmap's rule 4; main's M103 point 1) a card names the joint or row it bears on, or says none"""
    touches = fields.get("touches", "")
    if touches.strip().lower() == "none" or codes(touches):
        return []
    return ["touches names no joint or row (the roadmap's rule 4): name a joint of the scoreboard (%s), an identification row I-<n>, "
            "a register row P-<n>, a law-map row or one of the 19, or write none" % joint_ranges()]


# ADDED 2026-12-01 (main's M103 point 1): rule 4 is asked of every card filed after it landed on main, and of no card
# filed before, which was filed under the form as it stood. When it landed is read from main's own history, the
# first-parent commit that brought the line below, as main's M100 had it for M97, so the runner needs no date by hand.
RULE4_LINE = "def touches_problems(fields):"


def rule4_required_from(record_root):
    """the time, in the queue's form, at which rule 4 landed on main's first-parent line, or None if it has not"""
    import subprocess
    r = subprocess.run(["git", "log", "--first-parent", "--reverse", "--format=%ct", "-S", RULE4_LINE, "HEAD", "--",
                        "scripts/queue/card_form.py"], cwd=record_root, capture_output=True, text=True)
    first = (r.stdout.split() or [None])[0] if r.returncode == 0 else None
    if not first:
        return None
    import datetime
    return datetime.datetime.fromtimestamp(int(first), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def rule4_applies(rec, since):
    """true when the card was filed after rule 4 landed (since, from rule4_required_from)"""
    return bool(since) and bool(rec.get("history")) and rec["history"][0].get("at", "") > since


def form_problems(text, rule4=True):
    """every way a card's form fails; [] when it holds. rule4=False for a card filed before the roadmap's rule 4 landed"""
    title, f, bad = read(text)
    if title is None:
        return bad
    for name in FIELDS:
        if name not in f:
            bad.append("the field '%s' is missing" % name)
        elif not f[name]:
            bad.append("the field '%s' is empty" % name)
        elif f[name].lower() == "none" and name not in MAY_BE_NONE and not (name == "effect"
                                                                            and f.get("touches", "").lower() == "none"):
            bad.append("the field '%s' may not be none" % name)
    if bad:
        return bad
    if not CARD_ID.fullmatch(f["card id"]):
        bad.append("card id is not 'new' or 'refiles Q<nnnn>'")
    bad += ["seat code: %s" % p for p in QS.code_problems(f["seat code"], "the code")]
    parts = [p.strip() for p in f["seat, branch, commit"].split(",")]
    if len(parts) != 3 or not QS.COMMIT.fullmatch(parts[2]) or not QS.BRANCH.fullmatch(parts[1]):
        bad.append("'seat, branch, commit' is not three parts with a branch and a full 40-hex commit")
    elif parts[0] != f["seat code"]:
        bad.append("the seat in 'seat, branch, commit' is not the card's seat code")
    if f["kind"] not in KINDS:
        bad.append("kind is not one of %s" % ", ".join(KINDS))
    if f["effect"].lower() == "none":
        pass                                             # allowed only when touches is none (the check above)
    elif f["touches"].lower() == "none":
        bad.append("the card touches none, so its effect is not none: an effect names a code it touches")
    elif f["effect"].split(" ")[0] not in EFFECTS or " — " not in f["effect"]:
        bad.append("effect does not open with one of %s and name its code after ' — '" % ", ".join(EFFECTS))
    else:                                                 # A14, B10: the effect's codes are codes the card touches
        outside = sorted(codes(f["effect"].split(" — ", 1)[1]) - codes(f["touches"]))
        if outside:
            bad.append("the effect names what the card does not touch: %s" % ", ".join(outside))
        named = f["effect"].split(" — ", 1)[1]
        # R101-8: an effect that names nothing passed; asked of the cards that rule 4 is asked of, and not of those filed before. A code, an arc or a row of a page will do: of the 280 cards filed by 2026-12-26 two name no code and
        # are as they should be (Q0001: rows of the law map, by their arcs; Q0110: a row of a page)
        if rule4 and not codes(named) and not re.search(r"\bB\d{2,4}\b|\brows? \d+\b", named):
            bad.append("the effect names no code, arc or row after ' — '")
    bad += touches_problems(f) if rule4 else []
    bad += scope_problems(f["scope"])
    m = SCRIPT.match(f["decisive script"])
    if not m:
        bad.append("decisive script is not '<path>, SHA-256 <16 hex>, depends on <...>, run as <command>, output "
                   "SHA-256 <16 hex>'")
    else:
        path = m.group(1)
        if path.startswith("/") or ".." in path.split("/"):
            bad.append("the decisive script's path %r leaves the commit" % path)
        run = _argv(m.group(3))
        if not run or len(run) < 2 or run[1] != path:
            bad.append("'run as' does not run the declared script %s" % path)
        deps = [d.strip() for d in re.split(r",| and ", m.group(2)) if d.strip()]
        outside = not_allowed(deps)
        if outside:
            bad.append("decisive script depends on what is not allowed: %s" % ", ".join(outside))
    d = DECISIVE.fullmatch(f["decisive lines"])
    if not d or int(d.group(1)) < 1:
        bad.append("decisive lines is not '<n> lines marked \"DECISIVE:\", SHA-256 <16 hex>' with n of one or more")
    control = f["failing control"]
    if m and _argv(control) and _argv(control) == _argv(m.group(3)):       # A12: compared as commands, not as strings
        bad.append("the failing control is the decisive command itself")
    if len(control.split()) < 2:
        bad.append("the failing control is not a command")
    return bad


def main(argv):
    if not argv:
        print(__doc__)
        return 1
    n_bad = 0
    for path in argv:
        bad = form_problems(pathlib.Path(path).read_text(encoding="utf-8"))
        n_bad += bool(bad)
        print("%s: %s" % (path, "the form holds" if not bad else "; ".join(bad)))
    return 1 if n_bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
