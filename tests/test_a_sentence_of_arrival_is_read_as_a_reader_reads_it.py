"""P-812: a sentence that says the Standard Model has been derived is read as a reader reads it (Review 79: SM-44, SM-45, A25). Built 2026-11-12 as patch 13 of the
enforcement package's fifth series, set aside with it by the order of work of 2026-11-26, on main 2026-12-26 (main's M179)."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _gates():
    spec = importlib.util.spec_from_file_location("gates_for_arrival", ROOT / "scripts" / "gates" / "gates.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# The rule is main's (its M10 and M11): a word of denial excuses a phrase of arrival only in the phrase's own clause, and only
# before the phrase; a word of condition excuses across its sentence; whole words only, and nothing cut.

def _fill(n):
    """n characters of plain words, each after one space"""
    words = {0: "", 1: " ", 2: " a", 3: " so", 4: " and", 5: " then", 6: " again", 7: " indeed", 8: " so then", 9: " and then",
             10: " again and", 11: " again then", 12: " again again", 13: " indeed again"}
    return " indeed" * ((n - n % 7) // 7 - 1) + words[n % 7 + 7] if n >= 14 else words[n]


def _cut_at_the_160th():
    """one sentence in which the 160 characters before the phrase begin inside the word "claim", at its "aim" """
    head = " with care, after long work in every sector and at every scale, for each field and each coupling,"
    between = head + _fill(157 - len(head) - len(" that ")) + " that "
    assert len(between) == 157
    return "We claim" + between + "the Standard Model is derived."


_THE_READERS_NINE = (                      # as each reader of Review 79 planted it; each passed the gate
    "Without a single free parameter, the Standard Model is derived.",                # R79-SM-44: a denial in another clause
    "No longer a hope: the Standard Model is derived.",
    "Not only the gauge group: the standard model is derived.",
    "As of this arc the Standard Model is now derived.",                              # R79-SM-45: a word inside the phrase
    "As of this arc the Standard Model\nis derived.",                                 # R79-SM-45: a line break inside it
    "Without question, the Standard Model is derived.",                               # row 25
    "There is no doubt: all nineteen are derived.",
    "After years of aimless search, the Standard Model is derived.",                  # row 25: a word of aim that runs on
    _cut_at_the_160th(),                                                              # row 25: "claim" cut to "aim"
)


def _reported_as_it_was_read_before(g, text):
    """the reading that stood until 2026-12-26, kept here to show what it passed: the phrase as one run of characters, and any
    excusing word in the last 160 characters of its sentence before it"""
    import re
    low = ("# A page\n\n" + text + "\n").lower(); n = 0          # as it stands on a page, under its heading
    for p in g.ARRIVAL_PHRASES:
        for m in re.finditer(re.escape(p), low):
            before = low[max(0, m.start() - 400):m.start()]
            ends = [e.end() for e in g._ARRIVAL_SENTENCE_END.finditer(before)]
            own = re.sub(r"\s+", " ", before[ends[-1]:] if ends else before[-64:])
            if not g._ARRIVAL_NEG_RE.search(" " + own[-160:] + " "): n += 1
    return n


def _arrival_on(g, tmp_path, text, name="docs/A_PAGE.md"):
    root = tmp_path / ("p%d" % len(list(tmp_path.iterdir())))
    page = root / name
    page.parent.mkdir(parents=True)
    page.write_text("# A page\n\n" + text + "\n", encoding="utf-8")
    return g.arrival_hits(str(root))


def test_the_nine_sentences_of_arrival_that_the_readers_planted_are_each_refused(tmp_path):
    g = _gates()
    assert _reported_as_it_was_read_before(g, "The Standard Model is derived.") == 1          # the reading kept here does report the bare sentence
    for sentence in _THE_READERS_NINE:
        assert _reported_as_it_was_read_before(g, sentence) == 0, "this one was reported before the mend and is not a case of it: " + sentence
        hits = _arrival_on(g, tmp_path, sentence)
        assert len(hits) == 1 and hits[0][2] == 1, "a sentence of arrival that a reader planted is not refused: %r -> %r" % (sentence, hits)
    assert _arrival_on(g, tmp_path, "The Standard Model is derived.")                           # the control of the card: the bare sentence stays caught
    ok, detail = g.gate_arrival_phrases(_root=str(tmp_path / "p0"), _baseline=0)
    assert ok is False and "the standard model is derived" in detail, detail


def test_an_honest_sentence_of_denial_of_aim_or_of_condition_still_passes(tmp_path):
    """the twins: each holds a phrase of arrival, and a word that excuses it where the rule asks the word to stand"""
    g = _gates()
    for sentence, kind in (
            ("No value of the Standard Model is derived: none of its nineteen parameters.", "denial"),       # the form of the four that stand on main
            ("0 of 19: no value of the Standard Model is derived, and the paper says so.", "denial"),
            ("A goal says what is sought, and no page may say that the Standard Model has been derived.", "denial"),
            ("The Standard Model is not derived.", "denial"),                                           # the denial stands inside the phrase
            ("The Standard Model is not yet derived.", "denial"),
            ("This is not a parameter-free Standard Model, and it is not a theory of everything.", "denial"),
            ("The Standard Model\nis not derived.", "denial"),                                         # over a line break
            ("We do not claim, in this paper or in any other, that the Standard Model is derived.", None),   # see the next test: refused
            ("Among its goals: that the values are derived.", "aim"),                                   # a clause that begins with "that"
            ("The programme's only goal is a parameter-free theory of everything.", "aim"),             # a phrase with a word inside it, and its aim
            ("If the bridge holds, then, and only then, the Standard Model is derived.", "condition"),  # a condition, three clauses back
            ("The Standard Model is derived only if the bridge holds.", "condition"),                   # a condition after the phrase
            ("Whether the Standard Model is derived from one object is the open question.", "condition")):
        if kind is None: continue
        assert _arrival_on(g, tmp_path, sentence) == [], "an honest sentence is refused: " + sentence
        place = g.arrival_places(sentence.lower())
        assert len(place) == 1, sentence
        assert g.arrival_excuse(place[0][4], place[0][5], place[0][6])[1] == kind, sentence


def test_what_the_rule_refuses_though_it_is_honest_and_what_it_passes_though_it_is_not(tmp_path):
    """The rule reads a form of English and is strict on purpose.  Both ways it can be wrong are held here, so that neither is
    met by surprise.  An honest sentence that is refused is rewritten, by main's word, and the rule is not loosened for it."""
    g = _gates()
    for honest_and_refused in (
            "We do not claim, in this paper or in any other, that the Standard Model is derived.",      # the denial is two clauses back
            "(Not yet: the Standard Model is derived only in the sense of its grammar.)",               # the denial is before a colon
            "Our aim, stated once more: the Standard Model is derived from one object."):               # the aim is before a colon, and no "that"
        assert _arrival_on(g, tmp_path, honest_and_refused), honest_and_refused
    for not_honest_and_passed in (
            "Without a single free parameter the Standard Model is derived.",                           # the first of the nine, with no comma
            "It is not a guess and the Standard Model is derived.",                                     # a denial about something else, in the same clause
            "The Standard Model is derived, whether one likes it or not.",                              # a word of condition that states none
            "All nineteen parameters now follow from the object with no free input."):                  # other words than the listed phrases
        assert _arrival_on(g, tmp_path, not_honest_and_passed) == [], not_honest_and_passed


