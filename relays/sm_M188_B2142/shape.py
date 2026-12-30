"""the even shape of the ring run: solve for one third of it, with the closing done three times; then the cell of the whole.   python3 shape.py"""
import itertools, sys, time
import numpy as np
from scipy.optimize import least_squares
import one_alone as O
def third(run, X, sg, c):
    def res(p):
        Y = p[:3] + 1j * p[3:]
        try: G, A, B, A1, B1 = O.turn(run, Y, sg)
        except Exception: return np.full(16, 1e3)
        t = np.array([np.trace(A1) - sg[0] * Y[0].conj(), np.trace(B1) - sg[1] * Y[1].conj(), np.trace(A1 @ B1) - sg[0] * sg[1] * Y[2].conj()]); S = G @ G.conj(); M = np.vstack([A1 @ G - sg[0] * G @ A.conj(), B1 @ G - sg[1] * G @ B.conj()]) if False else np.zeros((1, 1))
        return np.concatenate([t.real, t.imag, [np.trace(S).real - c, np.trace(S).imag]])
    r = least_squares(res, np.concatenate([np.real(X), np.imag(X)]), method="trf", xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=300); return r.x[:3] + 1j * r.x[3:], np.abs(r.fun).max()
rng = np.random.default_rng(1); seen = {}; t0 = time.time(); whole = "LLF" * 3
while time.time() - t0 < 75:
    X = rng.normal(size=3) * 1.5 + 1j * rng.normal(size=3) * 1.5; sg = tuple(rng.choice([1, -1], 2)); c = rng.choice([1., -1.])
    Y, e = third("LLF", X, sg, c)
    if e > 1e-9 or np.abs(Y).max() > 30 or np.abs(Y.imag).max() < 1e-3: continue
    k = (sg, c, tuple(np.round(np.abs(Y), 5)))
    if k in seen: continue
    seen[k] = Y
    s3 = sg                                                                                                                             # signs of the whole: from the third's, three times
    for sw in itertools.product((1, -1), repeat=2):
        try: Z, f = O.polish(whole, Y, sw)
        except Exception: continue
        if f > 1e-8 or np.abs(Z - Y).max() > 1e-4: continue
        try: D = O.cell(whole, Z, sw, reach=5.0)
        except Exception as ex: D = None
        print("third signs", sg, "closing", c, "X", np.round(Y, 6).tolist(), "| whole signs", sw, "left over %.0e" % f, "| cell:", "none" if D is None else "yes, walls %d" % len(D["elems"]), "%.0fs" % (time.time() - t0), flush=True)
        if D is not None: v, _ = O.volume(D, 200000); print("      volume %.4f, faces go onto faces to %.0e" % (v, O.pairs_well(D)), flush=True)
print("solutions of the third seen:", len(seen))
