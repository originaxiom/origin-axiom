"""2026-12-03 (main's M131; Review 97, B2028, reader A; register rows P-885, P-887): Review 97's four items for the builder,
each with a test that fails on main's head before this patch.

R97-1 a manifest entry not an object, or without a plate, ends in "refused" and exit 2, never a traceback; R97-2 two lines
whose names slug alike ("the weave", "The Weave!") take two anchors; R97-3 style.fmt's docstring says where exponents
start, at both ends; R97-4 a queue/SCOPES.json entry for a VERIFIED card a later VERIFIED refile hides is shown on the
refile's row, naming the card, since the card is listed there, in the refile's chain."""
import contextlib
import importlib.util
import io
import json
import pathlib
import re
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


GA = _load("gallery_for_m131", "scripts/figures/gallery.py")
ST = _load("style_for_m131", "scripts/figures/style.py")
BQ = _load("banked_for_m131", "scripts/queue/banked.py")
WRITE = GA.write


def _plate(root, plate, line):
    figs = root / "docs" / "figures"
    figs.mkdir(parents=True, exist_ok=True)
    (figs / (plate + ".svg")).write_text('<svg xmlns="http://www.w3.org/2000/svg"><text>%s</text></svg>\n' % plate)
    (figs / (plate + ".data.json")).write_text(json.dumps({"plate": plate, "title": plate, "caption": "c"}))
    return {"plate": plate, "line": line, "title": plate, "owner": "B7",
            "svg": "docs/figures/%s.svg" % plate, "data": "docs/figures/%s.data.json" % plate}


def _manifest(root, entries):
    (root / "docs" / "figures").mkdir(parents=True, exist_ok=True)
    (root / "docs" / "figures" / "MANIFEST.json").write_text(json.dumps({"plates": entries}))


def _main(root, out, monkeypatch):
    monkeypatch.setattr(GA, "write", lambda o, **kw: WRITE(o, root=root, **kw))      # the command, on this repository
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = GA.main([str(out)])
    return code, buf.getvalue()


@pytest.mark.parametrize("bad, words", [
    (lambda e: [e, "a plate"], "entry 2 is not an object"),
    (lambda e: [e, ["x"]], "entry 2 is not an object"),
    (lambda e: [dict(e, plate=None)], "entry 1 has no plate"),
    (lambda e: [{k: v for k, v in e.items() if k != "plate"}], "entry 1 has no plate"),
    (lambda e: [dict(e, plate=7)], "entry 1 has no plate"),
    (lambda e: [dict(e, plate="  ")], "entry 1 has no plate"),
    (lambda e: [{k: v for k, v in e.items() if k != "svg"}], "entry 1 has no svg"),
    (lambda e: [dict(e, data=["x"])], "entry 1 has no data"),
    (lambda e: [dict(e, line=["the tower"])], "entry 1: its line is not a name"),
    (lambda e: [dict(e, line=3), dict(e, plate="b")], "entry 1: its line is not a name"),
])
def test_r97_1_an_entry_out_of_form_is_refused_not_a_traceback(tmp_path, monkeypatch, bad, words):
    root = tmp_path / "repo"
    _manifest(root, bad(_plate(root, "a", "the tower")))
    code, text = _main(root, tmp_path / "out" / "g.html", monkeypatch)    # on main's head: a traceback
    assert code == 2 and text.startswith("refused: ") and words in text, text
    assert not (tmp_path / "out" / "g.html").exists()


def test_r97_1_plates_not_a_list_and_a_good_manifest(tmp_path, monkeypatch):
    root = tmp_path / "repo"
    (root / "docs" / "figures").mkdir(parents=True)
    for plates in (7, {"a": 1}, None):
        (root / "docs" / "figures" / "MANIFEST.json").write_text(json.dumps({"plates": plates}))
        code, text = _main(root, tmp_path / "out" / "g.html", monkeypatch)
        assert code == 2 and text.startswith("refused: "), (plates, text)
    (root / "docs" / "figures" / "MANIFEST.json").write_text("[1, 2]")           # a list where an object stands
    code, text = _main(root, tmp_path / "out" / "g.html", monkeypatch)
    assert code == 2 and text.startswith("refused: docs/figures/MANIFEST.json cannot be read"), text
    _manifest(root, [_plate(root, "a", "the tower"), _plate(root, "b", None)])
    code, text = _main(root, tmp_path / "out" / "g.html", monkeypatch)
    assert code == 0 and "2 plates" in text, text


