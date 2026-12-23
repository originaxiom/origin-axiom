#!/usr/bin/env python3
"""The intake runner: one round of the intake (the framework's thin path, patch T7, with T7b; draft 1 § 9; main's M54,
M62, M64 and M65; P-885).

One round, in this order, for every claim card the queue's branch has not finished with:

  1. discovery (T3, T7b): every card version not yet in the queue is filed FILED by the runner, its seat code tied to its
     branch by queue/SEAT_CODES.json; the runner sights the card and its decisive script (T4) at the same moment;
  2. the form (T2): a card whose form fails is RETURNED_AT_INTAKE, with the form's reasons; so is a refile the card does
     not declare. A card that a later card refiles is not taken further;
  3. custody (T4): a card whose branch was rewritten past its commit, or whose script is not the one it hashes, is
     RETURNED_AT_INTAKE;
  4. the record check (T6), attached under queue/checks/: a premise arc RETRACTED or superseded returns the card; a
     premise card not VERIFIED, or a premise arc whose own card is not (D6), keeps it FILED, waiting [CHANGED 2026-11-29,
     main's M90: while that premise is not final; one that ended other than VERIFIED returns it at intake]; the firewall's words
     (A3) are a flag to the author, listed in the round's report;
  5. the rerun (T5, rebuilt by T7b): REPRODUCED, with `deciding` set from the record check; RETURNED_AT_INTAKE with its
     reasons; or HEAVY, when the card stays FILED, marked heavy, for the author's machine. A heavy card's rerun is the
     author's (main's M83): `rerun.py --heavy-result Q<nnnn>` writes queue/heavy/<card id>.json on the author's machine,
     main lands it, and the round checks it against the card (its sealed commit, script hash and stated decisive lines)
     and moves the card to REPRODUCED, or RETURNED_AT_INTAKE with the reasons; each round says which heavy cards still
     wait for the author's machine;
  6. the peer note (T8): a card OFFERED to a peer moves to PEERED once the peer's note, on its own branch, holds the
     runner's check (scripts/queue/peer_note.py), the peer's script rerun in the same sandbox; a note that does not is
     reported and the card stays OFFERED. The offer is main's, in queue/OFFERS.json on main (main's M79): a REPRODUCED
     card whose offer holds moves to OFFERED, by the runner, its note naming the peer's code and branch; an offer to the
     card's own seat or its own family is refused and reported; a card with no offer stays REPRODUCED, and the report
     says so. Only the offered peer's note is taken; another seat's is refused. [CHANGED 2026-11-29 (Review 90; M87 A,
     M91): a REPRODUCED card the file does not offer, the round offers it itself by the offers tool's rule; and a card the
     file offers to another peer, whose peer has sighted no note, is offered again (a re-offer), its time starting again];
  7. the end of the peer stage (T9): after the peer's note, or 72 hours after the last offer with no note that holds, a card
     that decides something goes to AT_BANKING, and a card that decides nothing ends at NOT_BANKED;
  8. banking (T9): the cards AT_BANKING, in queue order (M64 item 13), are checked against the two banking seats'
     sealed verdicts (scripts/queue/banking.py); two verdicts that hold decide the card, as banking.outcome has it.

A later round's peer or banking check is added to the card's check file under queue/checks/, beside its record check.

THE SANDBOX (T7b; main's M62 and M68). Seat code runs as the unprivileged user nobody in a network and a mount namespace,
with its own temporary directories (scripts/queue/rerun.py). Where no such wrap can be made the round goes on, and no seat
code runs: every rerun is HEAVY. `--allow-static-guard` runs seat code without the wrap, on the author's machine and by the
author's choice; the workflow never passes it.

THE QUEUE'S FOLDER (T7b; main's M62). The round reads the folder once, at the start, and holds what it decides in memory.
It writes only after every rerun, and writes nothing if the folder changed while it ran. It closes what it wrote with a
manifest, `.round_manifest.json`, and the record job refuses a file the round did not write (`--check-manifest`).

The queue as the round leaves it must hold its schema (T1, T1b, T7b) and the log its form (T4), or nothing is written.

    python3 scripts/queue/intake.py --queue-dir DIR                   # a round, printed; writes nothing
    python3 scripts/queue/intake.py --queue-dir DIR --write           # and writes the queue's files under DIR
      [--max-cards N] [--limit SECONDS] [--at TIME] [--allow-static-guard]
    python3 scripts/queue/intake.py --check-manifest DIR              # the record job's check of a round's queue
DIR holds `cards/`, `checks/` and `SIGHTINGS.jsonl`: the `queue/` folder of the queue's branch. Run `git fetch --all`
first. Exit 0 when the round ran, 1 when it refused to write or a manifest does not hold."""
import datetime
import hashlib
import importlib.util
import json
import re
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


QS = _load("queue_schema_for_intake", HERE / "queue_schema.py")
CF = _load("card_form_for_intake", HERE / "card_form.py")
D = _load("discover_for_intake", HERE / "discover.py")
CU = _load("custody_for_intake", HERE / "custody.py")
RC = _load("record_check_for_intake", HERE / "record_check.py")
RR = _load("rerun_for_intake", HERE / "rerun.py")
PN = _load("peer_note_for_intake", HERE / "peer_note.py")
BK = _load("banking_for_intake", HERE / "banking.py")
EF = _load("effects_for_intake", HERE / "effects.py")        # main's M103 point 1: the count by effect field
PEER_HOURS = 72                    # § 9: an offer with no note that holds goes to banking after 72 hours, marked so
OFFERS = ROOT / "queue" / "OFFERS.json"       # main's offers to peers (main's M79)
# CHANGED 2026-11-28 (main's M87 A): an offer the round made by the offers tool's rule is read the same way. The pattern as
# it stood: r"offered to (\S+) on (\S+) \(queue/OFFERS\.json\)"
BY_THE_RULE = "the runner, by the offers tool's rule"
OFFERED_TO = re.compile(r"offered to (\S+) on (\S+) \((?:queue/OFFERS\.json|%s)\)" % re.escape(BY_THE_RULE))
# ADDED 2026-12-02 (main's M113): an offer taken from queue/OFFERS.json, as a card's history records it
FROM_FILE = re.compile(r"offered to (\S+) on (\S+) \(queue/OFFERS\.json\)")
OUT_OF_ROTATION = "is not in queue/OFFERS.json's peers (taken out of the rotation)"
MAX_CARDS = 3                      # cards rerun in one round, so that a round stays inside the job's time


def _now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _move(rec, status, note, at):
    rec["history"].append({"at": at, "status": status, "by": "runner", "note": note[:2000]})
    rec["status"] = status


def _card_text(root, rec):
    r = subprocess.run(["git", "show", "%s:%s" % (rec["commit"], rec["card_path"])], cwd=root, capture_output=True,
                       text=True)
    return r.stdout if r.returncode == 0 else None


# ADDED 2026-11-30 (main's M101): each card's text, as it stands at the card's sealed commit, is copied by the runner to
# the queue's branch, so that a banking seat reads the claim card there and never fetches a producer's branch (sm3, a
# cloud seat, could not: its session refused the fetch as access to another seat's work). The copy's SHA-256 stands in the
# card's record (claim_sha256); the copy is checked against the commit each round, as custody is.
CLAIMS = "claims"


def claim_path(cid):
    return "queue/%s/%s.md" % (CLAIMS, cid)


def claims_check(qdir, root, cards):
    """(the ids held this round, report lines): each card's text read at its sealed commit, its SHA-256 recorded; a copy
    that differs from it, or from the record's SHA-256, holds the card (it moves nothing this round) and is said, and is not
    rewritten. A missing copy is written by `write`, after the round"""
    held, lines = set(), []
    for cid, rec in sorted(cards.items()):
        text = _card_text(root, rec)
        if text is None:
            continue
        sha = hashlib.sha256(text.encode("utf-8")).hexdigest()
        f = pathlib.Path(qdir, CLAIMS, "%s.md" % cid)
        have = hashlib.sha256(f.read_bytes()).hexdigest() if f.is_file() else None
        if rec.get("claim_sha256") not in (None, sha):
            held.add(cid)
            lines.append("%s: its record's claim_sha256 is %s, and the card at its sealed commit hashes to %s: the card is "
                         "held this round" % (cid, rec["claim_sha256"][:16], sha[:16]))
        elif have is not None and have != sha:
            held.add(cid)
            lines.append("%s: its copy %s differs from the card at its sealed commit (copy %s, card %s): the card is held "
                         "this round, and the copy is not rewritten" % (cid, claim_path(cid), have[:16], sha[:16]))
        else:
            rec["claim_sha256"] = sha
    return held, lines


def read_queue_dir(qdir):
    qdir = pathlib.Path(qdir)
    cards = D.read_queue(qdir / "cards")
    log = (qdir / "SIGHTINGS.jsonl").read_text(encoding="utf-8") if (qdir / "SIGHTINGS.jsonl").is_file() else ""
    return cards, log


def read_checks(qdir):
    """{id: the check attached to the card} as the queue's folder holds them, read once at the start of a round"""
    out = {}
    for f in sorted(pathlib.Path(qdir, "checks").glob("Q*.json")):
        try:
            out[f.stem] = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            pass
    return out


