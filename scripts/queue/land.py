#!/usr/bin/env python3
"""The landing tool: the single writer of a banked card's arc, its lock, its ledger row and the log pair (the framework's
thin path, patch T11; draft 1 §§ 4 and 9; docs/BANKING_PROTOCOL.md Part I, A, B and D; register row P-885).

A card that the queue holds VERIFIED (two banking ACCEPTs, the runner's move, T9) is landed on main by this tool alone, so
that two banking seats and main are not three writers of arc numbers, ledger rows and log entries. In this order:

  1. THE LOCK: one landing at a time on this machine (a lock file, created exclusively; THE_SWEEP_OF_2026-11-14 Q3);
  2. A FRESH CLONE of main, made for this landing (draft § 4: "a landing runs the suite on a fresh clone");
  3. THE CARD: its record on the queue's branch (or a queue folder given) must be VERIFIED, moved there by the runner, and
     not landed before (the CHANGELOG names every card it landed). And the VERIFIED is derived again on the clone, from
     the evidence, not read from the record, which a hand could append to (main's M72 point 1): both banking seats'
     verdicts, on their own branches, are checked as T9 checks them (each hashes to its seal; the expectation sighted no
     later than the seal, K3; both verdicts sighted after both seals, K1, by the queue's sighting log; D8; the verdict's
     form, K11; K2's checks that need no run), and the outcome rule must give VERIFIED. The seats' scripts are not rerun
     here: their reruns are the runner's, and their results stand in the queue's check file.
     [ADDED 2026-11-29, main's M94] Or the card was VERIFIED by a settlement: its SPLIT settled VERIFIED in
     queue/SETTLEMENTS.json, the round's move. Then both verdicts are derived again as above and must give the SPLIT, and
     the settlement is derived again on the clone, as the round reads it: the card's entry in the file on main, its outcome
     VERIFIED, a settler the queue's rule allows for this card, and the commit that added the entry the one the record's
     entry names, with the same settler and reason. A VERIFIED by neither path is refused;
  4. THE NUMBERS, taken at landing on the clone: the arc's (one more than the highest B<n> under frontier/ and in the arcs'
     verdict files) and the harvest row's (one more than the highest row of docs/HARVEST_LEDGER.md);
  5. THE WRITES, and no others: the arc's folder frontier/B<n>_<slug>/ (its FINDINGS.md and arc_verdict.json required,
     Part I A1 and A2), its lock tests/test_b<n>_<slug>.py (A4), the CHANGELOG's entry at the top and the PROGRESS_LOG's
     at the end (B6, B7), and the harvest row, which the tool writes itself from the queue's record. [ADDED 2026-11-29,
     main's M94] And the arc's chain of evidence, BANKING_RECORD.json in the arc's folder, written by the tool alone: the
     card, both opened verdicts (each seat's code, branch, verdict file, its commit, its seal, its word and its reason), how
     the card was banked, and for a settlement the entry's commit, its settler, its outcome and its reason. [ADDED
     2026-12-31, Review 105, R105-5: the list left out two writes that the tool makes] And docs/CAMPAIGN_STATUS.md's
     LATEST line (main's M89), and the views that step 6 regenerates; REWRITTEN below names the four files that every
     landing writes again;
  6. THE COMMIT, then the views regenerated (D16) and the commit amended with them;
  7. THE CHECKS on that commit: every gate (D17) and the full suite with `-rfE` (D18), compared with
     queue/KNOWN_FAILURES.json (T10). A failure or a red gate the list does not hold refuses the landing;
  8. [ADDED 2026-11-28, main's M87 C] MAIN AS IT STANDS: if main moved while the checks ran, and none of the files it moved
     is the landing's own (its arc's folder, its lock), the landing is written again on main as it stands with the same
     numbers, its own files byte for byte as checked, and the gates (not the suite) rerun on it; it says so. A move of its
     own files, or its numbers taken, refuses it.

The tool never pushes. A landing that holds ends with the clone's path and the command that pushes it; one that is refused
leaves its clone to be read, its commit unpushed. docs/CAMPAIGN_STATUS.md's LATEST line (B8) is main's words, given in the
prepared landing (latest.md) and written by the tool (main's M89); the surfaces of Part I C stay main's: they are
judgements, not a writer's.

THE PREPARED LANDING (a folder, written by main or a banking seat; placeholders {ARC}, {ROW} and {CARD} are replaced):
    LANDING.json   {"card": "Q0001", "slug": "lower_snake_case", "title": "the CHANGELOG heading",
                    "progress_title": "the PROGRESS_LOG heading", "message": "the commit's subject"}
    arc/           the arc's files: FINDINGS.md, arc_verdict.json (its "id" "{ARC}"), and any others
    lock.py        the arc's lock
    changelog.md   the CHANGELOG entry's body
    progress.md    the PROGRESS_LOG entry's body
    latest.md      [ADDED 2026-11-29, main's M89] the LATEST line of docs/CAMPAIGN_STATUS.md, main's words, one paragraph
                   opening "**LATEST (" and naming the arc as {ARC}; the landing writes it at the head of the LATEST lines

    python3 scripts/queue/land.py --landing DIR [--queue-dir QDIR] [--source REPO] [--work DIR] [--at DATE] [--lock FILE] [--suite CMD]
Exit 0 when the landing holds and is ready to push; 1 when it is refused; 2 when the command is not given as above (a flag
with no value, or no --landing); 3 when another landing holds the lock. [CHANGED 2026-11-29, Review 91, reader B: 2 also
meant the lock, and the usage line named neither --lock nor --suite.]"""
import datetime
import importlib.util
import json
import os
import pathlib
import re
import shlex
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


