#!/usr/bin/env python3
"""THE TOTAL-INPUTS SCOREBOARD (the owner's ruling of 2026-10-29, P-418; the borrowed-joints scaffold, P-661).

'0 of 19' alone hid the drift: a frame can reach more rows by borrowing more joints. This prints, beside '0 of 19', what
each frame borrows to reach what it claims -- every joint typed, counted once however many rows it feeds -- and the
identification price. Progress means these totals fall.

    python3 scripts/checks/inputs_scoreboard.py            # validate, print the headline (exit 1 on a defect)
    python3 scripts/checks/inputs_scoreboard.py --write    # also (re)write docs/TOTAL_INPUTS_SCOREBOARD.md
    python3 scripts/checks/inputs_scoreboard.py --check    # fail if the rendered page is stale
    python3 scripts/checks/inputs_scoreboard.py --selftest # planted defects must be caught

Data: docs/total_inputs_scoreboard.json. A joint typed FORCED-BY-MAIN or VERIFIED-BY-MAIN must name a row that exists in
THEOREM_REGISTRY or LAW_MAP (a T- name, or a quoted LAW_MAP title); everything else is BORROWED.

[ADDED 2026-12-01, main's M110] A frame may have joints "at one point" (`at_one_point`: a name and its joints): the
choices its read-out at one point adds to the frame on the whole. Frame C's is C10, the cusp depth (B1945): frame C on the
whole counts twelve borrowed joints, and at one point thirteen. Such a joint is never one of the frame's own joints.

[ADDED 2026-12-25, main's M164 and M166, P-915] A frame may CLAIM NO ROW and still be counted: `counts` holds how many choices and
whole numbers it has put in, one line for each time that changed, so that one sees it fall, or not. Borrowed joints are counted by the
rows they feed, and such a frame feeds none; all of its joints are counted instead, and with them the entries of the shared block that
`shared` names. THE LIST IS HELD AND NOT ONLY THE COUNT: one line of `counts` gives the whole `list`, each later one what went `out` and what
came `in`, and these together have to give the list as it stands. So one entry out and another in, the count the same, asks for a line
too, and is called a trade. A code that went out is not used again. Not seen: a line written over in place; git shows that. `head` is
one sentence that stands over the frame. Frame E, the closed histories, is the first of the kind.
"""
import copy, json, pathlib, re, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / "docs" / "total_inputs_scoreboard.json"
PAGE = ROOT / "docs" / "TOTAL_INPUTS_SCOREBOARD.md"
EARNED_TYPES = {"FORCED-BY-MAIN", "VERIFIED-BY-MAIN"}
BORROWED_TYPES = {"FORCED-CLAIMED", "CHOSEN", "FITTED", "MEASURED-INPUT", "ANSATZ", "REFUTED", "UNKNOWN"}


def _basis_exists(basis, reg, lm):
    names = re.findall(r"\bT-[A-Z0-9][A-Z0-9-]+", basis)
    titles = re.findall(r"(?<![A-Za-z])'([^']{6,}?)'(?![A-Za-z])", basis)   # an apostrophe inside a word opens no title
    if not names and not titles:
        return False
    # [2026-12-25, Review 100, R100-4: it asked whether the name stood anywhere in the text, so that one cut short passed.] A name is one
    # of the registry's, whole. A quotation in capitals begins a title of the law map, another stands in it; both end where a word ends
    rows = set(re.findall(r"\bT-[A-Z0-9][A-Z0-9-]+", reg))
    begins = lambda t: re.search(r"\*\*%s(?!\w)" % re.escape(t), lm, re.I)
    stands = lambda t: re.search(r"(?<!\w)%s(?!\w)" % re.escape(t), lm, re.I)
    return all(n in rows for n in names) and all(begins(t) if t == t.upper() else stands(t) for t in titles)


