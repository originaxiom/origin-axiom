#!/usr/bin/env python3
"""The peer note: its schema, the runner's check of it, and its grade (the framework's thin path, patch T8; draft 1
§§ 2.3 and 9; main's M54; register row P-885).

A peer offered a card (by hand in the trial; by rotation after it) files one note on its own branch, at
`relays/claims/peer/PEER_<card id>.json`:

    card          the card's id, Q<nnnn>
    card_commit   the full commit of the card the peer read
    peer_code     the peer's seat code (never a name); not the card's own seat
    finding       reproduced | fault | extended | extended, post hoc [ADDED 2026-12-01, main's M106: the note of a peer whose
                  own sealed check failed on its side, its support written after; graded "post hoc"]
    script        {path, sha256 (16 hex), run_as, control}: the peer's own script, at the commit the note is filed at, and
                  its failing control, which must fail as a card's does (T1b: exit 1, no traceback). [ADDED 2026-11-29,
                  main's M97] It may also hold `depends`, the packages the script depends on, each one of the allowed
                  (card_form.ALLOWED, "the standard library" among them); the run written for the rerun states them
    decisive      {lines, sha256}: the peer's decisive lines, normalised as the rerun normalises them
    note          what the peer found, in a few lines
    covers        [ADDED 2026-11-29, main's M97; optional] the card's decisive lines the note checks, by their numbers in
                  the card's run (1 for the first line marked "DECISIVE:"), against the card's own count

THE RUNNER'S CHECK. The note is read at the commit that last changed it, on the peer's branch.
  - Its form, and a peer that is not the card's own seat. The peer's lane is not checked yet: the lanes come with § 8's
    identity table, after the trial.
  - The note's commit was first sighted after the card was offered: a note written before the offer is refused.
  - The peer's script is rerun at the note's commit, in T7b's sandbox (its own namespaces, as nobody), with its own failing control.
  - "reproduced" holds only if the peer's decisive lines are the card's, count and hash.

THE GRADE. "re-derived" when the peer's script shares no file with the producer's: the script and every module beside
it that it imports, compared by their content; and when it does not reach for the producer's computation another way:
none of those files names the producer's decisive script, its folder or a file in it, and no file beside the peer's
script is a renamed copy of one of the producer's (`producer_reach`, main's M71 point 1). Otherwise "reran". Only a re-derived note moves a card up the banking
queue (§ 9). [ADDED 2026-11-29, main's M97 point 3] And only when it covers the card's decisive claim, which is all of the
card's decisive lines: a note found "reproduced" matches them all; any other covers them all only by its `covers`. A note
that would be re-derived and covers less, or does not say, is graded "re-derived in part". The check records the
coverage, and the banking seats see it in the queue's check file. Banking takes its cards in queue order (M64 item 13),
so no grade moves a card today; the grade is what the record and the banking seats read.
[ADDED 2026-12-01, main's M106, raised by chat1's A101 section 2] A note found "extended, post hoc" is graded "post hoc",
whatever its script shares: the peer's own sealed check failed on its side, and its support was written after. It ranks
below "extended, re-derived" (GRADES) and never moves the card in the banking order (MOVES_UP); the round's line says so.

THE OTHER FAMILY [ADDED 2026-11-29, main's M97 point 2]. A check is from another family when the peer's family is neither
the card's seat's nor that of any seat whose cards the card verifies: the seat codes its `second computation` field
names, and the seats of the queue's cards (Q<nnnn>) it names there. The round's line says which seats those are.

WHAT THE RUNNER CANNOT DO, said plainly. The note sits on a public branch, so the banking seats could read it before they
seal their verdicts. Blindness to the peer note is a rule of the banking seat's charter, measured by plants (a planted
"reproduced" note on a faulty card), not something this check enforces.

    python3 scripts/queue/peer_note.py NOTE.json --record queue/cards/Q0001.json [--root REPO]
Prints the check as JSON; exit 0 when the note holds, 1 when it does not."""
import hashlib
import importlib.util
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


