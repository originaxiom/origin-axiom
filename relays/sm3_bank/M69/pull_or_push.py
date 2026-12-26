"""M69: on an evenly curved closed history, does what goes round pull or push? Own code; ways.py first makes the ways_RUN.npz (python3 ways.py RUN CUT DIRECTORY).
python3 pull_or_push.py DIRECTORY [--control]   (the control forgets the ways that turn space over: the functions no longer go to one; exit 1)"""
import glob, os, sys
import numpy as np
from heat import Heat, functions, omega
from words import lift

CONTROL = "--control" in sys.argv
where = [a for a in sys.argv[1:] if not a.startswith("--")][0]
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""), flush=True)


def steps(name, q):
    """how many closed steps carry the sign q (whole numbers): z(uv) = z(u) + x(u) z(v), kept by the history done twice, less the changes of the zero"""
    h = lift(tuple(int(c == "F") for c in name))
    x = {k: (-1) ** q[k - 1] for k in (1, 2)}

    def z(w, base):
        s, out = 1, np.zeros(2, int)
        for c in w:
            if c > 0:
                out = out + s * base[c - 1]
                s *= x[c]
            else:
                s *= x[-c]
                out = out - s * base[-c - 1]
        return out
    B = np.eye(2, dtype=int)
    H = np.array([z(h[k], B) for k in (1, 2)])
    M = np.array([z(h[k], H) for k in (1, 2)]) - B
    return 2 - np.linalg.matrix_rank(M.astype(float)) - (1 if any(v == -1 for v in x.values()) else 0)


T0 = 0.55
rows = []
worst = [0, 0]
order = ["FFFFF", "LFLFLF", "LLFLFLF", "LLFFFFF", "LLLLFLFLF", "LFFLFFF", "LLFLLFLF", "LFLFFFF", "LLFLLFLLF", "FFFFFFF", "LFLFLFFF", "LFFFFFFF", "LLLLFFLFFF", "LLLLFFFLFF", "LLLLFLLFLLF"]
for nm in order:
    h = Heat(os.path.join(where, "ways_%s.npz" % nm))
    if CONTROL:
        h.w = np.where(h.over, 0, h.w)
    t = np.array([0.6, 0.8])
    f = functions(h, t)
    i = (4 * np.pi * t) ** -1.5
    b2 = 2 * (h.parts(t)[1] + h.vol * i * 2 * (1 + 2 * t))
    c2 = 2 * (h.parts(t)[2] + h.vol * i * 2 * (1 + 8 * t))
    # one, and above it a falling rest: no more than 0.04 is left at 0.8, and less than at 0.6; a hundredth below it for the ways left out
    worst[0] = max(worst[0], (f[1] - 1) / 4, 1 - f[1], 0.02 if f[1] > f[0] + 1e-9 else 0)
    assert steps(nm, (0, 0)) == 0
    h.lim = {q: (steps(nm, q), 2) for q in h.signs}
    plus = omega(h, None, T0)
    vary = [omega(h, None, x)["all"][1] for x in (0.45, 0.65)]
    short = Heat(os.path.join(where, "ways_%s.npz" % nm), h.cut - 0.6)
    short.lim = h.lim
    if not CONTROL:
        d = omega(short, None, T0)["all"][1]
        worst[1] = max(worst[1], max(abs(v - plus["all"][1]) for v in vary + [d]) / (plus["all"][2] - plus["all"][0]))
    k = h.c < 1.5
    print("%-10s volume %.4f; functions at 0.6, 0.8: %.4f %.4f; one-forms %.2f %.2f to -1; spin two %.2f %.2f to 2" % (nm, h.vol, *f, *b2, *c2))
    print("     force whole:       Omega %9.0f (%.0f to %.0f), force %.0f, matter %.0f: %s; as many copies as would even it: %.2f"
          % (2 * plus["all"][1], 2 * plus["all"][0], 2 * plus["all"][2], 2 * plus["force"][1], 2 * plus["matter"][1], "pulls" if plus["all"][0] > 0 else "pushes" if plus["all"][2] < 0 else "open",
             3 * plus["force"][1] / plus["matter"][1] if plus["matter"][1] > 0 else np.inf))
    rows.append((nm, "whole", 2 * plus["all"]))
    for q in h.signs:
        m = omega(h, q, T0)
        tot = plus["all"] + m["all"]
        F, G = plus["force"][1] + m["force"][1], plus["matter"][1] + m["matter"][1]
        s = h.sign(q)
        n = np.argmax(k & (s > 0))
        print("     sign on %-6s:    Omega %9.0f (%.0f to %.0f), force %.0f, matter %.0f: %s; steps with this sign %d; shortest way with a plus %.4f at %.1f"
              % ({(0, 1): "b", (1, 0): "a", (1, 1): "a and b"}[q], tot[1], tot[0], tot[2], F, G, "pulls" if tot[0] > 0 else "pushes" if tot[2] < 0 else "open", h.lim[q][0], h.l[n], np.degrees(np.arccos(h.c[n]))))
        rows.append((nm, q, tot))
say("the plain functions go to one on all of them", worst[0] < 0.01)
say("another cut in time or in length moves Omega by less than its own range", worst[1] < 1, "worst %.2f of the range" % worst[1])
pull = [r for r in rows if r[2][0] > 0]
push = [r for r in rows if r[2][2] < 0]
print("pulls: %d, pushes: %d, open: %d" % (len(pull), len(push), len(rows) - len(pull) - len(push)))
split = [r for r in rows if r[1] != "whole"]
print("with a sign: pulls %d of %d" % (sum(r[2][0] > 0 for r in split), len(split)))
print("the logarithm: Omega rises by 27 for each e-fold of the size; against the least of these, %.0f" % min(abs(r[2][1]) for r in rows))
say("both happen, with the force whole and with a sign", pull and push and any(r[2][2] < 0 for r in split) and any(r[2][0] > 0 for r in split))
print("ALL:", ok)
sys.exit(0 if ok else 1)