def validate(d, reg, lm):
    bad = []
    n = len(d["observables"])
    for key, fr in d["frames"].items():
        ids = [j["id"] for j in fr["joints"]]
        if len(ids) != len(set(ids)):
            bad.append("frame %s: a joint id twice" % key)
        for j in fr["joints"]:
            if j["type"] not in EARNED_TYPES | BORROWED_TYPES:
                bad.append("%s %s: unknown type %s" % (key, j["id"], j["type"]))
            if j["type"] in EARNED_TYPES and not _basis_exists(j.get("basis", ""), reg, lm):
                bad.append("%s %s: typed %s but its basis names no existing registry or law-map row" % (key, j["id"], j["type"]))
            if any(not (1 <= f <= n) for f in j.get("feeds", [])):
                bad.append("%s %s: feeds a row outside 1..%d" % (key, j["id"], n))
            if j.get("same_as"):
                # [R100-4: for a frame other than A and B it was looked up in B alone]
                if j["same_as"] not in {x["id"] for k, other in d["frames"].items() if k != key for x in other["joints"]}:
                    bad.append("%s %s: same_as %s does not exist" % (key, j["id"], j["same_as"]))
        if any(not (1 <= c <= n) for c in fr["claims"]):
            bad.append("frame %s: a claimed row outside 1..%d" % (key, n))
        # ADDED 2026-12-01 (main's M110): the joints a frame's read-out at one point adds, never the frame's own
        point = (fr.get("at_one_point") or {}).get("joints", [])
        pids = [j["id"] for j in point]
        if len(pids) != len(set(pids)):
            bad.append("frame %s at one point: a joint id twice" % key)
        for j in point:
            if j["id"] in ids:
                bad.append("frame %s: %s is a joint at one point and also of the frame on the whole" % (key, j["id"]))
            if j["type"] not in EARNED_TYPES | BORROWED_TYPES:
                bad.append("%s %s (at one point): unknown type %s" % (key, j["id"], j["type"]))
            if j["type"] in EARNED_TYPES and not _basis_exists(j.get("basis", ""), reg, lm):          # R101-5
                bad.append("%s %s (at one point): typed %s but its basis names no existing registry or law-map row" % (key, j["id"], j["type"]))
            if any(not (1 <= f <= n) for f in j.get("feeds", [])):
                bad.append("%s %s (at one point): feeds a row outside 1..%d" % (key, j["id"], n))
        bad += _count_problems(key, fr, d)
    for s in d["shared_block"]:
        if s["type"] not in BORROWED_TYPES | EARNED_TYPES:
            bad.append("shared %s: unknown type" % s["id"])
        if s["type"] in EARNED_TYPES and not _basis_exists(s.get("basis", ""), reg, lm):              # R101-5
            bad.append("shared %s: typed %s but its basis names no existing registry or law-map row" % (s["id"], s["type"]))
    return bad


def held(fr, d):
    """what a frame that claims no row has put in, {code: name}: each joint that is not earned, its own and the shared ones it stands on,
    and each whole number"""
    rows = [x for x in d["shared_block"] if x["id"] in fr.get("shared", [])] + fr["joints"]
    return {**{x["id"]: x["name"] for x in rows if x["type"] in BORROWED_TYPES}, **{n["id"]: n["name"] for n in fr.get("numbers", [])}}


def _two(codes):
    """(choices, whole numbers) among these codes: a joint is E04 or S01, a number is a word"""
    joints = sum(bool(re.fullmatch(r"[A-Z]{1,2}\d\d", c)) for c in codes)
    return joints, len(codes) - joints


def put_in(fr, d):
    """(choices, whole numbers) a frame that claims no row has put in"""
    return _two(held(fr, d))


def _words(choices, numbers):
    return "%d choice%s and %d whole number%s" % (choices, "" if choices == 1 else "s", numbers, "" if numbers == 1 else "s")


