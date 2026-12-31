"""M199, question 3, by a second way: waves in the ring run's room put together from round ones about a special point, and fitted at the walls of the cell. A level is where the misfit goes to nought.
python3 at_the_walls.py none|sign|sign2|sign3|root odd|even|both from to     a plain wave: with nothing, a sign or the cube root on the records; odd or even under the turn
python3 at_the_walls.py step|step:sign|step:root|step:both odd|even from to   a step without source, with nothing, a sign, the root or both on the records, by its level of curl squared"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "sm_thoughts_2026-12-31", "who_pulls_whom"))
import itertools
import numpy as np
from scipy.special import sph_harm_y
import one_alone as O
t0 = time.time(); what, turn_ = sys.argv[1:3]; what, _, with_ = what.partition(":"); lo, hi = float(sys.argv[3]), float(sys.argv[4]); LM, PER = [next((int(x.split("=")[1]) for x in sys.argv if x.startswith(k)), d) for k, d in (("--l=", 21), ("--per=", 44))]; ETA, run = O.ETA, "LLFLLFLLF"
X0, sg = O.FOUND[run]; X0, _ = O.polish(run, np.array(X0), sg); D = O.cell(run, X0, sg); t = O.trace(run); R = D["radius"]; walls = [(np.array(L), np.array(e)) for L, e in D["elems"]]; rng = np.random.default_rng(7)
def polar(X): r = np.arccosh(np.maximum(X[:, 0], 1 + 1e-15)); n = X[:, 1:] / np.linalg.norm(X[:, 1:], axis=1)[:, None]; return r, np.arccos(np.clip(n[:, 2], -1, 1)), np.arctan2(n[:, 1], n[:, 0])
# places on the walls and a little to both sides of them; and places inside
V = np.column_stack([np.ones(len(D["V"])), D["V"]]); PX, PZ, E, LL = [], [], [], []
for L, e in walls:
    q = V[np.abs(V @ ETA @ L[:, 0] - V[:, 0]) < 1e-6]; w = rng.dirichlet(np.ones(len(q)) * .7, size=PER); P = w @ q; P /= np.sqrt(np.einsum("ij,jk,ik->i", P, ETA, P))[:, None]; r = np.arccosh(P[:, 0]); d = P[:, 1:] / np.sinh(r)[:, None]; r = r + rng.uniform(-.2, .2, len(r)); X = np.column_stack([np.cosh(r), np.sinh(r)[:, None] * d]); PX.append(X); PZ.append(X @ (ETA @ L.T @ ETA).T); E += [e] * len(X); LL += [L] * len(X)
PX, PZ, E, LL = np.vstack(PX), np.vstack(PZ), np.array(E), np.array(LL); PI = O.inner_points(D, 6000, 8)[:900]; RMAX = max(np.arccosh(PX[:, 0].max()), np.arccosh(PZ[:, 0].max()), R)
def radial(l, lam, r):
    """the round wave of level lam and turning l that is smooth in the middle, by its series"""
    s = 1 + np.sqrt(1 - lam + 0j); z = np.tanh(r) ** 2; a, b, c = (l + s) / 2, (l + s + 1) / 2, l + 1.5; term = np.ones_like(z, complex); out = term.copy()
    for n in range(600):
        term = term * ((a + n) * (b + n) / ((c + n) * (n + 1))) * z; out += term
        if np.abs(term).max() < 1e-16 * np.abs(out).max(): break
    return (np.tanh(r) ** l * np.cosh(r) ** -s * out).real
ls = lambda parity: [l for l in range(0, LM + 1) if parity == "both" or l % 2 == (parity == "odd")]
def harmonics(P, l, slopes=False):
    r, th, ph = P; out = []
    for m in range(l + 1):
        if slopes: y, g = sph_harm_y(l, m, th, ph, diff_n=1); parts = np.stack([y, g[..., 0], 1j * m * y / np.sin(th)])
        else: parts = sph_harm_y(l, m, th, ph)[None]
        out.append(parts.real); 
        if m: out.append(parts.imag)
    return np.array(out).transpose(1, 2, 0)                                   # (value, slope th, slope ph) x places x m
sets = [polar(P) for P in (PX, PZ, PI)]; YY = {}
def angular(k, l):
    if (k, l) not in YY: YY[k, l] = harmonics(sets[k], l, what == "step")
    return YY[k, l]
def plain(k, lam): return np.hstack([radial(l, lam, sets[k][0])[:, None] / abs(radial(l, lam, np.array([RMAX]))[0]) * angular(k, l)[0] for l in ls(turn_)])
def frame(X):
    r, th, ph = polar(X); s, c = np.sin, np.cos; n = np.column_stack([s(th) * c(ph), s(th) * s(ph), c(th)]); return np.stack([np.column_stack([np.sinh(r), np.cosh(r)[:, None] * n]), np.column_stack([0 * r, c(th) * c(ph), c(th) * s(ph), -s(th)]), np.column_stack([0 * r, -s(ph), c(ph), 0 * r])], 1)
def steps(k, level):
    """steps without source, curl of curl = level: along the turnings, and the curl of these; numbers in the frame (outward, th, ph) of the place"""
    r = sets[k][0]; out = []; h = 1e-4
    for l in range(1, LM + 1):
        f = lambda x: radial(l, level + 1, x); y, yt, yp = angular(k, l); n = abs(f(np.array([RMAX]))[0]); a = f(r) / n; b = (np.sinh(r + h) * f(r + h) - np.sinh(r - h) * f(r - h)) / (2 * h * np.sinh(r)) / n
        if turn_ == "both" or l % 2 == (turn_ == "odd"): out.append(np.stack([0 * y, -a[:, None] * yp, a[:, None] * yt], 1))                      # x -> -x gives (-1)^l
        if turn_ == "both" or l % 2 == (turn_ == "even"): out.append(np.stack([l * (l + 1) * (a / np.sinh(r))[:, None] * y, b[:, None] * yt, b[:, None] * yp], 1) / l)      # and the curl of it the other sign
    return np.concatenate(out, 2)
if what == "step": FX, FZ = frame(PX), frame(PZ); GO = np.einsum("pai,ij,pjk,pbk->pab", FX, ETA, LL, FZ) * -1                                # the frame of Z carried over the wall, seen from the frame at X
signs = [np.array(x) * (t // 2) for x in ((1, 0), (0, 1), (1, 1))]; M = np.array(O.record_pages(run, t)[-1]); root = next(np.array(q) * (t // 3) for q in itertools.product(range(3), repeat=2) if q != (0, 0) and ((M @ (np.array(q) * (t // 3)) - np.array(q) * (t // 3)) % t == 0).all())
q = {"none": np.zeros(2, int), "sign": signs[0], "sign2": signs[1], "sign3": signs[2], "root": root, "step": {"": 0 * root, "sign": signs[0], "root": root, "both": (root + signs[0]) % t}[with_]}[what]; ch = np.exp(2j * np.pi * (E @ q) / t); ch = ch.real if np.abs(ch.imag).max() < 1e-9 else ch
def misfit(lam):
    if what == "step": A = steps(0, lam) - ch[:, None, None] * np.einsum("pab,pbm->pam", GO, steps(1, lam)); B = steps(2, lam); A, B = A.reshape(-1, A.shape[2]), B.reshape(-1, B.shape[2])
    else: A, B = plain(0, lam) - ch[:, None] * plain(1, lam), plain(2, lam)
    Q, _ = np.linalg.qr(np.vstack([A / np.sqrt(len(A)), B / np.sqrt(len(B))])); return np.linalg.svd(Q[:len(A)], compute_uv=False)[::-1][:4]
xs = np.arange(lo, hi, next((float(x[7:]) for x in sys.argv if x.startswith("--step=")), .06)); ys = np.array([misfit(x)[0] for x in xs]); found = []
for i in range(1, len(xs) - 1):
    if ys[i] < ys[i - 1] and ys[i] <= ys[i + 1]:                                 # the square of the misfit is a parabola about a level
        x, h = xs[i], xs[1] - xs[0]; f = [ys[i - 1], ys[i], ys[i + 1]]
        for _ in range(2):
            a, b, c = np.array(f) ** 2; x = x + h * (a - c) / (2 * (a - 2 * b + c)); h /= 6; f = [misfit(v)[0] for v in (x - h, x, x + h)]
        found.append((x, misfit(x)))
print("%s%s, %s under the turn, round waves up to %d, %d walls, reach %.2f (%.0f s); half a unit further on the misfit is %.1e" % (what, {"": "", "sign": " with a sign", "root": " with the root", "both": " with the root and a sign"}[with_], turn_, LM, len(walls), RMAX, time.time() - t0, misfit(hi + .5)[0]))
for x, s in found:
    k = next((k for k in range(1, 4) if s[k - 1] < .06 * s[k]), 0)                  # so many small ones, and then a gap
    if k: print("   level %.5f   misfits %s   so many alike: %d" % (x, " ".join("%.1e" % v for v in s), k))