BL = _load("baseline_for_landing", HERE / "baseline.py")      # T10's list and its comparison
BK = _load("banking_for_landing", HERE / "banking.py")        # T9's check of a sealed verdict
D = _load("discover_for_landing", HERE / "discover.py")       # the Pins table's seat names
IN = _load("intake_for_landing", HERE / "intake.py")          # main's M94: the settlements, read as the round reads them

SUITE = "python3 -B -m pytest -q -rfE -p no:cacheprovider"
REGENERATE = (                                           # Part I D16, as main runs them; each only where its script stands
    "scripts/atlas/atlas.py",
    "frontier/B1883_where_we_stand/verification/build_where_we_stand.py --write",
    "scripts/views/generate.py",
    "scripts/views/spine.py",
    "frontier/B1861_the_closure_programme/verification/build_programme.py --write",
)
LANDING_KEYS = ("card", "slug", "title", "progress_title", "message")
STATUS = "docs/CAMPAIGN_STATUS.md"          # main's M89: the landing writes its LATEST line there
SLUG = re.compile(r"[a-z0-9]+(_[a-z0-9]+)*")
CARD = re.compile(r"Q\d{4,}")
ARC_DIR = re.compile(r"B(\d+)_")
ROW_LINE = re.compile(r"\| (\d+) \|")
PLACEHOLDER = re.compile(r"\{(ARC|ROW|CARD)\}")
RECORD = "BANKING_RECORD.json"              # main's M94: the arc's chain of evidence, the tool's own write
SETTLED = re.compile(r"settled in queue/SETTLEMENTS\.json at ([0-9a-f]{4,40}): ")    # the round's note on a settlement
PAIR = re.compile(r"the banking verdicts: (ACCEPT|RETURN|REFUSE) and (ACCEPT|RETURN|REFUSE)$")


class Refused(Exception):
    pass


def _git(cwd, *args, check=True):
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise Refused("git %s: %s" % (" ".join(args[:2]), r.stderr.strip()[:300]))
    return r.stdout


def default_lock(root=ROOT):
    common = _git(root, "rev-parse", "--git-common-dir").strip()
    return pathlib.Path(root, common, "queue-landing.lock")


