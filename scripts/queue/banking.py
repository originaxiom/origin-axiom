#!/usr/bin/env python3
"""The banking verdict files: sealed, then opened; two ACCEPTs bank (the framework's thin path, patch T9; draft 1 §§ 2.4,
4 and 9; docs/roles/BANKING.md; main's M54 to M56; register row P-885).

THE SEATS. `queue/BANKING_SEATS.json` names the two banking seats, V1 and V2, each by its seat code and its branch. Main
and the author fill it; while it names no seat, the runner banks nothing.

THE FILES, on each banking seat's own branch, under `relays/claims/banking/`:
  EXPECT_<card>.md     the seat's expectation, committed before it runs (K3);
  SEAL_<card>.txt      one line: the SHA-256 of the verdict file's exact bytes, committed before either verdict is opened;
  VERDICT_<card>.json  {card, card_commit, seat, verdict, reason, script, decisive, labels}: ACCEPT, RETURN or REFUSE, one
                       paragraph of reasons, the seat's own script {path, sha256, run_as, control}, its decisive lines,
                       and the labels of docs/seats/README.md section 12 for its evidence (main's M60). The three words
                       name results, not rulings: ACCEPT, that the seat's own recomputation agrees with the card's
                       decisive lines; REFUSE, that it does not; RETURN, that the card could not be decided as filed.
                       [ADDED 2026-11-29, main's M99] The seat's own script exits 0 when it ran and printed its decisive
                       lines, whatever the verdict; non-zero only when it could not compute. The verdict is said here,
                       not by the script's exit: the round refuses a run that exits non-zero.
  CORRECTION_<card>.json [ADDED 2026-11-29, main's M100] {card, verdict_sha256, script, reason}: a new script for the
                       sealed verdict, read when it names the sealed verdict, is sighted after it, passes the static
                       checks and, rerun, gives the sealed decisive lines; queue/README.md gives the rule.
                       [ADDED 2026-12-01, main's M105] Or, a residual-bound correction: when the sealed lines print
                       rounding residuals whose digits differ from machine to machine, the new script prints each
                       residual as the bound the sealed script tested, and is compared line for line with the sealed
                       script's own output on the runner: every token the same, except numbers whose absolute value is
                       below the bound the new line prints at that place. The verdict's word cannot move.

  ABSTAIN_<card>.json  [ADDED 2026-12-02, main's M114] {card, seat, why}: the seat abstains under D8; the round routes the
                       card to the substitute queue/BANKING_SEATS.json names, where route_problems finds nothing and main's
                       queue/ROUTES.json does not name the card; queue/README.md gives the rule.

THE RUNNER'S CHECK of one verdict:
  - the verdict hashes to its seal, and is the seat's (its code and the card's id and commit);
  - the expectation was sighted no later than the seal (K3);
  - BLIND (K1): the verdict was first sighted in a round after the one in which both seals were in. The sighting log is
    the runner's clock, and this is enforced at the resolution of its rounds: a seat opens its verdict only when the queue
    shows both seals, and a verdict pushed before that is seen in the same round as the last seal and refused;
  - the seat's own script is rerun at the verdict's commit, in T7b's sandbox (its own namespaces, as nobody), with its failing control, and must print the
    decisive lines it gives; it shares no file with the producer's (K2: rerunning the producer's script is reproduction,
    which the intake has done). Nor does it reach for the producer's computation another way (main's M71 point 1): its
    text, and that of the modules beside it that it imports, names neither the producer's decisive script nor its folder
    nor a file in it, and no file beside it is a renamed copy of one of the producer's. That sees only what is written
    plainly; the auditor's sample covers what it cannot see. These checks come before the rerun;
  - a verdict's check is kept, and its script not rerun, while its verdict, seal, expectation and the other seal's
    sighting stay the same (main's M71 point 3).

THE OUTCOME, once both verdicts hold (the runner's move alone, T1b):
  - two ACCEPTs: VERIFIED; but a card of main's own waits for a check from another family (§ 8), which neither banking
    seat gives when both share main's family and the peer's check did not;
  - two RETURNs: RETURNED; two REFUSEs: REFUSED;
  - any two that differ: SPLIT, settled by main on a seat's card, and by the auditor or the author on main's own (T1b).
  Decided here and said for main: RETURN beside REFUSE is a SPLIT, not a RETURN. Both seats said no, but for different
  reasons, and which one stands is a judgement.

A verdict that does not hold is reported, and the card stays AT_BANKING. A sealed verdict cannot be changed, so such a
card waits for main.

THE PEER NOTE is not sealed here: the runner must read it to grade it, and it sits on a public branch (T8). The banking
seats' blindness to it is the charter's rule K1, measured by the plants.

    python3 scripts/queue/banking.py VERDICT.json      # the verdict file's form; exit 0 when it holds
"""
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


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


QS = _load("queue_schema_for_banking", HERE / "queue_schema.py")
CF = _load("card_form_for_banking", HERE / "card_form.py")
CU = _load("custody_for_banking", HERE / "custody.py")
RR = _load("rerun_for_banking", HERE / "rerun.py")
PN = _load("peer_note_for_banking", HERE / "peer_note.py")
DIR = "relays/claims/banking/"
SEATS_FILE = ROOT / "queue" / "BANKING_SEATS.json"
VERDICTS = ("ACCEPT", "RETURN", "REFUSE")
# ADDED 2026-11-29 (main's M99): the rule the round's rerun of a seat's own script always held, now written. sm's script
# for Q0006 exited 3 by design, to say RETURN, and was refused every round for a rule no page gave
EXIT_RULE = ("a verdict's own script exits 0 when it ran and printed its decisive lines, whatever the verdict (ACCEPT, "
             "RETURN or REFUSE); non-zero only when it could not compute; the verdict is said in VERDICT_<card>.json, "
             "not by the exit (queue/README.md)")
