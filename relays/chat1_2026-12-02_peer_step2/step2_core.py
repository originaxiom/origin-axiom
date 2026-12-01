"""The shared computation of this seat's peer notes on Q0163 and Q0149 (roadmap step 2): frame C's four declared
options, computed in this seat's own code (frame_c_peer.py) and compared with main's committed values. Imported by
q0163_check.py and q0149_check.py; it prints nothing itself. No value of the frame is printed by the check scripts:
only ratios of differences to tolerances, relative differences, and counts. Nothing is compared with any measured value.

Main's files, read as data only, copied byte for byte into main_inputs/ from main at 00816d66d and pinned here:
  BIG_RUN_VALUES_v2.json (B1940, the corrected values), BIG_RUN_VALUES.json (B1932, the uncorrected ones),
  fiber_grid_t90.json (B1932's frame on a grid), area_measure_mp.json (B1940's frame at 17 heights),
  grid.json (B1927) and the_canonical_cusp.json (B1667): the canonical end's table, the frame's definitional input.

THE OPTIONS, as main defines them (B1932's assemble_values.py and area_measure.py, B1940's area_measure_mp.py), computed
here by this seat's own means:
  (b) area: (3/pi) times the integral of F-bar over the fundamental domain against dx dy / y^2. Below Im tau = 6: Gauss-
      Legendre in x on [-1/2, 1/2] and in y on [sqrt(1 - x^2), 6], F-bar evaluated directly in double precision
      (no grid), at 24 x 24 and 40 x 40 nodes. Above 6: Gauss-Legendre in u = 1/y on [1/45, 1/6] at 6 and 10 nodes, plus
      F-bar(45)/45 for the rest (held at its height-45 value, as main), F-bar in extended precision at x = 0 (above 6 it
      is constant in x to about e^(-2 pi 6), shown at two heights by x = 1/2); the end above 6 held at its height-6
      value (the value) or continued on the trend A + B/y fitted to the table's L_2 at x = 0, heights 3 to 6 (the
      bracket). The seat's error: the two resolutions below and above 6 and the bracket, in quadrature.
  (a) move count: the length-weighted mean over closed geodesics of random words of 40 letters in {L, R} (not all one
      letter) of F-bar's mean along each geodesic (10 nodes per unit length, at least 32), each node carried into the
      fundamental domain. 3000 words of this seat's own seed (20261202, not main's), F-bar interpolated linearly on this
      seat's own grid (41 columns, 40 levels from the arc to 6, and rows at 7, 8, 9, 10, 11; nearest beyond); the
      seat's error: the 30-block jackknife and the interpolation's relative error on 200 seeded nodes, in quadrature.
THE TOLERANCE, B1937's, fixed before its look: per value |ln(v_seat / v_main)| <= 3 sqrt(e_m^2 + e_s^2 + delta^2),
e_m and e_s each side's relative error, delta = 5.4e-3.
"""
import hashlib
import json
import math
import random

import mpmath as mp
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import LinearNDInterpolator, NearestNDInterpolator

import frame_c_peer as F

IN = F.HERE / "main_inputs"
PINS = {
    "BIG_RUN_VALUES_v2.json": "9ece85e154238ae9c1fc3dc1664fbb3230a818096a3fcb608a5e22efca168115",
    "BIG_RUN_VALUES.json": "df1c9bee002ecf5eeb7f1f360e497a5c091bf092cdbaa499352ea3201d02b536",
    "fiber_grid_t90.json": "2c14acbf8e58d5be64eb8d457318c439b2442f35319213c39516e2d244a9bf1b",
    "area_measure_mp.json": "612367cccafddbf6ce1ef85aea41870de634a3f7499895d2db98c37a9489eb7f",
    "grid.json": "11d822f4357d1cb562078b3673826b228ab43ed3547bb414c7282d7b88b1dc29",
    "the_canonical_cusp.json": "688152749777970f21a85b3278a39ae33884b9ae99623d5eec541f41de34a774",
}
GRID_KEYS = ["up|L_2|St", "up|L_2|S", "down|L_2|S", "down|L_2|St", "ckm|L_2|St|S", "ckm|L_2|S|St"]
OPTS = ["W-|a (move count)", "W-|b (area)", "W+|a (move count)", "W+|b (area)"]
DELTA = 5.4e-3


def pins(plant=False):
    ok = True
    for name, want in PINS.items():
        raw = (IN / name).read_bytes()
        if plant and name == "BIG_RUN_VALUES_v2.json":
            raw = raw[:-2] + bytes([raw[-2] ^ 1]) + raw[-1:]
        ok = ok and hashlib.sha256(raw).hexdigest() == want
    return ok


def committed(name):
    return json.loads((IN / name).read_text())["options"]