def snapshot(qdir):
    """{relative path: sha256} of every file under the queue's folder"""
    qdir = pathlib.Path(qdir)
    if not qdir.is_dir():
        return {}
    return {str(f.relative_to(qdir)): hashlib.sha256(f.read_bytes()).hexdigest()
            for f in sorted(qdir.rglob("*")) if f.is_file()}


def _later(a, hours):
    """the time `hours` after `a`, in the queue's form"""
    f = "%Y-%m-%dT%H:%M:%SZ"
    return (datetime.datetime.strptime(a, f) + datetime.timedelta(hours=hours)).strftime(f)


def _hours(a, b):
    f = "%Y-%m-%dT%H:%M:%SZ"
    return (datetime.datetime.strptime(b, f) - datetime.datetime.strptime(a, f)).total_seconds() / 3600


# ADDED 2026-11-28 (main's M87 B): a SPLIT card is settled by a commit on main, never by a hand on the queue's branch. Main
# writes the settlement in queue/SETTLEMENTS.json; the round reads it, checks it against the card and the queue's rule of
# who settles (main on a seat's card; the auditor or the author on main's own), and makes the move, its entry naming the
# settler, the file and its commit. Who reads the sealed verdicts to settle is the author's question; this is the path only.
SETTLEMENTS = ROOT / "queue" / "SETTLEMENTS.json"
SETTLEMENTS_REL = "queue/SETTLEMENTS.json"
SETTLE_KEYS = ("branch", "by", "card", "outcome", "path", "why")


def read_settlements(path=SETTLEMENTS):
    """({card id: entry}, problems): main's queue/SETTLEMENTS.json. Its form:
    {"note": ..., "settlements": [{"card": <id>, "branch": <the card's branch>, "path": <the card's path>,
                                   "outcome": VERIFIED | RETURNED | REFUSED, "by": main | author | auditor, "why": <text>}]}"""
    try:
        d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except OSError:
        return {}, []
    except ValueError:
        return {}, ["%s is not JSON" % SETTLEMENTS_REL]
    out, bad, twice = {}, [], set()
    # ADDED 2026-11-29 (Review 91, reader A; main's M98): a card named by two entries moves by neither, whether or not the
    # first holds its form; only valid entries were counted, so a card whose first entry was invalid moved by its second
    entries = d.get("settlements", []) if isinstance(d, dict) else []
    named = [s.get("card") for s in entries if isinstance(s, dict) and isinstance(s.get("card"), str)]
    twice |= {c for c in named if named.count(c) > 1}
    for i, s in enumerate(entries, 1):
        if not isinstance(s, dict) or tuple(sorted(s)) != SETTLE_KEYS:
            bad.append("settlement %d holds exactly %s" % (i, ", ".join(SETTLE_KEYS)))
            continue
        problems = []
        if not isinstance(s["card"], str) or not QS.ID.fullmatch(s["card"]):       # Review 90: a list crashed the check
            bad.append("settlement %d: its card %r is not a card's id" % (i, s["card"]))
            continue
        if s["outcome"] not in [m for m in QS.MOVES["SPLIT"] if m != "WITHDRAWN"]:
            problems.append("its outcome %r is not one a split may take" % (s["outcome"],))
        if s["by"] not in ("main", "author", "auditor"):
            problems.append("its settler %r is not main, the author or the auditor" % (s["by"],))
        if not isinstance(s["why"], str) or len(s["why"].strip()) < 12:
            problems.append("it says no reason")
        if s["card"] in out or s["card"] in twice:
            # CHANGED 2026-11-29 (Review 90, M88): a card settled twice moves by neither entry, as queue/README.md says;
            # it moved by its first. The line as it stood: problems.append("the card is settled twice")
            out.pop(s["card"], None)
            twice.add(s["card"])
            problems.append("%s is settled twice, so neither entry moves it" % s["card"])
        if problems:
            bad.append("settlement %d: %s" % (i, "; ".join(problems)))
            continue
        out[s["card"]] = dict(s)
    return out, bad


# ADDED 2026-12-02 (main's M117): the author's rule for a seat's split. RETURNED when the returning reason holds or cannot
# be shown wrong; VERIFIED only after main recomputes the disputed point. A SPLIT card of a seat's that queue/SETTLEMENTS.json
# names in no entry SPLIT_HOURS after the round that split it is moved RETURNED by the round, its history quoting the
# returning verdict's reason. Main's own cards stay with the author or the auditor.
SPLIT_HOURS = QS.SPLIT_HOURS        # CHANGED 2026-12-02 (main's M120): one number, the schema's. It read: SPLIT_HOURS = 6
BY_THE_RULE_SPLIT = "settled by the author's rule (main wrote no VERIFIED after a recomputation)"


def named_in_settlements(path=SETTLEMENTS):
    """the cards queue/SETTLEMENTS.json names in any entry, a refused or doubled one among them: main's file speaks for
    them, so the author's rule moves none of them"""
    try:
        d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return set()
    entries = d.get("settlements", []) if isinstance(d, dict) else []
    return {s.get("card") for s in entries if isinstance(s, dict) and isinstance(s.get("card"), str)}


def split_at(rec):
    """the time of the card's last move to SPLIT, or None"""
    at = [e["at"] for e in rec.get("history") or [] if e.get("status") == "SPLIT"]
    return at[-1] if at else None


def returning_reason(root, cid, the_seats):
    """(V1 or V2, its word, its reason) of the verdict that does not accept, read on its seat's branch: a RETURN before
    a REFUSE; or None when neither can be read"""
    found = []
    for v, s in sorted(the_seats.items()):
        commit, _ = BK._at(root, "origin/" + s["branch"], BK.paths(cid)["verdict"])
        r = subprocess.run(["git", "show", "%s:%s" % (commit, BK.paths(cid)["verdict"])], cwd=root, capture_output=True,
                           text=True) if commit else None
        try:
            d = json.loads(r.stdout) if r is not None and r.returncode == 0 else None
        except ValueError:
            d = None
        if isinstance(d, dict) and d.get("verdict") in ("RETURN", "REFUSE"):
            found.append(((0 if d["verdict"] == "RETURN" else 1), v, d["verdict"], " ".join(str(d.get("reason") or "").split())))
    return min(found)[1:] if found else None


def settle_problems(rec, cid, s):
    """why a settlement cannot move the SPLIT card: not the card's branch or path, or a settler the queue's rule does not
    allow for this card (the round reads settlements for SPLIT cards alone)"""
    bad = []
    if (s["branch"], s["path"]) != (rec["branch"], rec["card_path"]):
        bad.append("it names %s %s, but %s is %s %s" % (s["branch"], s["path"], cid, rec["branch"], rec["card_path"]))
    may = ("auditor", "author") if rec["seat_code"] == QS.MAIN_CODE else ("main",)
    if s["by"] not in may:
        bad.append("a split on %s card is settled by %s, not %s" % (
            "main's own" if rec["seat_code"] == QS.MAIN_CODE else "a seat's", " or ".join(may), s["by"]))
    return bad


def _entry_commit(root, rel, cid, entry):
    """(Review 90) the commit that added this card's settlement as it stands: the oldest commit of the file, along its
    history, whose settlement for the card is this one; the file's last commit if none is found"""
    r = subprocess.run(["git", "log", "--reverse", "--format=%h", "--", rel], cwd=root, capture_output=True, text=True)
    for c in r.stdout.split():
        s = subprocess.run(["git", "show", "%s:%s" % (c, rel)], cwd=root, capture_output=True, text=True)
        try:
            ss = [e for e in json.loads(s.stdout).get("settlements", []) if isinstance(e, dict) and e.get("card") == cid]
        except (ValueError, AttributeError):
            continue
        if ss and ss[-1] == entry:
            return c
    return _file_commit(root, rel)


def _file_commit(root, rel):
    r = subprocess.run(["git", "log", "-1", "--format=%h", "--", rel], cwd=root, capture_output=True, text=True)
    return r.stdout.strip() or "(no commit)"


# ADDED 2026-11-29 (main's M88, R90-1): a seat withdraws its own card. The schema's WITHDRAWN is the card's own seat's move
# alone, and the queue's branch is the runner's, so the seat writes its word on its own branch, the one the card was filed
# from: relays/claims/WITHDRAW_<card id>.json, {"card", "path", "why"}. A card of main's own is withdrawn by the file on
# main, which only main pushes to. The round reads the file at the branch's head and makes the move, its entry naming
# the card's own seat as the one who moved it, the file and its commit; a file on any other branch is not read.
WITHDRAW_KEYS = ("card", "path", "why")


def withdraw_path(cid):
    return "relays/claims/WITHDRAW_%s.json" % cid


def withdrawal(root, rec, cid):
    """(the seat's withdrawal of its card, read on the card's own branch, or None; its commit; problems)"""
    rel, ref = withdraw_path(cid), "origin/%s" % rec["branch"]
    r = subprocess.run(["git", "show", "%s:%s" % (ref, rel)], cwd=root, capture_output=True, text=True)
    if r.returncode != 0:
        return None, None, []
    c = subprocess.run(["git", "log", "-1", "--format=%h", ref, "--", rel], cwd=root, capture_output=True, text=True)
    try:
        w = json.loads(r.stdout)
    except ValueError:
        return None, c.stdout.strip(), ["%s on %s is not JSON" % (rel, rec["branch"])]
    bad = []
    if not isinstance(w, dict) or tuple(sorted(w)) != WITHDRAW_KEYS:
        return None, c.stdout.strip(), ["%s holds exactly %s" % (rel, ", ".join(WITHDRAW_KEYS))]
    if w["card"] != cid or w["path"] != rec["card_path"]:
        bad.append("it names %s %s, but %s is %s" % (w["card"], w["path"], cid, rec["card_path"]))
    if not isinstance(w["why"], str) or len(w["why"].strip()) < 12:
        bad.append("it says no reason")
    return (None if bad else w), c.stdout.strip(), bad


