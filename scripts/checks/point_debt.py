#!/usr/bin/env python3
"""point-debt — every point a review raises has a row, a disposition and a place in one queue (docs/POINT_REGISTER.md).

THE FAILURE THIS EXISTS TO STOP (the owner, 2026-10-13)
-------------------------------------------------------
"we come up with conclusions like the ones from this session, we clarify the picture, but fail to address all the points
we made, and get lost to one of the multiple things we have to deal with. then over and over."

A review or audit raises many points; the record banks the one being worked on and the others survive only as prose.
Relays (relay_debt.py), seat items (harvest_debt.py) and leads (lead_debt.py) are aged; a *point* was not.

THE RULE (checked here)
-----------------------
1. Every row `| P-NNN | date | source | point | DISPOSITION | where | moved |` has one of DONE, QUEUED, LEAD, OWNER,
   DECLINED, and a non-empty `where`.
2. The IDs run P-001 … P-N without gaps or repeats, and N >= FLOOR: a row cannot be deleted. Adding rows means raising
   FLOOR in the same commit (the lock checks FLOOR equals N).
3. DONE names something checkable: every arc ID B<n> it names has a frontier directory, every path it names exists.
4. QUEUED names a slot Q<n> defined in the queue table; LEAD names an L<n> registered in docs/OPEN_LEADS.md and a slot.
5. A QUEUED or LEAD row whose `moved` date is more than STALE_DAYS old fails, unless its `where` carries
   ESCALATED(YYYY-MM-DD: next action) dated within STALE_DAYS. A row without a valid date is stale.
   [2026-11-03, the owner's ruling on P-587] This applies to DEBT rows only (rule 6).
6. TYPED (the owner, 2026-11-03, P-587: "yes" to main's proposal): every QUEUED or LEAD row's `where` carries exactly one
   type tag -- [DEBT] (a result the record uses is owed a check or a correction), [LEAD] (an idea, a question, a computation
   not done; nothing current rests on it) or [PROCESS] (tooling, documents, harvests, governance). Only debts age. Every
   open DEBT row is named in the register's ranked list (the section headed "## The debts, by load"), and that list names
   only open DEBT rows: debts are worked in that order.
7. DIRECTION LEADS AGE (the owner's ruling of 2026-11-04 on P-659, M1): a [LEAD] row that comes from the owner (source OW),
   from the brainstorms re-read or a brainstorm (BS), a meditation, the framing ledger (FL-nn) or a review (from R70 on) ages like a
   debt: unmoved for STALE_DAYS it fails unless ESCALATED -- its first step run, a dated decline, or put to the owner.
   Phase-in: the clock starts at M1_START for rows older than it.
8. A HOST CANNOT CLOSE OVER ITS CHILDREN (M2, M3): a row that says "joined under P-H" or "merged into P-H" keeps its own
   disposition, and P-H cannot be DONE while it is open; an umbrella row listing "children P-..." cannot be DONE while a
   listed child is open.
9. AUDIT-ROOM DRAFTS LAND OR ARE DECLINED (M6): an open row, one that waits for the owner among them (R102-5), citing a gitignored audit/ path fails once its moved date is
   more than DRAFT_DAYS old (STALE_DAYS for rows older than M1_START, the phase-in), unless its where carries
   DRAFT-DECLINED(YYYY-MM-DD: reason) -- land the draft (cite the tracked path) or decline it. [CHANGED 2027-01-01, main's M249:
   a row cites a draft by a path that begins at the room and goes into it (AUDIT_DRAFT); the five letters audit/ anywhere in
   the row were taken before, and so a folder whose name ends in the word, or the room named as a subject, was taken for a draft]
10. NO STAMP FROM THE FUTURE (R102-5, 2026-12-26): a date more than a day after the day of the run is a fault, in `moved` and in ESCALATED; it counted as fresh.
Every run also prints the open OWNER rows (M6: every report to the owner lists them) and, report-only until CARRY_FROM,
the carry scan (M4): a FINDINGS line of an arc from B1833 on saying "owed", "carried forward", "not computed" or "never
computed" whose arc no register row cites.
The day is the commit's own (commit_day.py; WP-0.7): --today DAY, which the gate passes, then OA_POINT_TODAY=YYYY-MM-DD for a
test or a look ahead, then the date of HEAD's commit. Never the wall clock. OA_POINT_REGISTER overrides the file.
"""
from __future__ import annotations

