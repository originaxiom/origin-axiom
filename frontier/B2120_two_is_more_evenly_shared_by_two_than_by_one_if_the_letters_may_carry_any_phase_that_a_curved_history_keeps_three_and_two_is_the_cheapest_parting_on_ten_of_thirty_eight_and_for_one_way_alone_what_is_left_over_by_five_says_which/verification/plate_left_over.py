"""The plate of B2120, sections 2 and 3: how one whole turn is shared most evenly by five letters, for five to nine phases, from one_way.py's own rule; and what is cheapest on thirty-eight histories, from the page's table (sm3's).
    python3 plate_left_over.py > ../figures/what-is-left-over-by-five.svg"""
import importlib.util, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent; OUT = (HERE/'one_way_out.txt').read_text(encoding='utf-8'); PAGE = (HERE.parent/'FINDINGS.md').read_text(encoding='utf-8')
WORDS = {"whole": "the whole force", "4+1": "four and one", "3+2": "three and two"}; COL = {"whole": "s0", "4+1": "s1", "3+2": "s2"}
def rule():
    """what n leaves by five -> how the letters part, from the kept run"""
    return {int(a): b for a, b in re.findall(r"(\d): '([^']+)'", re.search(r"and so the letters part.*", OUT).group(0))}
def shared(n):
    """n phases, one whole turn of n parts among five letters, as evenly as can be: the parts of each letter"""
    q, r = divmod(n, 5); return [q + 1]*r + [q]*(5 - r)
def census():
    """the page's table: (words, how many)"""
    return [(a.replace('*', '').strip(), int(b)) for a, b in re.findall(r"^\| ([^|]+) \| \**(\d+)\** \|$", PAGE[PAGE.index('| cheapest, of 38 curved histories'):], re.M)][:5]
LIGHT = {"bg": "#ffffff", "text": "#1c1c1e", "muted": "#5b5b60", "line": "#e4e4e7", "s0": "#1f5fbf", "s1": "#c2410c", "s2": "#047857", "s3": "#71717a"}; DARK = {"bg": "#111114", "text": "#f2f2f5", "muted": "#a1a1aa", "line": "#2e2e33", "s0": "#6ea8ff", "s1": "#fb923c", "s2": "#34d399", "s3": "#a1a1aa"}
W, H = 720, 480
def text(x, y, s, size=12, c="text", an="middle", w=400): return '<text x="%.1f" y="%.1f" font-size="%g" fill="var(--%s)" text-anchor="%s" font-weight="%d">%s</text>' % (x, y, size, c, an, w, s)
def line(x, y, u, v, c="line", w=1, more=""): return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="var(--%s)" stroke-width="%g"%s/>' % (x, y, u, v, c, w, more)
def frame(label, title, body, foot): return "\n".join(['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif" role="img" aria-label="%s">' % (W, H, label),
    '<style>svg{%s}@media (prefers-color-scheme: dark){svg{%s}}</style>' % tuple(";".join("--%s:%s" % i for i in d.items()) for d in (LIGHT, DARK)), '<rect width="%d" height="%d" fill="var(--bg)"/>' % (W, H), text(W/2, 32, title, 18, w=600), *body, *[text(W/2, H - 8 - 14*(len(foot) - 1 - i), s, 9.5, "muted") for i, s in enumerate(foot)], '</svg>'])
def svg():
    o = [text(196, 66, "One whole turn, shared by five letters", 14, w=600), text(196, 86, "a square is one part of it; as evenly as can be", 12, "muted"), text(548, 66, "What is cheapest", 14, w=600), text(548, 86, "on thirty-eight curved histories", 12, "muted")]; R = rule()
    for i, n in enumerate(range(5, 10)):
        y = 112 + 60*i; k = shared(n); c = COL[R[n % 5]]; o.append(text(92, y + 27, "%d phases" % n, 12, "text", "end"))
        for j, m in enumerate(k):
            more = m == max(k) and min(k) != max(k)
            for h in range(m): o.append('<rect x="%.1f" y="%.1f" width="19" height="19" rx="3" fill="var(--%s)" fill-opacity="%s"/>' % (108 + 26*j, y + 22 - 22*h, c if more or min(k) == max(k) else "s3", "1" if more or min(k) == max(k) else ".45"))
        o += [text(256, y + 20, WORDS[R[n % 5]], 13, "text", "start", 600), text(256, y + 37, "%d leaves %s by five" % (n, ("nothing", "one", "two", "three", "four")[n % 5]), 11, "muted", "start")]
    C = census(); top = max(v for _, v in C); name = {"4 + 1": ("four and one", "s1"), "3 + 2": ("three and two", "s2"), "whole, no phase": ("the whole, no phase", "s0"), "whole, five alike": ("the whole, five alike", "s0"), "3 + 1 + 1": ("three, one and one", "s3")}
    for i, (a, v) in enumerate(C):
        y = 114 + 60*i; w, c = name[a]; o += [text(430, y + 6, w, 12, "text", "start"), '<rect x="430" y="%.1f" width="%.1f" height="16" rx="3" fill="var(--%s)"/>' % (y + 14, 220*v/top, c), text(438 + 220*v/top, y + 27, v, 13, "text", "start", 600)]
    return frame("Left: one whole turn of five to nine parts shared by five letters; what is left over by five says how the letters part: nothing, the force is whole; one or four, four and one; two or three, three and two. Right: of thirty-eight curved histories eighteen part as four and one, ten as three and two, eight keep the whole force, two part as three, one and one.",
                 "Two is more evenly shared by two than by one", o, ("Left: proved for one closed way alone, where matter pushes. Right: whole histories, one loop; there it is a leaning and no law", "No reason for three and two: who picks the history picks the remainder", "B2120, one_way.py, and the table of section 3 (sm3's); compared with no data; 0 of 19"))
if __name__ == '__main__': print(svg())
