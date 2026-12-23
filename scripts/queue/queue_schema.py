#!/usr/bin/env python3
"""The queue's schema (the framework's thin path, patch T1; draft 1 § 9, main's M54; register row P-885).

Every claim card the intake has seen is one file, `queue/cards/Q<nnnn>.json`. The runner writes these files to the
queue's own branch; the landing tool and the gate `queue-schema` read them. A file holds:

    id          "Q" and four or more digits, the same as the file's name
    seat_code   the producing seat's neutral code (below), never a name
    branch      the seat branch the card was found on
    commit      the full 40-hex commit the card was sealed at
    card_path   the card's path on that branch, under relays/claims/
    title       the card's one line
    status      one of STATUSES; the same as the last entry of the history
    deciding    true, false, or null until the runner computes it
    heavy       true when the card is rerun on the author's machine, not on the workflow
    refiles     the ids of earlier cards this one refiles (a refiled card keeps its history)
    history     the moves, oldest first, each {at, status, by, note}; append-only

THE MOVES. A card moves only along MOVES. [CHANGED 2026-11-29 (Review 90, reader A): the moves the runner alone makes
are RUNNER_ONLY's: FILED, REPRODUCED, RETURNED_AT_INTAKE, NOT_BANKED, OFFERED, PEERED and AT_BANKING; the banking outcomes
are the runner's too, from the sealed verdicts; a split is settled by main or, on main's own card, by the author or the
auditor; WITHDRAWN is the card's own seat's. The sentence as it stood named the first three alone.] A card that is returned is not moved back: the seat refiles it, as a new card that names the old one
in `refiles`. A refile is a new id so that the old card's history is never rewritten.

THE SEAT CODE (draft § 8). `fam<n>-v<n>[.<n>]-<effort>-<nn>`: a family's number, a version, the effort the author
recorded at hire (or `unset`), and a serial for seats of the same kind. The mapping of family numbers to names is the
author's and is not in the repository. A code must not read as a code of the inputs scoreboard (A01 to A12, F1 to F4,
S01 to S03, LAMBDA, I-n) in any case, or the intake would take every card that names its seat as deciding.

Decided here, and said so for main (M54: a question of schema is decided in the patch):
  - PARKED, in the plan's list of statuses, is left out: the frozen list of unbanked claims is main's own file, and a
    claim on it becomes a card only when it is fed in;
  - "no peer check" is not a status but a move from OFFERED straight to AT_BANKING, whose note says so;
  - a returned card is never moved again; it is refiled as a new card that names it.

    python3 scripts/queue/queue_schema.py                    # the cards under queue/cards/ in this checkout
    python3 scripts/queue/queue_schema.py --dir PATH         # the cards in another directory
    python3 scripts/queue/queue_schema.py --ref REF          # the cards on a git ref, e.g. origin/queue
Exit 0 when every card holds, 1 when one does not."""
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
CARDS = "queue/cards"

STATUSES = ("FILED", "RETURNED_AT_INTAKE", "REPRODUCED", "OFFERED", "PEERED", "AT_BANKING",
            "SPLIT", "VERIFIED", "RETURNED", "REFUSED", "WITHDRAWN", "NOT_BANKED")
