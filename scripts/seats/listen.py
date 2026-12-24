#!/usr/bin/env python3
"""The listener: how a seat hears main, and how main hears the seats, with nobody relaying by hand.

A SEAT runs, in its own clone and in the background:

    python3 scripts/seats/listen.py --seat chat1

Every ten minutes it fetches main and looks at one file, the seat's page docs/seats/<seat>.md.  While the page is as the
seat last read it, the listener says nothing and waits.  When the page has changed it prints the messages of main that the
seat has not read, remembers that it showed them, and exits with status 0: the seat's session is woken, reads, acts, and
starts the listener again.

[ADDED 2026-11-28 (main's M86 point 2, the author's order that no chore waits on main): THE QUEUE.  The seat's listener also
fetches the queue's branch (`queue`) and wakes, printing the card ids and what is asked, when, for the seat's code (the
table "seats" of queue/SEAT_CODES.json on main, which names each seat's code by the name of its page):
  - a card is OFFERED to it (the card's last note names the code): its peer note is asked;
  - a card reaches AT_BANKING and the seat is V1 or V2 in queue/BANKING_SEATS.json: its expectation and seal are asked;
    and when the sighting log holds both banking seats' seals of the card: its verdict may now be pushed (K1);
  - one of its own cards (its seat code the seat's) changes status, or is RETURNED with reasons.
It remembers what it showed, as it does for the page (oa_seat_listener/<seat>.queue.json).  A clone whose remote has no
queue's branch, or a seat that the table does not name, hears its page alone, as before.]

MAIN runs:

    python3 scripts/seats/listen.py --main

It fetches every branch and exits when one that is not main has moved, appeared or gone, printing the names and the
commits and nothing of what the branches hold: some lanes are read only through a mask.  On its FIRST LOOK, when it has no
memory to compare with, it prints "FIRST LOOK" and where every branch is, and exits with status 0 as well.
[ADDED 2026-11-12 (Review 80; found by a reading of this file, made again before it was mended): the last sentence.  Main's
side has exited on its first look since Review 79, and this docstring and the line on --once below did not say so.]

    --once        look once: status 0 if there is something new (for main's side, also on its first look), 3 if there is not
    --interval N  seconds between looks (600 unless given)
    --peek        show what is new and do not remember having shown it

WHAT IT NEVER DOES: change a file of the working tree, move HEAD, merge, or push.  It fetches, and it keeps its memory in
the git directory, which is not tracked (oa_seat_listener/).

Status: 0 something new, shown; 2 it could not look (no repository, no such page, the fetch failed three times running);
3 nothing new (--once only).
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys
import time

# CHANGED 2026-11-13 (C16; a cold reader's finding on R80b's part 4, not checked by main, made again first): a heading was read
# only where its marks start the line, and a heading indented by one to three spaces, which Markdown reads as a heading, was
# taken into the message before it.  A message's heading, and the heading that ends it, may now stand after up to three
# spaces, as Markdown reads them; four spaces make a block of code and no heading.  The pattern as it stood:
#     MESSAGE = re.compile(r"^### M(\d+)\b.*$", re.M)
MESSAGE = re.compile(r"^ {0,3}### M(\d+)\b.*$", re.M)
_ENDS_A_MESSAGE = r"^ {0,3}#{1,3} "


GIT_SECONDS = 180          # a fetch that stalls is a failure to look, not a silence (Review 79: the call had no time limit)


def git(*args, cwd=None):
    try:
        r = subprocess.run(["git", *args], capture_output=True, text=True, cwd=cwd, timeout=GIT_SECONDS)
    except subprocess.TimeoutExpired:
        return 124, "", "git %s did not answer within %d seconds" % (args[0] if args else "", GIT_SECONDS)
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def recall(state_file, empty):
    """the listener's memory of one page or of the branches; (state, None), or (None, why) when the file is there and cannot be
    read (Review 79: a damaged file crashed the listener, where it should say that it could not look)"""
    if not state_file.is_file():
        return dict(empty), None
    try:
        s = json.loads(state_file.read_text(encoding="utf-8"))
        if not isinstance(s, dict):
            raise ValueError("not a table")
        return s, None
    except (OSError, ValueError) as ex:
        return None, "the listener's memory cannot be read (%s): %s. Remove it to start again from nothing" % (state_file, ex)


def memory(cwd):
    rc, out, _ = git("rev-parse", "--absolute-git-dir", cwd=cwd)
    if rc != 0:
        return None
    d = pathlib.Path(out) / "oa_seat_listener"
    d.mkdir(exist_ok=True)
    return d


def _fenced(page):
    """the spans of the page that lie inside a fenced block, where a line that begins with # is not a heading"""
    # CORRECTED 2026-11-12 (Review 79's second round; found by a reading on another family of model).  Any line that began
    # with three backticks or three tildes used to open or close a block.  So a block fenced with tildes that quoted one
    # fenced with backticks was closed early, and a line of prose that began with a span of code in three backticks opened a
    # block that never closed: every older message below it was dropped without a word.  A block now opens on a line that is a
    # fence and nothing else but its label (a backtick fence's label holds no backtick), and closes on a fence of the same
    # character, at least as long, with nothing after it.
    spans, start, char, size, at = [], None, None, 0, 0
    for line in page.split("\n"):
        m = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if m:
            fence, rest = m.group(1), m.group(2)
            if start is None:
                if not (fence[0] == "`" and "`" in rest):
                    start, char, size = at, fence[0], len(fence)
            elif fence[0] == char and len(fence) >= size and not rest.strip():
                spans.append((start, at + len(line))); start = None
        at += len(line) + 1
    if start is not None:
        spans.append((start, len(page)))
    return spans