# ---------------------------------------------------------------- pointwise, against main's committed frame
def pointwise(plant=None):
    G = json.loads((IN / "fiber_grid_t90.json").read_text())
    rng = random.Random(1202)
    idx = sorted(rng.sample(range(len(G)), 60))
    worst_np = 0.0
    for i in idx:
        x, y = G[i]["tau"]
        ref = np.concatenate([np.array(G[i]["F"]["canon"][k]) for k in GRID_KEYS])
        mine = F.fbar_np(x, y, plant=plant)
        worst_np = max(worst_np, float(np.max(np.abs(np.log(mine / ref)))))
    A = json.loads((IN / "area_measure_mp.json").read_text())
    L26 = F.L2_at(0.0, 6.0)
    worst_mp = 0.0
    for y in ("6", "10", "22", "45"):
        acc = 0
        for x in (-0.5, -0.25, 0.0, 0.25, 0.5):
            acc = acc + np.array([float(v) for v in F.fbar_mp(x, float(y), L2=L26, plant=plant)]) / 5
        worst_mp = max(worst_mp, float(np.max(np.abs(np.log(acc / np.array(A["fbar_at_heights_held"][y]))))))
    return worst_np, worst_mp, len(idx)


# ---------------------------------------------------------------- (b) area
def _low(n):
    xg, wx = leggauss(n)
    yg, wy = leggauss(n)
    tot = 0
    for x, w1 in zip(0.5 * xg, 0.5 * wx):
        y0 = math.sqrt(1 - x * x)
        ys = 0.5 * (6 - y0) * yg + 0.5 * (6 + y0)
        ws = 0.5 * (6 - y0) * wy
        for y, w2 in zip(ys, ws):
            tot = tot + w1 * w2 * F.fbar_np(x, y) / y ** 2
    return tot


def trend():
    ys = np.array([3.0, 3.5, 4.0, 4.5, 5.0, 6.0])
    L2s = np.array([F.L2_at(0.0, y) for y in ys])
    A = np.vstack([np.ones_like(ys), 1 / ys]).T
    (a, b), *_ = np.linalg.lstsq(A, L2s, rcond=None)
    return float(a), float(b)


def _high(n, bracket, cache):
    a, b = trend()
    L26 = F.L2_at(0.0, 6.0)

    def fb(y):
        key = (round(y, 12), bracket)
        if key not in cache:
            L2 = L26 if bracket == "held" else a + b / y
            cache[key] = np.array([float(v) for v in F.fbar_mp(0.0, y, L2=L2)])
        return cache[key]
    ug, wu = leggauss(n)
    lo, hi = 1 / 45, 1 / 6
    us = 0.5 * (hi - lo) * ug + 0.5 * (hi + lo)
    ws = 0.5 * (hi - lo) * wu
    return sum(w * fb(1 / u) for u, w in zip(us, ws)) + fb(45.0) / 45


def area():
    low24, low40 = _low(24), _low(40)
    cache = {}
    hi = {(n, br): _high(n, br, cache) for n in (6, 10) for br in ("held", "trend")}
    val = (3 / math.pi) * (low40 + hi[(10, "held")])
    err = (3 / math.pi) * np.sqrt((low40 - low24) ** 2 + (hi[(10, "held")] - hi[(6, "held")]) ** 2
                                  + (hi[(10, "trend")] - hi[(10, "held")]) ** 2)
    # x-independence above 6 (information): x = 1/2 against x = 0 at two heights, held
    L26 = F.L2_at(0.0, 6.0)
    xdep = 0.0
    for y in (6.0, 45.0):
        f0 = np.array([float(v) for v in F.fbar_mp(0.0, y, L2=L26)])
        f5 = np.array([float(v) for v in F.fbar_mp(0.5, y, L2=L26)])
        xdep = max(xdep, float(np.max(np.abs(np.log(f5 / f0)))))
    parts = {"low 24 vs 40": float(np.max(np.abs(low24 / low40 - 1))),
             "high 6 vs 10": float(np.max(np.abs(hi[(6, "held")] / hi[(10, "held")] - 1))),
             "bracket": float(np.max(np.abs(hi[(10, "trend")] / hi[(10, "held")] - 1))), "x-dependence above 6": xdep}
    return val, err, parts


# ---------------------------------------------------------------- (a) move count
def reduce(z):
    for _ in range(200):
        z = complex(z.real - math.floor(z.real + 0.5), z.imag)
        if abs(z) < 1 - 1e-15:
            z = -1 / z
        else:
            return z
    return z


def geodesic(word):
    M = np.eye(2)
    for c in word:
        M = M @ (np.array([[1.0, 0.0], [1.0, 1.0]]) if c == "L" else np.array([[1.0, 1.0], [0.0, 1.0]]))
    a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
    tr = a + d
    disc = math.sqrt((d - a) ** 2 + 4 * b * c)
    beta, betap = ((a - d) + disc) / (2 * c), ((a - d) - disc) / (2 * c)
    ell = 2 * math.acosh(abs(tr) / 2)
    return beta, betap, ell


def nodes(word, per_unit=10):
    beta, betap, ell = geodesic(word)
    n = max(32, int(per_unit * ell))
    s0 = -ell / 2
    pts = []
    for j in range(n):
        e = math.exp(s0 + ell * j / n)
        z = (beta * 1j * e + betap) / (1j * e + 1)
        pts.append(reduce(complex(z)))
    return np.array([[p.real, p.imag] for p in pts]), ell


