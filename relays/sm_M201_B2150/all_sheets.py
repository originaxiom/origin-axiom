"""M201: closed flat sheets of a room anywhere, not only along the rim's line; what the turn does to them; and what they give of the sort (2, 3), with no phase.
python3 all_sheets.py run [reach]            --short: one line for a room"""
import itertools, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "sm_M198_P1011"))
import numpy as np
from scipy.spatial import HalfspaceIntersection
import sheets as S
t0 = time.time(); r = tuple(int(c) for c in sys.argv[1].split(",")); num = [float(x) for x in sys.argv[2:] if x[0].isdigit()]; reach = num[0] if num else .5 * np.log(2 * 12000 * S.SHAPES[r][1] / np.pi); SHORT = "--short" in sys.argv; say = (lambda *a, **k: None) if SHORT else print; R = S.Room(r, reach); G, ETA, X0 = R.G, S.ETA, S.X0; E3 = S.E3
def key(n): n = n * np.sign(n[np.argmax(np.abs(np.round(n, 5)))]); return tuple(np.round(n, 3) + 0.)
# motions that only shift, or shift and mirror by half a turn: they leave planes where they are
tr = np.einsum("nii->n", G); d = np.arccosh(np.maximum(G[:, 0, 0], 1)); planes = {}; short = []
for L in G[(d > 1e-6) & (d < 4.6)]:
    w = np.linalg.eigvals(L); w = w[np.argsort(-np.abs(w))]; c = w[1].real
    if abs(w[1].imag) < 1e-5 and abs(abs(c) - 1) < 1e-5: u, s, v = np.linalg.svd(L - np.sign(c) * np.eye(4)); short.append(v[2:].T)
B = np.array(short); W = np.einsum("nia,nib->nab", B, B); say("rows %s: %d motions, by the size %.0f; %d of the shorter ones leave planes alone (%.0f s)" % (sys.argv[1], len(G), R.expected, len(B), time.time() - t0), flush=True)
for i in range(len(B)):                                                               # two of them with a plane in common
    M = np.concatenate([np.broadcast_to(B[i], (len(B) - i - 1, 4, 2)), -B[i + 1:]], 2); s = np.linalg.svd(M, compute_uv=False)
    for j in np.nonzero((s[:, 3] < 1e-6) & (s[:, 2] > 1e-3))[0]:
        v = np.linalg.svd(M[j])[2][3]; n = B[i] @ v[:2]; q = -(n @ ETA @ n)
        if q > 1e-6: n = n / np.sqrt(q); planes.setdefault(key(n), n)
def closes(n, st):
    """the cell of the sheet about its place nearest to the middle; its size in parts of 2 pi"""
    p = X0 + n * (X0 @ ETA @ n); p = p / np.sqrt(p @ ETA @ p); N = np.linalg.svd(np.array([ETA @ p, ETA @ n]))[2][2:]; e1 = N[0] / np.sqrt(-(N[0] @ ETA @ N[0])); e2 = N[1] + e1 * (N[1] @ ETA @ e1); e2 = e2 / np.sqrt(-(e2 @ ETA @ e2)); F = np.array([p, e1, e2]).T
    pts = np.array([(E3 @ F.T @ ETA @ L @ F)[:, 0] for L in st]); pts = pts[pts[:, 0] > 1 + 1e-6]
    if len(pts) < 4: return None
    box = np.array([[1, 0, -1.2], [-1, 0, -1.2], [0, 1, -1.2], [0, -1, -1.2]]); V = np.unique(np.round(HalfspaceIntersection(np.vstack([np.column_stack([pts[:, 1:], 1. - pts[:, 0]]), box]), np.zeros(2)).intersections, 8), axis=0)
    if (np.hypot(*V.T) > 1 - 1e-7).any(): return None
    V = V[np.argsort(np.arctan2(V[:, 1], V[:, 0]))]; Q = np.column_stack([np.ones(len(V)), V]) / np.sqrt(1 - (V ** 2).sum(1))[:, None]; a = 0.
    for i in range(len(Q)): x, y, z = Q[i], Q[i - 1], Q[(i + 1) % len(Q)]; u, w = y - x * (x @ E3 @ y), z - x * (x @ E3 @ z); a += np.arccos(np.clip(-(u @ E3 @ w) / np.sqrt((u @ E3 @ u) * (w @ E3 @ w)), -1, 1))
    return ((len(Q) - 2) * np.pi - a) / 2 / np.pi