# CHANGED 2026-11-26 (T1b, main's M56): a peer's note no longer sends a card back (PEERED -> RETURNED is gone: the peer
# stage is timed, not a gate); WITHDRAWN is a move from any status that is not final, made by the card's own seat alone.
# CHANGED 2026-11-27 (T7b, main's M64 item 10; Review 88's A7, B19, C19): REPRODUCED -> AT_BANKING is gone, so no card
# skips the peer offer; "no peer check" is OFFERED -> AT_BANKING, with a note. A card that decides nothing ends at
# NOT_BANKED after its peer stage (PEERED, or OFFERED past the time), the runner's move.
MOVES = {
    "FILED": ("REPRODUCED", "RETURNED_AT_INTAKE", "WITHDRAWN"),
    "REPRODUCED": ("OFFERED", "WITHDRAWN"),
    "OFFERED": ("OFFERED", "PEERED", "AT_BANKING", "NOT_BANKED", "WITHDRAWN"),   # a re-offer; a note; the time out
    "PEERED": ("AT_BANKING", "NOT_BANKED", "WITHDRAWN"),   # the peer's note is recorded and the card goes on
    # CHANGED 2026-12-02 (main's M114): AT_BANKING to AT_BANKING, the runner's note of a route an abstention made, or
    # [2026-12-23, main's M133] of a route of main's when the round first reads it. It read:
    # "AT_BANKING": ("VERIFIED", "RETURNED", "REFUSED", "SPLIT", "WITHDRAWN"),
    "AT_BANKING": ("AT_BANKING", "VERIFIED", "RETURNED", "REFUSED", "SPLIT", "WITHDRAWN"),
    "SPLIT": ("VERIFIED", "RETURNED", "REFUSED", "WITHDRAWN"),
    "RETURNED_AT_INTAKE": (), "VERIFIED": (), "RETURNED": (), "REFUSED": (), "WITHDRAWN": (), "NOT_BANKED": (),
}
# CHANGED 2026-11-29 (Review 90): OFFERED, PEERED and AT_BANKING are the runner's moves too (the round makes the offer,
# reads the peer's note and sends the card to banking); they were held to the runner only by the branch's ruleset. The
# line as it stood: RUNNER_ONLY = ("FILED", "REPRODUCED", "RETURNED_AT_INTAKE", "NOT_BANKED")
RUNNER_ONLY = ("FILED", "REPRODUCED", "RETURNED_AT_INTAKE", "NOT_BANKED", "OFFERED", "PEERED", "AT_BANKING")
BANKING = ("AT_BANKING", "SPLIT", "VERIFIED", "RETURNED", "REFUSED")
UNDECIDED_ALLOWED = ("FILED", "RETURNED_AT_INTAKE", "WITHDRAWN")
MAIN_CODE = "fam1-v1-unset-01"        # main's seat code until the author's identity table exists (main's M57)
SPLIT_HOURS = 6                       # main's M117: the author's rule returns a seat's split this long after it (M120: held here)
FIELDS = ("id", "seat_code", "branch", "commit", "card_path", "title", "status", "deciding", "heavy", "refiles",
          "history")
ENTRY_FIELDS = ("at", "status", "by", "note")
HEX64 = re.compile(r"[0-9a-f]{64}")
# ADDED 2026-11-30 (main's M101): the SHA-256 of the card's text at its sealed commit, whose copy the runner keeps at
# queue/claims/<id>.md; optional, since a record is given it by the first round after M101 lands
OPTIONAL_FIELDS = ("claim_sha256",)

# CHANGED 2026-11-29 (Review 90, reader A; main's M92): ASCII digits only. In a str pattern \d matches any Unicode digit,
# so an id of Arabic-Indic digits passed ID, SEAT_CODE and AT. The patterns as they stood used \d.
ID = re.compile(r"Q[0-9]{4,}")
SEAT_CODE = re.compile(r"fam[0-9]{1,2}-v[0-9]{1,2}(?:\.[0-9]{1,2})?-(?:low|medium|high|xhigh|max|unset)-[0-9]{2,3}")
BY_OTHER = ("runner", "main", "author", "auditor")
AT = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")


def _later_than(a, b):
    """hours from the queue's time a to b"""
    f = "%Y-%m-%dT%H:%M:%SZ"
    dt = __import__("datetime").datetime
    return (dt.strptime(b, f) - dt.strptime(a, f)).total_seconds() / 3600


def at_ok(value):
    """a time of the queue: the form, and a real date and time (Review 88's A23: the form alone let a month 13 through)"""
    if not isinstance(value, str) or not AT.fullmatch(value):
        return False
    try:
        __import__("datetime").datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")
        return True
    except ValueError:
        return False


def branch_ok(value):
    """a branch's name as discovery records it: no '..' anywhere (as git refuses it), no leading '-' or '/', no empty
    part (A23). CHANGED 2026-11-29 (Review 90, reader A): '..' was refused only as a whole part, and `a..b` passed"""
    return isinstance(value, str) and bool(BRANCH.fullmatch(value)) and not value.startswith(("-", "/")) \
        and ".." not in value and all(part not in ("", ".") for part in value.split("/"))
COMMIT = re.compile(r"[0-9a-f]{40}")
BRANCH = re.compile(r"[A-Za-z0-9._/-]+")
CARD_PATH = re.compile(r"relays/claims/CLAIM_[A-Za-z0-9._-]+\.md")
# the inputs scoreboard's codes, as scripts/checks/seat_intake.py reads them, here in any case
SCOREBOARD = re.compile(r"\b(A0[1-9]|A1[0-2]|F[1-4]|S0[1-3]|LAMBDA|I-\d+)\b", re.I)


