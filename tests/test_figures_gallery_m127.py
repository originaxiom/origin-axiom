"""2026-12-02 (main's M127 point 1; register row P-887): the gallery follows the host's page contract.

A host that wraps a page in its own document skeleton takes `--fragment`: the title, the meta tags given, the style and
the body's content, with no doctype, html, head or body. Without it, a whole document. Either way a root marked
data-theme="dark" or "light" redefines every colour token, the page's and the plates' own, so the viewer's choice wins
over the system's. On a repository built here (M125's), and on the repository's own manifest."""
import importlib.util
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


GA = _load("gallery_for_m127", ROOT / "scripts" / "figures" / "gallery.py")
ST = GA.STYLE
M125 = _load("gallery_tests_m125_for_m127", ROOT / "tests" / "test_figures_gallery_m125.py")


def _block(css, selector):
    m = re.search(re.escape(selector) + r"\{([^{}]*)\}", css)
    assert m, selector
    return dict(re.findall(r"--([\w-]+):([^;]+);", m.group(1)))


def test_a_fragment_holds_only_what_the_host_s_skeleton_takes(tmp_path):
    root, entries = M125._repo(tmp_path)
    frag = GA.build(root, fragment=True, metas=[("host-fit", "sides"), ("other", 'a "b" <c>')])
    assert frag == GA.build(root, fragment=True, metas=[("host-fit", "sides"), ("other", 'a "b" <c>')])
    for tag in ("<!doctype", "<html", "<head", "<body", "</body>", "</html>", 'name="viewport"', "<meta charset"):
        assert tag not in frag.lower(), tag
    assert frag.startswith("<title>The plates</title>\n<meta name=\"host-fit\" content=\"sides\">\n"
                           "<meta name=\"other\" content=\"a &quot;b&quot; &lt;c&gt;\">\n<style>")
    assert frag.index("</style>") < frag.index("<main>") and frag.rstrip().endswith("</main>")
    assert frag.count("<article ") == 3 and all((root / e["svg"]).read_text().rstrip("\n") in frag for e in entries)
    whole = GA.build(root)
    for tag in ("<!doctype html>", "<html", "<head>", "<body>", "</body>", "</html>", 'name="viewport"'):
        assert tag in whole, tag
    assert GA.build(root, metas=[("host-fit", "sides")]).count('<meta name="host-fit" content="sides">') == 1


def test_the_viewer_s_theme_redefines_every_token_page_and_plates():
    css = GA.CSS
    for theme in ("dark", "light"):
        block = _block(css, ':root[data-theme="%s"]' % theme)
        want = dict(GA.PAGE[theme])
        want.update(ST.INK[theme])
        want.update({"s%d" % i: pair[0 if theme == "light" else 1] for i, pair in enumerate(ST.SERIES)})
        assert block == want, theme
        for k in ("bg", "text", "muted", "grid", "axis", "ref", "s0", "s5", "page", "ink"):
            assert k in block, (theme, k)
    # an unmarked root follows the system, and the system never overrides a viewer's light
    assert _block(css, ":root") == GA.PAGE["light"]
    assert '@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){' in css
    # every token the plates draw with is one the page redefines
    plate = ST.svg({"title": "t", "caption": "c", "stamp": ["s"], "kind": "line", "x": {"label": "x"},
                    "y": {"label": "y"}, "series": [{"name": str(i), "points": [[1, 1], [2, 2]]} for i in range(6)]})
    used = set(re.findall(r"var\(--([\w-]+)\)", plate))
    assert used and used <= set(_block(css, ':root[data-theme="dark"]'))
    assert ':root[data-theme="dark"]' in GA.build(ROOT, fragment=True) and ':root[data-theme="light"]' in GA.build(ROOT)


def test_the_command_takes_the_options_and_refuses_their_misuse(tmp_path):
    out = tmp_path / "frag.html"
    assert GA.main([str(out), "--fragment", "--meta", "host-fit=sides"]) == 0
    text = out.read_text(encoding="utf-8")
    assert text.startswith("<title>") and '<meta name="host-fit" content="sides">' in text
    for argv in ([str(out), "--meta"], [str(out), "--meta", "nameonly"], [str(out), "--frag"], [],
                 [str(out), str(out)], [str(out), "--meta", "<x>=y"], [str(out), "--meta", "=y"]):
        assert GA.main(argv) == 2, argv