def read_offers(path=OFFERS):
    """({(the card's branch, its path): {"code", "branch"} of the peer}, problems): main's queue/OFFERS.json. Its form:
    {"note": ..., "offers": [{"branch": <the card's branch>, "path": <the card's path>,
                              "peer": {"code": <the peer's seat code>, "branch": <the peer's branch>}}]}
    [ADDED 2026-12-02 (main's M113): an offer may also name its card, "card": "Q0119"; it is then keyed (branch, path,
    card) and binds that card alone. Which card an offer keyed by branch and path binds is `file_offers`'s to say.]"""
    try:
        d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except OSError:
        return {}, []
    except ValueError:
        return {}, ["queue/OFFERS.json is not JSON"]
    offers, bad = {}, []
    for i, o in enumerate(d.get("offers", []) if isinstance(d, dict) else [], 1):
        peer = o.get("peer") if isinstance(o, dict) else None
        # CHANGED 2026-12-02 (main's M113): "card" is allowed. The test as it stood: sorted(o) != ["branch", "path", "peer"]
        if not isinstance(o, dict) or sorted(set(o) - {"card"}) != ["branch", "path", "peer"] or not isinstance(peer, dict) \
                or sorted(peer) != ["branch", "code"]:
            bad.append("offer %d holds exactly branch, path and peer {code, branch}, and may name its card" % i)
            continue
        problems = QS.code_problems(peer["code"], "the peer's code") + \
            ([] if QS.branch_ok(o["branch"]) else ["the card's branch is not a branch's name"]) + \
            ([] if QS.branch_ok(peer["branch"]) else ["the peer's branch is not a branch's name"])
        if not isinstance(o["path"], str) or not o["path"].startswith("relays/claims/"):
            problems.append("the card's path is not under relays/claims/")
        if "card" in o and not (isinstance(o["card"], str) and re.fullmatch(r"Q\d{4,}", o["card"])):
            problems.append("its card is not a card's id (Q and four digits or more)")
        key = (o["branch"], o["path"]) + ((o["card"],) if "card" in o else ())
        if key in offers:
            problems.append("the card is offered twice")
        if problems:
            bad.append("offer %d: %s" % (i, "; ".join(problems)))
            continue
        offers[key] = dict(peer)
    return offers, bad


def file_offers(offers, cards):
    """{card id: peer}: the card each offer of queue/OFFERS.json binds (main's M113). An offer naming its card binds that
    card. An offer keyed by branch and path binds one card: the first that took it from the file (the cards' histories say
    so; the first in time), or, while none has, the first card at that branch and path in queue order that is REPRODUCED
    or OFFERED, else the first that is FILED. Every other card at that path is the rotation's. A refile stands at its original's path, and an offer for
    the original bound it too (Q0171, Q0174 and Q0176 took main's old offers to fam2-v1-unset-01)"""
    took = {}
    for cid, rec in cards.items():
        for e in rec.get("history") or []:
            m = FROM_FILE.match(str(e.get("note") or "")) if e.get("status") == "OFFERED" else None
            if m:
                took.setdefault((rec["branch"], rec["card_path"], m.group(1)), []).append((str(e.get("at") or ""), cid))
    order = {cid: i for i, cid in enumerate(queue_order(cards))}
    waiting = {}
    for cid in queue_order(cards):
        rec = cards[cid]
        rank = {"REPRODUCED": 0, "OFFERED": 0, "FILED": 1}.get(rec.get("status"))
        if rank is not None:
            waiting.setdefault((rec["branch"], rec["card_path"]), []).append((rank, order[cid], cid))
    out = {}
    for cid in queue_order(cards):
        rec = cards[cid]
        at = (rec["branch"], rec["card_path"])
        if at + (cid,) in offers:
            out[cid] = offers[at + (cid,)]
            continue
        peer = offers.get(at)
        if peer is None:
            continue
        takers = sorted(took.get(at + (peer["code"],), []), key=lambda t: (t[0], order[t[1]]))
        first = takers[0][1] if takers else (min(waiting[at])[2] if waiting.get(at) else None)
        if first == cid:
            out[cid] = peer
    return out


def peers_order(path=OFFERS):
    """the peers' list of queue/OFFERS.json (main's choice of the seats that serve as peers), or None if it has none"""
    try:
        order = json.loads(pathlib.Path(path).read_text(encoding="utf-8")).get("peers")
    except (OSError, ValueError, AttributeError):
        return None
    return order if isinstance(order, list) else None


def offer_problems(rec, peer, codes):
    """why an offer cannot be made: the card's own seat, its own family, or a peer branch that is not the code's"""
    if peer["code"] == rec["seat_code"]:
        return ["it is offered to the card's own seat %s" % peer["code"]]
    if peer["code"].split("-")[0] == rec["seat_code"].split("-")[0]:
        return ["it is offered to the card's own family (%s)" % peer["code"].split("-")[0]]
    code, why = D.code_for(peer["branch"], codes, list(codes))
    if code != peer["code"]:
        return ["the peer's branch %s is %s in queue/SEAT_CODES.json, not %s" % (
            peer["branch"], code, peer["code"])] if code else [why]
    return []


def offered_to(rec):
    """(the peer's code, its branch) of the card's last offer made from queue/OFFERS.json, or None (an offer by hand)"""
    offers = [e for e in rec["history"] if e["status"] == "OFFERED"]
    m = OFFERED_TO.match(offers[-1]["note"]) if offers else None
    return (m.group(1), m.group(2)) if m else None


HEAVY_KEYS = ("at", "branch", "card", "commit", "control_exit", "decisive", "guard", "path", "reasons", "script", "status",
              "versions")
# ADDED 2026-11-29 (main's M95): the limit a heavy rerun ran under, in seconds. Optional, since the results landed before
# it (queue/heavy/Q0006.json, Q0036.json) do not hold it; when held, a whole number above 0
HEAVY_OPTIONAL = ("limit",)


def heavy_file(record_root, cid):
    """(the author's heavy result for a card as landed on main, or None; its path and the commit that landed it)"""
    rel = "%s/%s.json" % (RR.HEAVY_DIR, cid)
    f = pathlib.Path(record_root, rel)
    if not f.is_file():
        return None, rel
    r = subprocess.run(["git", "log", "-1", "--format=%h", "--", rel], cwd=record_root, capture_output=True, text=True)
    where = "%s at %s" % (rel, r.stdout.strip()) if r.returncode == 0 and r.stdout.strip() else rel
    try:
        return json.loads(f.read_text(encoding="utf-8")), where
    except ValueError:
        return {}, where


def heavy_problems(rec, got, card_text):
    """main's M83: the author's heavy result checked against the card, [] when it holds: the card's id, branch, path and
    sealed commit; the decisive script's path and hash as the card states them; the decisive lines' count and hash as
    the card states them; a run that reproduced, its control exiting 1"""
    if not isinstance(got, dict) or sorted(k for k in got if k not in HEAVY_OPTIONAL) != sorted(HEAVY_KEYS):
        return ["the result file holds exactly %s (and %s, if given)" % (", ".join(HEAVY_KEYS), ", ".join(HEAVY_OPTIONAL))]
    bad = []
    if "limit" in got and (type(got["limit"]) is not int or got["limit"] <= 0):      # main's M95; true is not 1
        bad.append("its limit %r is not a whole number of seconds above 0" % (got["limit"],))
    for key, want in (("card", rec["id"]), ("branch", rec["branch"]), ("path", rec["card_path"]), ("commit", rec["commit"])):
        if got[key] != want:
            bad.append("its %s is %r, the card's is %r" % (key, got[key], want))
    _t, f, _ = CF.read(card_text or "")
    m = CF.SCRIPT.match(f.get("decisive script", ""))
    d = CF.DECISIVE.fullmatch(f.get("decisive lines", ""))
    if not m or not d:
        return bad + ["the card's decisive script or lines are not in form"]
    want_script = {"path": m.group(1), "sha256": CF.HEX16.search(f["decisive script"]).group(1)}
    if got["script"] != want_script:
        bad.append("its script %s is not the card's %s" % (got["script"], want_script))
    # CHANGED 2026-11-29 (Review 91, reader A): a count of true is not 1 (bool is an int in Python)
    if not isinstance(got["decisive"], dict) or type(got["decisive"].get("lines")) is not int or \
            (got["decisive"].get("lines"), got["decisive"].get("sha256")) != \
            (int(d.group(1)), d.group(2)):
        bad.append("its decisive lines %s are not the card's %s lines with hash %s" % (got["decisive"], d.group(1), d.group(2)))
    if got["status"] != "REPRODUCED" or got["reasons"]:
        bad.append("the author's rerun did not reproduce it: %s" % ("; ".join(got["reasons"]) or got["status"]))
    if type(got["control_exit"]) is not int or got["control_exit"] != 1:   # Review 90: true is not 1
        bad.append("its failing control exited %r, not 1" % got["control_exit"])
    return bad