import datetime
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
REGISTER = ROOT / "docs" / "POINT_REGISTER.md"
LEADS = ROOT / "docs" / "OPEN_LEADS.md"
FLOOR = 1021                   # [2027-01-02, S316c: P-1021 (does the law of crossings require one common arrangement; the author's ruling on the physical seat's proposal) entered; 2027-01-01, S315z: P-1019 (who leads; the author's ruling) and P-1020 (the queue's open work; the author's ruling) entered; 2027-01-01, S315u: P-1018 (what one meeting of two histories keeps; the author's ruling on the physical seat's proposal) entered; 2026-12-31, S315f: P-1017 (the skeleton of the whole) entered; 2026-12-31, S315e: P-1016 (since when is space flat and still) entered; 2026-12-31, S315d: P-1012 (what needs a pick), P-1013 (what others have done), P-1014 (we listen and do not forbid) and P-1015 (dark matter and dark energy) entered; 2026-12-31, S314r: P-1011 (a number that is just nought on nine runs) entered; 2026-12-31, S314q: P-1010 (two doors left in the wall) entered; 2026-12-31, S314p: P-1008 (curved and clean) and P-1009 (the hand on the way from one to all) entered; 2026-12-31, S314m: P-1007 (all runs that can carry our pieces, together) entered; 2026-12-31, S314k: P-1006 (two of three) entered; 2026-12-31, S314j: P-1005 (what gives weight, as two halves that pair) entered; 2026-12-31, S314i: P-1004 (one history among eleven directions) entered; 2026-12-31, S314h: P-1002 (what the neighbours have too) and P-1003 (what closing costs) entered; 2026-12-30, S314g: P-1001 (what breaks the ring) entered; 2026-12-30, S314e: P-1000 (all pieces side by side) entered; 2026-12-30, S314c: P-999 (a rule and not a room) entered; 2026-12-30, S314a: P-998 (the rhythm) entered; 2026-12-30, S313z: P-997 (filed and not used) entered; 2026-12-30, S313y: P-994 (the opposite), P-995 (the walls are one) and P-996 (all histories together) entered; 2026-12-30, S313u: P-993 (three things that had not been asked) entered; 2026-12-30, S313t: P-992 (ready to look) entered; 2026-12-30, S313r: P-991 (L F, a round history that passes the wall) entered; 2026-12-30, S313n: P-990 (the larger force at the shortest length) entered; 2026-12-29, S313g: P-988 (matter on a history that grows), P-989 (one layer beneath two questions) entered; 2026-12-29, S313e: P-987 (what the strong force leaves) entered; 2026-12-29, S313d: P-985 (two letters and not four), P-986 (the negatives are gone through) entered; 2026-12-29, S313b: P-984 (can one of several that are alike be told from the others) entered; 2026-12-29, S312y: P-982 (is what undoes a thing the thing itself), P-983 (six families, and three of them go) entered; 2026-12-29, S312y: P-981 (is the force's lead over one family a line for five) entered; 2026-12-28, S312p: P-980 (does the crowd remember being touched) entered; 2026-12-28, S312o: P-979 (why are the light ones light) entered; 2026-12-28, S312m: P-978 (does what holds hold by a cancelling) entered; 2026-12-28, S312m: P-976 (the view from inside) and P-977 (which of the fourteen lines follow) entered; 2026-12-27, S312e: P-975 (nearly back) entered; 2026-12-27, S311x: P-974 (plus or minus) entered; 2026-12-27, S311v: P-973 (which letter comes next) entered; 2026-12-26, S311u: P-972 (which history, a wall) entered; 2026-12-26, S311t: P-971 (another road to four) entered; 2026-12-26, S311r: P-970 (which histories part as three and two, with phases) entered; 2026-12-26, S311p: P-969 (which of three worlds) entered; 2026-12-26, S311o: P-968 (for which things a size can be how often one is met) entered; 2026-12-26, S311n: P-966 (which parting is the cheapest) and P-967 (why a crowd should count more what a history makes) entered; 2026-12-26, S311m: P-965 (what holds the size of a curved history) entered; 2026-12-26, S311k: P-964 (do the lengths of three ticks come to rest) entered; 2026-12-26, S311j: P-962 (they go round each other) and P-963 (what a crowd does to what can be bent) entered; 2026-12-26, S311i: P-959 (what is light), P-960 (what does a push do) and P-961 (what nearly all histories have in common) entered; 2026-12-26, S311g: P-958 (how the sizes come back) entered; 2026-12-26, S311f: P-956 (which sizes are locked) and P-957 (how often one is met) entered; 2026-12-26, S311e: P-951 to P-955 (what the pages of the pause had besides) entered; 2026-12-26, S311d: P-948 to P-950 (one difference instead of two moves; the other seeds; all paths on a hole that is closed) entered; 2026-12-26, S311c: P-943 to P-947 (what the pages of the pause leave to be tried, and the author's question about the questions) entered; 2026-12-26, S311b: P-942 (on one tick it takes three to make one) entered; 2026-12-26, S310z: P-941 (why matter should carry two directions) entered; 2026-12-26, S310y: P-940 (whether a space that is turned over asks something of the whole) entered; 2026-12-26, S310u: P-939 (why the turn should do something to the letters) entered; 2026-12-26, S310t: P-938 (the list of algebras of changes) entered; 2026-12-26, S310o: P-936 (the second distinction) and P-937 (a way from the one language to the other) entered; 2026-12-26, S310m: P-935 (what stands if nothing is chosen) entered; 2026-12-26, S310l: P-934 (are the distinctions one) entered; 2026-12-26, S310k: P-933 (how many numbers stay free, and whose are they) entered; 2026-12-25, S310i: P-932 (which of the counts need a space) entered; 2026-12-25, S310h: P-929 (what does a step give), P-930 (a law with no lengths) and P-931 (all that can stand) entered; 2026-12-25, S310g: P-928 (a split that no place feels) entered; 2026-12-25, S310e: P-927 (the ceiling of this road) entered; 2026-12-25, S310d: P-926 (everything that can change in the one algebra) entered; 2026-12-25, S310a: P-924 (what matter is, in how many lines) and P-925 (what gives mass, if it is a change too) entered; 2026-12-25, S309z: P-923 (the same count for the plain theory) entered; 2026-12-25, S309v: P-922 (a history seen in something light) entered; 2026-12-25, S309v: P-921 (six further dimensions) entered; 2026-12-25, S309u: P-920 (which history) entered; 2026-12-25, S309o: P-919 (can a consistency condition ask for three) entered; 2026-12-25, S309n: P-917 (is the number four put in) and P-918 (one algebra and one rule) entered; 2026-12-25, S309l: P-915 (the count has to fall) and P-916 (three fixed lengths) entered; 2026-12-25, S309k: P-914 (in how many versions may matter stand) entered; 2026-12-25, S309h: P-913 (is matter just the forms) entered; 2026-12-25, S309g: P-912 (why every version) entered; 2026-12-25, S309f: P-910 (what puts the split there) and P-911 (phases on the records) entered; 2026-12-25, S309d: P-908 (how often must the tick be done to be nothing) and P-909 (what can stand on a closed run) entered; 2026-12-24, S309a: P-905 (the forces and the same state) P-906 (is the wave with spin forced) and P-907 (does bare comparison grow into the moves) entered; 2026-12-24, S308f: P-902 (the open cusp), P-903 (the level may come with the swap) and P-904 (the three, again) entered; 2026-12-24, S308e: P-901 entered (the wall of B2061); 2026-12-24, S308d: P-900 entered (where a three can come from); 2026-12-24, S308c: P-899 entered (time to think, undirected); 2026-12-24, S308b: P-897 (matter is not the forces' own) and P-898 (the finite part of the energy) entered; 2026-12-24, S308a: P-896 entered (can the split stand with a whole generation at the resting place); 2026-12-24, S307z: P-895 entered (what moves the turn of hypercharge off the edge); 2026-12-24, S307y: P-894 entered (does the swap's hand stand in for one the older road puts in); 2026-12-24, S307x: P-893 entered (the interaction, not a knot); 2026-12-24, S307v: P-892 entered (the Gieseking branch's hands); 2026-12-23, S307l: P-891 entered (B2045, the waves as particles); 2026-12-23: P-888 to P-890 had entered on 2026-12-23 (S307a) without the floor raised; found by the builder's run of the lock (M133's README), which no landing ran; 2026-12-01: P-886 (the row-1 census) and P-887 (the roadmap locked) entered; 2026-11-26: P-885 entered (the framework rebuilt); 2026-11-25: P-883 entered (the weave label drifted); 2026-11-25: P-882 entered (B1980, the whole instrument); 2026-11-24: P-880 (Review 86) and P-881 (the loop's long-carried items) entered; 2026-11-19, later still: P-879 entered (B1965's conjecture); 2026-11-19, later still: P-878 entered (the retracted-phrase registry's currency read at B1963); 2026-11-19, later: P-877 entered (Review 85); 2026-11-19: P-874 to P-876 had entered on 2026-11-18 without the floor raised (found by main's run of this lock before landing P-528; the lock is still not in the landing's set); 2026-11-18, afternoon: P-873 entered; 2026-11-18, midday: P-872 entered; 2026-11-18, later: P-870 and P-871 entered; 2026-11-18: P-859 to P-869 entered without the floor raised (found by the fresh-clone suite at Review 84; the lock that checks it is not in the landing's set); 2026-11-15: P-858 entered (Review 83 opened); 2026-11-14: P-850 to P-857; was 849]
STALE_DAYS = 21
M1_START = datetime.date(2026, 11, 4)   # the owner's ruling on P-659: direction leads and drafts age from here
DRAFT_DAYS = 7
CARRY_FROM = datetime.date(2026, 11, 18)   # M4 report-only before this date, failing from it
DIRECTION_SRC = re.compile(r"\b(OW|BS)\b|^R(?:[789]\d|[1-9]\d\d)(?!\d)")      # a review from 70 on (R101-6, R102-5; until 2026-12-26 R7n alone)
DIRECTION_POINT = re.compile(r"\bFL-\d+|Meditation")
LINK_RE = re.compile(r"(?:joined under|merged into) (P-\d{3,})")
CHILDREN_RE = re.compile(r"children ((?:P-\d{3,}(?:, | and |,)?)+)")
DRAFT_DECLINED = re.compile(r"DRAFT-DECLINED\((\d{4}-\d{2}-\d{2})")
DISPOSITIONS = {"DONE", "QUEUED", "LEAD", "OWNER", "DECLINED"}
ROW_RE = re.compile(r"^\|\s*(P-\d{3,})\s*\|(.*)\|\s*$")
SLOT_RE = re.compile(r"^\|\s*(Q\d+)\s*\|")
ESC_RE = re.compile(r"ESCALATED\((\d{4}-\d{2}-\d{2})")
TYPE_RE = re.compile(r"\[(DEBT|LEAD|PROCESS)\]")
RANK_HEAD = "## The debts, by load"
PATH_RE = re.compile(r"(?<![\w/.-])((?:docs|frontier|scripts|tests|papers|reports)/[\w./-]+\.\w+|GENESIS\.md)")


sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import commit_day  # noqa: E402  (the day is the commit's: see that module)


# a path into the room, with nothing of a path before audit/ and something of one after it (M249). The line as it stood, in both
# places of rule 9:  `"audit/" in point + where`.  Not caught, and named so in the test: a draft named by a path built some other
# way (the room's drafts/p555), and a link written ../audit/.
AUDIT_DRAFT = re.compile(r"(?<![\w./-])audit/[\w.-]")


def cites_a_draft(text: str) -> bool:
    return bool(AUDIT_DRAFT.search(text))


def _today() -> datetime.date:
    """the commit's day, never the wall clock (commit_day.py): --today, then the seam OA_POINT_TODAY, then HEAD's date"""
    return commit_day.today("OA_POINT_TODAY")


def _date(s: str):
    try:
        return datetime.date.fromisoformat(s.strip())
    except ValueError:
        return None


def ranked(text: str):
    """the P-ids of the ranked debt list, in order (the numbered lines under RANK_HEAD, up to the next heading)"""
    out, inside = [], False
    for line in text.splitlines():
        if line.startswith(RANK_HEAD):
            inside = True; continue
        if inside and line.startswith("## "):
            break
        if inside:
            m = re.match(r"^\s*\d+\.\s+\**(P-\d{3,})\b", line)
            if m: out.append(m.group(1))
    return out


