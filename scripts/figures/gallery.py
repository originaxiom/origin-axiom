#!/usr/bin/env python3
"""The gallery: every plate of the manifest on one self-contained HTML page (main's M125 point 1; register row P-887).

Main publishes the page to the author's phone at landings. The page is written OUTSIDE the repository, to the path
given: it is a copy for reading, and the plates, their data and the manifest stay the record.

WHAT IT HOLDS: every plate the manifest names, grouped by its line. Each plate has its SVG inline, exactly the bytes in
the repository, and in text beside it: its title, its caption, its stamp (each source file, its branch where it is on a
seat's branch, its SHA-256 and its commit), the heard lines it draws, and "Nothing compared with data."
ITS FORM: light and dark by the viewer's preference; legible at 400 px (the text wraps; a plate keeps a width at which
its own labels can be read and scrolls sideways inside its frame); nothing loaded from outside the page.
The same manifest, plates and data give the same bytes: nothing in it is a date or a clock.

    python3 scripts/figures/gallery.py OUT.html      # exit 0 written; 2 refused (a plate or its data missing, or
                                                      # OUT inside the repository)"""
import hashlib
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
MANIFEST = "docs/figures/MANIFEST.json"
NOTHING_COMPARED = "Nothing compared with data."
PLATE_MIN_WIDTH = 600          # px: below this a plate's 12 px labels shrink past reading; its frame scrolls instead

CSS = """
:root{--page:#ffffff;--ink:#1c1c1e;--ink2:#5b5b60;--rule:#e4e4e7;--card:#fafafa}
@media (prefers-color-scheme: dark){:root{--page:#111114;--ink:#f2f2f5;--ink2:#a1a1aa;--rule:#2e2e33;--card:#18181b}}
*{box-sizing:border-box}
body{margin:0;background:var(--page);color:var(--ink);
 font:16px/1.5 system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif}
main{max-width:880px;margin:0 auto;padding:16px}
h1{font-size:22px;line-height:1.25;margin:8px 0 4px}
h2{font-size:19px;margin:32px 0 8px;padding-top:8px;border-top:1px solid var(--rule)}
h3{font-size:17px;line-height:1.3;margin:0 0 8px}
p,li,footer,code{overflow-wrap:anywhere}
.lead{color:var(--ink2);margin:0 0 12px}
nav ul{margin:0;padding-left:20px}
a{color:inherit}
article{background:var(--card);border:1px solid var(--rule);border-radius:8px;padding:12px;margin:16px 0}
.frame{overflow-x:auto;-webkit-overflow-scrolling:touch;border-radius:4px}
.frame svg{display:block;min-width:%dpx}
.caption{margin:10px 0 6px}
.stamp{color:var(--ink2);font-size:13px;margin:0;padding-left:18px}
.stamp code{font-size:12px}
.heard,.nothing{color:var(--ink2);font-size:14px;margin:6px 0 0}
footer{color:var(--ink2);font-size:13px;margin:32px 0 16px}
""" % PLATE_MIN_WIDTH


def esc(s):
    return html.escape(str(s), quote=True)


def slug(s):
    return "line-" + (re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-") or "plates")


def _sources(entry, data):
    """[(key or "", source table)] of a plate: one file ("source") or several by key ("sources", M124)"""
    if isinstance(data.get("sources"), dict):
        return sorted(data["sources"].items())
    if isinstance(entry.get("sources"), dict):
        return sorted(entry["sources"].items())
    src = data.get("source") or entry.get("source")
    return [("", src)] if isinstance(src, dict) else []


def plate_html(entry, svg, data):
    out = ['<article id="plate-%s">\n' % esc(entry["plate"]),
           "<h3>%s</h3>\n" % esc(entry.get("title") or data.get("title") or entry["plate"]),
           '<div class="frame">\n%s\n</div>\n' % svg.rstrip("\n")]
    if data.get("caption"):
        out.append('<p class="caption">%s</p>\n' % esc(data["caption"]))
    out.append('<ul class="stamp">\n<li>%s</li>\n' % esc(entry.get("owner", "")))
    for key, s in _sources(entry, data):
        where = esc(s.get("file", ""))
        if s.get("branch"):
            where += " on " + esc(s["branch"])
        out.append("<li>%s%s<br>SHA-256 <code>%s</code><br>commit <code>%s</code></li>\n"
                   % ((esc(key) + ": ") if key else "", where, esc(s.get("sha256", "")), esc(s.get("commit", ""))))
    out.append("</ul>\n")
    heard = entry.get("heard") or []
    if heard:
        out.append('<p class="heard">Heard: %s</p>\n' % esc(", ".join(heard)))
    out.append('<p class="nothing">%s</p>\n</article>\n' % NOTHING_COMPARED)
    return "".join(out)


def build(root=ROOT):
    """the page's text; raises ValueError when a plate or its data cannot be read"""
    root = pathlib.Path(root)
    mf = root / MANIFEST
    try:
        raw = mf.read_bytes()
        plates = json.loads(raw.decode("utf-8"))["plates"]
    except (OSError, ValueError, KeyError) as exc:
        raise ValueError("%s cannot be read (%s)" % (MANIFEST, exc))
    lines = {}
    for e in plates:
        lines.setdefault(e.get("line") or "plates", []).append(e)
    body, toc = [], []
    for line in sorted(lines):
        entries = sorted(lines[line], key=lambda e: e["plate"])
        toc.append('<li><a href="#%s">%s</a> (%d)</li>\n' % (slug(line), esc(line), len(entries)))
        body.append('<section id="%s">\n<h2>%s</h2>\n' % (slug(line), esc(line)))
        for e in entries:
            try:
                svg = (root / e["svg"]).read_text(encoding="utf-8")
                data = json.loads((root / e["data"]).read_text(encoding="utf-8"))
            except (OSError, ValueError, KeyError) as exc:
                raise ValueError("plate %s: its SVG or data cannot be read (%s)" % (e.get("plate"), exc))
            if not svg.lstrip().startswith("<svg"):
                raise ValueError("plate %s: %s is not an SVG" % (e["plate"], e["svg"]))
            body.append(plate_html(e, svg, data))
        body.append("</section>\n")
    n = len(plates)
    return "".join([
        "<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n",
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n',
        '<meta name="color-scheme" content="light dark">\n',
        "<title>The plates</title>\n<style>%s</style>\n</head>\n<body>\n<main>\n" % CSS,
        "<h1>The plates</h1>\n",
        '<p class="lead">%d plate%s from the record, drawn by code from committed outputs. '
        "Each names its source, its SHA-256 and its commit.</p>\n" % (n, "" if n == 1 else "s"),
        "<nav>\n<ul>\n%s</ul>\n</nav>\n" % "".join(toc),
        "".join(body),
        "<footer>From %s, SHA-256 <code>%s</code>. %s</footer>\n" % (MANIFEST, hashlib.sha256(raw).hexdigest(),
                                                                       NOTHING_COMPARED),
        "</main>\n</body>\n</html>\n"])


def write(out, root=ROOT):
    out = pathlib.Path(out).resolve()
    r = pathlib.Path(root).resolve()
    if out == r or r in out.parents:
        raise ValueError("%s is inside the repository: the gallery is written outside it" % out)
    text = build(root)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return text


def main(argv):
    if len(argv) != 1:
        print(__doc__.split("\n\n")[-1])
        return 2
    try:
        text = write(argv[0])
    except ValueError as exc:
        print("refused: %s" % exc)
        return 2
    print("gallery written: %s (%d plates, %d bytes)" % (argv[0], text.count("<article "), len(text.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