NEXT_ROUND = "the next round: "
# ADDED 2026-11-28 (main's M84 point 2): a card that waits on a seat (OFFERED, for a peer's note; AT_BANKING, for the
# banking seats' files) needs a round to see what the seat pushes, though no round moves it. A round that moved nothing
# and left nothing while such a card waits says "after a wait": the workflow's job `next` then waits 20 minutes and
# dispatches the next round. The chain ends only when no card waits on anything a round can see.
WAITS_ON_A_SEAT = ("OFFERED", "AT_BANKING")


def next_round(was, cards, report):
    """main's M83 point 2 and M84 point 2: the round's last line, which the workflow reads to dispatch the next round.
    The next round is needed when this one moved a card (a status changed, or a card was filed) or left a card for the
    next round; it comes after a wait when this one did neither but a card waits on a seat; else it is not needed"""
    moved = sum(1 for cid, rec in cards.items() if was.get(cid) != rec["status"])
    left = sum(1 for r in report if "left for the next round" in r)
    waiting = sum(1 for rec in cards.values() if rec.get("status") in WAITS_ON_A_SEAT)
    word = "needed" if moved or left else ("after a wait" if waiting else "not needed")
    return "%s%s (this round moved %d card(s) and left %d for the next; %d wait on a seat)" % (
        NEXT_ROUND, word, moved, left, waiting)


def by_the_rule(cards, offers, codes, root, at, offers_file, seats_file=None, again=()):
    """({card id: peer}, [why a seat is left out], [the live peers found]): the offers the round makes itself (main's
    M87 A), by the offers tool's rule, for every REPRODUCED card that queue/OFFERS.json does not offer. The rotation counts
    every offer made already, from the file or by the round (the card's own history), so it goes on where it stands.
    [ADDED 2026-12-02 (main's M113): `again`, the OFFERED cards the rotation drafts again, their peer having left the
    peers' list.]"""
    O = _offers_tool()
    # CHANGED 2026-12-01 (main's M108): the offers read from the cards' histories are keyed by card, not by branch and
    # path: a refile stands at its original's path, and the original's offer counted as the refile's, which the round
    # then left unoffered for ever. The lines as they stood:
    #     made = dict(offers)
    #     ... made[(rec["branch"], rec["card_path"])] = {"code": got[0], "branch": got[1]}
    # CHANGED 2026-12-02 (main's M113): every card's own offer is read, the file's offers bind one card each
    # (`file_offers`, applied by the offers tool's draft). The lines as they stood:
    #     made, by_card = dict(offers), {}
    #     ... if got and (rec["branch"], rec["card_path"]) not in made:
    made, by_card = dict(offers), {}
    for cid, rec in cards.items():
        got = offered_to(rec)
        if got:
            by_card[cid] = {"code": got[0], "branch": got[1]}
    try:
        order = json.loads(pathlib.Path(offers_file).read_text(encoding="utf-8")).get("peers")
    except (OSError, ValueError):
        order = None
    the_seats = BK.seats(seats_file) if seats_file else BK.seats()
    the_peers, why = O.peers_now(root, at, order, codes, the_seats)
    if not the_peers:
        return {}, why or ["no peer is live"], []
    _, drafts, _ = O.draft(cards, made, the_peers, codes, statuses=("REPRODUCED",), by_card=by_card, again=again)
    return {d["card"]: d["peer"] for d in drafts if d["peer"]}, why, list(the_peers)


def no_peer_line(cid, rec, the_peers, why, codes):
    """(main's M108) the round's line for a card the offers tool's rule offers to no peer: each live peer it found and why
    each is refused for this card, and the seats it left out"""
    found = "; ".join("%s on %s (%s)" % (code, branch, "; ".join(offer_problems(rec, {"code": code, "branch": branch},
                                                                                  codes)) or "free")
                      for code, branch in the_peers) or "none"
    return "%s: the offers tool's rule offers it to no peer; the live peers it found: %s%s" % (
        cid, found, ("; left out: %s" % "; ".join(why)) if why else "")


def _offers_tool():
    import importlib.util as _ilu
    spec = _ilu.spec_from_file_location("offers_tool_for_the_round", pathlib.Path(__file__).resolve().parent / "offers.py")
    m = _ilu.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def queue_order(cards):
    """the cards' ids in queue order: by the number of the id, Q0001 first (M64 item 13: banking takes cards so)"""
    return sorted(cards, key=lambda c: (int(c[1:]) if c[1:].isdigit() else float("inf"), c))