def code_problems(code, what="seat_code"):
    """what is wrong with a seat code: its form, or a part that reads as a scoreboard code"""
    if not isinstance(code, str) or not SEAT_CODE.fullmatch(code):
        return ["%s %r is not of the form fam<n>-v<n>-<effort>-<nn>" % (what, code)]
    # Review 88's C24 and B21, answered (main's M64): on a code of the form above this check cannot fire. It stays as a
    # guard of the form, so that a wider form one day does not let a scoreboard code through unseen.
    if SCOREBOARD.search(code):
        return ["%s %r reads as a code of the inputs scoreboard" % (what, code)]
    return []


def card_problems(card, name=None, vendor_re=None):
    """every way one card's record breaks the schema; [] when it holds. `name` is the file's name without .json"""
    if not isinstance(card, dict):
        return ["the file is not a table"]
    bad = []
    missing = [f for f in FIELDS if f not in card]
    extra = sorted(set(card) - set(FIELDS) - set(OPTIONAL_FIELDS))
    if missing:
        bad.append("fields missing: %s" % ", ".join(missing))
    if extra:
        bad.append("fields not in the schema: %s" % ", ".join(extra))
    if missing:
        return bad
    if not isinstance(card["id"], str) or not ID.fullmatch(card["id"]):
        bad.append("id %r is not Q and four or more digits" % (card["id"],))
    elif name is not None and name != card["id"]:
        bad.append("id %s stands in the file %s.json" % (card["id"], name))
    bad += code_problems(card["seat_code"])
    if "claim_sha256" in card and (not isinstance(card["claim_sha256"], str) or not HEX64.fullmatch(card["claim_sha256"])):
        bad.append("claim_sha256 is not 64 hex")          # main's M101
    if not branch_ok(card["branch"]):
        bad.append("branch %r is not a branch's name" % (card["branch"],))
    if not isinstance(card["commit"], str) or not COMMIT.fullmatch(card["commit"]):
        bad.append("commit %r is not a full 40-hex commit" % (card["commit"],))
    if not isinstance(card["card_path"], str) or not CARD_PATH.fullmatch(card["card_path"]):
        bad.append("card_path %r is not a claim card under relays/claims/" % (card["card_path"],))
    # CHANGED 2026-11-29 (Review 90, reader A): a carriage return breaks the line too; the test refused "\n" alone
    # CHANGED 2026-11-29 (Review 91, reader A): one line by every separator str.splitlines knows (\x0b, \x0c, \x1c to
    # \x1e, \x85, U+2028, U+2029 as well as \r and \n); the test as it stood was re.search(r"[\r\n]", ...)
    if not isinstance(card["title"], str) or not card["title"].strip() or card["title"].splitlines() != [card["title"]] \
            or len(card["title"]) > 240:
        bad.append("title is not one line of 1 to 240 characters")
    if card["status"] not in STATUSES:
        bad.append("status %r is not one of the queue's statuses" % (card["status"],))
    if not (card["deciding"] is True or card["deciding"] is False or card["deciding"] is None):      # A11: not 0 or 1
        bad.append("deciding is not true, false or null")
    if not isinstance(card["heavy"], bool):
        bad.append("heavy is not true or false")
    refiles = card["refiles"]
    if not isinstance(refiles, list) or any(not isinstance(r, str) or not ID.fullmatch(r) for r in refiles):
        bad.append("refiles is not a list of card ids")
    elif card["id"] in refiles:
        bad.append("the card refiles itself")
    bad += history_problems(card["history"], card["status"], card["seat_code"])
    seen = [e.get("status") for e in card["history"] if isinstance(e, dict)] if isinstance(card["history"], list) else []
    if card["deciding"] is None and any(s not in UNDECIDED_ALLOWED for s in seen):
        bad.append("deciding is null past FILED: the intake computes it")
    if card["deciding"] is not True and any(s in BANKING for s in seen):
        bad.append("the card went to banking without deciding anything")
    if card["deciding"] is not False and "NOT_BANKED" in seen:
        bad.append("NOT_BANKED is the end of a card that decides nothing")
    if vendor_re is not None:
        text = json.dumps(card, ensure_ascii=False)
        if vendor_re.search(text):
            bad.append("the record names a vendor or a model; a seat is named by its code")
    return bad