QS = _load("queue_schema_for_peer", HERE / "queue_schema.py")
CF = _load("card_form_for_peer", HERE / "card_form.py")
CU = _load("custody_for_peer", HERE / "custody.py")
RR = _load("rerun_for_peer", HERE / "rerun.py")
PEER_DIR = "relays/claims/peer/"
FIELDS = ("card", "card_commit", "peer_code", "finding", "script", "decisive", "note")
OPTIONAL = ("covers",)                     # main's M97 point 3
SCRIPT_KEYS = ["control", "path", "run_as", "sha256"]
SCRIPT_OPTIONAL = ("depends",)             # main's M97 point 1
# CHANGED 2026-12-01 (main's M106): "extended, post hoc" added. The tuple as it stood:
#     FINDINGS = ("reproduced", "fault", "extended")
POST_HOC = "extended, post hoc"
FINDINGS = ("reproduced", "fault", "extended", POST_HOC)
# ADDED 2026-12-01 (main's M106): the grades, highest first, and those that move a card up the banking order (§ 9)
GRADES = ("re-derived", "re-derived in part", "reran", "post hoc")
MOVES_UP = ("re-derived",)
HEX16 = re.compile(r"[0-9a-f]{16}")


def note_path(cid):
    return "%sPEER_%s.json" % (PEER_DIR, cid)


def form_problems(note, rec=None):
    if not isinstance(note, dict):
        return ["the note is not a table"]
    missing = [f for f in FIELDS if f not in note]
    extra = sorted(set(note) - set(FIELDS) - set(OPTIONAL))
    bad = (["fields missing: %s" % ", ".join(missing)] if missing else []) + \
          (["fields not in the schema: %s" % ", ".join(extra)] if extra else [])
    if missing:
        return bad
    if not isinstance(note["card"], str) or not QS.ID.fullmatch(note["card"]):
        bad.append("card %r is not a card's id" % (note["card"],))
    if not isinstance(note["card_commit"], str) or not QS.COMMIT.fullmatch(note["card_commit"]):
        bad.append("card_commit is not a full 40-hex commit")
    bad += QS.code_problems(note["peer_code"], "peer_code")
    if note["finding"] not in FINDINGS:
        bad.append("finding %r is not one of %s" % (note["finding"], ", ".join(FINDINGS)))
    s = note["script"]
    if not isinstance(s, dict) or sorted(k for k in s if k not in SCRIPT_OPTIONAL) != SCRIPT_KEYS \
            or not isinstance(s.get("sha256"), str) or not HEX16.fullmatch(s["sha256"]):
        bad.append("script is not {path, sha256 (16 hex), run_as, control} (and depends, if given)")
    # ADDED 2026-11-29 (main's M97 point 1): the packages the note states its script depends on, each an allowed one
    elif "depends" in s and (not isinstance(s["depends"], list) or not s["depends"]
                             or not all(isinstance(x, str) for x in s["depends"])
                             or len({CF.package(x) for x in s["depends"]}) != len(s["depends"])):
        bad.append("script's depends is not a list of the packages it depends on, each named once")
    # CHANGED 2026-12-03 (main's M129): each name read as the form reads it, stripped, "standard library" as "the
    # standard library" (sm3's sealed verdicts Q0140, Q0141, Q0157, Q0170, Q0177, Q0181)
    elif "depends" in s and CF.not_allowed(s["depends"]):
        bad.append("script depends on what is not allowed: %s (allowed: %s)" % (
            ", ".join(CF.not_allowed(s["depends"])), ", ".join(CF.ALLOWED)))
    # ADDED 2026-11-29 (Review 90, M88): the script's fields are written into the card text the rerun reads, so each is one
    # line (a newline added a field), and its path a relative one inside the repository
    elif any(not isinstance(s[k], str) or not s[k].strip() or re.search(r"[\r\n]", s[k]) for k in ("path", "run_as", "control")):
        bad.append("script's path, run_as and control are each one line of text")
    elif s["path"].startswith("/") or ".." in pathlib.PurePosixPath(s["path"]).parts:
        bad.append("script's path is not a relative path inside the repository")
    d = note["decisive"]
    if not isinstance(d, dict) or sorted(d) != ["lines", "sha256"] or type(d.get("lines")) is not int \
            or d["lines"] < 1 or not isinstance(d.get("sha256"), str) or not HEX16.fullmatch(d["sha256"]):
        bad.append("decisive is not {lines (one or more), sha256 (16 hex)}")
    if not isinstance(note["note"], str) or not note["note"].strip() or len(note["note"]) > 2000:
        bad.append("note is not 1 to 2000 characters of text")
    # ADDED 2026-11-29 (main's M97 point 3): the card's decisive lines the note checks, by number; held to the card's
    # count in the check
    if "covers" in note and (not isinstance(note["covers"], list) or not note["covers"]
                             or any(type(k) is not int or k < 1 for k in note["covers"])
                             or note["covers"] != sorted(set(note["covers"]))):
        bad.append("covers is not the numbers of the card's decisive lines the note checks (1 for the first), each "
                   "once, in order")
    if rec is not None and not bad:
        if note["card"] != rec["id"]:
            bad.append("the note is for %s, not %s" % (note["card"], rec["id"]))
        if note["card_commit"] != rec["commit"]:
            bad.append("the note read the card at %s, not at its sealed commit" % note["card_commit"][:9])
        if note["peer_code"] == rec["seat_code"]:
            bad.append("the peer is the card's own seat")
    return bad


