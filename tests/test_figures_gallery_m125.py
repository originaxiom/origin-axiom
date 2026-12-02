"""2026-12-02 (main's M125 point 1; register row P-887): the gallery, one self-contained HTML page from the manifest.

Main publishes it to the author's phone at landings. It holds every plate the manifest names, grouped by line, each
with its SVG inline and, in text, its title, caption, stamp (each source, branch, SHA-256 and commit), heard lines and
"Nothing compared with data"; light and dark; nothing loaded from outside; the same manifest gives the same bytes; it is
written outside the repository. On a repository built here, and on the repository's own manifest."""
import importlib.util
import json
import pathlib
import re
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("gallery_for_m125", ROOT / "scripts" / "figures" / "gallery.py")
GA = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(GA)

SHA = "a" * 64


def _plate(root, plate, line, owner, sources=None, source=None, heard=()):
    figs = root / "docs" / "figures"
    figs.mkdir(parents=True, exist_ok=True)
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 480"><text>%s & <drawn></text></svg>\n' % plate
    (figs / (plate + ".svg")).write_text(svg.replace("& <drawn>", "&amp; &lt;drawn&gt;"))
    data = {"plate": plate, "title": "Title of " + plate, "caption": "The caption of %s <in words>." % plate}
    data.update({"sources": sources} if sources else {"source": source})
    (figs / (plate + ".data.json")).write_text(json.dumps(data))
    entry = {"plate": plate, "line": line, "title": "Title of " + plate, "owner": owner, "heard": list(heard),
             "svg": "docs/figures/%s.svg" % plate, "data": "docs/figures/%s.data.json" % plate}
    entry.update({"sources": sources} if sources else {"source": source})
    return entry


def _repo(tmp_path):
    root = tmp_path / "repo"
    entries = [
        _plate(root, "tower", "the tower", "relays/t on seat/x",
               source={"file": "relays/t/out.json", "branch": "seat/x", "sha256": SHA, "commit": "c" * 40},
               heard=["H37", "H38"]),
        _plate(root, "census", "the census", "B9", sources={
            "one": {"file": "frontier/B9/run.txt", "sha256": "b" * 64, "commit": "d" * 40},
            "two": {"file": "out.json", "branch": "seat/y", "sha256": "e" * 64, "commit": "f" * 40}}),
        _plate(root, "tower-two", "the tower", "B7", source={"file": "frontier/B7/o.json", "sha256": SHA,
                                                             "commit": "1" * 40})]
    entries = entries[::-1]                       # out of order in the manifest: the page orders lines and plates
    (root / "docs" / "figures" / "MANIFEST.json").write_text(json.dumps({"plates": entries}))
    return root, entries


def test_the_page_holds_every_plate_grouped_by_line_with_its_stamp(tmp_path):
    root, entries = _repo(tmp_path)
    page = GA.write(tmp_path / "out" / "gallery.html", root)
    assert page == (tmp_path / "out" / "gallery.html").read_text(encoding="utf-8")
    assert page.count("<article ") == 3 and page.count("<svg ") == 3
    for e in entries:
        svg = (root / e["svg"]).read_text().rstrip("\n")
        assert svg in page, e["plate"]                                   # the plate's own bytes, inline
        assert "Title of %s</h3>" % e["plate"] in page
        assert "The caption of %s &lt;in words&gt;." % e["plate"] in page
    # grouped by line, the lines in order, the plates of a line together
    assert page.index('<h2>the census</h2>') < page.index('id="plate-census"') < page.index('<h2>the tower</h2>') \
        < page.index('id="plate-tower"') < page.index('id="plate-tower-two"')
    assert '<a href="#line-the-tower">the tower</a> (2)' in page
    # the stamp: owner, each source with its branch, SHA-256 and commit; heard lines; nothing compared
    for words in ("relays/t/out.json on seat/x", SHA, "c" * 40, "one: frontier/B9/run.txt", "two: out.json on seat/y",
                  "b" * 64, "e" * 64, "f" * 40, "Heard: H37, H38", "<li>B9</li>"):
        assert words in page, words
    assert page.count("Nothing compared with data.") == 3 + 1          # each plate's line and the footer
    assert len(re.findall(r'<p class="nothing">Nothing compared with data\.</p>', page)) == 3
    assert "prefers-color-scheme: dark" in page and 'name="viewport"' in page


def test_the_same_manifest_gives_the_same_bytes_and_nothing_is_loaded(tmp_path):
    root, _ = _repo(tmp_path)
    a, b = GA.build(root), GA.build(root)
    assert a == b
    assert not re.search(r"""\bsrc=|@import|url\(|<link\b|<script\b|href=["']?(?:https?:)?//""", a)
    mf = root / "docs" / "figures" / "MANIFEST.json"
    mf.write_text(mf.read_text().replace("the census", "the census, renamed"))
    assert GA.build(root) != a                                            # the manifest is what it reads


def test_it_refuses_a_missing_plate_and_a_path_inside_the_repository(tmp_path):
    root, entries = _repo(tmp_path)
    with pytest.raises(ValueError, match="inside the repository"):
        GA.write(root / "docs" / "gallery.html", root)
    assert not (root / "docs" / "gallery.html").exists()
    (root / entries[1]["svg"]).unlink()
    with pytest.raises(ValueError, match="plate census: its SVG or data cannot be read"):
        GA.build(root)
    (root / entries[1]["svg"]).write_text("not a plate\n")
    with pytest.raises(ValueError, match="is not an SVG"):
        GA.build(root)
    inside = ROOT / "docs" / "figures" / "gallery-test-m125.html"
    assert GA.main([str(inside)]) == 2 and not inside.exists() and GA.main([]) == 2


def test_the_repository_s_manifest_makes_a_page_of_every_plate(tmp_path):
    plates = json.loads((ROOT / "docs" / "figures" / "MANIFEST.json").read_text())["plates"]
    assert GA.main([str(tmp_path / "gallery.html")]) == 0
    page = (tmp_path / "gallery.html").read_text(encoding="utf-8")
    assert page.count("<article ") == len(plates) >= 5
    for p in plates:
        assert 'id="plate-%s"' % p["plate"] in page and (ROOT / p["svg"]).read_text().rstrip("\n") in page