EXITED = re.compile(r"the decisive script exited with (-?[0-9]+)")
FIELDS = ("card", "card_commit", "seat", "verdict", "reason", "script", "decisive", "labels")
# docs/seats/README.md section 12 (main's M60): a verdict names a result, not a ruling, and gives the labels of its evidence
LABELS = ("computed once", "reproduced", "recomputed independently", "recomputed on another family of model",
          "expectations committed first", "tested against planted errors", "checked by a person",
          "checked outside the project", "not independently checked")
HEX64 = re.compile(r"[0-9a-f]{64}")
OUTCOME = {("ACCEPT", "ACCEPT"): "VERIFIED", ("RETURN", "RETURN"): "RETURNED", ("REFUSE", "REFUSE"): "REFUSED"}


def paths(cid):
    # CHANGED 2026-11-29 (main's M100): the correction of a sealed verdict's script, a fourth file of the seat's
    return {"expect": "%sEXPECT_%s.md" % (DIR, cid), "seal": "%sSEAL_%s.txt" % (DIR, cid),
            "verdict": "%sVERDICT_%s.json" % (DIR, cid), "correction": "%sCORRECTION_%s.json" % (DIR, cid)}


# ADDED 2026-11-29 (main's M100 point 1): a correction of a sealed verdict, the seat's own, on its banking branch. A sealed
# verdict cannot change, and a verdict whose script cannot be run as it stands (sm2's Q0019 on importlib, sm's Q0006 on its
# exit) waited for ever. The correction names the sealed verdict by its SHA-256 and gives a new script for it; the verdict,
# its decisive lines and its word stay as sealed.
CORRECTION_KEYS = ("card", "reason", "script", "verdict_sha256")


# ADDED 2026-12-01 (main's M105 point 2; sm2's proposal of 2026-11-29): a residual-bound correction. Eleven of sm2's sealed
# verdicts print rounding residuals ("worst change 1.3e-15") whose digits depend on the CPU's vector kernels, so no rerun
# on the runner gives the sealed hash, and a correction cannot either. Such a correction's new script prints each residual
# as the bound its sealed script tested ("worst change 1e-12") and changes nothing else. The runner reruns the sealed
# script and the new one and compares their decisive lines token by token: every token the same, except a number of the
# sealed script's output whose absolute value is below the positive number the new line prints at that place. At least
# one residual must be so bounded; the count of lines must be the sealed count. The verdict's word is the sealed one.
# Two guards the builder adds, so that only a residual is bounded and the finding cannot move: a bound is below 1, and it
# is a number the sealed script itself writes (the bound it tested: "worst < 1e-10"). Without them "n = 3" could be
# printed as "n = 4", 3 being below 4.
TOKEN = re.compile(r"([-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?j?)")


def _tokens(line):
    return [t for t in TOKEN.split(line) if t != ""]


def _number(token):
    try:
        return complex(token) if TOKEN.fullmatch(token) else None
    except ValueError:
        return None


# CHANGED 2026-12-01 (main's M107): a bound is one a script tests, not one it writes anywhere: a literal inside a comparison,
# a tolerance keyword (atol, rtol, tol, eps), or a name given a literal and compared. A bound printed and never tested
# no longer counts, which M107's "a bound the new script tests" needs, the new script printing its bounds. The function
# as it stood returned every literal between 0 and 1 in the text.
TOLERANCE_KEYWORDS = ("atol", "rtol", "tol", "eps")


def tested_bounds(source):
    """the positive numbers below 1 that a script tests against: literals in its comparisons, in tolerance keywords, and
    held by names that its comparisons read"""
    import ast
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError):
        return set()

    def consts(node):
        return {float(n.value) for n in ast.walk(node) if isinstance(n, ast.Constant) and type(n.value) in (int, float)
                and 0 < n.value < 1}
    named = {}
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
            named.setdefault(n.targets[0].id, set()).update(consts(n.value) if isinstance(n.value, (
                ast.Constant, ast.UnaryOp)) else set())
    out = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Compare):
            out |= consts(n)
            out |= {v for x in ast.walk(n) if isinstance(x, ast.Name) for v in named.get(x.id, ())}
        elif isinstance(n, ast.keyword) and n.arg in TOLERANCE_KEYWORDS:
            out |= consts(n.value)
    return out


def _precision(token):
    """the unit of the last digit a number is printed to: 1e-9 for "32.172564246", 1e-11 for "1.3e-10", 1 for "33" """
    m = re.fullmatch(r"[-+]?(\d*)(?:\.(\d*))?(?:[eE]([-+]?\d+))?j?", token)
    if not m:
        return None
    return 10.0 ** (int(m.group(3) or 0) - len(m.group(2) or ""))


def _same(x, y):
    return abs(x - y) <= 1e-9 * max(abs(x), abs(y))


def _disclosed(reason, *values):
    """true when the correction's reason names one of these numbers (main's M107: each difference disclosed)"""
    named = [_number(t) for t in TOKEN.findall(reason or "")]
    return any(n is not None and n.imag == 0 and _same(n.real, v) for n in named for v in values)


