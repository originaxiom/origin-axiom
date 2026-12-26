#!/usr/bin/env python3
"""B2100 -- the foundation at version 1.71: what the record has answered since, and where the work stands (register rows P-320, P-138, P-605, P-610, P-730, P-839).

Every change is held here by its whole text: the place, what stood, what stands. `version_1_71` gives the version from 1.70 and stops if a place is not there exactly
once; `taken_back` gives 1.70 again, to the letter.

    python3 write_version_1_71.py            # says what of the version the page holds, and writes nothing
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
LOG_HEAD = "## 10. Version log"
HEADER_WAS, HEADER_IS = "**Version 1.70 · 2026-12-23 · canonical.**", "**Version 1.71 · 2026-12-26 · canonical.**"
SECTION_BEFORE = "## 1. The principle\n"
SECTION = '## 0a. Where the work stands since 2026-12-24 **[v1.71]**\n\nNew work picks no space (register row P-893). It takes from this page two records and their moves (GM1, GM2), the swap\nas an act (GM5c, one branch of an open fork), and that a closed history is a space over a surface (GM4); frame E also\nthat what is done may be undone (GM5b). SE1, SE2, SE3 and the frames of section 5 are not used in it; what was found\nwith them stands with its own scope. The line of argument, with everything that it puts in, is `docs/THE_ARGUMENT.md`;\nwhere each question stands, and what is not to be done again, is `docs/THE_PATH.md`; what is put in is counted on\n`docs/TOTAL_INPUTS_SCOREBOARD.md`. **On the status of an item of the foundation this page holds. On what is being worked\non, those three do.** Nothing of the sizes is in work.\n\n'
ROW_189_WAS, ROW_189_IS, ROW_189_TIMES = "unverified on main: row 189;", "unverified on main: read in B1457, with no harvest row of its own **[v1.71]**;", 5
ENTRY = "- **v1.71 · 2026-12-26 · B2100.** What the record has answered since version 1.69, and where the work stands now; read line beside line before it was built (M182). **No item is added and no status changes.** A new section 0a says what of this page the work since 2026-12-24 uses. *Answered or half answered:* the puncture of GM4 (Q0033, checked twice; that it follows from the carrier is a reading, accepted); half of FK5 (B1910); the bit that FK3 asked about (B1248); GAP5's constant, once σ is fixed (P-138); FK10 inside the family slot of E₈ (Q0043's two verdicts, P-610); four lines of what is computed nowhere yet (P-320, P-605). *Against another place of the page:* § 6 and the row FK12 (P-839); FK14's hand; § 9's closings. *Not known here until now:* B1988 in PF5 and FK16; the hand of the waves on closed histories (B2053, B2055, B2064) in GM5c (c); the scope of GAP2 and GAP3; P-893 in SE2. Five pointers to harvest row 189 name another R57 and are corrected (P-730). GM5b's word ADOPTED, which is none of the page's five, waits for the author.\n"
CHANGES = (          # (the place, what stood at 1.70, what stands at 1.71)
    ('GM4',
     'Main has not verified sm:B1380 (its lead L239 (a)).',
     "**[v1.71]** The puncture is verified (Q0033, checked twice, each time with other code): of the four surfaces whose group is free on two letters, the tick and the tick done twice are motions of the once-punctured torus alone, since a boundary's class in the first homology is zero there and on none of the other three, and no power of a matrix with no root of unity as eigenvalue keeps a class that is not zero. Read with P019's A5, the puncture then follows from the carrier and is no premise of its own. That words are kept faithfully, and that they are read on a surface, stay premises (R57); B1910 names what the first costs."),
    ('FK5',
     '| an observable that needs word order or the commutator |',
     '| an observable that needs word order or the commutator. **[v1.71]** Half of it is there (B1910, PROVED): at the common point tr[a, b] = −2, and an abelian carrier has +2, so the abelian quotient is out. A nilpotent one is not: H₃(ℤ) carries the point through Q₈. What is left to settle is whether iterated commutators may cancel |'),
    ('FK3',
     'and asks, without asserting it, whether the genesis books one of the three bits twice (sm:B1519 K7)',
     "and asked whether the genesis books one of the three bits twice (sm:B1519 K7); **[v1.71]** it does not: the bit of a pair (B1248, 2 − κ up to squares) and the mirror of the manifold are two bits (B1327's addendum of 2026-09-16)"),
    ('GAP5',
     'gravitational action with no free dimensionless constant (B1088)',
     'gravitational action, with no free dimensionless constant once its one number σ = ℓ/4G₃ is fixed, which has no anchor yet (B1088, **[v1.71]** scoped as that page is since 2026-11-19; L154)'),
    ('FK10',
     'One unit of end data at the weave\'s cusp is adopted as a working postulate, as Λ is: results that use it carry "given the unit".',
     'One unit of end data at the weave\'s cusp is adopted as a working postulate, as Λ is: results that use it carry "given the unit". **[v1.71]** Not inside the family slot of E₈: there no whole unit is allowed for any twist (both verdicts on Q0043, which was returned for another part). C8\'s count (v1.59) and W134\'s are one count, and C8 is to be read outside that slot.'),
    ("the frontier's list, class index",
     "- the class-index frame on m369 or s639 built from their own arithmetic (main's L229 (iii));",
     '- the class-index frame on m369 or s639: **[v1.71]** computed once, not zero on 40 and 72 modules (harvest row 1810), and not made again since;'),
    ("the frontier's list, m000",
     'the Gieseking manifold m000 in F-HE and F-AP (offered for computation);',
     "the Gieseking manifold m000 in F-HE and F-AP: **[v1.71]** computed once (harvest row 1814: F-HE's count is zero on m000 and its odd levels, F-AP is not defined there), PROVISIONAL until another family has computed it; it came back from the queue (Q0039);"),
    ("the frontier's list, the metallic maps",
     "- **[v1.6]** the fixed loci of the metallic trace maps component by component (B130's question with isolated components\n  allowed; the audit lane's AR4);",
     '- **[v1.6]** the fixed loci of the metallic trace maps component by component: **[v1.71]** curves and no isolated point at m = 2, 3, 4 (B1463) and at m = 1 to 6 (harvest rows 1810, 1822); for every m it is open;'),
    ("the frontier's list, dark matter",
     "(the cloud seat's memo 122 [the seat's, unverified on main: row 371, scheduled; v1.51] is NEGATIVE for the\n  root's forced gauge 2-torsion only; the web seat's A5);",
     "(the cloud seat's memo 122 is NEGATIVE for the\n  root's forced gauge 2-torsion only; **[v1.71]** the stronger census, memo 123, was run again on main and agrees entry for entry, B1208; the web seat's A5);"),
    ('§ 6 against the row FK12',
     'FK12 keeps the question of experience only.',
     '**[v1.71]** Of the closings FK12 keeps the question of experience only; its question of the register, whether what keeps the order of the letters is part of the state, stands as its row has it.'),
    ("FK14, v1.28's grade",
     "the number forced by the records' parities, the hand forced at the puncture;",
     "the number forced by the records' parities, **[v1.71]** and that there is a hand forced at the puncture; which one is not (both the empty condition, +3, and the full one, −3, are kept);"),
    ('PF5',
     "and on the record's own map no result yet returns to fix an input (B1867).",
     'and on the record\'s own map no result yet returned to fix an input (B1867). **[v1.71]** One loop has been closed since (B1988, PROVED): if what is read acts back by the moves\' own form, the readings that every move keeps are the common point and "nothing", and PF1 leaves out the second. So the one outcome is the common point. That it acts back in this way is a reading, and so the claim stays OPEN.'),
    ('GM5c, (c)',
     'An outcome of the whole is then either a point the mirror fixes, where every tick is a symmetry of what is observed and there is no hand; or a pair the mirror exchanges, where at either member the even ticks are what is observed.',
     'An outcome of the whole is then either a point the mirror fixes, where every tick is a symmetry of what is observed and *the point itself* has no hand; or a pair the mirror exchanges, where at either member the even ticks are what is observed. **[v1.71]** By B1988 it is the point. A hand of another kind is there all the same: not of the point, but of the waves on the closed histories with an odd number of swaps (B2053, B2055, B2064). The two are not to be read for one another.'),
    ('GAP3',
     '**So a count needs three things together: an order of the pieces, an open end, and a source or a flux of\n  the right sign.**',
     '**So a count needs three things together: an order of the pieces, an open end, and a source or a flux of\n  the right sign.** **[v1.71]** This is about counts of flat modules on a space whose sides are not exchanged. On the closed space of an odd history that has a hand, closed along its turn done twice, the net hand is one, with none of the three (B2064, PROVED).'),
    ('SE2',
     'That is not derived, and it is not counted as derived: the status stays CHOSEN, and the input budget keeps its bit until the weight delivers the condition or fails to.',
     'That is not derived, and it is not counted as derived: the status stays CHOSEN, and the input budget keeps its bit until the weight delivers the condition or fails to. **[v1.71]** New work since 2026-12-24 picks no thread (P-893) and uses neither SE1 nor SE2.'),
    ('GAP2',
     '- **GAP2, the ends.** Chiral counts live at cusps, which have continuous spectrum,',
     '- **GAP2, the ends.** **[v1.71]** In these frames, chiral counts live at cusps, which have continuous spectrum,'),
    ('FK16',
     'that naming the member is the convention of the hand. |',
     "that naming the member is the convention of the hand. **[v1.71]** If PF5's loop closes as B1988 reads it, the outcome is a point and not a pair, and this fork is empty; see GM5c (c) |"),
    ('§ 9, the closings (C18)',
     '| THEOREM_LEDGER | not part of the genesis: an input of F-MC (§5).',
     '| THEOREM_LEDGER | not part of the genesis: an input of F-MC (§5); **[v1.71]** retired as an explanation at v1.55 (§ 6).'),
)


def version_1_71(text):
    """the foundation's text at version 1.70 -> at version 1.71; stops if a place it writes to is not there once"""
    assert text.count(HEADER_WAS) == 1 and HEADER_IS not in text, "the line that names version 1.70 is not there once"
    i = text.index(LOG_HEAD)
    living, log = text[:i], text[i:]
    for place, was, now in CHANGES:
        assert living.count(was) == 1, "%s: what stood is there %d time(s), not once" % (place, living.count(was))
        living = living.replace(was, now)
    assert living.count(ROW_189_WAS) == ROW_189_TIMES, "the pointer to row 189 stands %d time(s)" % living.count(ROW_189_WAS)
    living = living.replace(ROW_189_WAS, ROW_189_IS)
    assert living.count("\n" + SECTION_BEFORE) == 1
    living = living.replace("\n" + SECTION_BEFORE, "\n" + SECTION + SECTION_BEFORE)
    assert log.count("\n- **v1.70 ") == 1, "the entry of version 1.70 is not there once"
    k = log.index("\n- **v1.70 ") + 1
    return (living + log[:k] + ENTRY + log[k:]).replace(HEADER_WAS, HEADER_IS)


def problems(text):
    """what of version 1.71 the page does not hold as written, by the place's name"""
    bad = [] if text.count(HEADER_IS) == 1 else ["not at 1.71"]
    bad += [place for place, _was, now in CHANGES if text.count(now) != 1]
    bad += ["section 0a"] if text.count(SECTION) != 1 else []
    bad += ["the pointers to row 189"] if text.count(ROW_189_IS) != ROW_189_TIMES else []
    return bad + (["the entry"] if text.count(ENTRY) != 1 else [])


def taken_back(text):
    """the page with version 1.71 taken back, to the letter"""
    for _place, was, now in reversed(CHANGES):
        text = text.replace(now, was)
    return text.replace(ROW_189_IS, ROW_189_WAS).replace(SECTION, "").replace(ENTRY, "").replace(HEADER_IS, HEADER_WAS)


if __name__ == "__main__":
    bad = problems((ROOT / "GENESIS.md").read_text(encoding="utf-8"))
    print("version 1.71 is on the page as written" if not bad else "not as written: " + ", ".join(bad))