def test_r97_2_lines_that_slug_alike_take_distinct_anchors(tmp_path):
    root = tmp_path / "repo"
    names = ["the weave", "The Weave!", "the weave 2", "the-weave"]
    _manifest(root, [_plate(root, "p%d" % i, n) for i, n in enumerate(names)])
    page = GA.build(root)
    ids = re.findall(r'<section id="([^"]+)">', page)
    hrefs = re.findall(r'<a href="#([^"]+)">', page)
    assert len(ids) == 4 and len(set(ids)) == 4, ids                     # on main's head: three share one
    assert hrefs == ids                                                   # each link reaches its own section
    assert GA.anchors(names)["the weave 2"] == "line-the-weave-2"         # a line keeps its own slug
    a = GA.anchors(["a", "A", "a-2", "a 2", "plates", ""])
    assert len(set(a.values())) == 6 and a["A"] == "line-a" and a["a 2"] == "line-a-2"     # "a 2" sorts first
    assert GA.anchors(["x"]) == {"x": "line-x"} and GA.anchors(["the tower"]) == {"the tower": "line-the-tower"}


def test_r97_3_fmt_says_where_exponents_start():
    doc = " ".join(ST.fmt.__doc__.split())
    assert "no exponent below 1e6" not in doc                              # on main's head it says so
    assert "1e6 or more" in doc and "below 1e-4" in doc
    for v, plain in ((999999, True), (1e6, False), (999999.5, False), (1e-4, True), (9.9e-5, False), (1.5e-5, False),
                     (-1e-4, True), (-9.9e-5, False), (0.000123, True)):
        assert ("e" not in ST.fmt(v)) is plain, (v, ST.fmt(v))
    assert ST.fmt(1.5e-5) == "1.5e-5" and ST.fmt(1234567) == "1.23457e6" and ST.fmt(0.0001) == "0.0001"


def _cards():
    def text(touches):
        return "# CLAIM CARD — t\n\n- card id: new\n- touches: %s\n- effect: conditions — the row\n" % touches
    cards = {"Q0045": {"status": "RETURNED", "title": "the first", "refiles": []},
             "Q0110": {"status": "VERIFIED", "title": "the second", "refiles": ["Q0045"]},
             "Q0119": {"status": "VERIFIED", "title": "the third", "refiles": ["Q0110"]}}
    return cards, {c: text("A01; P-887") for c in cards}


def _scope(cid, words):
    return {"card": cid, "scope": words, "source": {"kind": "peer note", "path": "relays/n.md"}, "commit": "b" * 40}


def test_r97_4_a_hidden_card_s_scope_is_shown_on_its_refile_s_row_naming_it(tmp_path):
    cards, texts = _cards()
    rows = BQ.entries(cards, texts)
    assert [(r["id"], r["chain"]) for r in rows] == [("Q0119", ["Q0110", "Q0045"])]
    hidden = {"Q0110": _scope("Q0110", "the roster at modulus 30 only")}
    text = BQ.render("0" * 40, rows, hidden)
    lines = [ln for ln in text.splitlines() if ln.startswith("| Q0119 ")]
    assert len(lines) == 2                                                # under A01 and under P-887
    for ln in lines:                                                      # on main's head: never shown
        assert ln.endswith("“the third” — **as verified for Q0110:** the roster at modulus 30 only (source: peer note, "
                           "relays/n.md at bbbbbbbbb) |"), ln
    # the row's own scope first, then its chain's, each named
    both = dict(hidden, Q0119=_scope("Q0119", "the third card's narrower reading"))
    ln = [x for x in BQ.render("0" * 40, rows, both).splitlines() if x.startswith("| Q0119 ")][0]
    assert ln.index("**as verified:** the third card's") < ln.index("**as verified for Q0110:** the roster")
    assert "(1 card(s)); a card a later refile hides carries it on the refile's row, named." in text
    # and read from the file, such an entry passes the schema, as a VERIFIED card's, and is shown the same
    # CHANGED 2026-12-23 (Review 98's R98-3; main's M134): this read no file. It was
    # assert BQ.read_scopes.__doc__ and BQ._scoped(rows[0], hidden) == ["Q0110"]
    f = tmp_path / BQ.SCOPES_REL
    f.parent.mkdir(parents=True)
    f.write_text(json.dumps({"note": "n", "scopes": [hidden["Q0110"]]}), encoding="utf-8")
    read, bad = BQ.read_scopes(tmp_path, {c: r["status"] for c, r in cards.items()})
    assert bad == [] and read == hidden and BQ.render("0" * 40, rows, read) == text