def round_(qdir, root=ROOT, record_root=ROOT, refs=None, at=None, limit=RR.TIME_LIMIT, max_cards=MAX_CARDS,
           prefix=None, allow_static=False, codes=None, seats_file=None, offers_file=None, heavy_root=None,
           settlements_file=None, routes_file=None):
    """one round: (the cards after it, the log after it, {id: attachment}, report lines, exit status). The queue's folder
    is read once, at the start; what the round decides is held in memory and written only after every rerun (main's M62)"""
    at = at or _now()
    cards, log_text = read_queue_dir(qdir)
    cards = json.loads(json.dumps(cards))
    was = {cid: rec["status"] for cid, rec in cards.items()}       # main's M83: what this round moves
    start = json.loads(json.dumps(cards))                           # main's M101: a held card keeps its record
    old_checks = read_checks(qdir)
    entries, bad = CU.read_log(log_text)
    if bad:
        return cards, log_text, {}, ["the sighting log does not hold its form: " + "; ".join(bad[:3])], 1
    if prefix is None:
        prefix, guard = RR.sandbox_prefix()
    else:
        guard = " ".join(prefix) or "no sandbox"
    # T7b (M64 item 4): where no sandbox can be made, the round goes on and no seat code runs: each rerun is HEAVY
    report, attached, new_lines = ["the network guard: %s" % (guard if prefix else
                                                               guard + "; no seat code runs this round")], {}, []
    # ADDED 2026-11-28 (main, at the author's word, M78 point 2): why no sandbox could be made, one line per strategy
    if not prefix:
        report += ["  why: %s" % w for w in RR.WHY_NOT]

    def attach(cid):
        """the card's check, as filed with what this round adds: a later round's peer or banking part is added to it,
        and never takes the place of the record check filed before"""
        if cid not in attached:
            attached[cid] = json.loads(json.dumps(old_checks.get(cid, {})))
        return attached[cid]
    seen = {}
    for cid, r in cards.items():                      # the versions already filed, keyed on branch, path and blob (C25)
        rc = subprocess.run(["git", "rev-parse", "%s:%s" % (r["commit"], r["card_path"])], cwd=root, capture_output=True,
                            text=True)
        if rc.returncode == 0:
            seen[(r["branch"], r["card_path"], rc.stdout.strip())] = cid
    new, found = D.discover(cards, refs if refs is not None else D.branches(), root=root, at=at, seen_blobs=seen,
                            codes=codes)
    report += found
    for cid, rec in new.items():
        for path, what in [(rec["card_path"], "card")] + [(p, "script") for p in _script_path(root, rec)]:
            e = CU.sight(root, entries + new_lines, rec["branch"], rec["commit"], path, what, at)
            if e:
                new_lines.append(e)
    cards.update(new)
    entries = entries + new_lines
    done = 0
    refiled = {old for r in cards.values() for old in r["refiles"]}
    rule4_from = CF.rule4_required_from(record_root)       # main's M103 point 1: when the roadmap's rule 4 landed on main
    for cid in queue_order(cards):              # Review 90: queue order, not sorted() (Q10000 sorts before Q9999)
        rec = cards[cid]
        if rec["status"] != "FILED":
            continue
        if cid in refiled:                            # Review 88's A24: a refiled card's old version is not taken further
            report.append("%s is refiled by a later card, and is not taken further" % cid)
            continue
        text = _card_text(root, rec)
        if text is None:
            _move(rec, "RETURNED_AT_INTAKE", "the card is not at its sealed commit", at)
            continue
        # CHANGED 2026-12-01 (main's M103 point 1): rule 4, a card names the joint or row it bears on, asked of a card filed
        # after it landed. The line as it stood: problems = CF.form_problems(text)
        problems = CF.form_problems(text, rule4=CF.rule4_applies(rec, rule4_from))
        if "a refile of" in rec["history"][0]["note"] and "does not declare" in rec["history"][0]["note"]:
            problems.append("it refiles a card it does not declare: write 'card id: refiles Q<nnnn>'")
        if problems:
            _move(rec, "RETURNED_AT_INTAKE", "the form: " + "; ".join(problems), at)
            report.append("%s RETURNED_AT_INTAKE (form)" % cid)
            continue
        problems = CU.custody_problems(root, rec, entries)
        if problems:
            _move(rec, "RETURNED_AT_INTAKE", "custody: " + "; ".join(problems), at)
            report.append("%s RETURNED_AT_INTAKE (custody)" % cid)
            continue
        check = attach(cid)
        check.update(RC.check(record_root, text, cards, own=cid))      # CHANGED 2026-11-28 (M78 point 3): own=cid
        if check["firewall"]:
            report.append("%s FLAG for the author (A3): %s" % (cid, ", ".join(check["firewall"])))
        if check["retracted"]["premises"]:
            _move(rec, "RETURNED_AT_INTAKE", "the record: " + "; ".join(check["retracted"]["premises"]), at)
            report.append("%s RETURNED_AT_INTAKE (a premise retracted or superseded)" % cid)
            continue
        # ADDED 2026-11-29 (main's M90, the stricter ruling): a premise card that ended in a final state other than
        # VERIFIED will never be banked, so a card waiting on it waited for ever (agy's Q0027 and Q0028 on Q0003, which
        # ended NOT_BANKED). Such a card is returned at intake, saying which premise ended how; a premise not yet final
        # keeps it waiting, as before. A card is never banked on a premise the door did not bank.
        ended = [(q, cards[q]["status"]) for q in check["waits_on"]
                 if q in cards and cards[q]["status"] != "VERIFIED" and not QS.MOVES.get(cards[q]["status"])]
        if ended:
            _move(rec, "RETURNED_AT_INTAKE", "the premises (D6): " + "; ".join(
                "its premise %s ended %s" % (q, s) for q, s in ended) + "; refile without it, or with its result as a stated "
                "import", at)
            report.append("%s RETURNED_AT_INTAKE (D6: %s)" % (cid, ", ".join("its premise %s ended %s" % e for e in ended)
                                                            + "".join("; %s is refiled by %s, read in its place" % (a, b)
                                                                      for a, b in check.get("premises_refiled") or [])))
            continue
        # CHANGED 2026-11-30 (main's M102): the line says each premise read through its refile
        through = "; ".join("%s is refiled by %s, read in its place" % (a, b) for a, b in check.get("premises_refiled") or [])
        if check["waits_on"]:
            report.append("%s waits on %s (D6%s)" % (cid, ", ".join(check["waits_on"]), "; " + through if through else ""))
            continue
        if through:
            report.append("%s: %s (D6)" % (cid, through))
        if rec["heavy"]:                             # main's M83: its rerun is the author's, its result file on main
            got, where = heavy_file(heavy_root or record_root, cid)
            if got is None:
                report.append("%s HEAVY, waits for the author's machine: no %s on main yet" % (cid, where))
                continue
            why = heavy_problems(rec, got, text)
            check["heavy_result"] = {"file": where, "problems": why}
            if why:
                _move(rec, "RETURNED_AT_INTAKE", "the author's heavy rerun (%s): %s" % (where, "; ".join(why)), at)
                report.append("%s RETURNED_AT_INTAKE (the author's heavy rerun)" % cid)
                continue
            rec["deciding"] = bool(check["deciding"])
            _move(rec, "REPRODUCED", "the author's heavy rerun, %s: %d decisive lines, hash %s; the control exited 1; "
                  "guard: %s" % (where, got["decisive"]["lines"], got["decisive"]["sha256"], got["guard"]), at)
            report.append("%s REPRODUCED from the author's heavy rerun (deciding: %s)" % (cid, rec["deciding"]))
            continue
        if done >= max_cards:
            report.append("%s left for the next round (%d cards rerun in this one)" % (cid, max_cards))
            continue
        done += 1
        res = RR.rerun(root, rec["commit"], text, limit=limit, prefix=prefix, allow_static=allow_static)
        check["rerun"] = res
        if res["status"] == "REPRODUCED":
            rec["deciding"] = bool(check["deciding"])
            _move(rec, "REPRODUCED", "the rerun at the sealed commit: %d decisive lines, hash %s; the control exited 1; "
                  "guard: %s" % (res["decisive"]["lines"], res["decisive"]["sha256"], res["guard"]), at)
            report.append("%s REPRODUCED (deciding: %s)" % (cid, rec["deciding"]))
        elif res["status"] == "HEAVY":
            rec["heavy"] = True
            report.append("%s HEAVY, for the author's machine: %s" % (cid, "; ".join(res["reasons"])))
        else:
            _move(rec, "RETURNED_AT_INTAKE", "the rerun: " + "; ".join(res["reasons"]), at)
            report.append("%s RETURNED_AT_INTAKE (rerun)" % cid)
    # main's M79: the offers are main's, in queue/OFFERS.json; the runner moves a REPRODUCED card whose offer holds
    offers, bad = read_offers(offers_file or OFFERS)
    report += ["queue/OFFERS.json: %s" % b for b in bad]
    the_codes = codes if codes is not None else D.seat_codes()
    # ADDED 2026-11-28 (main's M87 A, the author's order that no seat waits for main): a REPRODUCED card the file does not
    # offer is offered by the round itself, by the offers tool's own rule (scripts/queue/offers.py: main's peers on their
    # live branches, the rotation in queue order, main's cards in it too since M91), its note saying so. Main's file is
    # needed only to change the peers' list, or to give a card another peer.
    # ADDED 2026-12-02 (main's M113, point 2): a card OFFERED to a seat that is not in the file's peers' list (taken out of
    # the rotation) is drafted again by the rotation, unless that seat's note for it was sighted, or a live offer of the
    # file binds it (main's file decides: the re-offer below makes it). An offer of the file to such a seat is not
    # followed, or the next round would draft the card again.
    order = peers_order(offers_file or OFFERS)
    out_of = (lambda code: order is not None and code not in order)
    dead = sorted(k for k, p in offers.items() if out_of(p["code"]))
    if dead:
        report.append("queue/OFFERS.json: %d offer(s) name a seat not in its peers (%s), and are not followed" % (
            len(dead), ", ".join(sorted({offers[k]["code"] for k in dead}))))
        offers = {k: p for k, p in offers.items() if not out_of(p["code"])}
    # CHANGED 2026-12-02 (main's M113, point 1): the file's offer binds one card (`file_offers`). It was read by the card's
    # branch and path: peer, how = offers.get((rec["branch"], rec["card_path"])), "queue/OFFERS.json"
    bound = file_offers(offers, cards)
    again, kept = set(), []
    for cid in queue_order(cards):
        rec, named = cards[cid], offered_to(cards[cid])
        if rec["status"] != "OFFERED" or named is None or not out_of(named[0]) or cid in bound:
            continue
        if any(e.get("what") == "peer" and e.get("branch") == named[1] and e.get("path") == PN.note_path(cid) for e in entries):
            kept.append("%s stays with %s, which %s: its note on %s was sighted" % (cid, named[0], OUT_OF_ROTATION, named[1]))
            continue
        again.add(cid)
    report += kept
    auto, auto_why, auto_peers = by_the_rule(cards, offers, the_codes, root, at, offers_file or OFFERS, seats_file,
                                             again=again)
    for cid in queue_order(cards):
        rec = cards[cid]
        if cid in again:
            named, peer = offered_to(rec), auto.get(cid)
            if peer is None:
                report.append("%s: it is offered to %s, which %s, and the rule finds no peer for it yet" % (
                    cid, named[0], OUT_OF_ROTATION))
                report.append(no_peer_line(cid, rec, auto_peers, auto_why, the_codes))
                continue
            why = offer_problems(rec, peer, the_codes)
            if why:
                report.append("%s: its offer by the offers tool's rule is refused: %s" % (cid, "; ".join(why)))
                continue
            _move(rec, "OFFERED", "offered to %s on %s (%s) again: drafted again from %s on %s, which %s" % (
                peer["code"], peer["branch"], BY_THE_RULE, named[0], named[1], OUT_OF_ROTATION), at)
            report.append("%s OFFERED again, to %s on %s (from %s, which %s; by the offers tool's rule)" % (
                cid, peer["code"], peer["branch"], named[0], OUT_OF_ROTATION))
            continue
        if rec["status"] != "REPRODUCED":
            continue
        peer, how = bound.get(cid), "queue/OFFERS.json"
        if peer is None:
            peer, how = auto.get(cid), BY_THE_RULE
        if peer is None:
            report.append("%s REPRODUCED, and queue/OFFERS.json offers it to no peer yet" % cid)
            # CHANGED 2026-12-01 (main's M108): the line names the live peers the rule found, and why each is refused,
            # not only the first three seats it left out. The line as it stood: "%s: the offers tool's rule finds no live
            # peer of another family (%s)" % (cid, "; ".join(auto_why[:3]))
            report.append(no_peer_line(cid, rec, auto_peers, auto_why, the_codes))
            continue
        why = offer_problems(rec, peer, the_codes)
        if why:
            report.append("%s: its offer %s is refused: %s" % (
                cid, "in queue/OFFERS.json" if how == "queue/OFFERS.json" else "by the offers tool's rule", "; ".join(why)))
            continue
        _move(rec, "OFFERED", "offered to %s on %s (%s)" % (peer["code"], peer["branch"], how), at)
        report.append("%s OFFERED to %s on %s%s" % (cid, peer["code"], peer["branch"],
                                                  "" if how == "queue/OFFERS.json" else " (by the offers tool's rule)"))
    # ADDED 2026-11-29 (main's M91): a re-offer. An OFFERED card that queue/OFFERS.json now offers to another peer is
    # offered again, if the peer it is offered to has sighted no note for it: OFFERED to OFFERED, its 72 hours starting
    # again (the time counts from the last offer), the old peer told by its listener. A card whose peer's note was
    # sighted stays with that peer, and the report says so.
    for cid in queue_order(cards):
        rec = cards[cid]
        # CHANGED 2026-12-02 (main's M113): the offer that binds this card, not any offer at its path. It read:
        # peer, named = offers.get((rec["branch"], rec["card_path"])), offered_to(rec)
        peer, named = bound.get(cid), offered_to(rec)
        if rec["status"] != "OFFERED" or peer is None or named is None or (peer["code"], peer["branch"]) == named:
            continue
        if any(e.get("what") == "peer" and e.get("branch") == named[1] and e.get("path") == PN.note_path(cid) for e in entries):
            report.append("%s: its re-offer to %s is refused: %s's note on %s was sighted" % (cid, peer["code"], named[0],
                                                                                              named[1]))
            continue
        why = offer_problems(rec, peer, the_codes)
        if why:
            report.append("%s: its re-offer in queue/OFFERS.json is refused: %s" % (cid, "; ".join(why)))
            continue
        _move(rec, "OFFERED", "offered to %s on %s (queue/OFFERS.json) again: re-offered from %s on %s, whose note was not "
              "sighted; its %d hours start again" % (peer["code"], peer["branch"], named[0], named[1], PEER_HOURS), at)
        report.append("%s OFFERED again, to %s on %s (from %s)" % (cid, peer["code"], peer["branch"], named[0]))
    depends_from = PN.depends_required_from(record_root)   # main's M100 point 4: when M97 landed on main
    # T8: a card OFFERED to a peer moves to PEERED when the peer's note, on the peer's own branch, holds the runner's check
    for cid in queue_order(cards):              # Review 90: queue order, not sorted() (Q10000 sorts before Q9999)
        rec = cards[cid]
        if rec["status"] != "OFFERED":
            continue
        text = _card_text(root, rec)
        named = offered_to(rec)                       # main's M79: only the offered peer's note is taken
        for key, ref in (refs if refs is not None else D.branches()):
            branch = ref.split("/", 1)[1] if ref.startswith("origin/") else ref
            rc = subprocess.run(["git", "log", "-1", "--format=%H", ref, "--", PN.note_path(cid)], cwd=root,
                                capture_output=True, text=True)
            commit = rc.stdout.strip()
            if rc.returncode != 0 or not commit:
                continue
            if named and branch != named[1]:
                report.append("%s: the peer note on %s is refused: the card is offered to %s on %s, not to this seat"
                              % (cid, ref, named[0], named[1]))
                continue
            raw = subprocess.run(["git", "show", "%s:%s" % (commit, PN.note_path(cid))], cwd=root, capture_output=True,
                                 text=True)
            if raw.returncode != 0:
                continue                                  # the note was removed at the branch's head
            try:
                note = json.loads(raw.stdout)
            except ValueError:
                report.append("%s: the peer note on %s is not JSON" % (cid, ref))
                continue
            paths = [(PN.note_path(cid), "peer")]
            if isinstance(note, dict) and isinstance(note.get("script"), dict) and note["script"].get("path"):
                paths.append((note["script"]["path"], "script"))
            for path, what in paths:
                e = CU.sight(root, entries, branch, commit, path, what, at)
                if e:
                    new_lines.append(e)
                    entries = entries + [e]
            res = PN.check(root, note, commit, branch, rec, text or "", entries, limit=limit, prefix=prefix,
                           allow_static=allow_static, cards=cards, depends_from=depends_from)
            if named and res["ok"] and note.get("peer_code") != named[0]:
                res = dict(res, ok=False, reasons=["the note's peer %s is not the offered peer %s" % (
                    note.get("peer_code"), named[0])])
            attach(cid)["peer"] = dict(res, branch=branch, commit=commit)
            if res["ok"]:
                # CHANGED 2026-11-29 (main's M97 points 2 and 3): the line says the note's coverage of the card's decisive
                # lines, and, for a card that verifies other seats' cards, which seats the family is held against
                cov = res.get("covers") or {}
                part = (" (covering %s of the card's %d decisive lines)" % (
                    "lines " + ", ".join(map(str, cov["lines"])) if cov.get("lines") else "none stated", cov["of"])
                    if cov and not cov.get("whole") else "")
                seen = res.get("verified_seats") or []
                fam = ("; a check from another family" if res["other_family"] else "") + (
                    (" than the card's seat and %s, whose cards it verifies" % ", ".join(seen)) if res["other_family"] else
                    ("; not a check from another family: the peer is of %s, as the card's seat or %s, whose cards it "
                     "verifies, is" % (PN.family(note["peer_code"]), ", ".join(seen)))) if seen else (
                    "; a check from another family" if res["other_family"] else "")
                # main's M100 point 4: a note filed before M97 that does not state its dependencies is said so
                fam += "; its script's dependencies not stated (filed before M97)" if res.get("depends_unstated") else ""
                _move(rec, "PEERED", "the peer note on %s at %s: %s, graded %s%s%s" % (
                    branch, commit[:9], note["finding"], res["grade"], part, fam), at)
                # CHANGED 2026-12-01 (main's M106): a post hoc note's line says it moves nothing. The line as it stood:
                #     report.append("%s PEERED (%s, %s)" % (cid, note["finding"], res["grade"]))
                report.append("%s PEERED (%s, %s)" % (cid, note["finding"], res["grade"]) if res["grade"] != "post hoc"
                              else "%s PEERED (%s, graded post hoc: the peer's own sealed check failed on its side and its "
                                   "support was written after; the note does not move the card in the banking order)"
                              % (cid, note["finding"]))
                break
            report.append("%s: the peer note on %s is refused: %s" % (cid, ref, "; ".join(res["reasons"])))
    # T9: the end of the peer stage. A deciding card goes to banking once its peer's note holds, or when no note has held
    # 72 hours after the offer; a card that decides nothing ends there at NOT_BANKED (T7b, M64 item 10)
    order = queue_order(cards)
    for cid in order:
        rec = cards[cid]
        if rec["deciding"] not in (True, False):
            continue
        if rec["status"] == "PEERED":
            why = "after the peer's note"
        elif rec["status"] == "OFFERED" and _hours(
                [e["at"] for e in rec["history"] if e["status"] == "OFFERED"][-1], at) >= PEER_HOURS:
            why = "no peer check: no note held within %d hours of the offer" % PEER_HOURS
        else:
            continue
        if rec["deciding"]:
            _move(rec, "AT_BANKING", "to banking " + why if why.startswith("after") else why, at)
            report.append("%s AT_BANKING (%s); its card's text: %s on the queue's branch" % (cid, why, claim_path(cid)))
        else:
            _move(rec, "NOT_BANKED", "it decides nothing; its peer stage is over (%s)" % why, at)
            report.append("%s NOT_BANKED (it decides nothing; %s)" % (cid, why))
    the_seats = BK.seats(seats_file) if seats_file else BK.seats()
    # ADDED 2026-11-29 (main's M100 point 2): main's queue/ROUTES.json names a substitute banking seat for a card
    routes, bad_routes = BK.read_routes(routes_file or BK.ROUTES_FILE)
    report += ["%s: %s" % (BK.ROUTES_REL, b) for b in bad_routes]
    report += ["%s: it routes %s, and the queue holds no card %s" % (BK.ROUTES_REL, c, c) for c in sorted(routes)
               if c not in cards]
    all_seats = the_seats
    owing = {}                                     # main's M105 point 1: (kind, seat) -> the cards it owes them on
    waiting = [cid for cid in order if cards[cid]["status"] == "AT_BANKING"]
    if waiting:
        report.append("the banking queue, in queue order (M64 item 13): " + ", ".join(waiting))
    # ADDED 2026-12-02 (main's M114): a banking seat that abstains under D8 writes relays/claims/banking/ABSTAIN_<card>.json
    # on its banking branch. A card main's queue/ROUTES.json does not name is routed by the round to the substitute of
    # queue/BANKING_SEATS.json, as a route of main's would be, where route_problems finds nothing; its history keeps the
    # route. Otherwise the report lists the abstention for main, with the problem. Two abstentions: neither seat banks it.
    named = BK.named_in_routes(routes_file or BK.ROUTES_FILE)
    sub = BK.substitute(seats_file) if seats_file else BK.substitute()
    for cid in waiting if all_seats else []:
        rec = cards[cid]
        held, abstains = BK.abstention_route(rec), {}
        for v, s in sorted(all_seats.items()):
            path = BK.abstain_path(cid)
            commit, _ = BK._at(root, "origin/" + s["branch"], path)
            if not commit:
                continue
            e = CU.sight(root, entries + new_lines, s["branch"], commit, path, "abstain", at)
            if e:
                new_lines.append(e)
                entries = entries + [e]
            shown = subprocess.run(["git", "show", "%s:%s" % (commit, path)], cwd=root, capture_output=True, text=True)
            try:
                d = json.loads(shown.stdout) if shown.returncode == 0 else None
            except ValueError:
                d = None
            why = BK.abstain_problems(d, cid, s["code"]) if d is not None else ["it is not JSON"]
            if why:
                report.append("%s: %s's abstention on %s is refused: %s" % (cid, v, s["branch"], "; ".join(why)))
                continue
            abstains[v] = d
        if not abstains or cid in named:
            continue
        if held:
            for v in sorted(set(abstains) - {held["replaces"]}):
                report.append("%s: %s abstains too, where %s's abstention routed the card: for main" % (
                    cid, v, held["replaces"]))
            continue
        if len(abstains) == 2:
            report.append("%s: V1 and V2 both abstain (%s), so neither seat banks it: for main" % (
                cid, "; ".join("%s: %s" % (v, " ".join(abstains[v]["why"].split())) for v in sorted(abstains))))
            continue
        (v, d), = abstains.items()
        if sub is None:
            report.append("%s: %s abstains (%s), and queue/BANKING_SEATS.json names no substitute: for main" % (
                cid, v, " ".join(d["why"].split())))
            continue
        route = {"card": cid, "replaces": v, "code": sub["code"], "branch": sub["branch"], "why": d["why"]}
        # ADDED 2026-12-23 (main's M133): the other seat's files are sighted before the route is read, so a verdict open by
        # this round is seen to be open
        for e in BK.sightings(root, entries, cid, {o: s for o, s in all_seats.items() if o != v}, at):
            new_lines.append(e)
            entries = entries + [e]
        why = BK.route_problems(rec, route, _card_text(root, rec) or "", cards, all_seats, entries)
        if why:
            report.append("%s: %s abstains (%s), and its route to %s on %s is refused: %s: for main" % (
                cid, v, " ".join(d["why"].split()), sub["code"], sub["branch"], "; ".join(why)))
            continue
        _move(rec, "AT_BANKING", BK.routed_note(cid, v, sub, all_seats[v], d["why"]), at)
        report.append("%s routed by %s's abstention to %s on %s, in its place (%s)" % (
            cid, v, sub["code"], sub["branch"], " ".join(d["why"].split())))
    # main's route wins; else the route an abstention made, from the card's history (main's M114)
    routes = BK.card_routes(routes, cards, named)
    for cid in waiting:
        rec = cards[cid]
        if rec["status"] != "AT_BANKING":
            continue
        if not all_seats:
            report.append("%s waits at banking: queue/BANKING_SEATS.json names no two seats yet" % cid)
            continue
        the_seats = all_seats
        route = routes.get(cid)
        if route:
            # ADDED 2026-12-23 (main's M133): as above, the other seat's files are sighted before the route is read
            for e in BK.sightings(root, entries, cid, {o: s for o, s in all_seats.items() if o != route["replaces"]}, at):
                new_lines.append(e)
                entries = entries + [e]
            why = BK.route_problems(rec, route, _card_text(root, rec) or "", cards, all_seats, entries)
            if why:
                report.append("%s: its route in %s is refused: %s" % (cid, BK.ROUTES_REL, "; ".join(why)))
            else:
                # ADDED 2026-12-23 (main's M133): the round keeps when it first read a route of main's that stands
                if BK.route_read_at(rec, route, entries) is None:
                    _move(rec, "AT_BANKING", BK.main_routed_note(route, all_seats), at)
                the_seats = BK.seats_for(all_seats, route)
                report.append("%s at banking: %s is %s on %s in place of the seat of queue/BANKING_SEATS.json (%s)"
                              % (cid, route["replaces"], route["code"], route["branch"], BK.ROUTES_REL))
        for e in BK.sightings(root, entries, cid, the_seats, at):
            new_lines.append(e)
            entries = entries + [e]
        text = _card_text(root, rec) or ""
        seal_at = {}
        for v, s in the_seats.items():
            c, b = BK._at(root, "origin/" + s["branch"], BK.paths(cid)["seal"])
            e = CU.first_sighting(entries, s["branch"], BK.paths(cid)["seal"], b) if b else None
            seal_at[v] = e["at"] if e else None
        if all(seal_at.values()):                     # main's M71 point 2: when a seat may open its verdict
            report.append("%s at banking: both seals first sighted by %s; verdicts may be opened from the next round on, "
                          "and one first sighted by then is refused (K1)" % (cid, max(seal_at.values())))
        else:
            report.append("%s at banking: seals sighted: %s; no verdict may be opened yet (K1)" % (cid, ", ".join(
                "%s at %s" % (v, a) if a else "%s not yet" % v for v, a in sorted(seal_at.items()))))
        got, before = {}, attach(cid).get("banking") or {}
        for v, s in sorted(the_seats.items()):
            other = seal_at["V2" if v == "V1" else "V1"]
            got[v] = BK.check_verdict(root, cid, rec, text, s, entries, other, limit=limit, prefix=prefix,
                                      allow_static=allow_static, cached=before.get(v))
        attach(cid)["banking"] = got
        if all(g["ok"] for g in got.values()):
            peer = attach(cid).get("peer") or {}
            status, note = BK.outcome(rec, got["V1"]["verdict"], got["V2"]["verdict"], peer.get("other_family"), the_seats)
            if status:
                _move(rec, status, note, at)
                report.append("%s %s (%s)" % (cid, status, note))
            else:
                report.append("%s waits at banking: %s" % (cid, note))
        else:
            report.append("%s at banking: %s" % (cid, "; ".join("%s: %s" % (v, "; ".join(g["reasons"]))
                                                             for v, g in sorted(got.items()) if not g["ok"])))
        if rec["status"] == "AT_BANKING":
            for v, s in sorted(the_seats.items()):
                kind = BK.owed(cid, entries, the_seats, v, got)[0]
                owing.setdefault((kind, "%s (%s)" % (s["code"], v)), []).append(cid)
    if owing:
        report.append(banking_count(owing))
    # main's M88: a seat's withdrawal of its own card, read on the card's own branch
    for cid in queue_order(cards):
        rec = cards[cid]
        if "WITHDRAWN" not in QS.MOVES.get(rec["status"], ()):
            continue
        w, commit, why = withdrawal(root, rec, cid)
        if why:
            report.append("%s: its withdrawal is refused: %s" % (cid, "; ".join(why)))
            continue
        if w is None:
            continue
        rec["history"].append({"at": at, "status": "WITHDRAWN", "by": rec["seat_code"], "note": (
            "withdrawn by its own seat in %s on %s at %s: %s" % (withdraw_path(cid), rec["branch"], commit, w["why"]))[:2000]})
        rec["status"] = "WITHDRAWN"
        report.append("%s WITHDRAWN by its own seat (%s on %s at %s)" % (cid, withdraw_path(cid), rec["branch"], commit))
    # main's M87 B: a split is settled by main's file on main, the round making the move
    settled, bad = read_settlements(settlements_file or SETTLEMENTS)
    in_file = named_in_settlements(settlements_file or SETTLEMENTS)        # main's M117
    report += ["%s: %s" % (SETTLEMENTS_REL, b) for b in bad]
    # ADDED 2026-11-29 (Review 90): a settlement for a card the queue does not hold is said, not passed over
    report += ["%s: it settles %s, and the queue holds no card %s" % (SETTLEMENTS_REL, c, c) for c in sorted(settled)
               if c not in cards]
    for cid in queue_order(cards):
        rec = cards[cid]
        if rec["status"] != "SPLIT":
            continue
        s = settled.get(cid)
        # ADDED 2026-12-02 (main's M117): the author's rule, for a seat's card main's file names in no entry
        since = split_at(rec)
        if s is None and rec["seat_code"] != QS.MAIN_CODE and cid not in in_file and since:
            if _hours(since, at) >= SPLIT_HOURS:
                route = routes.get(cid)
                seats = BK.seats_for(all_seats, route) if route and all_seats and not BK.route_problems(
                    rec, route, _card_text(root, rec) or "", cards, all_seats, entries) else all_seats
                got = returning_reason(root, cid, seats or {})
                quoted = ("%s's %s: %s" % got) if got else "the returning verdict could not be read on its branch"
                _move(rec, "RETURNED", ("%s: %d hours after the split of %s, %s names no settlement; %s" % (
                    BY_THE_RULE_SPLIT, SPLIT_HOURS, since, SETTLEMENTS_REL, quoted))[:2000], at)
                report.append("%s RETURNED (%s; %s)" % (cid, BY_THE_RULE_SPLIT, quoted[:300]))
                continue
            report.append("%s SPLIT, waits for its settlement: %s on main settles it not yet" % (cid, SETTLEMENTS_REL))
            report.append("%s: by the author's rule the round returns it from %s, %d hours after its split, unless main "
                          "settles it first" % (cid, _later(since, SPLIT_HOURS), SPLIT_HOURS))
            continue
        if s is None:
            report.append("%s SPLIT, waits for its settlement: %s on main settles it not yet" % (cid, SETTLEMENTS_REL))
            if rec["seat_code"] == QS.MAIN_CODE:
                report.append("%s: a split on main's own card waits for the author or the auditor; the author's rule does "
                              "not move it" % cid)
            elif cid in in_file:
                report.append("%s: the author's rule waits: %s names %s in an entry the round does not take (said above)"
                              % (cid, SETTLEMENTS_REL, cid))
            continue
        why = settle_problems(rec, cid, s)
        if why:
            report.append("%s: its settlement in %s is refused: %s" % (cid, SETTLEMENTS_REL, "; ".join(why)))
            continue
        # CHANGED 2026-11-29 (Review 90): the commit that added the entry, not the file's last. The line as it stood:
        #     commit = _file_commit(record_root, SETTLEMENTS_REL)
        commit = _entry_commit(record_root, SETTLEMENTS_REL, cid, s)
        rec["history"].append({"at": at, "status": s["outcome"], "by": s["by"],
                               "note": ("settled in %s at %s: %s" % (SETTLEMENTS_REL, commit, s["why"]))[:2000]})
        rec["status"] = s["outcome"]
        report.append("%s %s (settled by %s in %s at %s)" % (cid, s["outcome"], s["by"], SETTLEMENTS_REL, commit))
    # main's M101: the card's text on the queue's branch; a card whose copy differs is held, its record as it was
    held, lines = claims_check(qdir, root, cards)
    report += lines
    for cid in held:
        if cid in start:
            cards[cid] = start[cid]
        else:
            cards.pop(cid, None)
    log_after = CU.append(log_text, new_lines)
    problems = QS.queue_problems({k: json.dumps(v) for k, v in cards.items()}) + CU.read_log(log_after)[1]
    if problems:
        return cards, log_after, attached, report + ["the queue would not hold its schema: " + "; ".join(problems[:5])], 1
    # ADDED 2026-12-01 (main's M103 point 1): the count by effect field, before the round's last line
    texts = {cid: _counted_text(qdir, root, rec, cid) for cid, rec in cards.items()}
    # ADDED 2026-12-02 (main's M116): the banked cards the count's draft on main does not cite, an advisory line
    BQ = _load("banked_for_intake", HERE / "banked.py")
    cite = BQ.advisory(BQ.entries(cards, texts), BQ.drafts_text(record_root))
    return cards, log_after, attached, report + ([cite] if cite else []) + EF.lines(EF.count(cards, texts)) + \
        [next_round(was, cards, report)], 0