BELOW = "below "


def bound_problems(sealed_run, new_run, n_sealed, tested=None, added=None, reason=None):
    """([reasons], [each difference accepted, in words]): the comparison of the sealed script's decisive lines on the
    runner (sealed_run) with the new script's (new_run), both as printed, their spaces squeezed. Every token the same,
    except (main's M105) a number below a bound printed in its place that the sealed script tests (`tested`), and
    (main's M107) a number the sealed script tests against a tolerance, printed to that tolerance's precision and rounding
    to it, or a residual below a bound printed in its place that the new script tests (`added`); each of these two
    named in the correction's `reason`. The word "below" may stand before a bound, and before nothing else (Review 99, R99-3).
    A correction may round alone and bound nothing (R99-4). `tested` None reads no guard."""
    if len(sealed_run) != n_sealed:
        return ["the sealed script prints %d decisive lines on the runner; the verdict seals %d"
                % (len(sealed_run), n_sealed)], []
    if len(new_run) != len(sealed_run):
        return ["the new script prints %d decisive lines; the sealed script %d" % (len(new_run), len(sealed_run))], []
    bad, done = [], []
    for i, (a_line, b_line) in enumerate(zip(sealed_run, new_run), 1):
        a, b = _tokens(a_line), _tokens(b_line)
        if len(a) != len(b):
            bad.append("line %d: the new line does not keep the sealed line's words and numbers in place" % i)
            continue
        below = False
        for ta, tb in zip(a, b):
            if ta == tb:
                if below:                                       # Review 99 (R99-3): "n = 3" printed as "n = below 3"
                    bad.append("line %d: \"below\" stands before %s, which is not printed as a bound" % (i, tb.strip()))
                below = False
                continue
            if tb == ta + BELOW and _number(ta) is None:        # "worst " and "worst below ": the bound follows
                below = True
                continue
            x, y = _number(ta), _number(tb)
            if x is None or y is None:
                bad.append("line %d: %r is printed as %r, and only a number may be printed as its bound" % (i, ta, tb))
                below = False
                continue
            bound = y.imag == 0 and 0 < y.real < 1
            if bound and abs(x) < y.real:
                if tested is None or any(_same(y.real, t) for t in tested):
                    done.append("line %d: %s below %s" % (i, ta, tb))
                elif any(_same(y.real, t) for t in (added or ())):
                    if _disclosed(reason, y.real):
                        done.append("line %d: %s below %s, a bound the new script tests (M107)" % (i, ta, tb))
                    else:
                        bad.append("line %d: the bound %s, a test the new script adds, is not disclosed in the "
                                   "correction's reason (M107)" % (i, tb))
                else:
                    bad.append("line %d: the bound %s is not one the sealed script tests, nor one the new script tests"
                               % (i, tb))
            elif bound and (below or tested is None or any(_same(y.real, t) for t in (tested or set()) | set(added or ()))):
                bad.append("line %d: %s is not below the bound %s" % (i, ta, tb))
            else:
                u = _precision(tb)
                tols = [t for t in (tested or ()) if u and _same(u, 10.0 ** math.floor(math.log10(t) + 1e-12))]
                if not below and x.imag == 0 and y.imag == 0 and tols and abs(x.real - y.real) <= u / 2 * (1 + 1e-9):
                    if _disclosed(reason, y.real, *tols):
                        done.append("line %d: %s rounds to %s, to the precision of the tolerance %g (M107)"
                                    % (i, ta, tb, tols[0]))
                    else:
                        bad.append("line %d: %s (printed to the precision of %g) is not disclosed in the correction's "
                                   "reason (M107)" % (i, tb, tols[0]))
                else:
                    bad.append("line %d: %s is printed as %s: not below it as a bound, and not its value to a tested "
                               "tolerance's precision" % (i, ta, tb))
            below = False
        if below:                                               # the same fault at the line's end
            bad.append("line %d: \"below\" stands before nothing" % i)
    if not bad and not done:
        bad.append("no residual is printed as its bound and no number is rounded: the new lines are the sealed script's own")
    return bad, done


def _hash_alone(res):
    """true when a rerun ran, exited 0 and failed only on its decisive lines' count and hash"""
    return bool(res.get("decisive")) and bool(res.get("reasons")) and all(
        r.startswith("the decisive lines are ") for r in res["reasons"])


def correction_problems(c, cid, seal_text):
    """the correction's form, held to the card and the sealed verdict: [] when it holds"""
    if not isinstance(c, dict) or tuple(sorted(c)) != CORRECTION_KEYS:
        return ["it holds exactly %s" % ", ".join(CORRECTION_KEYS)]
    bad = []
    if c["card"] != cid:
        bad.append("it is for %r, not %s" % (c["card"], cid))
    if not isinstance(c["verdict_sha256"], str) or c["verdict_sha256"] != seal_text:
        bad.append("it names the verdict %r, and the sealed verdict is %s" % (c["verdict_sha256"], seal_text))
    if not isinstance(c["reason"], str) or len(c["reason"].strip()) < 12:
        bad.append("it says no reason")
    note_like = {"card": cid, "card_commit": "0" * 40, "peer_code": "fam1-v1-unset-01", "finding": "reproduced",
                 "script": c["script"], "decisive": {"lines": 1, "sha256": "0" * 16}, "note": "x"}
    bad += ["its " + b for b in PN.form_problems(note_like) if b.startswith("script")]
    return bad