def messages(page):
    """the page's messages of main, as {number: text}: each runs from its '### M<n>' line to the next heading of its level or
    above.  A line inside a fenced block is never a heading (Review 79: a '# comment' in a block of code cut a message short)."""
    fenced = _fenced(page)
    outside = lambda pos: not any(a <= pos < b for a, b in fenced)
    found = {}
    del DUPLICATES[:]
    heads = [m for m in MESSAGE.finditer(page) if outside(m.start())]
    for k, m in enumerate(heads):
        end = heads[k + 1].start() if k + 1 < len(heads) else len(page)
        # CORRECTED 2026-11-12 (Review 80; found by a reading of this function, checked by main on the pattern).  The pattern
        # was r"^#{1,2} ": a message ended at a heading above its own level and ran on through a heading of its own level
        # that is not a message, where the docstring says "of its level or above".  A message's heading has three marks.
        nxt = next((x for x in re.finditer(_ENDS_A_MESSAGE, page[m.end():end], re.M) if outside(m.end() + x.start())), None)
        body = page[m.start():(m.end() + nxt.start()) if nxt else end]
        # CHANGED 2026-11-13 (C16; a cold reader's finding on R80b's part 4, not checked by main, made again first).  The line was
        #     found[int(m.group(1))] = body.rstrip() + "\n"
        # so of two messages that share a number the second was kept and the first dropped without a word.  Both are kept now,
        # in the order of the page, under the number, and the number is recorded in DUPLICATES, which the look says aloud.
        n = int(m.group(1))
        if n in found:
            DUPLICATES.append(n)
            found[n] = found[n] + "\n" + body.rstrip() + "\n"
        else:
            found[n] = body.rstrip() + "\n"
    return found


DUPLICATES = []          # the numbers that more than one message of the page carries, as the last call of messages() found them