def _counted_text(qdir, root, rec, cid):
    """the card's text for the count: its copy on the queue's branch (main's M101), else the card at its sealed commit"""
    f = pathlib.Path(qdir, CLAIMS, "%s.md" % cid)
    return f.read_text(encoding="utf-8") if f.is_file() else _card_text(root, rec)


def banking_count(owing):
    """(main's M105 point 1) the round's line counting the cards at banking by what each waits on: for each seat, what it
    owes and on which cards, and the cards on which it owes nothing now"""
    cards = sorted({c for ids in owing.values() for c in ids})
    parts = []
    for kind in BK.OWED:
        for seat in sorted(s for k, s in owing if k == kind):
            ids = owing[(kind, seat)]
            what = "owes nothing now on" if kind == "nothing" else "owes %s on" % (
                "a verdict or correction the round refused" if kind == "refused" else
                "its verdict, to open," if kind == "verdict" else "its %s" % kind)
            parts.append("%s %s %d: %s" % (seat, what, len(ids), ", ".join(ids)))
    return "the banking queue by what each card waits on (main's M105): %d card(s) at banking; %s" % (
        len(cards), "; ".join(parts))


def _script_path(root, rec):
    text = _card_text(root, rec) or ""
    m = CF.SCRIPT.match(CF.read(text)[1].get("decisive script", ""))
    return [m.group(1)] if m else []