def own_alias(by, seat_code):
    """main's M64 item 9 (Review 88's A6, B19, C12): "main" on a card filed under the main seat's code is that card's own
    seat"""
    return by == "main" and seat_code == MAIN_CODE


def history_problems(history, status, seat_code=None):
    """the history: oldest first, opened by the runner at FILED, each move allowed, its time not going back, and its
    last status the card's. Who may make a move (T1b, main's M56): the intake's moves and the banking outcomes are the
    runner's; a split is settled by main on a seat's card and by the auditor or the author on main's own; after FILED the
    card's own seat makes no move but WITHDRAWN, and WITHDRAWN is its alone"""
    if not isinstance(history, list) or not history:
        return ["history is not a list of one or more moves"]
    bad = []
    for i, e in enumerate(history):
        if not isinstance(e, dict) or sorted(e) != sorted(ENTRY_FIELDS):
            bad.append("history entry %d does not hold exactly %s" % (i, ", ".join(ENTRY_FIELDS)))
            return bad
        if not at_ok(e["at"]):
            bad.append("history entry %d: at %r is not YYYY-MM-DDTHH:MM:SSZ" % (i, e["at"]))
        if e["status"] not in STATUSES:
            bad.append("history entry %d: status %r is not one of the queue's statuses" % (i, e["status"]))
        if e["by"] not in BY_OTHER:
            bad += ["history entry %d: %s" % (i, p) for p in code_problems(e["by"], "by")]
        if e["status"] in RUNNER_ONLY and e["by"] != "runner":
            bad.append("history entry %d: %s is the runner's move, made by %r" % (i, e["status"], e["by"]))
        if not isinstance(e["note"], str):
            bad.append("history entry %d: note is not text" % i)
    if bad:
        return bad
    if history[0]["status"] != "FILED":
        bad.append("the history opens at %s, not FILED" % history[0]["status"])
    for i in range(1, len(history)):
        a, b = history[i - 1], history[i]
        if b["status"] not in MOVES[a["status"]]:
            bad.append("history entry %d: %s to %s is not a move of the queue" % (i, a["status"], b["status"]))
        if b["at"] < a["at"]:
            bad.append("history entry %d goes back in time (%s after %s)" % (i, b["at"], a["at"]))
        if b["status"] == "WITHDRAWN":
            if b["by"] != seat_code and not own_alias(b["by"], seat_code):
                bad.append("history entry %d: WITHDRAWN is made by the card's own seat alone, not %r" % (i, b["by"]))
            continue
        if seat_code is not None and (b["by"] == seat_code or own_alias(b["by"], seat_code)):
            bad.append("history entry %d: after FILED the card's own seat makes no move but WITHDRAWN" % i)
        if a["status"] == "AT_BANKING" and b["by"] != "runner":
            bad.append("history entry %d: the banking outcome %s is the runner's, from the sealed verdicts, made by %r"
                       % (i, b["status"], b["by"]))
        if a["status"] == "SPLIT":
            may = ("auditor", "author") if seat_code == MAIN_CODE else ("main",)
            # CHANGED 2026-12-02 (main's M117): on a seat's card the runner may move a split RETURNED, by the author's rule
            # (scripts/queue/intake.py, SPLIT_HOURS). It read: if b["by"] not in may:
            by_rule = seat_code != MAIN_CODE and b["by"] == "runner" and b["status"] == "RETURNED"
            # ADDED 2026-12-02 (Review 95's R95-2, main's M120): and only SPLIT_HOURS after the split's entry, so that the
            # rule's guarantee does not rest on the runner alone
            if by_rule and b["by"] not in may and _later_than(a["at"], b["at"]) < SPLIT_HOURS:
                bad.append("history entry %d: the runner returns a split by the author's rule %d hours after the split (%s), "
                           "not at %s" % (i, SPLIT_HOURS, a["at"], b["at"]))
            if b["by"] not in may and not by_rule:
                bad.append("history entry %d: a split on %s card is settled by %s, not %r"
                           % (i, "main's own" if seat_code == MAIN_CODE else "a seat's", " or ".join(may), b["by"]))
    if history[-1]["status"] != status:
        bad.append("status %s is not the history's last (%s)" % (status, history[-1]["status"]))
    return bad