def _sum(text):
    import hashlib
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def look_seat(seat, cwd, remote, peek):
    """(status, text, remember): 0 and the unread messages, 3 and nothing, or 2 and why it could not look.

    `remember` is what stores the page as read.  The caller calls it AFTER the text has been printed, and not before
    (corrected 2026-11-12, Review 79: the page was stored as read before anything was shown, so a print that failed lost
    the message for good; and a page that could not be read was taken for an empty one and stored as read)."""
    mem = memory(cwd)
    if mem is None:
        return 2, "there is no git repository here", None
    rc, _, err = git("fetch", "--quiet", remote, "main", cwd=cwd)
    if rc != 0:
        return 2, "the fetch of main failed" + (": " + err.splitlines()[-1] if err else ""), None
    path = "docs/seats/%s.md" % seat
    rc, blob, err = git("rev-parse", "%s/main:%s" % (remote, path), cwd=cwd)
    if rc == 124:
        # CORRECTED 2026-11-12 (Review 80; found by a reading of the listener, made again before it was mended): a call of
        # git that did not answer in time was reported as "main has no page".  The page may well be there.
        return 2, "main's page %s could not be looked for: %s" % (path, err), None
    if rc != 0:
        return 2, "main has no page %s" % path, None
    state_file = mem / ("%s.json" % seat)
    state, why = recall(state_file, {"blob": None, "read": 0})
    if state is None:
        return 2, why, None
    if state.get("blob") == blob:
        return 3, "", None
    rc, page, err = git("show", "%s/main:%s" % (remote, path), cwd=cwd)
    if rc != 0:
        return 2, "main's page %s could not be read" % path + (": " + err.splitlines()[-1] if err else ""), None
    ms = messages(page)
    # CORRECTED 2026-11-12 (Review 80; the same reading).  The line was
    #     read, sums = int(state.get("read", 0)), state.get("sums") or {}
    # A memory that is a table and holds something that is not a number as what was read ("two", or nothing), or a record of
    # the messages that is not a table, ended the listener with an error of the language, where it should say that it could
    # not look.
    read, sums = state.get("read", 0), state.get("sums") or {}
    if isinstance(read, bool) or not isinstance(read, int) or read < 0 or not isinstance(sums, dict):
        return 2, ("the listener's memory cannot be read (%s): what it holds as read is not a whole number, or its record of the "
                   "messages is not a table. Remove it to start again from nothing" % state_file), None
    new = {n: t for n, t in ms.items() if n > read}
    # a message already read whose text has changed since is shown again (Review 79: an amendment in place was never shown)
    amended = {n: t for n, t in ms.items() if n <= read and str(n) in sums and sums[str(n)] != _sum(t)}
    rc, head, _ = git("rev-parse", "--short=9", "%s/main" % remote, cwd=cwd)
    out = ["YOUR PAGE ON MAIN HAS CHANGED (%s, main at %s)." % (path, head)]
    if DUPLICATES:
        out.append("Main's page has more than one message under the number %s: each is shown under that number, in the page's order."
                   % ", ".join("M%d" % n for n in sorted(set(DUPLICATES))))
    if new:
        out.append("Messages of main you have not read: %s. Newest first:\n" % ", ".join("M%d" % n for n in sorted(new)))
        out += [new[n] for n in sorted(new, reverse=True)]
    if amended:
        out.append("Messages you had read that main has CHANGED since: %s. As they stand now:\n" % ", ".join("M%d" % n for n in sorted(amended)))
        out += [amended[n] for n in sorted(amended, reverse=True)]
    # CORRECTED 2026-11-12 (Review 79's second round): a memory written before this listener kept the messages' text has
    # nothing to compare with.  It used to say "No new message" and then store the new text, so that a message main had
    # changed in place was lost for good.
    # CORRECTED 2026-11-12, a second time (Review 80; found by two readings of that mend).  The mend spoke only when nothing
    # was new and the memory held no record at all:
    #     if not new and not amended and read and not sums:
    # Two cases were still lost.  With such a memory and a new message together, the new message was shown, nothing was said
    # of the old ones, and all were stored as read.  And a memory that holds a record for some of the messages read and not
    # for others said nothing of the others.  Every message that was read and has no record of its text is named now,
    # whether or not a new one came.
    unknown = sorted(n for n in ms if n <= read and str(n) not in sums)
    if unknown:
        which = "M1 to M%d" % read if unknown == list(range(1, read + 1)) else ", ".join("M%d" % n for n in unknown)
        out.append(("" if new or amended else "No new message. ") + "This listener's memory holds no record of the text of %s, which you had "
                   "read, so it cannot tell whether main has changed one of them: read %s on the page again." % (which, which))
    elif not new and not amended:
        out.append("No new message: main changed the page elsewhere (your cards, or what it waits for). Read the page.")
    remembered = json.dumps({"blob": blob, "read": max([read] + list(ms)), "sums": {str(n): _sum(t) for n, t in ms.items()}})
    return 0, "\n".join(out), (None if peek else (lambda: state_file.write_text(remembered, encoding="utf-8")))


QUEUE_BRANCH = "queue"
RETURNED = ("RETURNED_AT_INTAKE", "RETURNED")