MANIFEST = ".round_manifest.json"
# ADDED 2026-11-28 (main's M87 D, the author's order that no notice waits for main to write a page): the round's notices,
# kept on the queue's branch. Each line of the round's report that names a card, or a card file on a seat's branch, is
# appended once (a line already there is not again), so a quiet round adds nothing; each seat's listener shows the notices
# of its own cards, of the cards offered to it or banked by it, and of its branches (scripts/seats/listen.py).
NOTICES = "NOTICES.jsonl"
NOTICE_CARD = re.compile(r"^(Q[0-9]{4,})\b")     # CHANGED 2026-11-29 (Review 91, reader A): ASCII digits; it read \d
NOTICE_BRANCH = re.compile(r"^origin/(\S+) (relays/claims/\S+): ")


def notices_after(old_text, report, at):
    """the notices' file after this round: the old one, then each report line that names a card or a seat's card file and
    is not there already, as {at, card, branch, text}"""
    seen = set()
    for line in (old_text or "").splitlines():
        try:
            seen.add(json.loads(line)["text"])
        except (ValueError, KeyError, TypeError):
            continue
    new = []
    for r in report:
        c, b = NOTICE_CARD.match(r), NOTICE_BRANCH.match(r)
        text = r[:2000]
        # ADDED 2026-11-29 (main's M99): a verdict refused for its script's exit is noticed each round it holds, not once,
        # so that the seat hears the rule until it mends the script
        repeat = BK.EXIT_RULE in text
        if not (c or b) or (text in seen and not repeat):
            continue
        seen.add(text)
        new.append(dict({"at": at, "card": c.group(1) if c else None, "branch": b.group(1) if b else None, "text": text},
                        **({"repeat": True} if repeat else {})))
    return (old_text or "") + "".join(json.dumps(e, sort_keys=True, ensure_ascii=False) + "\n" for e in new)


