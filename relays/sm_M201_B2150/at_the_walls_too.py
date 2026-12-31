"""M201, a second way for the count of five_halves.py: the light things as waves in the room. The kind of sort s comes from a wave F with the level - (s - 1)(s + 1) that a wall gives back up to a
form of degree s - 1 of the four directions (s = 1: a number; s = 2: the four directions; s = 3: the nine). Round waves about a special point, fitted at the walls; sixteen digits; no word in a and b.
python3 at_the_walls_too.py run s [highest turning]        odd or even under x -> - x is counted apart; the light hand is odd for s = 1 and 3 and even for s = 2"""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(HERE, "..", *f)) for f in (("sm_thoughts_2026-12-31", "who_pulls_whom"),)]
import numpy as np
from scipy.special import sph_harm_y
import one_alone as O
t0 = time.time(); r = tuple(int(c) for c in sys.argv[1].split(",")); s = int(sys.argv[2]); LM = int(sys.argv[3]) if len(sys.argv) > 3 else 20; ETA = O.ETA; run = "".join("L" * (n - 1) + "F" for n in r)
X = np.array([complex(*v) for v in next(o["X"] for o in json.load(open(os.path.join(HERE, "..", "sm_M197_P1008", "shapes65.json"))) if tuple(o["run"]) == r)])
for sg in ((1, 1), (-1, -1), (1, -1), (-1, 1)):
    Y, off = O.polish(run, X, sg); D = O.cell(run, Y, sg) if off < 1e-8 else None
    if D: break
walls = [(np.array(L), np.array(e)) for L, e in D["elems"]]; rng = np.random.default_rng(5); lam = -(s - 1) * (s + 1)
def polar(X): r = np.arccosh(np.maximum(X[:, 0], 1 + 1e-15)); n = X[:, 1:] / np.linalg.norm(X[:, 1:], axis=1)[:, None]; return r, np.arccos(np.clip(n[:, 2], -1, 1)), np.arctan2(n[:, 1], n[:, 0])
def radial(l, r):
    q = 1 + np.sqrt(1 - lam); z = np.tanh(r) ** 2; a, b, c = (l + q) / 2, (l + q + 1) / 2, l + 1.5; term = np.ones_like(z); out = term.copy()
    for n in range(900):
        term = term * ((a + n) * (b + n) / ((c + n) * (n + 1))) * z; out += term
        if term.max() < 1e-17 * out.max(): break
    return np.tanh(r) ** l * np.cosh(r) ** -q * out
V = np.column_stack([np.ones(len(D["V"])), D["V"]]); far = 0.; P = []
for L, e in walls:
    q = V[np.abs(V @ ETA @ L[:, 0] - V[:, 0]) < 1e-6]; w = rng.dirichlet(np.ones(len(q)) * .7, size=60); x = w @ q; x /= np.sqrt(np.einsum("ij,jk,ik->i", x, ETA, x))[:, None]; d = np.arccosh(x[:, 0]); n = x[:, 1:] / np.sinh(d)[:, None]; d = d + rng.uniform(-.2, .2, len(d)); x = np.column_stack([np.cosh(d), np.sinh(d)[:, None] * n]); y = x @ (ETA @ L.T @ ETA).T; P.append((x, y)); far = max(far, np.arccosh(x[:, 0].max()), np.arccosh(y[:, 0].max()))
def waves(x, parity):
    d, th, ph = polar(x); out = []
    for l in range(s, LM + 1):
        if l % 2 != parity: continue
        f = radial(l, d) / radial(l, np.array([far]))[0]
        for m in range(l + 1): y = sph_harm_y(l, m, th, ph); out += [f * y.real] + ([f * y.imag] if m else [])
    return np.array(out).T
def forms(x): return np.ones((len(x), 1)) if s == 1 else x if s == 2 else np.column_stack([x[:, i] * x[:, j] for i in range(4) for j in range(i, 4)])            # of degree s - 1; on the saddle x0 x0 is 1 + the others
inside = O.inner_points(D, 6000, 8)[:900]; text = []
for parity in (1, 0):
    rows = []
    for x, y in P:
        A = waves(x, parity) - waves(y, parity); u, d, _ = np.linalg.svd(forms(x), full_matrices=False); u = u[:, d > 1e-9 * d[0]]; rows.append(A - u @ (u.T @ A))
    A, B = np.vstack(rows), waves(inside, parity); Q, _ = np.linalg.qr(np.vstack([A / np.sqrt(len(A)), B / np.sqrt(len(B))])); v = np.linalg.svd(Q[:len(A)], compute_uv=False)[::-1]; n = next((k for k in range(1, 8) if v[k - 1] < .03 * v[k]), 0) if v[0] < 1e-3 else 0; text.append("%s: %d (misfits %s)" % ("odd" if parity else "even", n, " ".join("%.0e" % a for a in v[:6])))
print("rows %s, sort %d, %d walls, round waves up to %d: %s (%.0f s)" % (sys.argv[1], s, len(walls), LM, "; ".join(text), time.time() - t0))