def _count_problems(key, fr, d):
    """main's M164 and M166: a frame is counted by the rows it claims or, claiming none, by all it puts in; and count and list agree"""
    if not fr.get("counts"):
        return ["frame %s claims no row and has no counts, so that nothing of it would be seen" % key] if not fr["claims"] else []
    bad, ids, counts = [], {j["id"] for j in fr["joints"]}, fr["counts"]
    if fr["claims"]:
        bad.append("frame %s: it claims rows and is counted as one that claims none" % key)
    if any(j.get("feeds") for j in fr["joints"]):
        bad.append("frame %s: a joint feeds a row, and the frame claims none" % key)
    if len({n["id"] for n in fr.get("numbers", [])}) != len(fr.get("numbers", [])):
        bad.append("frame %s: a whole number twice" % key)
    bad += ["frame %s: the number %s belongs to %s, which is not in the list" % (key, n["id"], n.get("of")) for n in fr.get("numbers", []) if n.get("of") not in ids]
    bad += ["frame %s: %s is not in the shared block" % (key, s) for s in fr.get("shared", []) if s not in {x["id"] for x in d["shared_block"]}]
    bad += ["frame %s: the count of %s names no arc" % (key, c["date"]) for c in counts if not re.search(r"\bB\d+\b", c.get("basis", ""))]
    bad += ["frame %s: a count of %s stands after one of %s" % (key, b["date"], a["date"]) for a, b in zip(counts, counts[1:]) if b["date"] < a["date"]]
    whole = [i for i, c in enumerate(counts) if "list" in c]
    if len(whole) != 1:
        return bad + ["frame %s: one line of the counts gives the whole list, and %d do" % (key, len(whole))]
    now, gone = dict(counts[whole[0]]["list"]), set()
    for i, c in enumerate(counts[whole[0]:]):
        if i:
            came, went = c.get("in", {}), c.get("out", [])
            if not came and not went:
                bad.append("frame %s: the count of %s says neither what went out nor what came in" % (key, c["date"]))
            bad += ["frame %s: %s goes out on %s and was not in the list" % (key, x, c["date"]) for x in went if x not in now]
            bad += ["frame %s: the code %s comes in on %s and was used before" % (key, x, c["date"]) for x in came if x in now or x in gone]
            gone |= set(went)
            now = {**{k: v for k, v in now.items() if k not in went}, **came}
        if _two(now) != (c["choices"], c["numbers"]):
            bad.append("frame %s: the count of %s says %d and %d, and its list holds %d and %d" % (key, c["date"], c["choices"], c["numbers"], *_two(now)))
    have = held(fr, d)
    if have != now:
        went, came = sorted(k for k in now if have.get(k) != now[k]), {k: v for k, v in have.items() if now.get(k) != v}
        bad.append("frame %s: the list has changed since the last count. Enter a line, with its date and basis: %s, out %s, in %s. (Where only the words of an entry "
                   "changed, change them in the line it came in with; where it is another entry, give it a new code.)" % (key, _words(*put_in(fr, d)), went, came))
    return bad


def _trade(c):
    """a line on which something went out and as much came in, or more"""
    return bool(c.get("out")) and len(c.get("in", {})) >= len(c["out"])


def _traded(c):
    """what the table says of a line on which something went out and something came in (R102-7: where more went out than came in, it said nothing)"""
    out, came = len(c.get("out", [])), len(c.get("in", {}))
    if not out or not came: return ""
    return "**a trade:** " if came >= out else "**%d traded, %d saved:** " % (came, out - came)


def _course(fr):
    """the counts in a line, oldest first: "17 and 3, then 16 and 2, now 14 and 2" """
    say = lambda c: ["%s" % c["say"]] if c.get("say") else []
    # R101-5: a line on which something came in is marked also where more went out: one of what went was a trade
    trade = lambda c: ["%s%d out, %d in" % ("a trade: " if _trade(c) else "", len(c["out"]), len(c["in"]))] if c.get("out") and c.get("in") else []
    c = ["%d and %d%s" % (x["choices"], x["numbers"], " (%s)" % "; ".join(say(x) + trade(x)) if say(x) + trade(x) else "") for x in fr["counts"]]
    return ", ".join([c[0], *("then " + x for x in c[1:-1]), "now " + c[-1]]) if len(c) > 1 else c[0]


def tally(d):
    out = {}
    shared = [s for s in d["shared_block"] if s["type"] in BORROWED_TYPES]
    for key, fr in d["frames"].items():
        if not fr["claims"]:                         # main's M164: counted by all it puts in, and not by the rows it feeds
            choices, numbers = put_in(fr, d)
            rows = [x for x in d["shared_block"] if x["id"] in fr.get("shared", [])] + fr["joints"]
            out[key] = {"claims": 0, "choices": choices, "numbers": numbers, "by_type": dict(Counter(x["type"] for x in rows if x["type"] in BORROWED_TYPES))}
            continue
        borrowed = [j for j in fr["joints"] if j["type"] in BORROWED_TYPES and set(j.get("feeds", [])) & set(fr["claims"])]
        by_type = Counter(j["type"] for j in borrowed) + Counter(s["type"] for s in shared)
        per_row = {r: sum(1 for j in borrowed if r in j.get("feeds", [])) + len(shared) for r in fr["claims"]}
        reach = sorted(((len(set(j["feeds"]) & set(fr["claims"])), j["id"], j["type"], j["name"]) for j in borrowed),
                       key=lambda x: (-x[0], x[1]))
        out[key] = {"claims": len(fr["claims"]), "borrowed": len(borrowed) + len(shared), "by_type": dict(by_type),
                    "per_row": per_row, "reach": reach}
        # ADDED 2026-12-01 (main's M110): the frame at one point counts its own joints and those its point adds
        point = [j for j in (fr.get("at_one_point") or {}).get("joints", [])
                 if j["type"] in BORROWED_TYPES and set(j.get("feeds", [])) & set(fr["claims"])]
        if fr.get("at_one_point"):
            out[key]["at_one_point"] = {"borrowed": out[key]["borrowed"] + len(point), "added": [j["id"] for j in point]}
    return out