def seats(path=SEATS_FILE, text=None):
    """{"V1": {"code", "branch"}, "V2": {...}} when both are named; {} while they are not. `text`, when given, is read in
    place of the file (main's M104: the listener reads main's file as fetched)"""
    try:
        d = json.loads(text if text is not None else pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    if not isinstance(d, dict):
        return {}
    out = {}
    for v in ("V1", "V2"):
        s = d.get(v) or {}
        if isinstance(s, dict) and isinstance(s.get("code"), str) and not QS.code_problems(s["code"]) \
                and isinstance(s.get("branch"), str) and s["branch"]:
            out[v] = {"code": s["code"], "branch": s["branch"]}
    if len(out) == 2 and (out["V1"]["code"] == out["V2"]["code"] or out["V1"]["branch"] == out["V2"]["branch"]):
        return {}                                   # Review 90: two seats on one branch are one seat's files
    return out if len(out) == 2 else {}


# ADDED 2026-11-29 (main's M100 point 2): a substitute banking seat for one card, named by main in queue/ROUTES.json and
# read each round as the settlements are: the card's V1 or V2 is replaced by the seat the route names, for that card alone.
ROUTES_FILE = ROOT / "queue" / "ROUTES.json"
ROUTES_REL = "queue/ROUTES.json"
ROUTE_KEYS = ("branch", "card", "code", "replaces", "why")


def read_routes(path=ROUTES_FILE, text=None):
    """({card id: route}, problems): main's queue/ROUTES.json, its form
    {"note": ..., "routes": [{"card": <id>, "replaces": "V1" | "V2", "code": <the substitute's code>,
                              "branch": <its banking branch>, "why": <text>}]}. A card routed twice is routed by neither.
    `text`, when given, is read in place of the file (main's M104: the listener reads main's file as fetched)"""
    try:
        d = json.loads(text if text is not None else pathlib.Path(path).read_text(encoding="utf-8"))
    except OSError:
        return {}, []
    except ValueError:
        return {}, ["%s is not JSON" % ROUTES_REL]
    entries = d.get("routes", []) if isinstance(d, dict) else []
    named = [r.get("card") for r in entries if isinstance(r, dict)]
    out, bad = {}, []
    for i, r in enumerate(entries, 1):
        if not isinstance(r, dict) or tuple(sorted(r)) != ROUTE_KEYS:
            bad.append("route %d holds exactly %s" % (i, ", ".join(ROUTE_KEYS)))
            continue
        problems = []
        if not isinstance(r["card"], str) or not QS.ID.fullmatch(r["card"]):
            problems.append("its card %r is not a card's id" % (r["card"],))
        elif named.count(r["card"]) > 1:
            problems.append("%s is routed twice, so neither route holds" % r["card"])
        if r["replaces"] not in ("V1", "V2"):
            problems.append("it replaces %r, not V1 or V2" % (r["replaces"],))
        problems += QS.code_problems(r["code"], "its code")
        if not isinstance(r["branch"], str) or not QS.branch_ok(r["branch"]):
            problems.append("its branch %r is not a branch's name" % (r["branch"],))
        if not isinstance(r["why"], str) or len(r["why"].strip()) < 12:
            problems.append("it says no reason")
        if problems:
            bad.append("route %d: %s" % (i, "; ".join(problems)))
            continue
        out[r["card"]] = dict(r)
    return out, bad


# ADDED 2026-12-23 (main's M133): a route made after the other seat's verdict is open does not stand. On 2026-12-01 main
# routed V1's place on Q0016 and Q0099 to sm3 after V2's verdicts on both were sighted; sm3 then sealed while V2's verdict
# could be read, and K1 refuses V2's verdict for ever. The time a route was first read is the round's own: the entry the
# round writes in the card's history when it first reads the route and it stands (an abstention's route has had one since
# M114), or, for a route read before M133, the first file of the substitute's the round sighted on the card, since it
# looks at a substitute's branch only under a route.
LATE = "the other seat's verdict is open; a substitute's seal now would make it fail K1"
MAIN_ROUTED = re.compile(r"routed by queue/ROUTES\.json: (V1|V2) is (\S+) on (\S+) in place of (\S+)")
# The two routes of 2026-12-01, by the blob of the verdict they came after: they are read as they were (main's M133).
READ_BEFORE_M133 = {"Q0016": "2fb3e0c83883fce87dd2beb8c23c4a09307b8c83",
                    "Q0099": "6a503b65c4d62ec60448922b7e225a3586e5d68a"}


def main_routed_note(route, the_seats):
    """the history's note of a route of main's the round reads for the first time, and that stands"""
    return "routed by %s: %s is %s on %s in place of %s" % (
        ROUTES_REL, route["replaces"], route["code"], route["branch"], the_seats[route["replaces"]]["code"])


def route_read_at(rec, route, entries):
    """when the round first read this route (the same place, code and branch), or None when it has not"""
    at = [e["at"] for e in rec.get("history") or [] if e.get("status") == "AT_BANKING" and e.get("by") == "runner"
          for m in [MAIN_ROUTED.match(str(e.get("note") or "")) or ABSTAINED.match(str(e.get("note") or ""))]
          if m and m.group(1, 2, 3) == (route["replaces"], route["code"], route["branch"])]
    files = set(paths(route["card"]).values())
    at += [e["at"] for e in entries if e.get("branch") == route["branch"] and e.get("path") in files]
    return min(at) if at else None


def late_problems(rec, route, entries, the_seats):
    """[the reason] when the verdict of the seat the route does not replace was first sighted before the route was first
    read, else []. A route not read yet is late as soon as that verdict is sighted"""
    v = "V2" if route["replaces"] == "V1" else "V1"
    cid, branch = route["card"], (the_seats.get(v) or {}).get("branch")
    opened = [e for e in entries if e.get("branch") == branch and e.get("path") == paths(cid)["verdict"]]
    if not opened or READ_BEFORE_M133.get(cid) == opened[0].get("blob"):
        return []
    read = route_read_at(rec, route, entries)
    if read is not None and read <= opened[0]["at"]:
        return []
    return ["%s (%s's verdict was first sighted at %s, and the route %s)" % (
        LATE, v, opened[0]["at"], "was first read at %s" % read if read else "had not been read")]


# CHANGED 2026-12-23 (main's M133): `entries`, the sighting log, for the late route. It read:
# def route_problems(rec, route, card_text, cards, the_seats):
def route_problems(rec, route, card_text, cards, the_seats, entries=None):
    """why a route cannot stand for this card: its substitute produced the card, peered it, or is named by the card as
    built on (its premises on main name the seat, or a card of the seat's), or is the other banking seat; or, read against
    the sighting log `entries`, the other seat's verdict was open before the route was first read (late_problems)"""
    bad = []
    code, branch = route["code"], route["branch"]
    if code == rec["seat_code"]:
        bad.append("its substitute %s produced the card" % code)
    for e in rec.get("history") or []:
        if e.get("status") == "PEERED" and ("on %s at " % branch) in (e.get("note") or ""):
            bad.append("its substitute peered the card (%s)" % branch)
            break
    premises = CF.read(card_text or "")[1].get("premises on main", "") or ""
    built = set(QS.SEAT_CODE.findall(premises)) | {
        (cards.get(q) or {}).get("seat_code") for q in re.findall(r"\bQ[0-9]{4,}\b", premises)}
    if code in built:
        bad.append("the card is built on its substitute's work (its premises on main name %s or a card of its)" % code)
    other = the_seats.get("V2" if route["replaces"] == "V1" else "V1") or {}
    if code == other.get("code") or branch == other.get("branch"):
        bad.append("its substitute is the other banking seat")
    return bad + (late_problems(rec, route, entries, the_seats) if entries is not None else [])


# ADDED 2026-12-02 (main's M114): a banking seat that abstains under D8 says so in a file of its own, on its banking
# branch, and the round routes the card to the substitute that queue/BANKING_SEATS.json names, as a route in
# queue/ROUTES.json would, where route_problems finds nothing. Main's route wins; the route made is kept in the card's
# history, so that the round, the landing and the listener read it alike.
ABSTAIN_KEYS = ("card", "seat", "why")
ABSTAINED = re.compile(r"routed by an abstention: (V1|V2) is (\S+) on (\S+) in place of (\S+), which abstains "
                       r"\((\S+) on (\S+)\): (.*)", re.S)


def abstain_path(cid):
    return "%sABSTAIN_%s.json" % (DIR, cid)


def abstain_problems(d, cid, code):
    """what is wrong with a seat's abstention from card `cid`, the seat's code being `code`: its form {card, seat, why},
    the card's id, the seat's own code, and a why that names its reason (the premise of the seat's own the card rests on)"""
    if not isinstance(d, dict) or tuple(sorted(d)) != ABSTAIN_KEYS:
        return ["the abstention holds exactly %s" % ", ".join(ABSTAIN_KEYS)]
    bad = []
    if d["card"] != cid:
        bad.append("its card %r is not %s" % (d["card"], cid))
    if d["seat"] != code:
        bad.append("its seat %r is not the banking seat %s" % (d["seat"], code))
    if not isinstance(d["why"], str) or len(d["why"].strip()) < 12:
        bad.append("it says no reason")
    return bad


def substitute(path=SEATS_FILE, text=None):
    """{"code", "branch"} of the substitute banking seat queue/BANKING_SEATS.json names under "substitute", or None"""
    try:
        d = json.loads(text if text is not None else pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    s = d.get("substitute") if isinstance(d, dict) else None
    if isinstance(s, dict) and sorted(s) == ["branch", "code"] and not QS.code_problems(s["code"]) \
            and QS.branch_ok(s["branch"]):
        return {"code": s["code"], "branch": s["branch"]}
    return None


def routed_note(cid, v, sub, abstainer, why):
    """the history's note of a route made by an abstention, read back by `abstention_route`"""
    return "routed by an abstention: %s is %s on %s in place of %s, which abstains (%s on %s): %s" % (
        v, sub["code"], sub["branch"], abstainer["code"], abstain_path(cid), abstainer["branch"], " ".join(why.split()))


def abstention_route(rec):
    """the route an abstention made for this card, as its history keeps it (the last such entry, the runner's, at
    AT_BANKING: a note of another status or by another hand routes nothing), in the form of a route of queue/ROUTES.json,
    or None"""
    for e in reversed(rec.get("history") or []):
        m = ABSTAINED.match(str(e.get("note") or "")) if e.get("status") == "AT_BANKING" and e.get("by") == "runner" \
            else None
        if m:
            return {"card": rec.get("id"), "replaces": m.group(1), "code": m.group(2), "branch": m.group(3),
                    "why": "%s abstains: %s" % (m.group(1), m.group(7))}
    return None


def named_in_routes(path=ROUTES_FILE, text=None):
    """the cards queue/ROUTES.json names in any entry, a card routed twice among them: main's file speaks for them, so an
    abstention routes none of them"""
    try:
        d = json.loads(text if text is not None else pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return set()
    entries = d.get("routes", []) if isinstance(d, dict) else []
    return {r.get("card") for r in entries if isinstance(r, dict) and isinstance(r.get("card"), str)}


def card_routes(routes, cards, named=None):
    """{card id: route}: main's routes (queue/ROUTES.json, as read_routes keeps them), then, for a card main's file does
    not name, the route an abstention made, from the card's history (main's M114). Main's route wins"""
    named = set(routes) | set(named or ())
    out = dict(routes)
    for cid, rec in cards.items():
        if cid not in named and isinstance(rec, dict):
            r = abstention_route(rec)
            if r:
                out[cid] = r
    return out


def seats_for(the_seats, route):
    """the two banking seats of one card: the seats of queue/BANKING_SEATS.json, with a route's substitute in its place"""
    out = {v: dict(s) for v, s in the_seats.items()}
    if route and the_seats:
        out[route["replaces"]] = {"code": route["code"], "branch": route["branch"]}
    return out


def form_problems(v, rec=None, code=None):
    if not isinstance(v, dict):
        return ["the verdict is not a table"]
    missing = [f for f in FIELDS if f not in v]
    extra = sorted(set(v) - set(FIELDS))
    bad = (["fields missing: %s" % ", ".join(missing)] if missing else []) + \
          (["fields not in the schema: %s" % ", ".join(extra)] if extra else [])
    if missing:
        return bad
    if v["verdict"] not in VERDICTS:
        bad.append("verdict %r is not one of %s" % (v["verdict"], ", ".join(VERDICTS)))
    if not isinstance(v["labels"], list) or not v["labels"] or any(l not in LABELS for l in v["labels"]):
        bad.append("labels is not a list of one or more of section 12's labels")
    if not isinstance(v["reason"], str) or not v["reason"].strip() or "\n\n" in v["reason"].strip() or len(v["reason"]) > 3000:
        bad.append("reason is not one paragraph of 1 to 3000 characters")
    note_like = {"card": v["card"], "card_commit": v["card_commit"], "peer_code": v["seat"], "finding": "reproduced",
                 "script": v["script"], "decisive": v["decisive"], "note": "x"}
    bad += [b.replace("peer_code", "seat") for b in PN.form_problems(note_like) if "finding" not in b]
    if rec is not None and not bad:
        if v["card"] != rec["id"] or v["card_commit"] != rec["commit"]:
            bad.append("the verdict is not for this card at its sealed commit")
        if code is not None and v["seat"] != code:
            bad.append("the verdict's seat %s is not the banking seat %s" % (v["seat"], code))
        if v["seat"] == rec["seat_code"]:
            bad.append("a banking seat does not bank a card of its own (D8)")
    return bad


def _at(root, ref, path):
    """(the commit that last changed path on ref, the blob) or (None, None)"""
    r = subprocess.run(["git", "log", "-1", "--format=%H", ref, "--", path], cwd=root, capture_output=True, text=True)
    c = r.stdout.strip()
    if r.returncode != 0 or not c:
        return None, None
    b = subprocess.run(["git", "rev-parse", "%s:%s" % (c, path)], cwd=root, capture_output=True, text=True)
    return (c, b.stdout.strip()) if b.returncode == 0 else (None, None)


def sightings(root, entries, cid, the_seats, at):
    """the log's new lines for the banking files of one card on both seats' branches"""
    new = []
    for v, s in sorted(the_seats.items()):
        for kind, path in sorted(paths(cid).items()):
            commit, _ = _at(root, "origin/" + s["branch"], path)
            if commit:
                e = CU.sight(root, entries + new, s["branch"], commit, path, kind, at)
                if e:
                    new.append(e)
    return new


def check_verdict(root, cid, rec, card_text, s, entries, other_seal_at, limit=RR.TIME_LIMIT, prefix=None,
                  allow_static=False, cached=None, run=True):
    """{ok, verdict, reasons, rerun, key}: one banking seat's verdict on one card. `cached` is the check a past round made;
    it is kept, and nothing is rerun, while the verdict, the seal, the expectation and the other seal's sighting are the
    same (main's M71 point 3: a filed seat's script runs once, not every round). A check whose run could not happen (HEAVY)
    carries no key, so the next round makes it again (Review 99, R99-1)"""
    out = {"ok": False, "verdict": None, "reasons": [], "rerun": None}
    ref, p = "origin/" + s["branch"], paths(cid)
    found = {k: _at(root, ref, path) for k, path in p.items()}
    if not found["verdict"][0]:
        return dict(out, reasons=["no verdict opened yet"])
    # CHANGED 2026-11-29 (Review 90): the run's mode is part of the key, so a check made with the static guard is not kept
    # for a round in the sandbox. The line as it stood had no mode.
    key = [found["verdict"][1], found["seal"][1], found["expect"][1], other_seal_at, "static" if allow_static else "sandbox",
           found["correction"][1]]                # main's M100: a correction is part of what the check was made on
    if isinstance(cached, dict) and cached.get("key") == key:
        return cached
    out["key"] = key
    seen = {k: CU.first_sighting(entries, s["branch"], p[k], blob) for k, (_, blob) in found.items() if blob}
    if "seal" not in seen or seen.get("seal") is None:
        return dict(out, reasons=["the verdict has no seal sighted before it"])
    seal_text = subprocess.run(["git", "show", "%s:%s" % (found["seal"][0], p["seal"])], cwd=root, capture_output=True,
                               text=True).stdout.strip()
    raw = subprocess.run(["git", "cat-file", "blob", found["verdict"][1]], cwd=root, capture_output=True).stdout
    if not HEX64.fullmatch(seal_text) or hashlib.sha256(raw).hexdigest() != seal_text:
        out["reasons"].append("the verdict does not hash to its seal")
    if seen.get("expect") is None:
        out["reasons"].append("no expectation was sighted (K3)")
    elif seen["expect"]["at"] > seen["seal"]["at"]:
        out["reasons"].append("the expectation was sighted after the seal (K3)")
    last_seal = max(seen["seal"]["at"], other_seal_at or "9999")
    if seen.get("verdict") is None or other_seal_at is None or seen["verdict"]["at"] <= last_seal:
        out["reasons"].append("the verdict was opened before both seals were in (K1): it was first sighted in the round "
                              "of the last seal, or before")
    try:
        v = json.loads(raw.decode("utf-8"))
    except ValueError:
        return dict(out, reasons=out["reasons"] + ["the verdict is not JSON"])
    out["verdict"] = v.get("verdict") if isinstance(v, dict) else None
    out["reasons"] += form_problems(v, rec, s["code"])
    if out["reasons"]:
        return out
    # ADDED 2026-11-29 (main's M100 point 1): a correction, when the seat filed one, gives the script the verdict is
    # checked with, at the correction's commit; the verdict, its decisive lines and its word are the sealed ones
    script_commit, where = found["verdict"][0], "the verdict's commit"
    sealed = v
    if found["correction"][0]:
        cname = "%sCORRECTION_%s.json" % (DIR, cid)
        try:
            corr = json.loads(subprocess.run(["git", "cat-file", "blob", found["correction"][1]], cwd=root,
                                             capture_output=True).stdout.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            corr = None
        why = correction_problems(corr, cid, seal_text)
        if not why and (seen.get("correction") is None or seen["correction"]["at"] <= seen["verdict"]["at"]):
            why.append("it was not sighted after the verdict it corrects")
        if why:
            return dict(out, reasons=["the correction %s is refused: %s" % (cname, "; ".join(why))])
        v = dict(v, script=corr["script"])
        script_commit, where = found["correction"][0], "the correction's commit"
        out["corrected"] = {"commit": script_commit, "script": corr["script"], "reason": corr["reason"]}
    blob = subprocess.run(["git", "cat-file", "blob", "%s:%s" % (script_commit, v["script"]["path"])], cwd=root,
                          capture_output=True)
    if blob.returncode != 0 or hashlib.sha256(blob.stdout).hexdigest()[:16] != v["script"]["sha256"]:
        return dict(out, reasons=["the seat's script at %s is not the one the %s hashes" % (
            where, "correction" if out.get("corrected") else "verdict")])
    m = CF.SCRIPT.match(CF.read(card_text)[1].get("decisive script", ""))
    producer = PN._files(root, rec["commit"], m.group(1)) if m else set()
    if PN._files(root, script_commit, v["script"]["path"]) & producer:
        return dict(out, reasons=["the seat's script shares a file with the producer's (K2)"])
    reach = PN.producer_reach(root, rec["commit"], m.group(1), script_commit, v["script"]["path"]) if m else []
    if reach:                                     # main's M71 point 1: a rerun passing as a recomputation
        return dict(out, reasons=["the seat's script reaches for the producer's computation (K2): %s" % "; ".join(reach)])
    if not run:                                   # the landing's check (T11, main's M72): the reruns are the runner's
        return dict(out, ok=True, rerun="left to the runner")
    note_like = {"script": v["script"], "decisive": v["decisive"]}
    res = RR.rerun(root, script_commit, PN._as_card(note_like), limit=limit, prefix=prefix,
                   allow_static=allow_static)
    out["rerun"] = res
    if res["status"] != "REPRODUCED" and out.get("corrected") and _hash_alone(res):
        # ADDED 2026-12-01 (main's M105 point 2): a correction whose lines differ from the sealed ones is read as a
        # residual-bound correction: the sealed script is rerun at the verdict's commit, and the new one is compared with
        # it line for line
        n_sealed = sealed["decisive"]["lines"]
        src = subprocess.run(["git", "cat-file", "blob", "%s:%s" % (found["verdict"][0], sealed["script"]["path"])],
                             cwd=root, capture_output=True)
        tested = tested_bounds(src.stdout.decode("utf-8", "replace")) if src.returncode == 0 else set()
        # ADDED 2026-12-01 (main's M107): the bounds the new script tests, and the correction's reason, which discloses
        new_src = subprocess.run(["git", "cat-file", "blob", "%s:%s" % (script_commit, v["script"]["path"])], cwd=root,
                                 capture_output=True)
        added = tested_bounds(new_src.stdout.decode("utf-8", "replace")) if new_src.returncode == 0 else set()
        why = out["corrected"]["reason"]
        a = RR.rerun(root, found["verdict"][0], PN._as_card({"script": sealed["script"], "decisive": sealed["decisive"]}),
                     limit=limit, prefix=prefix, allow_static=allow_static, accept=lambda lines: [])
        if a["status"] == "HEAVY":
            out.pop("key", None)                  # Review 99 (R99-1): the sealed script's run could not happen here
        if a["status"] != "REPRODUCED":
            return dict(out, reasons=["the seat's own run: %s; read as a residual-bound correction (main's M105), the "
                                      "sealed script cannot be rerun on the runner to compare with: %s" % (
                                          "; ".join(res["reasons"]), "; ".join(a["reasons"]) or a["status"])])
        b = RR.rerun(root, script_commit, PN._as_card(note_like), limit=limit, prefix=prefix, allow_static=allow_static,
                     accept=lambda lines: bound_problems(a["decisive_lines"], lines, n_sealed, tested, added, why)[0])
        first, out["rerun"], res = res, b, b
        # ADDED 2026-12-01 (main's M110 point 5): the check keeps the sealed script's lines on the runner beside the new
        # script's, so that a seat sees what was compared
        b["sealed_lines"] = RR.capped(a["decisive_lines"])
        if b["status"] == "REPRODUCED":
            out["corrected"]["residual_bounds"] = bound_problems(a["decisive_lines"], b["decisive_lines"], n_sealed,
                                                                 tested, added, why)[1]
        elif b.get("decisive_lines") is not None:
            return dict(out, reasons=["the seat's own run: %s; read as a residual-bound correction (main's M105), it does "
                                      "not hold: %s" % ("; ".join(first["reasons"]), "; ".join(b["reasons"]))])
    # ADDED 2026-12-24 (Review 99, R99-1): a run that could not happen (no sandbox, past the time limit, the hand-over of its
    # directory failed) says nothing of the verdict, and the key says only "sandbox"; it was kept, and never run again
    if res["status"] == "HEAVY":
        out.pop("key", None)
    if res["status"] != "REPRODUCED":
        # CHANGED 2026-11-29 (main's M99): a run that exited non-zero is refused with the rule it broke, said
        e = next((EXITED.search(r) for r in res["reasons"] if EXITED.search(r)), None)
        if e:
            return dict(out, reasons=["the seat's own run exited %s: %s" % (e.group(1), EXIT_RULE)])
        return dict(out, reasons=["the seat's own run: %s" % ("; ".join(res["reasons"]) or res["status"])])
    out["ok"] = True
    return out


# ADDED 2026-12-01 (main's M105 point 1): what a banking seat owes on a card at banking now, read from the round's sighting
# log and its last check of the seat's verdict, the same for the round's count and the seat's listener. The banking seats
# stood idle on about fifty cards: the listener reported new events only, so a card that went quiet (both seals in and no
# verdict opened, or a verdict or correction refused) was never shown again.
OWED = ("expectation", "seal", "verdict", "refused", "nothing")
OWED_WORDS = {"expectation": "its expectation, then its seal (K3)", "seal": "its seal",
              "verdict": "its verdict, to open now: both seals are in (K1)",
              "refused": "a new correction, or main's word: its verdict is refused by the round"}


def _seen(entries, branch, cid, kind):
    name = paths(cid)[kind].rsplit("/", 1)[-1]
    return any(e.get("what") == kind and e.get("branch") == branch and str(e.get("path", "")).rsplit("/", 1)[-1] == name
               for e in entries)


def owed(cid, entries, the_seats, v, check=None):
    """(kind, words): what the seat at `v` of the_seats (V1 or V2, a route's substitute in its place) owes on the card now.
    `check` is the round's last check of the card's verdicts ({V1: ..., V2: ...}, the card's checks file's "banking")"""
    s, other = the_seats[v], the_seats["V2" if v == "V1" else "V1"]
    if not _seen(entries, s["branch"], cid, "expect"):
        return "expectation", OWED_WORDS["expectation"]
    if not _seen(entries, s["branch"], cid, "seal"):
        return "seal", OWED_WORDS["seal"]
    if not _seen(entries, other["branch"], cid, "seal"):
        return "nothing", "nothing now: its seal is in, and %s's is not" % other["code"]
    if not _seen(entries, s["branch"], cid, "verdict"):
        return "verdict", OWED_WORDS["verdict"]
    g = (check or {}).get(v) if isinstance(check, dict) else None
    if isinstance(g, dict) and g.get("ok"):
        return "nothing", "nothing now: its verdict holds (%s)" % g.get("verdict")
    if isinstance(g, dict) and g.get("reasons") and g["reasons"] != ["no verdict opened yet"]:
        return "refused", "%s: %s" % (OWED_WORDS["refused"], "; ".join(map(str, g["reasons"]))[:900])
    return "nothing", "nothing now: its verdict is sighted, and the round has not checked it yet"


def outcome(rec, v1, v2, peer_other_family=None, the_seats=None):
    """the move the two verdicts decide, and its note: (status or None, note)"""
    pair = tuple(sorted((v1, v2)))
    status = OUTCOME.get((v1, v2)) if v1 == v2 else "SPLIT"
    if status == "VERIFIED" and rec["seat_code"] == QS.MAIN_CODE:
        fam = QS.MAIN_CODE.split("-")[0]
        banks_other = any(s["code"].split("-")[0] != fam for s in (the_seats or {}).values())
        if not banks_other and not peer_other_family:
            return None, "two ACCEPTs; a card of main's own waits for a check from another family (section 8)"
    return status, "the banking verdicts: %s and %s" % pair


def main(argv):
    v = json.loads(pathlib.Path(argv[0]).read_text(encoding="utf-8"))
    bad = form_problems(v)
    for b in bad:
        print(b)
    print("%d problem(s)" % len(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