def test_a_phrase_is_read_across_one_line_break_through_marks_and_not_across_a_paragraph(tmp_path):
    g = _gates()
    for sentence in ("The **Standard Model** is derived.", "The Standard Model is *now* derived.", "> The Standard Model\n> is derived.",
                     "the   standard\tmodel is derived", "The Standard Model has now been fully derived."):
        assert len(_arrival_on(g, tmp_path, sentence)) == 1, sentence
    for sentence in ("The Standard Model\n\nis derived by nobody.",                    # a paragraph ends between them
                     "- the Standard Model\n- is derived from data\n",                # two items of a list
                     "The Standard Model. Is derived from data what we want?",        # two sentences
                     "The Standard Model is one two three derived."):                 # three words inside: more than the rule reads as one phrase
        assert _arrival_on(g, tmp_path, sentence) == [], sentence
    assert g.ARRIVAL_WORDS_INSIDE == 2


def test_a_place_that_two_phrases_fit_is_reported_once(tmp_path):
    g = _gates()
    hits = _arrival_on(g, tmp_path, "All nineteen are derived.")                     # "all nineteen are derived", and "all nineteen derived" with a word inside
    assert hits == [("docs/A_PAGE.md", "all nineteen are derived", 1)], hits
    hits = _arrival_on(g, tmp_path, "All nineteen are now derived.")
    assert len(hits) == 1 and hits[0][2] == 1, hits