def my_grid():
    pts = []
    for x in np.linspace(-0.5, 0.5, 41):
        y0 = math.sqrt(1 - x * x)
        for j in range(40):
            pts.append((x, y0 + (6 - y0) * (j / 39) ** 1.5))
        for y in (7.0, 8.0, 9.0, 10.0, 11.0):
            pts.append((x, y))
    XY = np.array(pts)
    V = np.array([F.fbar_np(x, y) for x, y in XY])
    return XY, V, LinearNDInterpolator(XY, V), NearestNDInterpolator(XY, V)


def move_count(plant=None):
    XY, V, lin, near = my_grid()

    def interp(P):
        v = lin(P)
        bad = ~np.all(np.isfinite(v), axis=1)
        if bad.any():
            v[bad] = near(P[bad])
        return v
    rng = random.Random(20261202)
    words = []
    while len(words) < 3000:
        w = "".join(rng.choice("LR") for _ in range(40))
        if "L" in w and "R" in w:
            words.append(w)
    A, ell, allp = [], [], []
    above = 0
    for w in words:
        P, L = nodes(w)
        above += int(np.sum(P[:, 1] > 11))
        A.append(interp(P).mean(0))
        ell.append(L)
        allp.append(P)
    A, ell = np.array(A), np.array(ell)
    R = (ell[:, None] * A).sum(0) / ell.sum()
    jk = []
    for bl in np.array_split(np.arange(len(words)), 30):
        m = np.ones(len(words), bool)
        m[bl] = False
        jk.append((ell[m][:, None] * A[m]).sum(0) / ell[m].sum())
    se = np.sqrt(29 * np.mean((np.array(jk) - R) ** 2, 0))
    # the interpolation's relative error on 200 seeded nodes below 11
    rng2 = random.Random(7)
    flat = np.concatenate(allp)
    flat = flat[flat[:, 1] <= 11]
    pick = flat[rng2.sample(range(len(flat)), 200)]
    direct = np.array([F.fbar_np(x, y) for x, y in pick])
    rel = np.sqrt(np.mean((interp(pick) / direct - 1) ** 2, 0))
    err = np.sqrt(se ** 2 + (rel * R) ** 2)
    info = {"nodes": int(sum(len(p) for p in allp)), "above 11": above, "grid": len(XY),
            "interp rms rel (max)": float(rel.max()), "jackknife rel (max)": float(np.max(se / R))}
    return R, err, info


# ---------------------------------------------------------------- the comparison
def compare(mine, committed_opts, swap_worlds=False):
    """per option and position, |ln(v_seat / v_main)| / tolerance (B1937)"""
    out = {}
    for opt in OPTS:
        ref_opt = opt
        if swap_worlds:
            ref_opt = opt.replace("W-", "W#").replace("W+", "W-").replace("W#", "W+")
        vs, es = mine[opt]
        vm = np.array(committed_opts[ref_opt]["values"])
        em = np.array(committed_opts[ref_opt]["error"])
        dl = np.log(np.array(vs) / vm)
        tol = 3 * np.sqrt((em / vm) ** 2 + (np.array(es) / np.array(vs)) ** 2 + DELTA ** 2)
        out[opt] = (np.abs(dl) / tol).tolist()
    return out


def options(plant=None):
    """the 28 values and errors, per option, in the committed order"""
    va, ea, ia = move_count(plant)
    vb, eb, pb = area()
    mine = {}
    for w in ("W-", "W+"):
        mine["%s|a (move count)" % w] = (F.pick(list(va), w), F.pick(list(ea), w))
        mine["%s|b (area)" % w] = (F.pick(list(vb), w), F.pick(list(eb), w))
    return mine, ia, pb


# ---------------------------------------------------------------- the cusp
LIMITS = {"W-": [0, 0, 0, 0, mp.mpf(5) / 12, mp.mpf(5) / 12, mp.mpf(7) / 12],
          "W+": [0, 0, 0, 0, mp.mpf(7) / 12, mp.mpf(7) / 12, mp.mpf(5) / 12]}


def cusp(y):
    f = F.fbar_mp(0.0, y, L2=F.L2_at(0.0, 6.0))
    return {w: max(abs(v - lim) for v, lim in zip(F.pick(f, w), LIMITS[w])) for w in ("W-", "W+")}


def underflow(ys=(20.0, 30.0, 45.0)):
    """max |d ln| between the double-precision and the extended-precision frame (non-finite counts as infinite)"""
    out = {}
    L26 = F.L2_at(0.0, 6.0)
    for y in ys:
        with np.errstate(all="ignore"):
            try:
                a = F.fbar_np(0.0, y, L2=L26)
            except (ValueError, np.linalg.LinAlgError, ZeroDivisionError, OverflowError):
                a = np.full(14, np.nan)
        b = np.array([float(v) for v in F.fbar_mp(0.0, y, L2=L26)])
        with np.errstate(all="ignore"):
            d = np.abs(np.log(a / b))
        out[y] = float(np.max(np.where(np.isfinite(d), d, np.inf)))
    return out
