"""A row of docs/POINT_REGISTER.md or docs/RELAY_LEDGER.md may be held by a stamp, ESCALATED(day: ... Review N ...). When Review N has been entered the
stamp is spent: what it promised for that review was done there, or it was not. `point-debt` looks at the stamp's day alone, says ok for 21 days more, and then
all rows stamped on one day fail on one day; `relay-debt` asks for a stamp and not for its day, so a relay stamped once is never asked about again. This names the spent stamps, holds their number to a ceiling that may only fall, and says when
the wall comes (2026-12-26; the reading of the documents for Review 100; register row P-885).

    python3 scripts/checks/spent_stamps.py            the rows, and the day
"""
import datetime
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "review"))
PAGES = {"point": ("docs/POINT_REGISTER.md", re.compile(r"^\|\s*(P-\d{3,4})\s*\|"), re.compile(r"\| (?:QUEUED|LEAD|OWNER) \|")),
         "relay": ("docs/RELAY_LEDGER.md", re.compile(r"^\|\s*`([^`]+)`"), re.compile(r"\| OPEN \|"))}
CEILING = {"point": 132, "relay": 60}                      # as found on 2026-12-26, for Review 98 (three relays: Review 74); lower it when they are worked off
LIVES = 21                                                 # days, as in point_debt.py
STAMP = re.compile(r"ESCALATED\(\s*(\d{4}-\d{2}-\d{2})([^)]*)\)")


def last_entered(root=ROOT):
    import documents
    seen = documents.entered((pathlib.Path(root) / documents.REVIEWS).read_text(encoding="utf-8"))
    return seen[-1][0] if seen else 0


def spent(text, name, last):
    """[(row, the review it waited for, the stamp's day)] of the open rows whose newest stamp names a review that has been entered"""
    _, row, is_open = PAGES[name]
    out = []
    for line in text.split("\n"):
        m, stamps = row.match(line), STAMP.findall(line)
        if not m or not stamps or not is_open.search(line):
            continue
        day, words = max(stamps, key=lambda s: s[0])
        named = [int(n) for n in re.findall(r"\bReview (\d+)\b", words)]
        if named and max(named) <= last:
            out.append((m.group(1), max(named), day))
    return out


def report(root=ROOT, ceiling=None):
    """(what is wrong, the sentence, {page: rows})"""
    last, ceiling, bad, parts, found = last_entered(root), ceiling or CEILING, [], [], {}
    for name, (rel, _, _) in PAGES.items():
        got = found[name] = spent((pathlib.Path(root) / rel).read_text(encoding="utf-8"), name, last)
        if len(got) > ceiling[name]:
            bad.append("%s: %d open rows are held by a stamp for a review that is over, above the ceiling of %d: say what was done there, or name one to come: %s" % (
                rel, len(got), ceiling[name], ", ".join(r for r, _, _ in got[-3:])))
        if got and name == "relay":
            parts.append("%d relay rows do, the oldest stamped %s, and relay-debt never asks again" % (len(got), min(d for _, _, d in got)))
        elif got:
            wall = min(datetime.date.fromisoformat(d) for _, _, d in got) + datetime.timedelta(days=LIVES + 1)
            n = sum(1 for _, _, d in got if datetime.date.fromisoformat(d) + datetime.timedelta(days=LIVES + 1) == wall)
            parts.append("%d %s rows wait for a review that is over (the last is %d); on %s %d of them have no stamp left" % (len(got), name, last, wall, n))
    return bad, "; ".join(parts) or "no row waits for a review that is over", found


if __name__ == "__main__":
    bad, said, found = report()
    print(said)
    for name, got in found.items():
        print("%s: %s" % (name, ", ".join(r for r, _, _ in got)))
    print("\n".join(bad))
    sys.exit(1 if bad else 0)