def headline(d, t):
    parts = ["%d of 19 earned" % d["earned"], "identification price %d" % d["identification_price"]["count"]]
    for key in sorted(t):
        fr = d["frames"][key]
        if "choices" in t[key]:                      # main's M164
            parts.append("frame %s (%s): no row claimed, %s put in%s [%s]" % (key, fr["name"].split(":")[0], _words(t[key]["choices"], t[key]["numbers"]),
                         ", %s of the shared block among them" % ", ".join(fr["shared"]) if fr.get("shared") else "", _course(fr)))
            continue
        parts.append("frame %s (%s): %d rows claimed, %d borrowed joints [%s]%s" % (
            key, fr["name"].split(":")[0], t[key]["claims"], t[key]["borrowed"],
            ", ".join("%d %s" % (v, k.lower()) for k, v in sorted(t[key]["by_type"].items(), key=lambda kv: -kv[1])),
            "; at one point %d (%s added)" % (t[key]["at_one_point"]["borrowed"], ", ".join(t[key]["at_one_point"]["added"]))
            if "at_one_point" in t[key] else ""))
    return "inputs-scoreboard: " + " | ".join(parts)


def _who_stands_on_it(d):
    whole = [k for k in sorted(d["frames"]) if "shared" not in d["frames"][k]]
    part = ["frame %s on %s" % (k, ", ".join(d["frames"][k]["shared"]) + " alone" if d["frames"][k]["shared"] else "none of it") for k in sorted(d["frames"]) if "shared" in d["frames"][k]]
    return "; ".join(["frames %s stand on it" % ", ".join(whole), *part])


def _render_put_in(key, fr, tk):
    """a frame that claims no row: what it puts in, each once, and the count's course (main's M164 and M166)"""
    cell = lambda s: str(s).replace("|", "∣")
    L = ["", "## Frame %s — %s" % (key, fr["name"]), ""] + (["*%s*" % fr["head"], ""] if fr.get("head") else [])
    L += ["*Status:* " + fr["status"] + ".", "",
          "**Put in: %s** (%s)." % (_words(tk["choices"], tk["numbers"]), ", ".join("%d %s" % (v, k) for k, v in sorted(tk["by_type"].items()))) +
          (" %s of the shared block is among them." % ", ".join(fr["shared"]) if fr.get("shared") else ""), "",
          "| id | what is put in | type | register | basis |", "|---|---|---|---|---|"]
    L += ["| %s | (shared, see the shared block) | | | |" % s for s in fr.get("shared", [])]
    L += ["| %s | %s | %s | %s | %s |" % (j["id"], cell(j["name"]), j["type"], j.get("register", ""), cell(j.get("basis", ""))[:300]) for j in fr["joints"]]
    L += ["| %s | a whole number: %s | CHOSEN | | with %s |" % (n["id"], cell(n["name"]), n["of"]) for n in fr.get("numbers", [])]
    L += ["", "**The count, each time it changed** (P-915: it has to fall, and an entry that goes out while another comes in is a trade and not a saving; of two that go out while one comes in, one is traded and one is saved):", "",
          "| date | choices | whole numbers | out | in | basis |", "|---|---|---|---|---|---|"]
    for c in fr["counts"]:
        out, came = _traded(c) + ", ".join(c.get("out", [])), ", ".join(c.get("in", {})) + (" (%s)" % c["say"] if c.get("say") else "")
        L.append("| %s | %d | %d | %s | %s | %s |" % (c["date"], c["choices"], c["numbers"], out, cell(came), cell(c["basis"])))
    return L