def _files(root, commit, path):
    """the content hashes of the script and of every module beside it that it imports, at a commit, written from their
    blobs as the rerun writes them (T7b: not `git archive`, which a commit's .gitattributes can bend)"""
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="peer_"))
    try:
        modes = RR.materialise(root, commit, tmp)
        if modes is None or not (tmp / path).is_file():
            return set()
        seen = set()
        if path.endswith(".py"):
            RR.imports_of(tmp / path, tmp, seen, modes)
        else:
            seen = {tmp / path}
        return {hashlib.sha256(f.read_bytes()).hexdigest() for f in seen if f.is_file()}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def producer_reach(root, producer_commit, producer_script, commit, script):
    """M71 point 1: how a script at `commit` could rerun the producer's computation rather than recompute it, though it
    imports none of the producer's files: the reasons, [] when none is seen.
      - its text, or the text of a module beside it that it imports, names the producer's decisive script (its path or its
        name), the producer's folder, or the path of a file in that folder (the producer's committed output);
      - a file in its own folder has the content of a file in the producer's folder (a copy of the output, renamed).
    It sees only what is written plainly: a path built at run time, or fetched, passes. The auditor's sample covers what
    this cannot see."""
    a = pathlib.Path(tempfile.mkdtemp(prefix="reach_p_"))
    b = pathlib.Path(tempfile.mkdtemp(prefix="reach_s_"))
    try:
        pm, sm = RR.materialise(root, producer_commit, a), RR.materialise(root, commit, b)
        if pm is None or sm is None or not (b / script).is_file():
            return ["the scripts cannot be read at their commits"]
        folder = pathlib.PurePosixPath(producer_script).parent.as_posix()
        folder = "" if folder == "." else folder
        theirs = [p for p in pm if (pathlib.PurePosixPath(p).parent.as_posix() if "/" in p else "") == folder]
        names = {producer_script, pathlib.PurePosixPath(producer_script).name} | set(theirs) | ({folder} if folder else set())
        seen = set()
        if script.endswith(".py"):
            RR.imports_of(b / script, b, seen, sm)
        seen.add(b / script)
        bad = []
        for f in sorted(seen):
            try:
                text = f.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                continue
            # CHANGED 2026-11-29 (Review 90, M88): a name after "./" or "/" escaped this (a path that ends in the name is
            # read as naming it). The pattern as it stood: r"(?<![\w./-])%s(?![\w-])"
            hit = sorted(n for n in names if n and re.search(r"(?<![\w.-])%s(?![\w-])" % re.escape(n), text))
            if hit:
                bad.append("%s names the producer's %s" % (f.relative_to(b), ", ".join(hit)))
        mine = pathlib.PurePosixPath(script).parent.as_posix()
        mine = "" if mine == "." else mine
        hashes = {hashlib.sha256((a / p).read_bytes()).hexdigest(): p for p in theirs if (a / p).is_file()}
        for p in sorted(sm):
            if (pathlib.PurePosixPath(p).parent.as_posix() if "/" in p else "") == mine and (b / p).is_file():
                h = hashlib.sha256((b / p).read_bytes()).hexdigest()
                if h in hashes and hashes[h] != p:     # the same file at the same path is shared, not copied, and
                    bad.append("%s is the producer's %s, copied" % (p, hashes[h]))      # reading it names its path
        return bad
    finally:
        shutil.rmtree(a, ignore_errors=True)
        shutil.rmtree(b, ignore_errors=True)


