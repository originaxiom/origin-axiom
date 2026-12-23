#!/usr/bin/env python3
"""The figures' shared style (main's M123; the author's rule of 2026-12-02, WORKING_RULES "A RESULT THAT VARIES CARRIES A
FIGURE"; register row P-887).

One palette, one typeface and one spacing for every plate, light and dark in one file, legible on a phone. Plates are
static SVG, written by this module's own few lines of drawing code and no plotting library: the same data gives the same
bytes on any machine and any library version, so a plate regenerates exactly (the rule's "it regenerates exactly").

    svg(plate) -> str     plate: {title, caption, stamp (lines), kind (line | scatter | bar | categories), x {label, scale},
                                  y {label, scale}, series [{name, points [[x, y], ...]}],
                                  reference_lines [{axis (x | y), value, name}],
                                  categories [labels]   (kind categories: a point's x is its category's index)}

A log axis holds positive values only, and carries at most LOG_TICKS ticks: where a tick at each power of ten would be more,
it ticks every few decades (main's M124: a weight share falling to 1e-15). A categories plate draws one bar per category and series, its count printed on it.

The dark palette is taken when the viewer prefers it (CSS prefers-color-scheme), from the same file. Series take the
categorical colours in a fixed order, never cycled: a plate holds at most len(SERIES) series."""
import math

WIDTH, HEIGHT = 720, 480
MARGIN = {"left": 76, "right": 24, "top": 64, "bottom": 112}
FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif"
SIZE = {"title": 17, "label": 13, "tick": 12, "caption": 12, "stamp": 10}
# categorical colours, light and dark, in a fixed order (each pair legible on its own background)
SERIES = (("#1f5fbf", "#6ea8ff"), ("#c2410c", "#fb923c"), ("#047857", "#34d399"), ("#7c3aed", "#c4b5fd"),
          ("#a16207", "#facc15"), ("#be185d", "#f9a8d4"))
INK = {"light": {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "grid": "#e4e4e7", "axis": "#8e8e93",
                 "ref": "#3f3f46"},
       "dark": {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "grid": "#2e2e33", "axis": "#71717a",
                "ref": "#d4d4d8"}}
STROKE, MARKER = 2, 4
LOG_TICKS = 8                                   # at most this many ticks on a log axis
HALO = 'paint-order="stroke" stroke="var(--bg)" stroke-width="4" stroke-linejoin="round"'   # a label stays legible over a line


def fmt(v):
    """a number as a plate prints it: at most six significant digits, no trailing zeros. A number whose size, rounded to
    six digits, is 1e6 or more, or below 1e-4, is written with an exponent and no padding (1.23457e6, 1.5e-5); between,
    without one (0.0001, 999999). CHANGED 2026-12-03 (Review 97's R97-3, main's M131): it said the exponent began at
    1e6, though the small numbers took one too"""
    if v == 0:
        return "0"
    s = "%.6g" % v                              # past 1e6 and below 1e-4 this is already an exponent form
    if "e" in s:
        mant, exp = s.split("e")
        return "%se%d" % (mant, int(exp))       # 1.5e-05 -> 1.5e-5, 1.23457e+06 -> 1.23457e6
    return s


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def nice_ticks(lo, hi, n=6):
    """ticks at 1, 2, 2.5 or 5 times a power of ten covering [lo, hi]. Each tick is a whole multiple of the step, kept to
    twelve significant digits (not twelve decimal places: a range of 1e-15 keeps its ticks)"""
    if hi == lo:
        hi, lo = hi + (abs(hi) or 1) * 0.5, lo - (abs(lo) or 1) * 0.5
    raw = (hi - lo) / max(1, n - 1)
    mag = 10 ** math.floor(math.log10(raw))
    step = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw)
    k0, k1 = math.floor(lo / step), math.ceil(hi / step - 1e-9)
    return [float("%.12g" % (k * step)) for k in range(k0, k1 + 1)]


def log_ticks(lo, hi):
    """powers of ten covering [lo, hi], at most LOG_TICKS of them: every k-th power, k the fewest that fits"""
    a, b = math.floor(math.log10(lo)), math.ceil(math.log10(hi))
    # CHANGED 2026-12-23 (Review 98's R98-2; main's M134): k is raised until the ticks fit. It was
    # max(1, math.ceil((b - a) / (LOG_TICKS - 1))) alone, and the ends, then moved out to multiples of k, could add a ninth
    k = 1
    while math.ceil(b / k) - math.floor(a / k) + 1 > LOG_TICKS:
        k += 1
    return [10.0 ** (e * k) for e in range(math.floor(a / k), math.ceil(b / k) + 1)]