def render(d, t):
    L = ["# THE TOTAL-INPUTS SCOREBOARD", "",
         "*Generated by `scripts/checks/inputs_scoreboard.py --write` from `docs/total_inputs_scoreboard.json`; do not edit by hand.*", "",
         "**The rule.** " + d["rule"], "",
         "**Headline.** " + headline(d, t).split(": ", 1)[1], "",
         "A joint is EARNED only if a banked theorem or law on main supplies it (FORCED-BY-MAIN, or VERIFIED-BY-MAIN for an "
         "exact identity checked but not proved); every other joint is BORROWED: CHOSEN, FITTED, MEASURED-INPUT, ANSATZ, "
         "FORCED-CLAIMED (a seat's word), REFUTED or UNKNOWN. A joint counts once however many rows it feeds. Progress means "
         "the borrowed totals fall.", "",
         "**The identification price:** %d (%s)." % (d["identification_price"]["count"], d["identification_price"]["basis"]), "",
         "## The shared block (%s)" % _who_stands_on_it(d), "", "| id | joint | type | basis | register |", "|---|---|---|---|---|"]
    for s in d["shared_block"]:
        L.append("| %s | %s | %s | %s | %s |" % (s["id"], s["name"], s["type"], s["basis"], s.get("register", "")))
    for key in sorted(d["frames"]):
        fr = d["frames"][key]; tk = t[key]; obs = d["observables"]
        if "choices" in tk:
            L += _render_put_in(key, fr, tk)
            continue
        L += ["", "## Frame %s — %s" % (key, fr["name"]), "", "*Status:* " + fr["status"] + ".", "",
              "Rows claimed: %s." % ", ".join(obs[c - 1] for c in fr["claims"])]
        for lab, k in (("Held out (sealed)", "held_out"), ("Graded an input", "graded_input"), ("No frame", "no_frame")):
            if fr.get(k):
                L.append("%s: %s." % (lab, ", ".join(obs[c - 1] for c in fr[k])))
        L += ["", "**Borrowed joints: %d** (%s), the shared block included." % (
            tk["borrowed"], ", ".join("%d %s" % (v, k2) for k2, v in sorted(tk["by_type"].items(), key=lambda kv: -kv[1]))), "",
              "| id | joint | type | rows fed | same as | register | basis |", "|---|---|---|---|---|---|---|"]
        for j in fr["joints"]:
            fed = len(set(j.get("feeds", [])) & set(fr["claims"]))
            L.append("| %s | %s | %s | %d | %s | %s | %s |" % (j["id"], j["name"].replace("|", "∣"), j["type"], fed,
                                                              j.get("same_as", ""), j.get("register", ""), j.get("basis", "").replace("|", "∣")[:300]))
        if "at_one_point" in tk:                      # main's M110
            L += ["", "**At one point: %d borrowed joints**, the frame's on the whole and these (%s):" % (
                tk["at_one_point"]["borrowed"], fr["at_one_point"]["name"]), "",
                  "| id | joint | type | rows fed | register | basis |", "|---|---|---|---|---|---|"]
            for j in fr["at_one_point"]["joints"]:
                L.append("| %s | %s | %s | %d | %s | %s |" % (j["id"], j["name"].replace("|", "∣"), j["type"],
                                                             len(set(j.get("feeds", [])) & set(fr["claims"])),
                                                             j.get("register", ""), j.get("basis", "").replace("|", "∣")[:300]))
        L += ["", "Borrowed joints per claimed row (shared block included): " +
              "; ".join("%s %d" % (obs[r - 1], v) for r, v in tk["per_row"].items()) + "."]
        L += ["", "**The joints to earn first (by rows released):** " +
              "; ".join("%s %s (%s, %d rows)" % (i, n, ty.lower(), k) for k, i, ty, n in tk["reach"][:8]) + "."]
    return "\n".join(L).replace("|  |", "| |") + "\n"


def load():
    return (json.loads(DATA.read_text(encoding="utf-8")), (ROOT / "docs" / "THEOREM_REGISTRY.md").read_text(encoding="utf-8"),
            (ROOT / "docs" / "LAW_MAP.md").read_text(encoding="utf-8"))


