"""A run w with one tick or three, done m times: by the symmetry of doing the same again its even shape is that of w itself, closed with the m-th part of a whole turn: tr(G conj G) = 2 cos(pi/m). Carried on in small steps from m = 3. Then: the rings of its rows, the ring where the hole was closed, the volume (SnapPy, for the open and closed space), and the worth from these rings alone.   python3 over_and_over.py RUN"""
import sys, itertools, time, json
sys.path[:0] = [".."]
import numpy as np, one_alone as O
from scipy.optimize import least_squares
w = sys.argv[1]; J = lambda z: z; rng = np.random.default_rng(7)
def res(p, sg, e):
    Y = p[:3] + 1j * p[3:]; G, A, B, A1, B1 = O.turn(w, Y, sg); S = G @ G.conj(); z = np.array([np.trace(A1) - sg[0] * Y[0].conj(), np.trace(B1) - sg[1] * Y[1].conj(), np.trace(A1 @ B1) - sg[0] * sg[1] * Y[2].conj(), np.trace(S) - e]); return np.concatenate([z.real, z.imag])
def length(M): t = np.trace(M); l = 2 * np.arccosh(t / 2 + 0j); l = l if l.real > 0 else -l; x = (l.imag + np.pi) % (2 * np.pi) - np.pi; return l.real, abs(x)
def rings(p):
    """each row's ring: the first record at the start of the row; and the loop round both"""
    A, B = O.pair(p[:3] + 1j * p[3:]); out = []; i = 0
    while i < len(w):
        k = 0
        while w[i + k] == "L": k += 1
        out.append((k, *length(A)))
        for c in w[i:i + k + 1]: A, B = (A, B @ A) if c == "L" else (B @ A, A)
        i += k + 1
    A, B = O.pair(p[:3] + 1j * p[3:]); return out, length(A @ B @ np.linalg.inv(A) @ np.linalg.inv(B))
want = float(sys.argv[2]) if len(sys.argv) > 2 else None; t0 = time.time(); start = None
while time.time() - t0 < 40 and start is None:                                               # the start: m = 3, told by the length of the closing ring that SnapPy gives
    sg = [(1, 1), (1, -1), (-1, 1), (-1, -1)][rng.integers(4)]; e = [1., -1.][rng.integers(2)]
    try: q = least_squares(res, rng.normal(size=6) * 1.6, args=(sg, e), method="lm", max_nfev=200)
    except Exception: continue
    if np.abs(q.fun).max() > 1e-10: continue
    try: R, c = rings(q.x)
    except Exception: continue
    if abs(c[0] - want) < 1e-3 and c[1] < 1e-5: start = (q.x, sg, e)
assert start, "no start"
p, sg, e = start; out = {}
for m in np.concatenate([np.arange(3, 15.01, .25), np.arange(16, 40, 1)]):
    q = least_squares(res, p, args=(sg, np.sign(e) * 2 * np.cos(np.pi / m)), method="lm", xtol=1e-15, ftol=1e-15, max_nfev=400)
    if np.abs(q.fun).max() > 1e-8: print("lost at", m); break
    p = q.x
    if abs(m - round(m)) < 1e-9 and round(m) % 2: out[int(round(m))] = rings(p)
json.dump({m: [[list(map(float, r)) for r in R], list(map(float, c))] for m, (R, c) in out.items()}, open("over_%s.json" % w, "w"))
for m, (R, c) in out.items(): print("%s x %2d: rows' rings %s | closing ring %.4f, turning %.0e" % (w, m, " ".join("k=%d %.4f %.1f deg" % (k, l, np.degrees(x)) for k, l, x in R), c[0], c[1]))