def write(qdir, cards, log_text, attached, before=None, notices=None, root=None):
    """write the round's queue: refused when the folder changed while the round ran (`before`, its snapshot at the start),
    and closed by a manifest of what the round wrote, which the record job checks (main's M62). -> problems, [] when done"""
    qdir = pathlib.Path(qdir)
    if before is not None:
        now = snapshot(qdir)
        changed = sorted(set(before) ^ set(now) | {k for k in before if k in now and before[k] != now[k]})
        if changed:
            return ["the queue's folder changed while the round ran, so the round writes nothing: %s" % ", ".join(changed[:5])]
    (qdir / "cards").mkdir(parents=True, exist_ok=True)
    (qdir / "checks").mkdir(parents=True, exist_ok=True)
    for cid, rec in cards.items():
        (qdir / "cards" / ("%s.json" % cid)).write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for cid, check in attached.items():
        (qdir / "checks" / ("%s.json" % cid)).write_text(json.dumps(check, indent=1, ensure_ascii=False) + "\n",
                                                        encoding="utf-8")
    (qdir / "SIGHTINGS.jsonl").write_text(log_text, encoding="utf-8")
    if root is not None:                                     # main's M101: each card's text, copied once, as recorded
        (qdir / CLAIMS).mkdir(parents=True, exist_ok=True)
        for cid, rec in cards.items():
            f = qdir / CLAIMS / ("%s.md" % cid)
            text = None if f.exists() else _card_text(root, rec)
            if text is not None and hashlib.sha256(text.encode("utf-8")).hexdigest() == rec.get("claim_sha256"):
                f.write_text(text, encoding="utf-8")
    if root is not None:                                     # main's M110: the count by effect field, as a file
        texts = {cid: (qdir / CLAIMS / ("%s.md" % cid)).read_text(encoding="utf-8")
                 if (qdir / CLAIMS / ("%s.md" % cid)).is_file() else None for cid in cards}
        (qdir / EF.FILE).write_text(json.dumps(EF.as_json(EF.count(cards, texts)), indent=1, sort_keys=True,
                                               ensure_ascii=False) + "\n", encoding="utf-8")
    if notices is not None:                                  # main's M87 D
        (qdir / NOTICES).write_text(notices, encoding="utf-8")
    written = {k: v for k, v in snapshot(qdir).items() if k != MANIFEST}
    (qdir / MANIFEST).write_text(json.dumps(written, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return []


def manifest_problems(qdir):
    """the record job's check: every file of the round's queue is one the round wrote, with the content it wrote"""
    qdir = pathlib.Path(qdir)
    try:
        written = json.loads((qdir / MANIFEST).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ["the round's queue has no manifest of what it wrote"]
    now = {k: v for k, v in snapshot(qdir).items() if k != MANIFEST}
    extra, lost = sorted(set(now) - set(written)), sorted(set(written) - set(now))
    changed = sorted(k for k in set(now) & set(written) if now[k] != written[k])
    return (["a file the round did not write: %s" % ", ".join(extra[:5])] if extra else []) + \
           (["a file the round wrote is missing: %s" % ", ".join(lost[:5])] if lost else []) + \
           (["a file is not as the round wrote it: %s" % ", ".join(changed[:5])] if changed else [])


def main(argv):
    # CHANGED 2026-11-29 (Review 90): a flag given last, with no value, is read as not given; it was an IndexError
    # CHANGED 2026-11-29 (Review 91, reader A): a value that is another flag is no value (`--at --write` took "--write")
    arg = lambda k, d=None: argv[argv.index(k) + 1] if k in argv and argv.index(k) + 1 < len(argv) \
        and not argv[argv.index(k) + 1].startswith("--") else d
    missing = [k for k in ['--at', '--check-manifest', '--limit', '--max-cards', '--queue-dir'] if k in argv and arg(k) is None]   # Review 90: a flag given last, with no value
    if missing:
        print("refused: %s needs a value" % ", ".join(missing), file=sys.stderr)
        return 2
    if arg("--at") is not None and not QS.AT.fullmatch(arg("--at")):      # Review 91, reader A
        print("refused: --at is not a time of the form YYYY-MM-DDTHH:MM:SSZ", file=sys.stderr)
        return 2
    if "--check-manifest" in argv:
        bad = manifest_problems(arg("--check-manifest"))
        for b in bad:
            print(b)
        print("%d problem(s) in the round's manifest" % len(bad))
        return 1 if bad else 0
    qdir = arg("--queue-dir")
    if not qdir:
        print(__doc__)
        return 1
    before = snapshot(qdir)
    at = arg("--at") or _now()
    cards, log_text, attached, report, status = round_(
        qdir, at=at, limit=int(arg("--limit", RR.TIME_LIMIT)), max_cards=int(arg("--max-cards", MAX_CARDS)),
        allow_static="--allow-static-guard" in argv)
    for line in report:
        print(line)
    if status == 0 and "--write" in argv:
        old = pathlib.Path(qdir, NOTICES)
        notices = notices_after(old.read_text(encoding="utf-8") if old.is_file() else "", report, at)
        bad = write(qdir, cards, log_text, attached, before, notices=notices, root=ROOT)
        for b in bad:
            print(b)
        if bad:
            return 1
        print("written to %s" % qdir)
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
