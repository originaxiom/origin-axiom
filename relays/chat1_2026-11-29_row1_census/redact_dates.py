#!/usr/bin/env python3
"""Row 1's census: the dating rescan's output, windowed before it was committed (the public-text rule).

    python3 relays/chat1_2026-11-29_row1_census/redact_dates.py RAW OUT

The rescan (extract.py dates, as committed before it ran) stored each first match's line to 600 characters and the
added lines on either side of it. Those carry main's text well beyond the match. This script keeps, for every match,
the matched string and 120 characters on each side of it within its own line (already digit-masked where A94 § 5 masks),
and drops the neighbouring lines. Nothing else in the file changes. The raw output was not committed.
"""
import json
import sys


def window(entry):
    line, m = entry.get("line", ""), entry.get("match")
    i = line.find(m) if m else -1
    if i < 0:
        w = line[:240]
    else:
        w = ("..." if i > 120 else "") + line[max(0, i - 120):i + len(m) + 120] + \
            ("..." if i + len(m) + 120 < len(line) else "")
    out = {k: v for k, v in entry.items() if k not in ("before", "after", "line")}
    out["line"] = w
    return out


d = json.load(open(sys.argv[1]))
d["patterns"] = {k: [window(e) for e in v] for k, v in d["patterns"].items()}
if d.get("code"):
    d["code"] = window(d["code"])
d["redacted"] = "each matched line windowed to 120 characters around its match; neighbouring lines dropped"
open(sys.argv[2], "w").write(json.dumps(d, indent=0, sort_keys=True) + "\n")
