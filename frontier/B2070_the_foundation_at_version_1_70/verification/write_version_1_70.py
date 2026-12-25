#!/usr/bin/env python3
"""B2070 -- the foundation at version 1.70: two open forks entered in section 8, FK17 and FK18.

Version 1.70 was written on the page on 2026-12-23 (S307c, commit 6b116ecff; register row P-890) without a script and without a
lock. This script is made after it (main's M158, 2026-12-25), from the page as that commit left it: it names each line the
version adds by its whole text, and gives version 1.70 from version 1.69 to the letter.

    python3 write_version_1_70.py            # checks that the page holds the version, and writes nothing
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
LOG_HEAD = "## 10. Version log"
HEADER_WAS, HEADER_IS = "**Version 1.69 · 2026-11-14 · canonical.**", "**Version 1.70 · 2026-12-23 · canonical.**"
FK17 = ("| FK17 **[v1.70]** | Which completeness principle closes the domain after a first distinction: finite "
        "identification (every record is identified at some finite depth), or the strong principle (the domain has no "
        "proper conservative extension). From Q0241, closed unbanked on 2026-12-19, as A132 checked it whole (register "
        "row P-890) | OPEN | With two or more records, either principle gives exactly one empty record (A132's C1, C2). "
        "Only the strong principle excludes, by itself, the empty domain and the single record that holds itself; its "
        "cost is that it is applied to an empty world. Finite looks cannot tell the two apart (C4), and no completeness "
        "premise derives existence from less than itself (C5). Settled by a reason from §1 that picks one, or by a "
        "computation the programme uses on which they differ |\n")
FK18 = ("| FK18 **[v1.70]** | Whether views can count: a view that merges equal entries (plain), or one that keeps how "
        "many there are (counting). From the same question and its check (register row P-890) | OPEN | The empty record "
        "does not depend on it: with two or more records, either principle of FK17 gives exactly one, plain or counting "
        "(A132's C1 and C2). The maximal whole does depend on it: with counting views it is the finitely branching "
        "rooted trees in which no node has two isomorphic child subtrees (C2), and with plain views it is another. §2's "
        "updates act on integer counts (GM1). Settled by a reason that views must, or must not, count; until then it is "
        "a choice to be priced |\n")
ENTRY = ("- **v1.70 · 2026-12-23 · S307c.** Two forks entered in §8, FK17 (which completeness principle) and FK18 "
        "(whether views can count), from Q0241 as A132 checked it whole (register row P-890). Both are open and neither "
        "is adopted. No other item is added and no status changes.\n")


def version_1_70(text):
    """the foundation's text at version 1.69 -> at version 1.70; stops if a place it writes to is not there once"""
    i = text.index(LOG_HEAD)
    living, log = text[:i], text[i:]
    assert "| FK17 " not in living and "| FK18 " not in living, "a row FK17 or FK18 stands already"
    rows = [l for l in living.split("\n") if l.startswith("| FK16 ")]
    assert len(rows) == 1, "the row FK16 stands %d time(s), not once" % len(rows)
    living = living.replace(rows[0] + "\n", rows[0] + "\n" + FK17 + FK18)
    assert log.count("\n- **v1.69 ") == 1, "the entry of version 1.69 is not there once"
    k = log.index("\n- **v1.69 ") + 1                      # each version's entry stands above the one before it
    text = living + log[:k] + ENTRY + log[k:]
    assert text.count(HEADER_WAS) == 1 and HEADER_IS not in text, "the line that names version 1.69 is not there once"
    return text.replace(HEADER_WAS, HEADER_IS)


if __name__ == "__main__":
    page = (ROOT / "GENESIS.md").read_text(encoding="utf-8")
    for name, line in (("the header", HEADER_IS), ("FK17", FK17), ("FK18", FK18), ("the log's entry", ENTRY)):
        print("%s stands %d time(s)" % (name, page.count(line)))