def queue_asks(cards, log_entries, code, banking, routes=None):
    """{key: line}: what the queue asks of the seat whose code is `code` (main's M86 point 2). `cards` is {id: record} of the
    queue's branch, `log_entries` its sighting log, `banking` queue/BANKING_SEATS.json. A key names one event, so that each
    is shown once: an offer, a card at banking, both seals in, a status of one of the seat's own cards"""
    asks = {}
    all_banking = banking
    for cid in sorted(cards):
        rec = cards[cid]
        # CHANGED 2026-11-29 (main's M100 point 2): a card's banking seats are queue/BANKING_SEATS.json's with a route's
        # substitute in its place (queue/ROUTES.json); the seat replaced is not asked for that card, the substitute is
        r = (routes or {}).get(cid)
        banking = dict(all_banking or {})
        if isinstance(r, dict) and r.get("replaces") in ("V1", "V2") and r.get("code") and r.get("branch"):
            banking[r["replaces"]] = {"code": r["code"], "branch": r["branch"]}
        roles = sorted(v for v, s in banking.items() if isinstance(s, dict) and s.get("code") == code)
        hist = rec.get("history") or [{}]
        last, status, n = hist[-1], rec.get("status"), len(hist)
        note = str(last.get("note") or "")
        # CHANGED 2026-11-29 (main's M91; Review 90): the seat offered is the one the note names after "offered to", not any
        # code the note holds (a re-offer's note names the old peer too). The line as it stood: if status == "OFFERED" and
        # code in note:
        if status == "OFFERED" and _offered_code(note) == code:
            asks["offered:%s:%d" % (cid, n)] = "%s OFFERED to you (%s): your peer note is asked; the card is %s on %s" % (
                cid, note, rec.get("card_path"), rec.get("branch"))
        if status == "AT_BANKING" and roles:
            # CHANGED 2026-11-30 (main's M101): the card's text is read on the queue's branch, never the producer's branch
            asks["banking:%s" % cid] = "%s AT_BANKING, you are %s: your expectation and seal are asked, before you read the card's " \
                                       "decisive lines (K1); the card's text is queue/claims/%s.md on the queue's branch" % (
                                           cid, " and ".join(roles), cid)
            seal = "SEAL_%s.txt" % cid
            branches = {s["branch"] for s in banking.values() if isinstance(s, dict) and s.get("branch")}
            sealed = {e.get("branch") for e in log_entries if e.get("what") == "seal" and str(e.get("path", "")).endswith("/" + seal)}
            if len(branches) == 2 and branches <= sealed:
                asks["seals:%s" % cid] = "%s at banking: both banking seats' seals are sighted: your verdict may now be pushed " \
                                         "(it is refused if it was sighted before both seals were in, K1)" % cid
        # ADDED 2026-11-29 (main's M91): the old peer of a re-offer is told its note is no longer asked
        offers_made = [h for h in hist if h.get("status") == "OFFERED"]
        if status == "OFFERED" and _offered_code(note) != code and any(_offered_code(h.get("note")) == code
                                                                       for h in offers_made[:-1]):
            asks["reoffered:%s:%d" % (cid, n)] = "%s is no longer offered to you: %s; your note is not asked" % (cid, note)
        if rec.get("seat_code") == code and n > 1:
            word = "RETURNED, with its reasons" if status in RETURNED else "now %s" % status
            if status == "SPLIT":
                word = "SPLIT: the banking seats differ, and it waits for its settlement in queue/SETTLEMENTS.json on main"
            asks["own:%s:%d" % (cid, n)] = "%s (your card %s) is %s: %s" % (cid, rec.get("card_path"), word, note)
        # ADDED 2026-11-28 (main's M87 D): a banking seat is told how a card it banked ended
        if roles and status in BANKED and any(h.get("status") == "AT_BANKING" for h in hist):
            asks["banked:%s:%s" % (cid, status)] = "%s, which you bank as %s, is now %s: %s" % (
                cid, " and ".join(roles), status, note)
    return asks


BANKED = ("VERIFIED", "RETURNED", "REFUSED", "SPLIT")
OFFERED_CODE = re.compile(r"^offered to `?([A-Za-z0-9-]+)`?(?=[\s(]|$)")