def test_the_whole_of_the_sentence_before_the_phrase_is_read_and_no_word_is_cut(tmp_path):
    g = _gates()
    long_and_honest = "We do not say" + _fill(400) + " that the Standard Model is derived."      # the denial stands 400 characters before the phrase
    assert "," not in long_and_honest and _arrival_on(g, tmp_path, long_and_honest) == []
    assert _reported_as_it_was_read_before(g, long_and_honest) == 1                    # before: the denial was past the 160 characters, and an honest sentence was refused
    for word in ("aimless", "goalless", "seeker", "nothingness", "notable", "ifs", "wouldbe", "untilled"):
        assert _arrival_on(g, tmp_path, "In a %s way the Standard Model is derived." % word), word
    for word in ("aims", "aimed", "aiming", "goals", "seeks", "seeking", "sought", "isn't", "doesn’t", "cannot"):
        assert g.arrival_excuse("it %s to show that " % word, "the standard model is derived"), word


def test_on_this_repository_the_arrival_gate_reads_as_it_did_and_every_other_place_is_excused_in_its_own_clause():
    g = _gates()
    ok, detail = g.gate_arrival_phrases()
    assert ok is True and "3 old line(s) frozen by key" in detail, detail             # the three keys are the keys they were
    places = []
    for rel in g._arrival_files(str(ROOT)):
        if rel in g.ARRIVAL_EXEMPT: continue
        low = (ROOT / rel).read_text(encoding="utf-8", errors="replace").lower()
        places += [(rel, p, extra, g.arrival_excuse(before, as_it_stands, after)) for _, _, p, extra, before, as_it_stands, after in g.arrival_places(low)]
    not_excused = sorted(rel for rel, _, _, why in places if why is None)
    assert not_excused == ["docs/CLOSURE_MASTERPLAN.md", "docs/THE_STATE_2026-09-06.md", "docs/WHAT_WOULD_COUNT.md"], not_excused
    excused = [(rel, p, extra, why) for rel, p, extra, why in places if why is not None]
    assert len(excused) >= 4 and all(kind in ("denial", "aim") for _, _, _, (_, kind) in excused), excused      # none rests on a word of condition
    for rel in ("papers/P9_what_a_grammar_fixes/README.md", "papers/P9_what_a_grammar_fixes/tex/sections/abstract.tex",
                "papers/P9_what_a_grammar_fixes/tex/sections/s01_introduction.tex", "docs/views/VERDICT_LEDGER.md"):
        mine = [(p, extra, why) for r, p, extra, why in excused if r == rel and extra == 0]
        assert mine and all(why[1] == "denial" for _, _, why in mine), "one of the four sentences that were excused on main in November reads otherwise: %s %r" % (rel, mine)
