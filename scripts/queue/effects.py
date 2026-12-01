#!/usr/bin/env python3
"""The count by effect field (the roadmap's rule 4; docs/THE_ROADMAP_2026-12-01.md, locked by the author on 2026-12-01;
main's M103 point 1; register rows P-885 and P-887).

Rule 4: each card names the joint or row it bears on, or says none, and the ledger keeps the count by effect field; when
that count shows a line of work whose cards bear on no joint or row, main asks the author whether it pauses. The
roadmap's own steps are exempt.

The count, by seat (a seat's cards are its line of work): its cards by the first word of their `effect` (removes,
irreducible, conditions, adds, supports, refutes, or none), the banked ones (VERIFIED) in brackets, and how many bear on
a joint or row (their `touches` names a code the form reads: card_form.codes). A seat none of whose cards bears on one is
said on a line of its own, for main to ask the author. A card on one of the roadmap's steps names P-887, a register row,
and so bears on a row.

Left out: withdrawn cards, cards returned at intake (their form or custody failed, so what they say was never taken), and
a card refiled by a later card that is itself counted (the refile is counted in its place). A card whose text cannot be read is counted apart.

Each round prints the count before its last line, and writes it to the queue's branch as `queue/EFFECTS.json` (main's
M110: the ledger of the roadmap's step 1 cites that file). The command prints it from the queue's folder, reading each
card's text from its copy there (main's M101), as lines or, with --json, as the file is written:

    python3 scripts/queue/effects.py --queue-dir DIR [--json]
Exit 0."""
import collections
import importlib.util
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("card_form_for_effects", HERE / "card_form.py")
CF = importlib.util.module_from_spec(_spec)
sys.dont_write_bytecode = True
_spec.loader.exec_module(CF)

LEFT_OUT = ("WITHDRAWN", "RETURNED_AT_INTAKE")
COLUMNS = CF.EFFECTS + ("none",)
BANKED = "VERIFIED"
HEAD = "the count by effect field (the roadmap's rule 4)"


def effect_word(fields):
    """the effect field's first word, or none (an effect not of the form's words is counted none)"""
    words = (fields.get("effect") or "").split()
    return words[0].lower() if words and words[0].lower() in CF.EFFECTS else "none"


def bears(fields):
    """true when the card's `touches` names a joint or row: a code the form reads"""
    touches = (fields.get("touches") or "").strip()
    return touches.lower() != "none" and bool(CF.codes(touches))


def count(cards, texts):
    """{seat code: {"effects": Counter, "banked": Counter, "cards": n, "bear": n, "unread": [ids]}} over the counted
    cards; texts is {card id: the card's text, or None}"""
    # a refile counts in the card's place only if it is itself counted: a refile withdrawn or returned at intake never
    # took its place (Q0087, VERIFIED, refiled by Q0100, withdrawn: Q0087 is counted)
    refiled = {old for rec in cards.values() if rec.get("status") not in LEFT_OUT for old in rec.get("refiles") or []}
    out = {}
    for cid in sorted(cards):
        rec = cards[cid]
        if rec.get("status") in LEFT_OUT or cid in refiled:
            continue
        row = out.setdefault(rec["seat_code"], {"effects": collections.Counter(), "banked": collections.Counter(),
                                                "cards": 0, "bear": 0, "unread": []})
        text = texts.get(cid)
        if text is None:
            row["unread"].append(cid)
            continue
        fields = CF.read(text)[1]
        word = effect_word(fields)
        row["cards"] += 1
        row["effects"][word] += 1
        row["banked"][word] += rec.get("status") == BANKED
        row["bear"] += bears(fields)
    return out


def _cells(effects, banked):
    return ", ".join("%s %d%s" % (w, effects[w], " (%d banked)" % banked[w] if banked[w] else "")
                     for w in COLUMNS if effects[w]) or "no card read"


def lines(table):
    """the count as the round prints it"""
    total, total_banked = collections.Counter(), collections.Counter()
    for row in table.values():
        total.update(row["effects"])
        total_banked.update(row["banked"])
    n = sum(row["cards"] for row in table.values())
    out = ["%s: %d card(s) of %d seat(s), by effect, banked (%s) in brackets; withdrawn cards, cards returned at intake "
           "and refiled cards left out: %s" % (HEAD, n, len(table), BANKED, _cells(total, total_banked))]
    for seat in sorted(table):
        row = table[seat]
        unread = (" (%d not read: %s)" % (len(row["unread"]), ", ".join(row["unread"]))) if row["unread"] else ""
        out.append("  %s: %s; bear on a joint or row: %d of %d%s" % (seat, _cells(row["effects"], row["banked"]),
                                                                     row["bear"], row["cards"], unread))
    for seat in sorted(table):
        row = table[seat]
        if row["cards"] and not row["bear"]:
            out.append("  %s: none of its %d card(s) bears on a joint or row: main asks the author whether this line of "
                       "work pauses (the roadmap's rule 4)" % (seat, row["cards"]))
    return out


FILE = "EFFECTS.json"


def as_json(table):
    """(main's M110) the count as queue/EFFECTS.json holds it: per seat, its cards by the first word of `effect`, the
    banked ones (VERIFIED) apart, how many bear on a joint or row, and the cards whose text could not be read; and the
    totals"""
    seats, effects, banked = {}, collections.Counter(), collections.Counter()
    for seat in sorted(table):
        row = table[seat]
        effects.update(row["effects"])
        banked.update(row["banked"])
        seats[seat] = {"cards": row["cards"], "effects": {w: row["effects"][w] for w in COLUMNS if row["effects"][w]},
                       "banked": {w: row["banked"][w] for w in COLUMNS if row["banked"][w]},
                       "bear_on_a_joint_or_row": row["bear"], "unread": list(row["unread"])}
    return {"note": "the count by effect field (the roadmap's rule 4; main's M103 and M110), written by each round: per "
                    "seat, its cards by the first word of their effect, the banked (VERIFIED) apart, and how many bear on "
                    "a joint or row; withdrawn cards, cards returned at intake and cards refiled by a counted card are "
                    "left out. scripts/queue/effects.py",
            "total": {"cards": sum(r["cards"] for r in table.values()), "seats": len(table),
                      "effects": {w: effects[w] for w in COLUMNS if effects[w]},
                      "banked": {w: banked[w] for w in COLUMNS if banked[w]}},
            "seats": seats}


def read_dir(qdir):
    """(cards, texts) from the queue's folder: its records and the copies of the cards' texts (main's M101)"""
    import json
    qdir = pathlib.Path(qdir)
    cards, texts = {}, {}
    for f in sorted((qdir / "cards").glob("Q*.json")):
        try:
            rec = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if isinstance(rec, dict) and isinstance(rec.get("seat_code"), str):
            cards[f.stem] = rec
            copy = qdir / "claims" / ("%s.md" % f.stem)
            texts[f.stem] = copy.read_text(encoding="utf-8") if copy.is_file() else None
    return cards, texts


def main(argv):
    if "--queue-dir" not in argv or argv.index("--queue-dir") + 1 >= len(argv):
        print(__doc__)
        return 1
    cards, texts = read_dir(argv[argv.index("--queue-dir") + 1])
    if "--json" in argv:                               # main's M110: as queue/EFFECTS.json holds it
        import json
        print(json.dumps(as_json(count(cards, texts)), indent=1, sort_keys=True))
        return 0
    for line in lines(count(cards, texts)):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
