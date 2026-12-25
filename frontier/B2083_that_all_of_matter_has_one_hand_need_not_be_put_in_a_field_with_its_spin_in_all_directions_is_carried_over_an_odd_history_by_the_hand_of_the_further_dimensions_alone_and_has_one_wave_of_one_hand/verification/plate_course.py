"""The plate of B2083: the choices the line of closed histories puts in, each time their number changed (the board's course, docs/TOTAL_INPUTS_SCOREBOARD.md), beside the plain theory's, counted by the rule that the last step uses (sm3's M45; ten beside fifteen without it, B2082).
    python3 plate_course.py > ../figures/each-time-it-changed.svg"""
COURSE = [(17, 3, "the first count"), (16, 2, "no field can run along the five; the level is the run's"), (14, 2, "matter is the forms"), (15, 2, "the fields are flat, counted late"), (15, 1, "the four goes with the five"),
          (16, 1, "which history, counted late"), (16, 1, "two choices traded for two"), (15, 1, "the five needs no level, so no history is picked"), (14, 1, "the one hand follows")]
PLAIN = (9, 1, "the plain theory, by the same last rule")
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s1": "#1f5fbf", "s2": "#c2410c"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s1": "#6ea8ff", "s2": "#fb923c"}
W, x0, x1, top, step, bar = 760, 372, 640, 92, 32, 16; H = top + step*(len(COURSE) + 1) + 66; X = lambda v: x0 + (x1 - x0)*v/18
text = lambda x, y, s, size=13, c="text", an="middle", w=400: '<text x="%.1f" y="%.1f" font-size="%d" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
def row(y, v, c, bold): return '<path d="M%.1f %.1f h%.1f a4 4 0 0 1 4 4 v%.1f a4 4 0 0 1 -4 4 h-%.1f z" fill="var(--%s)" fill-opacity="%s"/>' % (x0, y - bar/2, X(v) - x0 - 4, bar - 8, X(v) - x0 - 4, c, "1" if bold else ".55")
if __name__ == "__main__":
  o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="The choices put in, each time their number changed: 17, 16, 14, 15, 15, 16, 16, 15, 14. The plain theory puts in 9 by the rule of the last step.">' % (W, H),
     '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % (";".join("--%s:%s" % i for i in LIGHT.items()), ";".join("--%s:%s" % i for i in DARK.items())), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H),
     text(W/2, 32, "From seventeen to fourteen, and nine beside it", 18, w=600), text(W/2, 54, "Plain choices put in by hand, each time their number changed", 13, "muted"), text(x1 + 78, 78, "whole numbers", 11, "muted", "end")]
  for v in (0, 5, 10, 15): o += ['<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="var(--line)"/>' % (X(v), top - 14, X(v), H - 50), text(X(v), H - 34, str(v), 11, "muted")]
  for i, (c, n, s) in enumerate(COURSE + [PLAIN]):
      y = top + step*i + (8 if i == len(COURSE) else 0); last = i >= len(COURSE) - 1
      o += [text(x0 - 12, y + 4, s, 12, "text", "end", 600 if last else 400), row(y, c, "s2" if i == len(COURSE) else "s1", last), text(X(c) + 8, y + 4, str(c), 12, "text", "start", 600 if last else 400), text(x1 + 78, y + 4, str(n), 12, "text", "end")]
  o += [text(W/2, H - 10, "B2083; the board's own course; the plain theory is ten beside fifteen without the last rule; no data; 0 of 19", 10, "muted"), '</svg>']; print("\n".join(o))