def parse(text: str):
    rows, slots = [], set()
    for line in text.splitlines():
        m = ROW_RE.match(line)
        if m:
            cells = [c.strip() for c in m.group(2).split("|")]
            rows.append((m.group(1), cells))
            continue
        q = SLOT_RE.match(line)
        if q:
            slots.add(q.group(1))
    return rows, slots


_HISTORY = {}
def _in_history(root, path):
    """2026-11-13 (GOVERNANCE section 12): a file removed from the tree counts as named when git has that exact file at the
    commit docs/REORGANIZATIONS.md gives for its folder; the rule and its reader are the path check's (scripts/checks/
    check_path_references.py), not a copy of them"""
    key = str(root)
    if key not in _HISTORY:
        import importlib.util
        spec = importlib.util.spec_from_file_location("_cpr_for_point_debt", pathlib.Path(root) / "scripts" / "checks" / "check_path_references.py")
        try:
            m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); m.ROOT = str(root)
            _HISTORY[key] = m.removed_in_history()
        except Exception:
            _HISTORY[key] = {}
    return any(path.startswith(pre) and path in files for pre, (c, files) in _HISTORY[key].items())


def check(text: str, root: pathlib.Path = ROOT, leads_text: str | None = None, today: datetime.date | None = None):
    today = today or _today()
    if leads_text is None:
        leads_text = LEADS.read_text(encoding="utf-8") if (root / "docs" / "OPEN_LEADS.md").exists() else ""
    leads = set(re.findall(r"^## (L\d+)\b", leads_text, flags=re.M))
    frontier = {d.name.split("_")[0] for d in (root / "frontier").iterdir()} if (root / "frontier").exists() else set()
    rows, slots = parse(text)
    fails, open_rows = [], []
    ids = [r[0] for r in rows]
    if len(ids) != len(set(ids)):
        fails.append("repeated ID")
    want = [f"P-{i:03d}" for i in range(1, len(ids) + 1)]
    if ids != want:
        fails.append(f"IDs not P-001..P-{len(ids):03d} in order (a gap is a deleted point)")
    if len(ids) < FLOOR:
        fails.append(f"{len(ids)} rows < FLOOR {FLOOR}: a point was deleted")
    for pid, cells in rows:
        if len(cells) != 6:
            fails.append(f"{pid}: {len(cells)} cells, expected 6"); continue
        _reg, _src, point, disp, where, moved = cells
        if disp not in DISPOSITIONS:
            fails.append(f"{pid}: disposition {disp!r}"); continue
        if not where or not point:
            fails.append(f"{pid}: empty point or where"); continue
        if disp == "DONE":
            for arc in re.findall(r"(?<![:\w])B(\d{3,4})\b", where):      # agy:B1761 or sm:B1384 is an arc on that seat's branch (2026-12-26, P-384)
                if f"B{arc}" not in frontier:
                    fails.append(f"{pid}: DONE names B{arc}, no frontier directory")
            for path in PATH_RE.findall(where):
                if not (root / path).exists() and not _in_history(root, path):
                    fails.append(f"{pid}: DONE names {path}, which does not exist")
        for when in [moved, *ESC_RE.findall(where)]:                  # rule 10; a day of grace, since the day is that of the last commit
            if _date(when) and (_date(when) - today).days > 1:
                fails.append(f"{pid}: a stamp of {when}, {(_date(when) - today).days} days after today (rule 10)")
        if disp == "OWNER" and _date(moved) and cites_a_draft(point + " " + where) and not DRAFT_DECLINED.search(where):
            wait, limit = (today - max(_date(moved), M1_START)).days, DRAFT_DAYS if _date(moved) >= M1_START else STALE_DAYS
            if wait > limit:
                fails.append(f"{pid}: waits for the owner and cites an audit-room draft unmoved {wait} days (> {limit}) -- land it at a tracked path or mark DRAFT-DECLINED (rule 9, M6)")
        if disp in ("QUEUED", "LEAD"):
            named = set(re.findall(r"\bQ\d+\b", where))
            if not named:
                fails.append(f"{pid}: {disp} without a queue slot")
            for q in named - slots:
                fails.append(f"{pid}: slot {q} not defined in the queue table")
            if disp == "LEAD":
                for lead in re.findall(r"\bL\d+\b", where):
                    if lead not in leads:
                        fails.append(f"{pid}: {lead} not registered in OPEN_LEADS")
                if not re.search(r"\bL\d+\b", where):
                    fails.append(f"{pid}: LEAD without an L-number")
            types = set(TYPE_RE.findall(where))
            if len(types) != 1:
                fails.append(f"{pid}: {disp} row {'untyped' if not types else 'with two types'} -- tag it [DEBT], [LEAD] or [PROCESS] (rule 6)")
            typ = next(iter(types)) if len(types) == 1 else "?"
            d = _date(moved)
            esc = [_date(e) for e in ESC_RE.findall(where)]
            fresh_esc = any(e and (today - e).days <= STALE_DAYS for e in esc)
            age = (today - d).days if d else None
            if typ == "DEBT" and (age is None or age > STALE_DAYS) and not fresh_esc:
                fails.append(f"{pid}: {disp} DEBT unmoved {age if age is not None else '?'} days (> {STALE_DAYS}) without ESCALATED")
            clock = (today - max(d, M1_START)).days if d else None
            if typ == "LEAD" and (DIRECTION_SRC.search(_src) or DIRECTION_POINT.search(point)) and not fresh_esc \
                    and (clock is None or clock > STALE_DAYS):
                fails.append(f"{pid}: a direction lead unmoved {clock if clock is not None else '?'} days (> {STALE_DAYS}) -- run its first step, decline it with a date, or put it to the owner (rule 7, M1)")
            if cites_a_draft(point + " " + where) and not DRAFT_DECLINED.search(where) and d:
                limit = DRAFT_DAYS if d >= M1_START else STALE_DAYS
                if clock is not None and clock > limit:
                    fails.append(f"{pid}: cites an audit-room draft unmoved {clock} days (> {limit}) -- land it at a tracked path or mark DRAFT-DECLINED (rule 9, M6)")
            open_rows.append((pid, sorted(named)[0] if named else "?", age, typ))
    disp_of = {pid: cells[3] for pid, cells in rows if len(cells) == 6}
    open_ids = {pid for pid, dd in disp_of.items() if dd in ("QUEUED", "LEAD", "OWNER")}
    for pid, cells in rows:
        if len(cells) != 6:
            continue
        for host in LINK_RE.findall(cells[2] + " " + cells[4]):
            if pid in open_ids and disp_of.get(host) == "DONE":
                fails.append(f"{host}: DONE while {pid}, joined or merged into it, is open (rule 8, M3)")
        if cells[3] == "DONE":
            for grp in CHILDREN_RE.findall(cells[2]):
                for child in re.findall(r"P-\d{3,}", grp):
                    if child in open_ids:
                        fails.append(f"{pid}: an umbrella DONE while its child {child} is open (rule 8, M2)")
    rank = ranked(text)
    debts = {pid for pid, _, _, t in open_rows if t == "DEBT"}
    for pid in sorted(debts - set(rank)):
        fails.append(f"{pid}: an open DEBT missing from the ranked list ({RANK_HEAD!r})")
    for pid in rank:
        if pid not in debts:
            fails.append(f"the ranked list names {pid}, which is not an open DEBT row")
    if len(rank) != len(set(rank)):
        fails.append("the ranked list names a row twice")
    return fails, open_rows, rows