def with_a_made_up_frame():
    """(the board with a small made-up line in frame E's place, the registry, the law map): for the selftest and for the tests. What frame
    E puts in is main's to change, and a check of the machinery that leans on it turns when the list does (main's M170, 2026-12-25)"""
    d, reg, lm = load()
    shared = next(x for x in d["shared_block"] if x["id"] == "S01")
    names = {"E01": "the first choice", "E02": "the second choice", "E03": "the third choice"}
    d["frames"]["E"] = {
        "name": "a made-up line: it stands for no work of the record", "status": "made up", "head": "Nothing is meant by it.",
        "claims": [], "held_out": [], "graded_input": [], "no_frame": [], "shared": ["S01"],
        "joints": [{"id": i, "name": n, "type": "CHOSEN", "basis": "B2", "feeds": [], "register": "", "same_as": ""} for i, n in names.items()],
        "numbers": [{"id": "seven", "of": "E03", "name": "how many there are"}],
        "counts": [{"date": "2026-01-01", "choices": 6, "numbers": 2, "basis": "B1"},
                   {"date": "2026-01-02", "choices": 3, "numbers": 2, "basis": "B2", "list": {**names, "seven": "how many there are", "eight": "how wide it is"}},
                   {"date": "2026-01-03", "choices": 4, "numbers": 2, "basis": "B3", "say": "counted late", "in": {"S01": shared["name"]}, "out": []},
                   {"date": "2026-01-04", "choices": 4, "numbers": 1, "basis": "B4", "in": {}, "out": ["eight"]}]}
    return d, reg, lm


def selftest():
    """each planted defect has to be refused, and is counted here, not by hand (R100-4)"""
    assert not validate(*load()), validate(*load())
    d, reg, lm = with_a_made_up_frame()
    assert not validate(d, reg, lm), validate(d, reg, lm)
    joint = lambda f, i=0: lambda p: p["frames"][f]["joints"][i]
    a0, e0, e1 = joint("A"), joint("E"), joint("E", 1)
    plants = [
        ("a FORCED-BY-MAIN joint with a basis that does not exist", lambda p: a0(p).update(type="FORCED-BY-MAIN", basis="T-NO-SUCH-THEOREM")),
        ("a theorem's name cut short", lambda p: a0(p).update(type="FORCED-BY-MAIN", basis="T-FA-NOR")),
        ("a title of the law map cut short", lambda p: a0(p).update(type="FORCED-BY-MAIN", basis="LAW_MAP 'THE FRAME-ARC LA'")),
        ("a joint id twice", lambda p: p["frames"]["A"]["joints"].append(copy.deepcopy(a0(p)))),
        ("a feed outside the rows", lambda p: joint("B")(p).update(feeds=[99])),
        ("a same_as that no other frame has", lambda p: joint("C")(p).update(same_as="C02")),
        # ADDED 2026-12-01 (main's M110)
        ("a joint at one point counted in the frame on the whole", lambda p: p["frames"]["C"]["joints"].append(copy.deepcopy(p["frames"]["C"]["at_one_point"]["joints"][0]))),
        # ADDED 2026-12-25 (main's M164 and M166): the list of a frame that claims no row, changed with no new line; the third is a trade
        ("frame E: a choice taken off", lambda p: p["frames"]["E"]["joints"].pop(1)),
        ("frame E: a whole number that belongs to no choice", lambda p: p["frames"]["E"]["numbers"][0].update(of="E99")),
        ("frame E: a choice put in the place of another, the count the same", lambda p: e1(p).update(name="another choice")),
        ("frame E: a joint that feeds a row", lambda p: e0(p).update(feeds=[1])),
    ]
    for say, plant in plants:
        p = copy.deepcopy(d)
        plant(p)
        assert validate(p, reg, lm), "not caught: " + say
    t = tally(d); p = copy.deepcopy(d); p["frames"]["A"]["joints"][0]["type"] = "VERIFIED-BY-MAIN"
    p["frames"]["A"]["joints"][0]["basis"] = "T-FA-NORM"
    assert tally(p)["A"]["borrowed"] == t["A"]["borrowed"] - 1, "earning a joint did not lower the total"
    print("selftest: %d planted defects caught; earning one joint lowers the total by one" % len(plants))


def main(argv):
    if "--selftest" in argv:
        selftest(); return 0
    d, reg, lm = load()
    bad = validate(d, reg, lm)
    if bad:
        print("inputs-scoreboard: " + "; ".join(bad[:6])); return 1
    t = tally(d)
    if "--write" in argv:
        PAGE.write_text(render(d, t), encoding="utf-8")
    if "--check" in argv and (not PAGE.exists() or PAGE.read_text(encoding="utf-8") != render(d, t)):
        print("inputs-scoreboard: docs/TOTAL_INPUTS_SCOREBOARD.md is stale (run --write)"); return 1
    print(headline(d, t)); return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
