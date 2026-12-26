"""WHAT_THE_TWO_POINTS_CARRY.md: a law that is the same at every place, on a history that is turned over, and something that goes out from a place and comes back turned. How much of it sits at the special points, and how much is that beside what the whole history makes? By the known spreading of heat in evenly curved space, on real histories. No data. python3 two_points.py [RUN ...]"""
import sys
import numpy as np
import one_alone as O
ETA = O.ETA
heat = lambda r, t: (4 * np.pi * t) ** -1.5 * np.where(r > 1e-9, r / np.sinh(np.maximum(r, 1e-9)), 1.) * np.exp(-t - r * r / (4 * t))           # after the time t, at the distance r
def study(run):
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = O.cell(run, X, sg); T = np.diag([1., -1, -1, -1]); G = [g for g, _ in D["group"]]; vol = O.volume(D, 400000)[0]
    assert np.allclose(D["T"], T, atol=1e-6)                                                                            # the turn keeps the middle and takes every direction to its opposite
    # the places that the turn, with a motion of the history, keeps: solve g T x = x
    pts = []
    for g in [np.eye(4)] + G:
        w, v = np.linalg.eig(g @ T); i = [k for k in range(4) if abs(w[k] - 1) < 1e-7 and (v[:, k].conj() @ ETA @ v[:, k]).real > 1e-9]
        if len(i) == 1: p = v[:, i[0]].real; p = p / np.sqrt(p @ ETA @ p) * np.sign(p[0]); pts.append(p)
    cls = []
    for p in pts:
        if not any(min(p @ ETA @ (h @ q) for h in [np.eye(4)] + G) < 1 + 1e-6 for q in cls): cls.append(p)
    rng = np.random.default_rng(8); out = []
    for t in (.04, .02, .01, .005):
        s = 0
        for p in cls:                                                                                                    # places near p, drawn as the returned share falls off; the share that comes back turned
            B = O.boost_to(p); x = rng.normal(size=(60000, 3)) * np.sqrt(t / 2); r = np.linalg.norm(x, axis=1); w = heat(2 * r, t) * (np.sinh(r) / np.maximum(r, 1e-12)) ** 2 / (np.exp(-r * r / t) / (np.pi * t) ** 1.5); s += w.mean()
        out.append((t, s, vol * heat(np.array(0.), t)))
    print("%-9s special points: %d; volume %.3f" % (run, len(cls), vol))
    for t, a, b in out: print("   spread %.3f: what comes back turned, over all places: %.4f (two eighths are 0.2500) | what comes back unturned: %.1f | the one over the other, over the cube of the spread over the volume: %.3f" % (np.sqrt(t), a, b, a / b / (np.sqrt(t) ** 3 / vol)))
for run in sys.argv[1:] or ["LFLFFFF", "FFFFFL", "LLFFLFFF"]: study(run)
print("so the points' share beside the whole goes as the third power of the shortest length over the size, with the number %.2f before it: 2/8 times (4 pi) to the 3/2" % (.25 * (4 * np.pi) ** 1.5))