def queue_problems(cards, vendor_re=None):
    """{name: text} of card files -> the list of problems, each named by its file; ids must be unique and every
    refile must name a card in the queue"""
    bad, ids = [], set()
    parsed = {}
    for name in sorted(cards):
        if name == "(strays)":
            bad.append("files in the queue that are not cards: %s" % ", ".join(json.loads(cards[name])["strays"]))
            continue
        try:
            card = json.loads(cards[name])
        except ValueError as exc:
            bad.append("%s.json: not JSON (%s)" % (name, exc))
            continue
        parsed[name] = card
        bad += ["%s.json: %s" % (name, p) for p in card_problems(card, name, vendor_re)]
        if isinstance(card, dict) and card.get("id") in ids:
            bad.append("%s.json: id %s stands twice" % (name, card.get("id")))
        if isinstance(card, dict):
            ids.add(card.get("id"))
    for name, card in parsed.items():
        if isinstance(card, dict) and isinstance(card.get("refiles"), list):
            for r in card["refiles"]:
                if isinstance(r, str) and r not in ids:
                    bad.append("%s.json: refiles %s, which is not in the queue" % (name, r))
    return bad


def read_dir(path):
    """the card files of a directory, {name: text}; a directory that is not there holds no cards. A file that is not a
    card's .json, or a folder inside, is a stray (Review 88's A10)"""
    p = pathlib.Path(path)
    if not p.is_dir():
        return {}
    # CHANGED 2026-11-29 (Review 91, reader A): a file named "(strays).json" is a stray; it took the name the strays are
    # reported under, and hid them (its own entry here is overwritten by the strays' report below)
    out = {f.stem: f.read_text(encoding="utf-8") for f in sorted(p.glob("*.json")) if f.is_file()}
    strays = [f.name + ("/" if f.is_dir() else "") for f in sorted(p.iterdir())
              if f.is_dir() or (f.suffix != ".json" and f.name != "README.md") or f.stem == "(strays)"]
    if strays:
        out["(strays)"] = json.dumps({"strays": strays})
    return out


def read_ref(ref, root=ROOT):
    """the card files on a git ref, {name: text}, read without a checkout; strays as read_dir reports them (A10)"""
    r = subprocess.run(["git", "ls-tree", "-z", "%s:%s" % (ref, CARDS)], cwd=root, capture_output=True)
    if r.returncode != 0:
        raise RuntimeError("the ref %s holds no %s (%s)" % (ref, CARDS, r.stderr.decode("utf-8", "replace").strip()))
    out, strays = {}, []
    for entry in r.stdout.split(b"\0"):
        if not entry:
            continue
        meta, raw = entry.split(b"\t", 1)
        kind, name = meta.decode().split()[1], raw.decode("utf-8", "surrogateescape")
        if kind == "blob" and name.endswith(".json") and name != "(strays).json":      # Review 91, reader A
            s = subprocess.run(["git", "show", "%s:%s/%s" % (ref, CARDS, name)], cwd=root, capture_output=True, text=True)
            out[name[:-5]] = s.stdout
        elif name != "README.md":
            strays.append(name + ("/" if kind == "tree" else ""))
    if strays:
        out["(strays)"] = json.dumps({"strays": strays})
    return out


def _vendor_re():
    import importlib.util
    spec = importlib.util.spec_from_file_location("gates_for_the_queue", ROOT / "scripts" / "gates" / "gates.py")
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m._VENDOR_RE


def main(argv):
    # ADDED 2026-11-29 (Review 91, reader A): a flag given last, or followed by another, is refused; it raised
    missing = [k for k in ("--ref", "--dir") if k in argv and (argv.index(k) + 1 >= len(argv)
                                                                or argv[argv.index(k) + 1].startswith("--"))]
    if missing:
        print("refused: %s needs a value" % ", ".join(missing), file=sys.stderr)
        return 2
    if "--ref" in argv:
        cards = read_ref(argv[argv.index("--ref") + 1])
        where = argv[argv.index("--ref") + 1]
    else:
        d = argv[argv.index("--dir") + 1] if "--dir" in argv else str(ROOT / CARDS)
        cards, where = read_dir(d), ("queue/cards" if "--dir" not in argv else d)
    bad = queue_problems(cards, _vendor_re())
    for b in bad:
        print(b)
    print("%d card(s) read on %s; %d problem(s)" % (len([n for n in cards if n != "(strays)"]), where, len(bad)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