def main(argv=None) -> int:
    if os.environ.get("OA_POINT_REGISTER") and "PYTEST_CURRENT_TEST" not in os.environ:      # P-806: it stands in for the register, and only for a test
        print("point-debt: OA_POINT_REGISTER is set outside a test: it would stand in for the register. Unset it"); return 1
    path = pathlib.Path(os.environ.get("OA_POINT_REGISTER", REGISTER))
    if not path.exists():
        print("point-debt: docs/POINT_REGISTER.md missing"); return 1
    fails, open_rows, rows = check(path.read_text(encoding="utf-8"))
    text = path.read_text(encoding="utf-8")
    rank = ranked(text)
    by = {t: [r for r in open_rows if r[3] == t] for t in ("DEBT", "LEAD", "PROCESS", "?")}
    oldest = max((a for _, _, a, t in open_rows if t == "DEBT" and a is not None), default=0)
    print(f"point-debt: {len(rows)} points, {len(open_rows)} open -- {len(by['DEBT'])} debts (oldest {oldest} days), "
          f"{len(by['LEAD'])} leads, {len(by['PROCESS'])} process" + (f", {len(by['?'])} untyped" if by['?'] else "")
          + f"; next debt {rank[0] if rank else 'none'}")
    owner = [pid for pid, cells in rows if len(cells) == 6 and cells[3] == "OWNER"]
    print(f"  owner calls open ({len(owner)}): " + ", ".join(owner))
    carry = carry_scan(text)
    today = _today()
    if carry:
        tag = "FAIL" if today >= CARRY_FROM else "carry-scan (report-only until %s)" % CARRY_FROM
        for c in carry[:8]:
            print("  " + tag, c)
        if today >= CARRY_FROM:
            fails = fails + carry
    for f in fails:
        print("  FAIL", f)
    return 1 if fails else 0


def carry_scan(text: str, root: pathlib.Path = ROOT, first: int = 1833):
    """M4: every 'owed / carried forward / not computed' line in an arc's FINDINGS (from B1833 on) has a register row citing the arc"""
    out = []
    fr = root / "frontier"
    if not fr.exists():
        return out
    for dd in sorted(fr.iterdir()):
        mm = re.match(r"B(\d+)_", dd.name)
        if not mm or int(mm.group(1)) < first or not (dd / "FINDINGS.md").exists():
            continue
        body = (dd / "FINDINGS.md").read_text(encoding="utf-8", errors="replace")
        if re.search(r"\b(owed|carried forward|not computed|never computed)\b", body, flags=re.I) and \
                not re.search(r"\bB%s\b" % mm.group(1), text):
            out.append(f"B{mm.group(1)}: its FINDINGS name owed or uncomputed work and no register row cites the arc (M4)")
    return out


if __name__ == "__main__":
    sys.exit(main())
