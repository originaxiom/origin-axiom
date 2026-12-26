"""The control of open_end.py: the same count, by the same lines, on odd histories that ARE closed (T done twice is nothing). It has to say three. (The advisor seat, 2026-12-27.)

    python3 closed_control.py          no SnapPy needed for the search; under a minute

T is put at the centre of space as x -> -x, that is T g T^-1 = (g*)^-1 for g in SL(2, C). So a closed history is two matrices x, y with phi(x) = (x*)^-1 and phi(y) = (y*)^-1, up to a sign.
They are searched for from random starts; kept are those that have no common line, are not all turns about one point, and turn space over at a point at T and at T [x, y], the two points.
Some keep a plane; they are no closed space of three dimensions, but a representation all the same, and the count is a statement on representations: H1 less H0, as for the forms."""
import itertools, warnings
warnings.filterwarnings("ignore")
import numpy as np
from scipy.optimize import least_squares
from open_end import waves
SIG = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]
adj = lambda g: np.array([[g[1, 1], -g[0, 1]], [-g[1, 0], g[0, 0]]])                                            # the inverse, at determinant one
o31 = lambda g: np.array([[np.trace(SIG[i] @ g @ SIG[j] @ g.conj().T).real / 2 for j in range(4)] for i in range(4)])
def phi(word):
    """L: x -> x, y -> x y; F: x <-> y.  The images of x and y as words, the first letter of the history done first"""
    a, b = "x", "y"; inv = lambda w: w[::-1].swapcase()
    for c in word:
        sub = {"x": "x", "y": "xy"} if c == "L" else {"x": "y", "y": "x"}; sub.update({k.upper(): inv(v) for k, v in sub.items()}); a, b = ("".join(sub[t] for t in w) for w in (a, b))
    return a, b
def val(w, m):
    P = np.eye(2, dtype=complex)
    for c in w: P = P @ (m[c.lower()] if c.islower() else adj(m[c.lower()]))
    return P
class Closed:
    def __init__(s, word, m): s.word, s.m = word, m; s.a, s.b = phi(word)
    def generators(s): return ["x", "y", "t"]
    def relators(s): inv = lambda w: w[::-1].swapcase(); return ["txT" + inv(s.a), "tyT" + inv(s.b), "tt"]
    def peripheral_curves(s): return [("tt", "xyXY")]
def find(word, rng, tries=60):
    a, b = phi(word); got = []
    for _ in range(tries):
        e1, e2 = rng.choice([1, -1], 2)
        def res(p):
            c = p[:8] + 1j * p[8:]; m = {"x": c[:4].reshape(2, 2), "y": c[4:].reshape(2, 2)}
            r = np.concatenate([(val(a, m) - e1 * adj(m["x"]).conj().T).ravel(), (val(b, m) - e2 * adj(m["y"]).conj().T).ravel(), [np.linalg.det(m["x"]) - 1, np.linalg.det(m["y"]) - 1]]); return np.concatenate([r.real, r.imag])
        try: s = least_squares(res, rng.normal(size=16) * 1.2, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400)
        except Exception: continue
        if s.cost > 1e-22: continue
        c = s.x[:8] + 1j * s.x[8:]; m = {"x": c[:4].reshape(2, 2), "y": c[4:].reshape(2, 2)}; comm = val("xyXY", m)
        if abs(np.trace(comm) - 2) < 1e-3 or max(np.linalg.norm(o31(g) - np.linalg.inv(o31(g)).T) for g in m.values()) < 1e-3: continue
        T = np.diag([1., -1, -1, -1]); L = {"x": o31(m["x"]), "y": o31(m["y"]), "t": T}
        if abs(np.trace(T @ o31(comm)) + 2) > 1e-4: continue
        got.append((round(float(np.trace(comm).real), 4), Closed(word, m), L))
    return {g[0]: g for g in got}.values()
if __name__ == "__main__":
    rng = np.random.default_rng(20261227); tally = {}
    for n in range(4, 8):
        for w in map("".join, itertools.product("LF", repeat=n)):
            if w.count("F") % 2 == 0 or "L" not in w or w != min(w[i:] + w[:i] for i in range(n)) or "FF" in w + w[0] and "FFF" not in w + w: continue
            for k, G, L in find(w, rng):
                s = {"x": 1., "y": 1., "t": -1.}; o = {}
                for sign in (1, -1): c = {g: 1. if sign > 0 else s[g] for g in L}; o[sign] = (waves(G, {g: np.array([[c[g]]]) for g in L}, 1), waves(G, {g: c[g] * L[g] for g in L}, 4))
                f = o[1][0][0] - o[-1][0][0] - (o[1][0][1] - o[-1][0][1]); t = o[1][1][1] - o[-1][1][1] - (o[1][1][0] - o[-1][1][0]); plane = o[1][1][0] + o[-1][1][0] > 0; tally.setdefault(("keeps a plane" if plane else "fills space", f, t, f + t), []).append((w, k)); print("%-9s %-13s [x, y] has the trace %9.4f | H1 of the forms %d %d; with space-time H0 %d %d, H1 %d %d | net %d and %d, together %d" % (w, "keeps a plane" if plane else "fills space", k, o[1][0][1], o[-1][0][1], o[1][1][0], o[-1][1][0], o[1][1][1], o[-1][1][1], f, t, f + t))
    print("\nall together:", {k: len(v) for k, v in tally.items()})