def _scale(axis, lo, hi, a, b):
    if axis.get("scale") == "log":
        llo, lhi = math.log10(lo), math.log10(hi)
        return lambda v: a + (math.log10(v) - llo) / ((lhi - llo) or 1) * (b - a)
    return lambda v: a + (v - lo) / ((hi - lo) or 1) * (b - a)


def _range(values, axis, refs, pad=True):
    vals = list(values) + list(refs)
    if axis.get("scale") == "log":
        vals = [v for v in vals if v > 0]
        t = log_ticks(min(vals), max(vals))
        return t[0], t[-1], t
    t = nice_ticks(min(vals), max(vals))
    return t[0], t[-1], t


def _wrap(text, width):
    words, lines, cur = str(text).split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w) if cur else w
    if cur:
        lines.append(cur)
    return lines


def svg(plate):
    """the plate as SVG text"""
    series = plate["series"]
    if len(series) > len(SERIES):
        raise ValueError("a plate holds at most %d series; fold the rest or make small multiples" % len(SERIES))
    refs = plate.get("reference_lines") or []
    xs = [p[0] for s in series for p in s["points"]]
    ys = [p[1] for s in series for p in s["points"]]
    if not xs:
        raise ValueError("a plate with no points")
    x_ax, y_ax = plate.get("x") or {}, plate.get("y") or {}
    kind = plate.get("kind", "line")
    for ax, vals in ((x_ax, xs), (y_ax, ys)):
        if ax.get("scale") == "log" and any(v <= 0 for v in vals):
            raise ValueError("a log axis holds positive values only")
    cats = list(plate.get("categories") or [])
    if kind == "categories":
        if not cats or any(not (p[0] == int(p[0]) and 0 <= p[0] < len(cats)) for p in [q for s in series for q in s["points"]]):
            raise ValueError("a categories plate's points are its categories' indices")
        x_ax = dict(x_ax, scale="linear")
        xs = [-0.5, len(cats) - 0.5]
    ylo_vals = ys + ([0] if kind in ("bar", "categories") and y_ax.get("scale") != "log" else [])
    x0, x1, xt = _range(xs, x_ax, [r["value"] for r in refs if r["axis"] == "x"])
    if kind == "categories":
        x0, x1, xt = -0.5, len(cats) - 0.5, []
    y0, y1, yt = _range(ylo_vals, y_ax, [r["value"] for r in refs if r["axis"] == "y"])
    L, R, T, B = MARGIN["left"], WIDTH - MARGIN["right"], MARGIN["top"], HEIGHT - MARGIN["bottom"]
    caption = _wrap(plate.get("caption", ""), 104)
    stamp = [w for s in plate.get("stamp") or [] for w in _wrap(s, 112)]
    height = HEIGHT + 16 * max(0, len(caption) - 2) + 13 * max(0, len(stamp) - 2)
    sx, sy = _scale(x_ax, x0, x1, L, R), _scale(y_ax, y0, y1, B, T)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="100%%" role="img" aria-label="%s">\n'
           % (WIDTH, height, esc(plate.get("title", "")))]
    css = [":root{"]
    for k, v in INK["light"].items():
        css.append("--%s:%s;" % (k, v))
    for i, (lc, _) in enumerate(SERIES):
        css.append("--s%d:%s;" % (i, lc))
    css.append("}@media (prefers-color-scheme: dark){:root{")
    for k, v in INK["dark"].items():
        css.append("--%s:%s;" % (k, v))
    for i, (_, dc) in enumerate(SERIES):
        css.append("--s%d:%s;" % (i, dc))
    css.append("}}text{font-family:%s;fill:var(--text)}.m{fill:var(--muted)}" % FONT)
    out.append("<style>%s</style>\n" % "".join(css))
    out.append('<rect width="%d" height="%d" fill="var(--bg)"/>\n' % (WIDTH, height))
    out.append('<text x="%d" y="30" font-size="%d" font-weight="600">%s</text>\n' % (L, SIZE["title"], esc(plate.get("title", ""))))
    # grid and ticks
    for t in yt:
        y = sy(t)
        out.append('<line x1="%d" x2="%d" y1="%.2f" y2="%.2f" stroke="var(--grid)" stroke-width="1"/>\n' % (L, R, y, y))
        out.append('<text x="%d" y="%.2f" font-size="%d" text-anchor="end" class="m">%s</text>\n' % (L - 8, y + 4, SIZE["tick"], fmt(t)))
    for t in xt:
        x = sx(t)
        out.append('<line x1="%.2f" x2="%.2f" y1="%d" y2="%d" stroke="var(--axis)" stroke-width="1"/>\n' % (x, x, B, B + 5))
        out.append('<text x="%.2f" y="%d" font-size="%d" text-anchor="middle" class="m">%s</text>\n' % (x, B + 20, SIZE["tick"], fmt(t)))
    for j, c in enumerate(cats if kind == "categories" else []):
        out.append('<text x="%.2f" y="%d" font-size="%d" text-anchor="middle" class="m">%s</text>\n' % (sx(j), B + 20, SIZE["tick"], esc(c)))
    out.append('<line x1="%d" x2="%d" y1="%d" y2="%d" stroke="var(--axis)" stroke-width="1"/>\n' % (L, R, B, B))
    out.append('<text x="%.2f" y="%d" font-size="%d" text-anchor="middle">%s</text>\n' % ((L + R) / 2, B + 40, SIZE["label"], esc(x_ax.get("label", ""))))
    out.append('<text x="18" y="%.2f" font-size="%d" text-anchor="middle" transform="rotate(-90 18 %.2f)">%s</text>\n'
               % ((T + B) / 2, SIZE["label"], (T + B) / 2, esc(y_ax.get("label", ""))))
    # reference lines, each with its name
    for r in refs:
        if r["axis"] == "y":
            y = sy(r["value"])
            out.append('<line x1="%d" x2="%d" y1="%.2f" y2="%.2f" stroke="var(--ref)" stroke-width="1" stroke-dasharray="5 4"/>\n' % (L, R, y, y))
            out.append('<text x="%d" y="%.2f" font-size="%d" class="m" %s>%s</text>\n' % (L + 6, y - 6, SIZE["tick"], HALO, esc(r["name"])))
        else:
            x = sx(r["value"])
            out.append('<line x1="%.2f" x2="%.2f" y1="%d" y2="%d" stroke="var(--ref)" stroke-width="1" stroke-dasharray="5 4"/>\n' % (x, x, T, B))
            out.append('<text x="%.2f" y="%d" font-size="%d" class="m" %s>%s</text>\n' % (x + 4, T + 12, SIZE["tick"], HALO, esc(r["name"])))
    # the series
    n = len(series)
    for i, s in enumerate(series):
        pts = sorted(s["points"]) if kind == "line" else list(s["points"])
        col = "var(--s%d)" % i
        if kind == "categories":
            w = (sx(1) - sx(0)) * 0.7 / n
            base = sy(max(y0, 0) if y_ax.get("scale") != "log" else y0)
            for x, y in pts:
                cx = sx(x) - w * n / 2 + w * i
                top = sy(y)
                out.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" rx="3" fill="%s"/>\n'
                           % (cx + 1, min(top, base), max(w - 2, 1), abs(base - top), col))
                out.append('<text x="%.2f" y="%.2f" font-size="%d" text-anchor="middle" class="m">%s</text>\n'
                           % (cx + w / 2, min(top, base) - 5, SIZE["tick"], fmt(y)))
            continue
        if kind == "bar":
            xsorted = sorted(set(xs))           # the narrowest gap on the page, so a log x axis never takes log10(0)
            w = min(sx(b) - sx(a) for a, b in zip(xsorted, xsorted[1:])) * 0.7 / n if len(xsorted) > 1 else 24
            for x, y in pts:
                cx = sx(x) - w * n / 2 + w * i
                top, base = sy(y), sy(max(y0, 0) if y_ax.get("scale") != "log" else y0)
                out.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" rx="3" fill="%s"/>\n'
                           % (cx + 1, min(top, base), max(w - 2, 1), abs(base - top), col))
            continue
        if kind == "line" and len(pts) > 1:
            d = " ".join("%s%.2f %.2f" % ("M" if j == 0 else "L", sx(x), sy(y)) for j, (x, y) in enumerate(pts))
            out.append('<path d="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linejoin="round"/>\n' % (d, col, STROKE))
        for x, y in pts:
            out.append('<circle cx="%.2f" cy="%.2f" r="%d" fill="%s" stroke="var(--bg)" stroke-width="2"/>\n' % (sx(x), sy(y), MARKER, col))
    # legend, above the plot area, for two series or more
    if n > 1:
        lx = L
        for i, s in enumerate(series):
            out.append('<rect x="%d" y="40" width="12" height="12" rx="2" fill="var(--s%d)"/>\n' % (lx, i))
            out.append('<text x="%d" y="50" font-size="%d">%s</text>\n' % (lx + 18, SIZE["label"], esc(s["name"])))
            lx += 18 + 8 * len(s["name"]) + 24
    # caption and stamp
    y = B + 62
    for line in caption:
        out.append('<text x="%d" y="%d" font-size="%d">%s</text>\n' % (L, y, SIZE["caption"], esc(line)))
        y += 16
    for line in stamp:
        out.append('<text x="%d" y="%d" font-size="%d" class="m">%s</text>\n' % (L, y, SIZE["stamp"], esc(line)))
        y += 13
    out.append("</svg>\n")
    return "".join(out)