sheets, known = [], set()
for k, n in sorted(planes.items(), key=lambda x: abs(x[1][0])):
    if k in known or abs(n[0]) > np.sinh(1.8): continue
    im = G @ n; plus, minus = np.abs(im - n).max(1) < 1e-5, np.abs(im + n).max(1) < 1e-5; area = closes(n, G[plus | minus]) if (plus | minus).sum() > 6 else None
    for v in im[np.abs(im[:, 0]) < np.sinh(3.)]: known.add(key(v))
    if area: sheets.append(dict(n=n, area=area, far=np.arcsinh(abs(n[0])), sides=1 if minus.any() else 2, copies={key(v) for v in im[np.abs(im[:, 0]) < np.sinh(3.)]}))
for q in sheets: q["turned"] = next((j for j, p in enumerate(sheets) if key(R.T @ q["n"]) in p["copies"]), None)
PAIRS = [(i, j) for i in range(4) for j in range(i, 4)]
def nine(q, g):
    """the squares of the directions of the copies between the middle and its image, each with the sign of the side"""
    im = G @ q["n"]; im = im[np.unique(np.round(im, 3) + 0., axis=0, return_index=True)[1]]; im = im[tight(im)]; b = np.cosh(.013) * X0 + np.sinh(.013) * np.concatenate([[0], [.36, .48, .8]]); s0, s1 = im @ ETA @ b, im @ ETA @ (g @ b); c = s0 * s1 < 0; U, s = im[c], np.sign(s1[c]); return sum((x * (np.outer(u, u) + ETA / 4 * 1.) for x, u in zip(s, U)), np.zeros((4, 4)))
def tight(im):
    """each copy once, also where rounding falls to both sides"""
    o = np.argsort(im[:, 0]); keep = np.ones(len(im), bool)
    for a in range(1, 12): close = np.abs(im[o[a:]] - im[o[:-a]]).max(1) < 1e-4; keep[o[a:][close]] = False
    return keep
def flat(z): return np.concatenate([[m[i, j] for i, j in PAIRS] for m in z])
empty = []
for i, j in PAIRS: M = np.zeros((4, 4)); M[i, j] = M[j, i] = 1; M = M - ETA * np.sum(ETA * M) / 4; empty.append(flat([M - g @ M @ g.T for g in (R.a, R.b)]))
empty = np.array(empty); u = np.linalg.svd(empty, full_matrices=False); E = u[2][u[1] > 1e-9 * u[1][0]]; Z = []
for i, q in enumerate(sheets):
    z = None
    if q["sides"] == 2: z = flat([nine(q, g) for g in (R.a, R.b)]); z = z - E.T @ (E @ z); Z.append((i, z))
    say("  sheet %d: size %.2f, %s, %.3f from the special point; the turn takes it to %s%s" % (i, q["area"], "one side only" if q["sides"] == 1 else "two sides", q["far"], "itself" if q["turned"] == i else "sheet %s" % q["turned"], "" if z is None else "; gives %.2f of this sort" % np.linalg.norm(z)), flush=True)
sv = np.linalg.svd(np.array(list(zz.values())), compute_uv=False) if (zz := dict(Z)) else np.zeros(0); rank = lambda A: int((np.linalg.svd(np.array(A), compute_uv=False) > 1e-4).sum()) if len(A) else 0
hand = [zz[i] + zz[sheets[i]["turned"]] for i in zz if sheets[i]["turned"] in zz]; other = [zz[i] - zz[sheets[i]["turned"]] for i in zz if sheets[i]["turned"] in zz]; n = rank(list(zz.values()))
print("%s%d closed sheets, %d with one side, %d that the turn takes to another; the ones with two sides give %d light things of the sort (2, 3): of the light hand %d, of the other %d%s (%.0f s)" % (sys.argv[1] + " t=%d: " % R.t if SHORT else "  ", len(sheets), sum(q["sides"] == 1 for q in sheets), sum(q["turned"] != i for i, q in enumerate(sheets)), n, rank(hand), rank(other), " (sizes %s)" % " ".join("%.1e" % v for v in sv[:6]) if n else "", time.time() - t0), flush=True)