def _offered_code(note):
    """the seat code an offer's note names after "offered to", or None"""
    m = OFFERED_CODE.match(str(note or ""))
    return m.group(1) if m else None


def notices_for(notices, cards, code, banking, branches, routes=None):
    """{key: line}: the round's notices (queue/NOTICES.jsonl) that concern the seat (main's M87 D): those of its own cards,
    of the cards ever offered to it, of the cards it banks, and of the card files on its branches"""
    roles = any(isinstance(s, dict) and s.get("code") == code for s in (banking or {}).values())
    mine = set()
    for cid, rec in cards.items():
        hist = rec.get("history") or []
        # CHANGED 2026-11-29 (Review 90): an offer is the seat's when its note names the seat's whole code after "offered
        # to"; the line as it stood matched any note holding the code as a substring
        routed = isinstance((routes or {}).get(cid), dict) and (routes or {})[cid].get("code") == code   # main's M100
        if rec.get("seat_code") == code or any(h.get("status") == "OFFERED" and _offered_code(h.get("note")) == code for h in hist) \
                or ((roles or routed) and any(h.get("status") == "AT_BANKING" for h in hist)):
            mine.add(cid)
    out = {}
    for e in notices:
        if (e.get("card") in mine) or (e.get("branch") in branches):
            import hashlib
            # CHANGED 2026-11-29 (main's M99): a repeating notice is heard each round it is written, its round in the key
            key = ("%s %s" % (e.get("at"), e.get("text"))) if e.get("repeat") else str(e.get("text"))
            out["notice:%s" % hashlib.sha256(key.encode("utf-8")).hexdigest()[:16]] = \
                "notice of the round of %s: %s" % (e.get("at"), e.get("text"))
    return out