def _as_card(note):
    """the note's run, written as a card the rerun reads"""
    s, d = note["script"], note["decisive"]
    # CHANGED 2026-11-29 (main's M97 point 1): the note's own stated dependencies, which the rerun does not read (it reads
    # the script's imports); the run as it stood said "the standard library" whatever the script imports
    depends = " and ".join(CF.package(x) for x in s["depends"]) if s.get("depends") else "what the note does not state"
    return ("# CLAIM CARD — the peer's run\n\n"
            "- decisive script: %s, SHA-256 %s, depends on %s, run as %s, output SHA-256 %s\n"
            "- decisive lines: %d lines marked \"DECISIVE:\", SHA-256 %s\n- failing control: %s\n"
            % (s["path"], s["sha256"], depends, s["run_as"], "0" * 16, d["lines"], d["sha256"], s["control"]))


# ADDED 2026-11-29 (main's M100 point 4): `depends` is required of every note first sighted after M97 landed on main, and
# optional only for notes already filed; when M97 landed is read from main's own history, the first-parent commit that
# brought M97's optional `depends` (its line below), so the runner needs no date written by hand
M97_LINE = 'SCRIPT_OPTIONAL = ("depends",)'


def depends_required_from(record_root):
    """the time, in the sighting log's form, at which M97 landed on main's first-parent line, or None if it has not"""
    r = subprocess.run(["git", "log", "--first-parent", "--reverse", "--format=%ct", "-S", M97_LINE, "HEAD", "--",
                        "scripts/queue/peer_note.py"], cwd=record_root, capture_output=True, text=True)
    first = (r.stdout.split() or [None])[0] if r.returncode == 0 else None
    if not first:
        return None
    import datetime
    return datetime.datetime.fromtimestamp(int(first), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def verified_seats(card_text, rec, cards=None):
    """(main's M97 point 2) the seats whose cards this card verifies: the seat codes its `second computation` field names,
    and the seats of the queue's cards (Q<nnnn>) named there; the card's own seat is not among them"""
    field = CF.read(card_text or "")[1].get("second computation", "") or ""
    seats = set(QS.SEAT_CODE.findall(field))
    for cid in re.findall(r"\bQ[0-9]{4,}\b", field):
        other = (cards or {}).get(cid)
        if isinstance(other, dict) and isinstance(other.get("seat_code"), str):
            seats.add(other["seat_code"])
    return sorted(seats - {rec["seat_code"]})


def family(code):
    return code.split("-")[0]


def check(root, note, note_commit, peer_branch, rec, card_text, entries, limit=RR.TIME_LIMIT, prefix=None,
          allow_static=False, cards=None, depends_from=None):
    """{ok, grade, reasons, rerun, other_family, verified_seats, covers}: the runner's check of one note"""
    out = {"ok": False, "grade": None, "reasons": form_problems(note, rec), "rerun": None, "other_family": None,
           "verified_seats": [], "covers": None}
    if out["reasons"]:
        return out
    offered = [e["at"] for e in rec["history"] if e["status"] == "OFFERED"]
    if not offered:
        out["reasons"].append("the card was never offered")
        return out
    rc = subprocess.run(["git", "rev-parse", "%s:%s" % (note_commit, note_path(rec["id"]))], cwd=root,
                        capture_output=True, text=True)
    seen = CU.first_sighting(entries, peer_branch, note_path(rec["id"]), rc.stdout.strip()) if rc.returncode == 0 else None
    if seen is None:
        out["reasons"].append("the note was never sighted by the runner")
    # CHANGED 2026-11-29 (main's M91): a card can be offered again, to another peer; the note is held to its last offer.
    # The lines as they stood read offered[0], the first offer.
    # CHANGED 2026-11-29 (Review 90): a note first sighted at the offer's own time stood on the branch when the offer was
    # made, so it was written before it; refused. The test as it stood was <.
    elif seen["at"] <= offered[-1]:
        out["reasons"].append("the note was sighted (%s) before the card was offered, or at the time it was offered (%s)"
                              % (seen["at"], offered[-1]))
    # ADDED 2026-11-29 (main's M100 point 4): a note first sighted after M97 landed states its script's dependencies
    if "depends" not in note["script"]:
        if seen is not None and depends_from and seen["at"] > depends_from:
            out["reasons"].append("the note does not state its script's dependencies (script.depends), required of a "
                                  "note first sighted after M97 landed on main (%s)" % depends_from)
        else:
            out["depends_unstated"] = True
    s = note["script"]
    p = subprocess.run(["git", "cat-file", "blob", "%s:%s" % (note_commit, s["path"])], cwd=root, capture_output=True)
    if p.returncode != 0 or hashlib.sha256(p.stdout).hexdigest()[:16] != s["sha256"]:
        out["reasons"].append("the peer's script at the note's commit is not the one the note hashes")
    if out["reasons"]:
        return out
    res = RR.rerun(root, note_commit, _as_card(note), limit=limit, prefix=prefix, allow_static=allow_static)
    out["rerun"] = res
    if res["status"] != "REPRODUCED":
        out["reasons"].append("the peer's run: %s" % ("; ".join(res["reasons"]) or res["status"]))
        return out
    m = CF.SCRIPT.match(CF.read(card_text)[1].get("decisive script", ""))
    d = CF.DECISIVE.fullmatch(CF.read(card_text)[1].get("decisive lines", ""))
    # ADDED 2026-11-29 (Review 90, M88): a card whose decisive lines or script cannot be read gives nothing to hold a note
    # against; "reproduced" passed unchecked, and the grade came out re-derived against an empty set. Refused, closed.
    if d is None or m is None:
        out["reasons"].append("the card's decisive %s cannot be read, so the note cannot be held to it" % (
            "lines" if d is None else "script"))
        return out
    if note["finding"] == "reproduced" and (note["decisive"]["lines"], note["decisive"]["sha256"]) != \
            (int(d.group(1)), d.group(2)):
        out["reasons"].append("the note says reproduced, and its decisive lines are not the card's")
        return out
    # ADDED 2026-11-29 (main's M97 point 3): what share of the card's decisive lines the note checks
    n = int(d.group(1))
    if "covers" in note and note["covers"][-1] > n:
        out["reasons"].append("the note covers line %d of the card's decisive lines, and the card has %d"
                              % (note["covers"][-1], n))
        return out
    if note["finding"] == "reproduced" and "covers" in note and note["covers"] != list(range(1, n + 1)):
        out["reasons"].append("the note says reproduced, which matches every decisive line of the card, and covers %s of %d"
                              % (note["covers"], n))
        return out
    lines = list(range(1, n + 1)) if note["finding"] == "reproduced" else note.get("covers")
    out["covers"] = {"lines": lines, "of": n, "whole": lines == list(range(1, n + 1))}
    producer = _files(root, rec["commit"], m.group(1)) if m else set()
    peer = _files(root, note_commit, s["path"])
    out["reach"] = producer_reach(root, rec["commit"], m.group(1), note_commit, s["path"]) if m else []
    out["grade"] = "re-derived" if peer and not (peer & producer) and not out["reach"] else "reran"
    # CHANGED 2026-11-29 (main's M97 point 3): re-derived counts only when the note covers the card's decisive claim
    if out["grade"] == "re-derived" and not out["covers"]["whole"]:
        out["grade"] = "re-derived in part"
    # CHANGED 2026-11-29 (main's M97 point 2): another family than the card's seat's and than every seat whose cards the
    # card verifies. The line as it stood compared the peer with the card's own seat alone:
    #     out["other_family"] = note["peer_code"].split("-")[0] != rec["seat_code"].split("-")[0]
    out["verified_seats"] = verified_seats(card_text, rec, cards)
    out["other_family"] = family(note["peer_code"]) not in {family(rec["seat_code"])} | {family(c) for c in out["verified_seats"]}
    # ADDED 2026-12-01 (main's M106): a note whose own sealed check failed on the peer's side is graded post hoc
    if note["finding"] == POST_HOC:
        out["grade"] = "post hoc"
    out["moves_up"] = out["grade"] in MOVES_UP
    out["ok"] = True
    return out


def main(argv):
    # ADDED 2026-11-29 (Review 91, reader A): the note's path, and --record with its value, or refused; they raised
    rec_at = argv.index("--record") + 1 if "--record" in argv else None
    if not argv or argv[0].startswith("--") or rec_at is None or rec_at >= len(argv) or argv[rec_at].startswith("--"):
        print("refused: peer_note.py NOTE.json --record RECORD; --record needs a value", file=sys.stderr)
        return 2
    note = json.loads(pathlib.Path(argv[0]).read_text(encoding="utf-8"))
    rec = json.loads(pathlib.Path(argv[rec_at]).read_text(encoding="utf-8"))
    print(json.dumps({"form": form_problems(note, rec)}, indent=1))
    return 0 if not form_problems(note, rec) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
