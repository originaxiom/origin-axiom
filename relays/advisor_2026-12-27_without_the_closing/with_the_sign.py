"""The same count for what feels a sign on the two records, on histories left open and on closed ones. (The advisor seat, 2026-12-27.)

    python3 with_the_sign.py [N]          needs SnapPy; under a minute

Of a whole family the quark doublet Q and the lepton doublet L feel the sign that two letters carry; u, d, e and the neutral state do not. For what feels it there is no constant wave, so its
hand has to come from the ways round. Printed: how many of one hand less those of the other, without a direction and with one. The sign is one that is not trivial on the surface."""
import itertools, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np, snappy
from open_end import waves
from closed_control import find, phi
def signs(gens, words):
    """all maps to +1 and -1"""
    for e in itertools.product((1., -1.), repeat=len(gens)):
        c = dict(zip(gens, e))
        if all(np.prod([c[a.lower()] for a in w]) > 0 for w in words): yield c
def net(G, L, s, e, col):
    """col 1: all classes (closed); col 2: those that die on the cusp (open)"""
    f, t = [], []
    for k in (1, -1): c = {g: e[g] * (1. if k > 0 else s[g]) for g in L}; f.append(waves(G, {g: np.array([[c[g]]]) for g in L}, 1)); t.append(waves(G, {g: c[g] * L[g] for g in L}, 4))
    a = f[0][0] - f[1][0] - (f[0][col] - f[1][col]); b = t[0][col] - t[1][col] - (t[0][0] - t[1][0]); return a, b, a + b
if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 7; tally = {}
    for n in range(1, N + 1):
        for w in map("".join, itertools.product("RL", repeat=n)):
            if w != min(w[i:] + w[:i] for i in range(n)): continue
            for head in ("b-+", "b--"):
                M = snappy.Manifold(head + w)
                if M.is_orientable() or not M.solution_type().startswith("all"): continue
                M = M.high_precision(); G = M.fundamental_group(); L = {g: np.array([float(x) for x in G.O31(g).list()]).reshape(4, 4) for g in G.generators()}; s = {g: float(np.sign(np.linalg.det(L[g]))) for g in L}
                E = [e for e in signs(list(L), G.relators()) if any(e[g] != 1 for g in L) and any(e[g] != s[g] for g in L)]
                tally.setdefault(("open", "no room for a sign") if not E else None, []).append(head + w)
                for e in E: a, b, c = net(G, L, s, e, 2); tally.setdefault(("open", "feels the sign", "without direction %d" % abs(a), "with one %d" % abs(c)), []).append(head + w)
    tally.pop(None, None); rng = np.random.default_rng(7)
    for w in ("FL", "FLL", "FLLL", "FLLLL", "FLFLFL", "FLFLFLL", "FLFLFLLLL"):
        a, b = phi(w)
        for k, G, L in find(w, rng, 150):
            s = {"x": 1., "y": 1., "t": -1.}; H0 = waves(G, {g: L[g] for g in L}, 4)[0] + waves(G, {g: s[g] * L[g] for g in L}, 4)[0]
            for e in signs(["x", "y", "t"], G.relators()):
                if e["x"] == e["y"] == 1: continue
                p, q, r = net(G, L, s, e, 1); tally.setdefault(("closed", "feels the sign", "without direction %d" % abs(p), "with one %d" % abs(r)), []).append(w)
    for k, v in sorted(tally.items()): print("%-75s %4d  (%s)" % (", ".join(k), len(v), ", ".join(sorted(set(v))[:4])))