def take_lock(path):
    """the lock, created exclusively; None when another landing holds it"""
    try:
        fd = os.open(str(path), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    except FileExistsError:
        return None
    os.write(fd, ("%d\n" % os.getpid()).encode())
    os.close(fd)
    return path


def read_landing(d):
    """the prepared landing's LANDING.json and the problems of its form"""
    d = pathlib.Path(d)
    bad = []
    try:
        meta = json.loads((d / "LANDING.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return None, ["LANDING.json cannot be read: %s" % e]
    if not isinstance(meta, dict) or sorted(meta) != sorted(LANDING_KEYS):
        return None, ["LANDING.json holds exactly %s" % ", ".join(LANDING_KEYS)]
    if any(not isinstance(meta[k], str) or not meta[k].strip() or "\n" in meta[k] for k in LANDING_KEYS):
        # CHANGED 2026-11-29 (Review 91, reader B): refused here; a card or slug that is not text raised in the checks below
        return meta, ["each field of LANDING.json is one line of text"]
    if not CARD.fullmatch(meta["card"]):
        bad.append("the card is a queue id, Q followed by its number")
    if not SLUG.fullmatch(meta["slug"]):
        bad.append("the slug is lower_snake_case")
    for name in ("lock.py", "changelog.md", "progress.md", "arc/FINDINGS.md", "arc/arc_verdict.json"):
        if not (d / name).is_file():
            bad.append("the landing has no %s (BANKING_PROTOCOL Part I A)" % name)
    # ADDED 2026-11-29 (main's M89): the LATEST line of docs/CAMPAIGN_STATUS.md, main's words, which the landing writes. A
    # landing without it could not pass its own representation gate: a substantial arc must be cited on a surface
    if not (d / "latest.md").is_file():
        bad.append("the landing has no latest.md, the LATEST line main writes for docs/CAMPAIGN_STATUS.md (main's M89: "
                   "without it a substantial arc is cited on no surface, and the representation gate refuses the landing)")
    else:
        text = (d / "latest.md").read_text(encoding="utf-8").strip()
        if not text.startswith("**LATEST (") or "\n\n" in text or "{ARC}" not in text:
            bad.append("latest.md is one paragraph opening with \"**LATEST (\" and naming the arc as {ARC}")
    for f in sorted(p for p in d.rglob("*") if p.is_symlink()):
        bad.append("%s is a symbolic link" % f.relative_to(d))
    # ADDED 2026-11-29 (Review 91, reader B): the tool writes every file of the landing as text, filling its placeholders;
    # a file that is not UTF-8 raised there. Refused here
    for f in sorted(p for p in d.rglob("*") if p.is_file() and not p.is_symlink()):
        try:
            f.read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            bad.append("%s is not UTF-8 text: the tool writes the landing's files as text" % f.relative_to(d))
    return meta, bad


def card_record(clone, cid, queue_dir=None):
    """the card's record, from a queue folder given or from the queue's branch as the clone fetched it"""
    if queue_dir:
        f = pathlib.Path(queue_dir, "cards", "%s.json" % cid)
        return json.loads(f.read_text(encoding="utf-8")) if f.is_file() else None
    r = subprocess.run(["git", "show", "origin/queue:queue/cards/%s.json" % cid], cwd=clone, capture_output=True, text=True)
    return json.loads(r.stdout) if r.returncode == 0 else None


def verified_by(rec):
    """(main's M94) how the queue's record says the card was VERIFIED: "verdicts", the runner's move on two ACCEPTs;
    "settlement", the round's move on main's settlement of its SPLIT (the entry before it the runner's SPLIT on two
    verdicts that differ, the entry itself by a settler, naming the file and the commit of its entry); None otherwise"""
    h = rec.get("history") if isinstance(rec, dict) else None
    if not isinstance(h, list) or not h or not all(isinstance(e, dict) for e in h):
        return None
    last = h[-1]
    note = last.get("note") if isinstance(last.get("note"), str) else ""
    if last.get("status") != "VERIFIED":
        return None
    if last.get("by") == "runner" and "ACCEPT and ACCEPT" in note:
        return "verdicts"
    split = h[-2] if len(h) > 1 else {}
    pair = PAIR.match(split.get("note", "") if isinstance(split.get("note"), str) else "")
    if (last.get("by") in ("main", "author", "auditor") and SETTLED.match(note) and split.get("status") == "SPLIT"
            and split.get("by") == "runner" and pair and pair.group(1) != pair.group(2)):
        return "settlement"
    return None


def card_problems(rec, cid, changelog):
    if rec is None:
        return ["the queue holds no card %s" % cid]
    bad = []
    if rec.get("status") != "VERIFIED":
        bad.append("the card is %s, not VERIFIED: only two banking ACCEPTs, or a split settled VERIFIED, bank a card"
                   % rec.get("status"))
    elif not isinstance(rec.get("history"), list) or not rec["history"]:       # Review 90: no history is refused
        bad.append("the card's record has no history")
    elif verified_by(rec) is None:
        # CHANGED 2026-11-29 (main's M94): a split settled VERIFIED in queue/SETTLEMENTS.json is the second path
        bad.append("the card's VERIFIED is not the runner's move on two ACCEPTs, nor the round's on a settlement of its "
                   "SPLIT in queue/SETTLEMENTS.json")
    if "queue card %s)" % cid in changelog:
        bad.append("the card %s is landed already (the CHANGELOG names it)" % cid)
    return bad


def _show(cwd, spec):
    r = subprocess.run(["git", "show", spec], cwd=cwd, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def derived_problems(clone, rec, cid, queue_dir=None):
    """M72 point 1: the problems of a VERIFIED derived on the clone from the sealed verdicts; [] when it holds"""
    return derive(clone, rec, cid, queue_dir)[0]


def _opened(clone, cid, s):
    """(main's M94) one opened verdict, as the chain of evidence names it"""
    p = BK.paths(cid)
    commit, blob = BK._at(clone, "origin/" + s["branch"], p["verdict"])
    _sc, seal_blob = BK._at(clone, "origin/" + s["branch"], p["seal"])
    raw = subprocess.run(["git", "cat-file", "blob", blob], cwd=clone, capture_output=True).stdout if blob else b""
    seal = subprocess.run(["git", "cat-file", "blob", seal_blob], cwd=clone, capture_output=True,
                          text=True).stdout.strip() if seal_blob else None
    try:
        v = json.loads(raw.decode("utf-8"))
    except ValueError:
        v = {}
    return {"code": s["code"], "branch": s["branch"], "file": p["verdict"], "commit": commit, "seal": seal,
            "verdict": v.get("verdict"), "reason": v.get("reason")}


def settlement_problems(clone, rec, cid):
    """(main's M94) (problems, the settlement as the chain names it): the settlement derived again on the clone, as the
    round reads it, and held against the record's entry"""
    last = rec["history"][-1]
    named = SETTLED.match(last["note"]).group(1)
    settled, _bad = IN.read_settlements(pathlib.Path(clone, IN.SETTLEMENTS_REL))
    s = settled.get(cid)
    if s is None:
        return ["%s on main holds no settlement of %s that moves it" % (IN.SETTLEMENTS_REL, cid)], None
    bad = []
    if s["outcome"] != "VERIFIED":
        bad.append("%s on main settles %s %s, not VERIFIED" % (IN.SETTLEMENTS_REL, cid, s["outcome"]))
    bad += IN.settle_problems(rec, cid, s)
    if s["by"] != last["by"]:
        bad.append("the record's settler is %s, the file's %s" % (last["by"], s["by"]))
    full = lambda c: subprocess.run(["git", "rev-parse", "--verify", "-q", c + "^{commit}"], cwd=clone,
                                    capture_output=True, text=True).stdout.strip()
    added = full(IN._entry_commit(clone, IN.SETTLEMENTS_REL, cid, s))     # the commit on main that added the entry
    if full(named) != added:
        bad.append("the record's entry names %s, but the settlement of %s was added at %s" % (named, cid, added[:9]))
    elif last["note"] != ("settled in %s at %s: %s" % (IN.SETTLEMENTS_REL, named, s["why"]))[:2000]:
        bad.append("the record's entry does not give the settlement's reason as the file does")
    return bad, {"file": IN.SETTLEMENTS_REL, "commit": added or None, "by": s["by"], "outcome": s["outcome"],
                 "why": s["why"]}


def _queue_cards(clone, queue_dir=None):
    """(main's M100) {id: record} of the queue, from a queue folder given or the queue's branch as the clone fetched it"""
    out = {}
    if queue_dir:
        for f in sorted(pathlib.Path(queue_dir, "cards").glob("Q*.json")):
            try:
                out[f.stem] = json.loads(f.read_text(encoding="utf-8"))
            except ValueError:
                continue
        return out
    names = subprocess.run(["git", "ls-tree", "--name-only", "origin/queue:queue/cards"], cwd=clone, capture_output=True,
                           text=True).stdout.split()
    for n in names:
        try:
            out[n[:-5]] = json.loads(_show(clone, "origin/queue:queue/cards/%s" % n) or "")
        except ValueError:
            continue
    return out


def derive(clone, rec, cid, queue_dir=None):
    """(problems, the arc's chain of evidence): M72 point 1, the VERIFIED derived on the clone from the sealed verdicts;
    main's M94, or from the sealed verdicts' SPLIT and main's settlement of it"""
    seats = BK.seats(pathlib.Path(clone, "queue", "BANKING_SEATS.json"))
    if not seats:
        return ["queue/BANKING_SEATS.json on main names no two banking seats"], None
    # ADDED 2026-11-29 (main's M100 point 2): a card routed to a substitute banking seat is derived with that seat, as the
    # round banked it; a route the round would refuse is refused here too
    # CHANGED 2026-12-02 (main's M114): a route an abstention made, kept in the card's history, is read as the round reads
    # it, main's own winning. The line read only main's file:
    #     route = BK.read_routes(pathlib.Path(clone, BK.ROUTES_REL))[0].get(cid)
    all_cards = _queue_cards(clone, queue_dir)
    route = BK.card_routes(BK.read_routes(pathlib.Path(clone, BK.ROUTES_REL))[0], {cid: rec},
                           BK.named_in_routes(pathlib.Path(clone, BK.ROUTES_REL))).get(cid)
    # CHANGED 2026-12-23 (main's M133): the sighting log is read before the route, which is read against it; the route's
    # check stood here
    if queue_dir:
        f = pathlib.Path(queue_dir, "SIGHTINGS.jsonl")
        log = f.read_text(encoding="utf-8") if f.is_file() else None
        c = pathlib.Path(queue_dir, "checks", "%s.json" % cid)
        check = c.read_text(encoding="utf-8") if c.is_file() else None
    else:
        log = _show(clone, "origin/queue:queue/SIGHTINGS.jsonl")
        check = _show(clone, "origin/queue:queue/checks/%s.json" % cid)
    if log is None:
        return ["the queue's sighting log cannot be read"], None
    entries, bad = BK.CU.read_log(log)
    if bad:
        return ["the queue's sighting log does not hold its form"], None
    if route:
        text0 = _show(clone, "%s:%s" % (rec["commit"], rec["card_path"])) or ""
        why = BK.route_problems(rec, route, text0, all_cards, seats, entries)
        if why:
            return ["its route in %s does not stand: %s" % (BK.ROUTES_REL, "; ".join(why))], None
        seats = BK.seats_for(seats, route)
    text = _show(clone, "%s:%s" % (rec["commit"], rec["card_path"]))
    if text is None:
        return ["the card cannot be read at its commit on the clone"], None
    seal_at = {}
    for v, s in seats.items():
        _c, b = BK._at(clone, "origin/" + s["branch"], BK.paths(cid)["seal"])
        e = BK.CU.first_sighting(entries, s["branch"], BK.paths(cid)["seal"], b) if b else None
        seal_at[v] = e["at"] if e else None
    got = {v: BK.check_verdict(clone, cid, rec, text, s, entries, seal_at["V2" if v == "V1" else "V1"], run=False)
           for v, s in sorted(seats.items())}
    bad = ["%s's verdict, derived again: %s" % (v, "; ".join(g["reasons"])) for v, g in sorted(got.items()) if not g["ok"]]
    if bad:
        return bad, None
    try:
        peer = (json.loads(check) if check else {}).get("peer") or {}
    except ValueError:
        peer = {}
    status, note = BK.outcome(rec, got["V1"]["verdict"], got["V2"]["verdict"], peer.get("other_family"), seats)
    path = verified_by(rec)
    chain = {"card": cid, "seat_code": rec["seat_code"], "branch": rec["branch"], "card_path": rec["card_path"],
             "card_commit": rec["commit"], "verdicts": {v: _opened(clone, cid, s) for v, s in sorted(seats.items())},
             "banked_by": "two banking ACCEPTs" if path == "verdicts" else "a SPLIT settled VERIFIED", "settlement": None}
    if path == "settlement":                      # main's M94: the verdicts split, and main's settlement banks the card
        if status != "SPLIT":
            return ["the verdicts, derived again, give %s, not the SPLIT a settlement settles: %s" % (status, note)], None
        bad, chain["settlement"] = settlement_problems(clone, rec, cid)
        return (["the settlement, derived again: " + "; ".join(bad)], None) if bad else ([], chain)
    if status != "VERIFIED":
        return ["the verdicts, derived again, give %s, not VERIFIED: %s" % (status, note)], None
    return [], chain


def write_record(clone, meta, arc, chain):
    """(main's M94) the arc's chain of evidence, written by the tool alone; returns its path, relative to the clone"""
    rel = "frontier/B%d_%s/%s" % (arc, meta["slug"], RECORD)
    pathlib.Path(clone, rel).write_text(json.dumps(chain, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return rel


def seat_name(clone, branch):
    """the seat as the harvest ledger's Pins table names it (main's M72 point 2), or its branch when no row names it"""
    for key, ref in D.branches(root=clone):
        if key != "main" and ref == "origin/" + branch:
            return key
    return branch


def numbers(clone):
    """(the arc's number, the harvest row's number), taken at landing: one more than the highest of each on the clone"""
    clone = pathlib.Path(clone)
    arcs = [int(m.group(1)) for p in (clone / "frontier").iterdir() if p.is_dir() for m in [ARC_DIR.match(p.name)] if m] \
        if (clone / "frontier").is_dir() else []
    for v in clone.glob("frontier/*/arc_verdict.json"):
        try:
            m = re.fullmatch(r"B(\d+)", str(json.loads(v.read_text(encoding="utf-8")).get("id", "")))
        except (ValueError, AttributeError):
            m = None
        if m:
            arcs.append(int(m.group(1)))
    ledger = clone / "docs" / "HARVEST_LEDGER.md"
    rows = [int(m.group(1)) for l in ledger.read_text(encoding="utf-8").splitlines() for m in [ROW_LINE.match(l)] if m] \
        if ledger.is_file() else []
    return max(arcs, default=0) + 1, max(rows, default=0) + 1


def _fill(text, subs):
    return PLACEHOLDER.sub(lambda m: subs[m.group(1)], text)


def write_landing(clone, d, meta, rec, arc, row, at):
    """the writes of step 5; returns the paths written, relative to the clone"""
    clone, d = pathlib.Path(clone), pathlib.Path(d)
    tag = "B%d" % arc
    subs = {"ARC": tag, "ROW": str(row), "CARD": meta["card"]}
    arc_dir = "frontier/%s_%s" % (tag, meta["slug"])
    if (clone / arc_dir).exists():
        raise Refused("%s exists on the clone" % arc_dir)
    written = []
    if (d / "arc" / RECORD).exists():                # main's M94: the chain of evidence is the tool's write alone
        raise Refused("the prepared arc holds %s, which the tool writes itself" % RECORD)
    for f in sorted(p for p in (d / "arc").rglob("*") if p.is_file()):
        rel = "%s/%s" % (arc_dir, f.relative_to(d / "arc").as_posix())
        (clone / rel).parent.mkdir(parents=True, exist_ok=True)
        (clone / rel).write_text(_fill(f.read_text(encoding="utf-8"), subs), encoding="utf-8")
        written.append(rel)
    try:
        verdict = json.loads((clone / arc_dir / "arc_verdict.json").read_text(encoding="utf-8"))
    except ValueError:
        raise Refused("the arc's arc_verdict.json is not JSON")
    if not isinstance(verdict, dict) or verdict.get("id") != tag:
        raise Refused("the arc's arc_verdict.json does not name its id as {ARC}, which the tool fills (%s)" % tag)
    lock = "tests/test_b%d_%s.py" % (arc, meta["slug"])
    if (clone / lock).exists():
        raise Refused("%s exists on the clone" % lock)
    (clone / lock).parent.mkdir(parents=True, exist_ok=True)
    (clone / lock).write_text(_fill((d / "lock.py").read_text(encoding="utf-8"), subs), encoding="utf-8")
    written.append(lock)
    cl = clone / "CHANGELOG.md"
    text = cl.read_text(encoding="utf-8")
    head = "# Changelog\n\n"
    if not text.startswith(head):
        raise Refused("CHANGELOG.md does not open with its title")
    entry = "## %s (%s; queue card %s) (%s)\n\n%s\n\n" % (_fill(meta["title"], subs), tag, meta["card"], at,
                                                          _fill((d / "changelog.md").read_text(encoding="utf-8"), subs).strip())
    cl.write_text(head + entry + text[len(head):], encoding="utf-8")
    pl = clone / "PROGRESS_LOG.md"
    body = _fill((d / "progress.md").read_text(encoding="utf-8"), subs).strip()
    pl.write_text(pl.read_text(encoding="utf-8").rstrip("\n") + "\n\n## %s — %s (%s)\n\n%s\n" % (
        at, _fill(meta["progress_title"], subs), tag, body), encoding="utf-8")
    hl = clone / "docs" / "HARVEST_LEDGER.md"
    lines = hl.read_text(encoding="utf-8").split("\n")
    last = max((i for i, l in enumerate(lines) if ROW_LINE.match(l)), default=None)
    if last is None:
        raise Refused("docs/HARVEST_LEDGER.md holds no row to follow")
    cell = lambda s: s.replace("|", "/").strip()
    title = cell(_fill(meta["title"], subs))
    head = (_show(clone, "%s:%s" % (rec["commit"], rec["card_path"])) or "").split("\n", 1)[0]
    head = head[len("# CLAIM CARD — "):] if head.startswith("# CLAIM CARD — ") else ""
    words = head.split()
    quote = '"%s"' % cell(" ".join(words[:25]) + (" ..." if len(words) > 25 else "")) if words else "—"
    # main's M72 point 2: the ledger's eight cells, | # | seat | item | headline | path @ commit | disposition | arc | date |
    how = "two banking ACCEPTs in the queue"
    if verified_by(rec) == "settlement":            # main's M94: the row says the split and who settled it, and where
        settled, split = rec["history"][-1], PAIR.match(rec["history"][-2]["note"])
        how = "a SPLIT of %s and %s in the queue, settled by %s in %s at %s" % (
            split.group(1), split.group(2), settled["by"], IN.SETTLEMENTS_REL, SETTLED.match(settled["note"]).group(1)[:9])
    lines.insert(last + 1, "| %d | %s (%s) | %s | %s | %s @ %s | **VERIFIED** (%s, card %s; "
                           "landed by the landing tool) | %s | %s |" % (
                               row, seat_name(clone, rec["branch"]), rec["seat_code"], title, quote, rec["card_path"],
                               rec["commit"][:9], how, meta["card"], tag, at))
    hl.write_text("\n".join(lines), encoding="utf-8")
    # main's M89: the LATEST line, at the head of docs/CAMPAIGN_STATUS.md's LATEST lines, as the log pair is written
    cs = clone / STATUS
    text = cs.read_text(encoding="utf-8") if cs.is_file() else None
    if text is None:
        raise Refused("%s is not on the clone" % STATUS)
    at_line = text.find("\n**LATEST (")
    if at_line < 0:
        raise Refused("%s holds no LATEST line to go before" % STATUS)
    line = _fill((d / "latest.md").read_text(encoding="utf-8"), subs).strip()
    cs.write_text(text[:at_line + 1] + line + "\n\n" + text[at_line + 1:], encoding="utf-8")
    written += ["CHANGELOG.md", "PROGRESS_LOG.md", "docs/HARVEST_LEDGER.md", STATUS]
    return written


def regenerate(clone):
    # CHANGED 2026-12-30 (M237, item 4): a view generator that crashed was not heard, and the landing went on with the
    # views as they were. The line as it stood ran each and read nothing back:
    #     subprocess.run([sys.executable, "-B", *parts], cwd=clone, capture_output=True, text=True)
    for cmd in REGENERATE:
        parts = shlex.split(cmd)
        if (pathlib.Path(clone) / parts[0]).is_file():
            r = subprocess.run([sys.executable, "-B", *parts], cwd=clone, capture_output=True, text=True)
            if r.returncode != 0:
                raise Refused("the views were not made: %s ended with exit %d: %s" % (
                    parts[0], r.returncode, (r.stderr.strip().splitlines() or ["no words"])[-1][:300]))


GATES_RUN = ("import importlib.util, json, sys\n"
             "spec = importlib.util.spec_from_file_location('gates_at_landing', 'scripts/gates/gates.py')\n"
             "g = importlib.util.module_from_spec(spec); sys.dont_write_bytecode = True; spec.loader.exec_module(g)\n"
             "red = []\n"
             "for name, fn in g.GATES.items():\n"
             "    try:\n"
             "        ok = bool(fn()[0])\n"
             "    except Exception:\n"
             "        ok = False\n"
             "    if not ok:\n"
             "        red.append(name)\n"
             "print(json.dumps(red))\n")


def red_gates(clone):
    r = subprocess.run([sys.executable, "-B", "-c", GATES_RUN], cwd=clone, capture_output=True, text=True)
    if r.returncode != 0:
        raise Refused("the gates did not run: %s" % (r.stderr.strip().splitlines() or ["?"])[-1][:300])
    return json.loads(r.stdout.strip().splitlines()[-1])


def suite_failures(clone, suite=SUITE):
    """the failing ids of the full suite, as `-rfE` prints them; refused when the suite did not run to its end"""
    r = subprocess.run(shlex.split(suite), cwd=clone, capture_output=True, text=True)
    lines = r.stdout.splitlines()
    if r.returncode not in (0, 1) or not any(re.search(r"\d+ (passed|failed)", l) for l in lines[-3:]):
        raise Refused("the suite did not run to its end (exit %d): %s" % (r.returncode, (lines or ["no output"])[-1][:300]))
    return sorted({BL.test_id(l) for l in lines if l.startswith(("FAILED ", "ERROR "))})


# ADDED 2026-11-28 (main's M87 C): a landing no longer freezes main. The suite takes hours; main moves meanwhile. When the
# checks hold, the landing looks at main again; if main moved, and none of the files it moved is one of the landing's own
# (its arc's folder, its lock), the landing is written again on main as it stands, with the same numbers, its own files
# compared byte for byte with those checked, and the gates (not the suite) are rerun on that commit. The log pair, the
# harvest ledger and the views are written again there, as a landing writes them (entries at their places, the row after
# the last row, the views regenerated), so main's own edits of them are kept, not merged by hand. A move of the
# landing's own files, or numbers taken meanwhile, refuses it: land again.
REWRITTEN = ("CHANGELOG.md", "PROGRESS_LOG.md", "docs/HARVEST_LEDGER.md", "docs/CAMPAIGN_STATUS.md")   # M89: its LATEST line
REBASES = 3


def suite_not_rerun(moved):
    """why the suite was not rerun on main as it stands, said truly of the files that every landing writes again (M237)"""
    shared = [p for p in moved if p in REWRITTEN]
    if not shared:
        return "no file that it writes moved"
    return "of the files that it writes, main moved %s, and it wrote them again on main's" % ", ".join(shared)


def onto_main_as_it_stands(clone, landing, meta, rec, arc, row, at, written, failures, rebases=REBASES, *, chain=None):
    """the report's lines: main has not moved; or the landing written again on main as it stands, the gates rerun"""
    out = []
    for _ in range(rebases + 1):
        base = _git(clone, "rev-parse", "HEAD~1").strip()
        _git(clone, "fetch", "-q", "origin", "main")
        now = _git(clone, "rev-parse", "FETCH_HEAD").strip()
        if now == base:
            return out or ["main has not moved since the clone was made (%s)" % base[:9]]
        if len(out) == rebases:
            raise Refused("main moved %d times while this landing was checked, last to %s: land again" % (rebases + 1, now[:9]))
        # ADDED 2026-11-29 (Review 90): main as it stands descends from the landing's base, or the landing is refused
        if subprocess.run(["git", "merge-base", "--is-ancestor", base, now], cwd=clone).returncode != 0:
            raise Refused("main as it stands (%s) does not descend from the landing's base %s: land again" % (now[:9], base[:9]))
        moved = sorted(p for p in _git(clone, "diff", "--name-only", base, now).split() if p)
        own = [p for p in written if p not in REWRITTEN]
        # CHANGED 2026-11-29 (Review 90, M88): the landing's own folder is the arc's, frontier/B<n>_<slug>/; it was taken
        # from the first file written, in sorted order, which may lie in a subfolder of it. The line as it stood:
        #     folder = own[0].rsplit("/", 1)[0] + "/" if own else None
        folder = "frontier/B%d_%s/" % (arc, meta["slug"])
        clash = [p for p in moved if p in own or p.startswith(folder)]
        if clash:
            raise Refused("main moved, from %s to %s, file(s) of this landing's own: %s; land again" % (
                base[:9], now[:9], ", ".join(clash[:5])))
        # CHANGED 2026-11-29 (Review 90): byte for byte, as bytes. The line as it stood read each through `_show`, as text
        checked = {p: subprocess.run(["git", "show", "HEAD:%s" % p], cwd=clone, capture_output=True).stdout for p in own}
        _git(clone, "checkout", "-q", "--detach", now)
        # ADDED 2026-11-29 (Review 91, reader B): main as it stands is checked as main was: the card not landed there, and a
        # settled card's settlement standing there as it did
        again_bad = [b for b in card_problems(rec, meta["card"], (pathlib.Path(clone) / "CHANGELOG.md").read_text(encoding="utf-8"))
                     if "landed already" in b]
        if chain is not None and chain.get("settlement") is not None:
            sb, s_now = settlement_problems(clone, rec, meta["card"])
            again_bad += sb or ([] if s_now == chain["settlement"] else ["its settlement on main changed"])
        if again_bad:
            raise Refused("main as it stands (%s): %s; land again" % (now[:9], "; ".join(again_bad)))
        if numbers(clone) != (arc, row):
            raise Refused("main as it stands (%s) takes arc B%d or harvest row %d; land again" % (now[:9], arc, row))
        again = write_landing(clone, landing, meta, rec, arc, row, at)
        if chain is not None:                        # main's M94: the chain of evidence, written again with the rest
            again.append(write_record(clone, meta, arc, chain))
        differ = [p for p in own if (pathlib.Path(clone) / p).read_bytes() != checked[p]]
        if again != written or differ:
            raise Refused("written again on %s, the landing's own files differ from those checked: %s" % (
                now[:9], ", ".join(differ) or "its writes"))
        _git(clone, "add", "--", *again)
        _git(clone, "commit", "-q", "-m", "%s\n\nLanded by scripts/queue/land.py: arc B%d, harvest row %d, queue card %s."
             % (_fill(meta["message"], {"ARC": "B%d" % arc, "ROW": str(row), "CARD": meta["card"]}), arc, row, meta["card"]))
        regenerate(clone)
        if _git(clone, "status", "--porcelain").strip():
            _git(clone, "add", "-A")
            _git(clone, "commit", "-q", "--amend", "--no-edit")
        red = red_gates(clone)
        new, _ = BL.compare(BL.load(clone), failures, red)
        if new:
            raise Refused("written again on main as it stands (%s), new against queue/KNOWN_FAILURES.json: %s" % (
                now[:9], "; ".join(new)))
        # CHANGED 2026-12-30 (M237, item 4): "only files outside its writes moved" was not so of the four that every
        # landing writes again (REWRITTEN): main may have moved them too. The report now names those apart.
        out.append("main moved from %s to %s while the landing was checked (%d file(s), none of the landing's own: %s); "
                   "the landing is written again on main as it stands, %s, its log pair, harvest row and views made there; "
                   "the gates rerun on it: %d red (%s); the suite was not rerun: %s"
                   % (base[:9], now[:9], len(moved), ", ".join(moved[:6]) + (" ..." if len(moved) > 6 else ""),
                      _git(clone, "rev-parse", "HEAD").strip()[:9], len(red), ", ".join(red) or "none",
                      suite_not_rerun(moved)))
    return out


def land(landing, source=None, work=None, queue_dir=None, at=None, suite=SUITE, lock=None):
    """one landing: (exit status, report lines, the clone's path or None)"""
    at = at or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    lock = pathlib.Path(lock) if lock else default_lock()
    if take_lock(lock) is None:
        return 3, ["another landing holds the lock %s; nothing was done" % lock], None      # Review 91: 3, not 2
    report, clone = [], None
    try:
        meta, bad = read_landing(landing)
        if bad:
            raise Refused("; ".join(bad))
        source = source or _git(ROOT, "remote", "get-url", "origin").strip()
        work = pathlib.Path(work or tempfile.mkdtemp(prefix="landing_"))
        clone = work / "clone"
        _git(work, "clone", "-q", "--no-hardlinks", "--branch", "main", str(source), str(clone))
        _git(clone, "fetch", "-q", "origin", "queue:refs/remotes/origin/queue", check=False)
        rec = card_record(clone, meta["card"], queue_dir)
        bad = card_problems(rec, meta["card"], (clone / "CHANGELOG.md").read_text(encoding="utf-8"))
        if bad:
            raise Refused("; ".join(bad))
        bad, chain = derive(clone, rec, meta["card"], queue_dir)
        if bad:
            raise Refused("the VERIFIED in the queue's record is not borne out by the sealed verdicts: " + "; ".join(bad))
        # ADDED 2026-11-29 (Review 91, reader B): the harvest row gives the record's SPLIT words; they are held to the
        # verdicts derived again, which the row never was
        if chain["settlement"] is not None:
            said = PAIR.match(rec["history"][-2]["note"]).groups()
            derived = (chain["verdicts"]["V1"]["verdict"], chain["verdicts"]["V2"]["verdict"])
            if sorted(said) != sorted(derived):
                raise Refused("the record's SPLIT reads %s and %s, and the verdicts derived again are %s and %s"
                              % (said + derived))
        if chain["settlement"] is None:
            report.append("the VERIFIED derived again from both sealed verdicts (their reruns are the runner's)")
        else:                                       # main's M94
            report.append("the VERIFIED derived again: both sealed verdicts hold and split (%s and %s), and %s's "
                          "settlement in %s at %s makes it VERIFIED" % (
                              chain["verdicts"]["V1"]["verdict"], chain["verdicts"]["V2"]["verdict"],
                              chain["settlement"]["by"], IN.SETTLEMENTS_REL, (chain["settlement"]["commit"] or "")[:9]))
        arc, row = numbers(clone)
        report.append("the numbers taken at landing: arc B%d, harvest row %d" % (arc, row))
        written = write_landing(clone, landing, meta, rec, arc, row, at)
        written.append(write_record(clone, meta, arc, chain))       # main's M94: the arc's chain of evidence
        _git(clone, "add", "--", *written)
        _git(clone, "commit", "-q", "-m", "%s\n\nLanded by scripts/queue/land.py: arc B%d, harvest row %d, queue card %s."
             % (_fill(meta["message"], {"ARC": "B%d" % arc, "ROW": str(row), "CARD": meta["card"]}), arc, row, meta["card"]))
        regenerate(clone)
        if _git(clone, "status", "--porcelain").strip():
            _git(clone, "add", "-A")
            _git(clone, "commit", "-q", "--amend", "--no-edit")
        report.append("the commit %s on the fresh clone, with the views regenerated" % _git(clone, "rev-parse", "HEAD").strip()[:9])
        red = red_gates(clone)
        failures = suite_failures(clone, suite)
        new, gone = BL.compare(BL.load(clone), failures, red)
        report.append("the gates: %d red (%s); the suite: %d failing" % (len(red), ", ".join(red) or "none", len(failures)))
        for g in gone:
            report.append("on the known-failures list and passing now, to take off: %s" % g)
        if new:
            raise Refused("new against queue/KNOWN_FAILURES.json: %s" % "; ".join(new))
        report += onto_main_as_it_stands(clone, landing, meta, rec, arc, row, at, written, failures, chain=chain)
        report.append("ready: nothing is pushed. To land it: git -C %s push origin HEAD:main" % clone)
        return 0, report, clone
    except Refused as e:
        report.append("REFUSED: %s" % e)
        if clone and clone.exists():
            report.append("the clone is left to be read, nothing pushed: %s" % clone)
        return 1, report, clone
    finally:
        try:
            lock.unlink()
        except FileNotFoundError:
            pass


def main(argv):
    # CHANGED 2026-11-29 (Review 90): a flag given last, with no value, is read as not given; it was an IndexError
    # CHANGED 2026-12-24 (Review 99, R99-7): a value that is another flag is no value, as intake.py has it since Review 91
    arg = lambda k: argv[argv.index(k) + 1] if k in argv and argv.index(k) + 1 < len(argv) \
        and not argv[argv.index(k) + 1].startswith("--") else None
    missing = [k for k in ['--at', '--landing', '--lock', '--queue-dir', '--source', '--suite', '--work'] if k in argv and arg(k) is None]   # Review 90: a flag given last, with no value
    if missing:
        print("refused: %s needs a value" % ", ".join(missing), file=sys.stderr)
        return 2
    if not arg("--landing"):
        print(__doc__)
        return 2                                  # Review 91, reader B: a usage error, not a refusal
    status, report, _ = land(arg("--landing"), source=arg("--source"), work=arg("--work"), queue_dir=arg("--queue-dir"),
                             at=arg("--at"), suite=arg("--suite") or SUITE, lock=arg("--lock"))
    print("\n".join(report))
    # CHANGED 2026-12-30 (M237, item 4): a clone that failed is no tree to count in; the line as it stood:
    #     print(landings_since_anchor(_ or ROOT))
    print(landings_since_anchor(_ if _ and pathlib.Path(_).is_dir() else ROOT))
    return status


def landings_since_anchor(tree):
    """main's wish of 2026-12-28 (M213): the landings since the last review's anchor, counted as the review gates count them, in the tree landed in"""
    code = ("import sys; sys.path.insert(0, 'scripts/gates'); import gates as g; n, _ = g.review_status(); "
            "print(n, g.REVIEW_OPEN, g.REVIEW_HARD)")
    # CHANGED 2026-12-30 (M237, item 4): a count that took too long, or a tree that is not there, ended in a traceback
    # after the landing had been reported
    try:
        r = subprocess.run([sys.executable, "-c", code], cwd=str(tree), capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return "landings since the last review's anchor: not counted here (the count took more than 120 seconds)"
    except OSError as e:
        return "landings since the last review's anchor: not counted here (%s)" % e
    try:
        n, opens, fires = r.stdout.split()
    except ValueError:
        return "landings since the last review's anchor: not counted here (%s)" % (r.stderr.strip().splitlines() or ["no answer"])[-1]
    if n == "None":
        return "landings since the last review's anchor: no anchor yet"
    return "landings since the last review's anchor: %s (a review is opened by %s, and fires at %s)" % (n, opens, fires)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
