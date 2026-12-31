"""R105-7: the rules that stand before a look at nature, word for word.  A cold reader does not see that a rule has been turned round (Review 105 missed three of three), so a test holds them.
Whoever changes one of these on purpose changes it here in the same landing, and says so."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1]
flat = lambda p: re.sub(r"\s+", " ", (ROOT / p).read_text(encoding="utf-8"))
READY = ("By 31 January 2027 we have one statement that is ready to be compared with nature, or we say openly that we have none.",
         "1. It is said of a history that can last, or of no history at all. 2. It can turn out wrong. 3. The plain theory does not say it too. 4. We do not all know the answer already. *Where we do, only a no is worth anything.*",
         "1. What counts as a yes, as a no, and as neither, is written down before. 2. What is not on the sheet when it is sealed counts as not there. 3. It is done once, by a program that has been tried on made-up numbers.")
STOPS = ("**Not in force** before the author has said yes.", "*at the one look that the author has allowed*", "What is not on it when it is sealed counts as not there:", "after a no it is no excuse.** Nor: go to another history; choose the band anew; look a second time",
         "*a run that does not end is no look; one that ends is the look, whatever is found afterwards*", "**after three tries by three seats, or by 31 January 2027, whichever comes first.**", "a yes to line 1 ends nothing and shows little, for every one of us knows the books; a no is worth more.")
VOICES = ("**nature is against it: they grow** (the SM seat).", "| c | the history lies *inside,* beside our directions, and is not where we are | **we** |", "| f | one history, and not the sum of them all | **we.**")


def missing(text, rules): return [r for r in rules if text.count(r) < 1]


def test_the_rules_stand_word_for_word():
    assert missing(flat("docs/READY_TO_LOOK.md"), READY) == [] and missing(flat("docs/THE_PLAN.md"), STOPS) == [] and missing(flat("docs/WHO_SAID_IT.md"), VOICES) == []


def test_a_rule_turned_round_is_seen():
    a, b, c = (flat("docs/" + n + ".md") for n in ("READY_TO_LOOK", "THE_PLAN", "WHO_SAID_IT"))
    assert len(missing(a.replace("only a no is worth anything", "only a yes is worth anything"), READY)) == 1 and len(missing(b.replace("whichever comes first", "whichever comes last"), STOPS)) == 1 and len(missing(c.replace("nature is against it", "nature says so"), VOICES)) == 1