def _banking():
    """the round's own banking module, scripts/queue/banking.py of this checkout, loaded by its path (main's M104)"""
    import importlib.util
    spec = importlib.util.spec_from_file_location("banking_for_the_listener",
                                                  pathlib.Path(__file__).resolve().parents[1] / "queue" / "banking.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# CHANGED 2026-12-23 (main's M133): `entries`, the queue's sighting log, so that a route made after the other seat's
# verdict is open asks no one, as the round refuses it. It read: def round_banking(seats_text, routes_text, cards, card_text):
def round_banking(seats_text, routes_text, cards, card_text, entries=None):
    """(main's M104 point 1) (banking seats, routes) as the round reads them: the seats by banking.seats, the routes by
    banking.read_routes (a card routed twice is routed by neither), each route kept only where banking.route_problems
    finds nothing, as the round keeps it; no route holds while the seats are not both named. `card_text(cid)` gives the
    card's text, or "" """
    BK = _banking()
    the_seats = BK.seats(text=seats_text) if seats_text is not None else {}
    routes = BK.read_routes(text=routes_text)[0] if routes_text is not None else {}
    # CHANGED 2026-12-02 (main's M114): the routes an abstention made, kept in the cards' histories, are read as the round
    # reads them, main's own winning. The line read only main's file
    routes = BK.card_routes(routes, cards, BK.named_in_routes(text=routes_text) if routes_text is not None else set())
    held = {}
    for cid, route in sorted(routes.items()):
        rec = cards.get(cid)
        if the_seats and isinstance(rec, dict) and not BK.route_problems(rec, route, card_text(cid) or "", cards, the_seats,
                                                                         entries):
            held[cid] = route
    return the_seats, held


# ADDED 2026-12-01 (main's M105 point 1): the banking seats stood idle on about fifty cards while their listeners said
# nothing waited: the listener reported new events only, so a card that went quiet (both seals in and neither verdict
# opened, or a verdict or correction the round refused) was never shown again. Every report now carries the seat's whole
# banking worklist, each card with what is owed from the seat now (banking.owed, as the round counts it); a change in
# what it owes wakes the seat, and so does a worklist that still owes something REMIND_HOURS after it was last shown.
REMIND_HOURS = 6


def worklist(cards, log_entries, code, banking, routes=None, check_of=None):
    """[(card, V1 or V2, kind, words)]: every card at banking that the seat whose code is `code` banks (a route's
    substitute in its seat's place), with what it owes now (banking.owed); `check_of(card)` gives the round's last check
    of the card's verdicts"""
    if not banking:
        return []
    BK = _banking()
    items = []
    for cid in sorted(cards):
        if (cards[cid] or {}).get("status") != "AT_BANKING":
            continue
        seats = BK.seats_for(banking, (routes or {}).get(cid))
        for v, s in sorted(seats.items()):
            if s.get("code") == code:
                kind, words = BK.owed(cid, log_entries, seats, v, check_of(cid) if check_of else None)
                items.append((cid, v, kind, words))
    return items


def worklist_asks(items, now, last=None):
    """{key: line}: what the worklist adds to what wakes the seat: the set of things it owes. A change wakes it, and the
    same set wakes it again REMIND_HOURS after it was last shown. `last` is what the listener remembers of that:
    {"key": the set's key, "at": when it was shown}"""
    owe = sorted((cid, kind) for cid, _v, kind, _w in items if kind != "nothing")
    if not owe:
        return {}
    import hashlib
    h = hashlib.sha256(json.dumps(owe).encode("utf-8")).hexdigest()[:16]
    # CHANGED 2026-12-24 (Review 99, R99-6): the key held the number of the fixed six-hour span `now` lies in, so a set shown
    # just before a mark was shown again just after it. The key as it stood: "worklist:%s:%d" % (h, now // the hours)
    key = "worklist:%s" % h
    if isinstance(last, dict) and last.get("key") == key and isinstance(last.get("at"), (int, float)) \
            and 0 <= now - last["at"] < REMIND_HOURS * 3600:
        return {}
    return {key:
            "you owe %d thing(s) at banking: your worklist is below" % len(owe)}


def worklist_text(items):
    lines = ["YOUR BANKING WORKLIST: every card at banking you bank, and what is owed from you now (%d card(s); %d owe "
             "something):" % (len({c for c, *_ in items}), sum(1 for i in items if i[2] != "nothing"))]
    lines += ["  %s (you are %s): %s" % (cid, v, words) for cid, v, kind, words in items]
    return "\n".join(lines)


def look_queue(seat, cwd, remote, peek):
    """(status, text, remember) for the queue's part: 0 and what is newly asked, 3 and nothing, 2 and why it could not look"""
    rc, codes_text, _ = git("show", "%s/main:queue/SEAT_CODES.json" % remote, cwd=cwd)
    try:
        code = (json.loads(codes_text).get("seats") or {}).get(seat) if rc == 0 else None
    except ValueError:
        return 2, "main's queue/SEAT_CODES.json cannot be read", None
    if not code:
        return 3, "", None                              # a seat the table does not name hears its page alone
    rc, _, err = git("fetch", "--quiet", remote, "+refs/heads/%s:refs/remotes/%s/%s" % (QUEUE_BRANCH, remote, QUEUE_BRANCH), cwd=cwd)
    if rc != 0:
        if "couldn't find remote ref" in err:
            return 3, "", None                          # no queue's branch on this remote
        return 2, "the fetch of the queue's branch failed" + (": " + err.splitlines()[-1] if err else ""), None
    ref = "%s/%s" % (remote, QUEUE_BRANCH)
    rc, names, err = git("ls-tree", "--name-only", "%s:queue/cards" % ref, cwd=cwd)
    cards = {}
    for name in (names.split() if rc == 0 else []):
        if name.endswith(".json"):
            rc2, text, _ = git("show", "%s:queue/cards/%s" % (ref, name), cwd=cwd)
            try:
                cards[name[:-5]] = json.loads(text) if rc2 == 0 else None
            except ValueError:
                cards[name[:-5]] = None
            if cards[name[:-5]] is None:
                return 2, "the queue's card %s cannot be read" % name, None
    rc, log, _ = git("show", "%s:queue/SIGHTINGS.jsonl" % ref, cwd=cwd)
    entries = []
    for line in (log.splitlines() if rc == 0 else []):
        try:
            entries.append(json.loads(line))
        except ValueError:
            pass
    # CHANGED 2026-12-01 (Review 92; main's M104 point 1): the banking seats and main's routes to a substitute (M100) are
    # read by the round's own readers, banking.seats and banking.read_routes, and a route is kept only where the round
    # would not refuse it (banking.route_problems), the card's text read from its copy on the queue's branch (M101). The
    # routes were keyed by card here, so a card routed twice went to its last entry's substitute, where the round routes it
    # to neither, and a substitute was asked for a route the round refuses. The lines as they stood:
    #     banking = json.loads(bk) if rc == 0 else {}
    #     routes = {r["card"]: r for r in (json.loads(rt).get("routes") or []) if isinstance(r, dict)
    #               and isinstance(r.get("card"), str)} if rc == 0 else {}
    rc, bk, _ = git("show", "%s/main:queue/BANKING_SEATS.json" % remote, cwd=cwd)
    rc2, rt, _ = git("show", "%s/main:queue/ROUTES.json" % remote, cwd=cwd)

    def claim(cid):
        rc3, text, _ = git("show", "%s:queue/claims/%s.md" % (ref, cid), cwd=cwd)
        return text if rc3 == 0 else ""
    banking, routes = round_banking(bk if rc == 0 else None, rt if rc2 == 0 else None, cards, claim, entries)
    asks = queue_asks(cards, entries, code, banking, routes)
    # main's M87 D: the round's notices that concern the seat
    rc, nt, _ = git("show", "%s:queue/NOTICES.jsonl" % ref, cwd=cwd)
    notices = []
    for line in (nt.splitlines() if rc == 0 else []):
        try:
            notices.append(json.loads(line))
        except ValueError:
            pass
    try:
        branches = {b for b, c in (json.loads(codes_text).get("codes") or {}).items() if c == code}
    except ValueError:
        branches = set()
    asks.update(notices_for(notices, cards, code, banking, branches, routes))
    # ADDED 2026-12-01 (main's M105 point 1): the seat's whole banking worklist, printed with every report

    def check_of(cid):
        rc4, ck, _ = git("show", "%s:queue/checks/%s.json" % (ref, cid), cwd=cwd)
        try:
            return (json.loads(ck).get("banking") or {}) if rc4 == 0 else {}
        except (ValueError, AttributeError):
            return {}
    items = worklist(cards, entries, code, banking, routes, check_of)
    now = time.time()
    mem = memory(cwd)
    state_file = mem / ("%s.queue.json" % seat)
    state, why = recall(state_file, {"shown": []})
    if state is None:
        return 2, why, None
    shown = state.get("shown")
    if not isinstance(shown, list):
        return 2, "the listener's memory cannot be read (%s): what it holds as shown is not a list" % state_file, None
    # CHANGED 2026-12-24 (Review 99, R99-6): when the worklist was last shown is remembered beside what was shown, and a wake
    # by the page alone, which prints it too, counts as showing it
    last = state.get("worklist")
    due, key = worklist_asks(items, now, last), next(iter(worklist_asks(items, now)), None)
    asks.update(due)
    new = [k for k in sorted(asks) if k in due or k not in shown]

    def remembers(keys):
        keep = {"shown": sorted(k for k in keys if not k.startswith("worklist:"))}
        if key or last:
            keep["worklist"] = {"key": key, "at": now} if key else last
        text = json.dumps(keep)
        return None if peek else (lambda: state_file.write_text(text, encoding="utf-8"))
    if not new:                                     # main's M105: the worklist goes with a wake the page alone makes
        return 3, (worklist_text(items) if items else ""), (remembers(shown) if key else None)
    rc, head, _ = git("rev-parse", "--short=9", ref, cwd=cwd)
    text = "THE QUEUE ASKS SOMETHING OF YOU (%s, your code %s, the queue's branch at %s):\n" % (seat, code, head) + \
        "\n".join("  " + asks[k] for k in new) + ("\n" + worklist_text(items) if items else "")
    return 0, text, remembers(set(shown) | set(asks))


def look_seat_and_queue(seat, cwd, remote, peek):
    """the page and the queue together: 0 when either has something new, with both texts and both memories"""
    s1, t1, r1 = look_seat(seat, cwd, remote, peek)
    if s1 == 2:
        return s1, t1, r1
    s2, t2, r2 = look_queue(seat, cwd, remote, peek)
    if s2 == 2:
        return s2, t2, None
    if s1 == 3 and s2 == 3:
        return 3, "", None
    # CHANGED 2026-12-01 (main's M105 point 1): a wake by the page alone carries the seat's banking worklist too. The line
    # as it stood: text = "\n\n".join(x for x in (t1 if s1 == 0 else "", t2 if s2 == 0 else "") if x)
    text = "\n\n".join(x for x in (t1 if s1 == 0 else "", t2) if x)
    both = [r for r in (r1 if s1 == 0 else None, r2) if r]      # r2 with the worklist's own showing too (Review 99, R99-6)
    return 0, text, ((lambda: [r() for r in both]) if both else None)


def look_main(cwd, remote, peek):
    mem = memory(cwd)
    if mem is None:
        return 2, "there is no git repository here", None
    rc, _, err = git("fetch", "--quiet", "--prune", remote, cwd=cwd)
    if rc != 0:
        return 2, "the fetch failed: " + (err.splitlines()[-1] if err else ""), None
    rc, out, err = git("for-each-ref", "--format=%(refname:short) %(objectname:short=9)", "refs/remotes/%s" % remote, cwd=cwd)
    if rc != 0:
        # CORRECTED 2026-11-12 (Review 79's second round): the answer was read whatever git returned.  When the command timed
        # out the list was empty, every branch was reported as gone, and the memory was emptied.
        return 2, "the branches could not be listed" + (": " + err.splitlines()[-1] if err else " (git returned %d)" % rc), None
    heads = {}
    for line in out.splitlines():
        name, sha = line.split()
        if name not in ("%s/main" % remote, "%s/HEAD" % remote, remote):
            heads[name] = sha
    state_file = mem / "main.json"
    first = not state_file.is_file()
    old, why = recall(state_file, {})
    if old is None:
        return 2, why, None
    moved = ["%s  %s -> %s" % (n, old.get(n, "(new)"), s) for n, s in sorted(heads.items()) if old.get(n) != s]
    gone = ["%s  %s -> (gone)" % (n, s) for n, s in sorted(old.items()) if n not in heads]
    remember = None if peek else (lambda: state_file.write_text(json.dumps(heads), encoding="utf-8"))
    if first and heads:
        # the first look has nothing to compare with.  It used to remember the branches and say nothing, so what a seat had pushed
        # before the listener was first started was never reported (Review 79).  It now shows where every branch is, once.
        return 0, ("FIRST LOOK: nothing to compare with. These branches are on the remote now (names and commits only); what each holds since "
                   "you last read it is yours to check:\n" + "\n".join("  %s  %s" % (n, s) for n, s in sorted(heads.items()))), remember
    if not (moved or gone):
        if remember:
            remember()                      # nothing is shown, so nothing can be lost by storing now
        return 3, "", None
    return 0, "SEATS' BRANCHES HAVE MOVED (names and commits only; read each as its lane is read):\n" + "\n".join("  " + x for x in moved + gone), remember


def main(argv=None):
    ap = argparse.ArgumentParser(description="the listener between main and the seats (see docs/seats/README.md)")
    who = ap.add_mutually_exclusive_group(required=True)
    who.add_argument("--seat", metavar="NAME", help="your seat's name, as your page under docs/seats/ is named")
    who.add_argument("--main", action="store_true", help="main's side: watch every seat's branch")
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--peek", action="store_true")
    ap.add_argument("--interval", type=int, default=600, metavar="SECONDS")
    ap.add_argument("--remote", default="origin")
    ap.add_argument("--repo", default=".", help="the clone to look from (the current folder unless given)")
    a = ap.parse_args(argv)
    if a.seat and not re.fullmatch(r"[a-z0-9][a-z0-9-]*", a.seat):
        print("refused: a seat's name is lower-case letters, digits and hyphens", file=sys.stderr)
        return 2
    failures = 0
    while True:
        # CHANGED 2026-11-28 (main's M86 point 2): a seat hears the queue too. The call as it stood: look_seat(a.seat, ...)
        status, text, remember = look_main(a.repo, a.remote, a.peek) if a.main else look_seat_and_queue(a.seat, a.repo, a.remote, a.peek)
        if status == 0:
            print(text, flush=True)
            if remember:
                remember()                  # stored as read only once it has been shown
            return 0
        if status == 2:
            failures += 1
            if a.once or failures >= 3:
                print("the listener could not look: " + text, file=sys.stderr)
                return 2
        else:
            failures = 0
            if a.once:
                return 3
        time.sleep(max(1, a.interval))


if __name__ == "__main__":
    sys.exit(main())
