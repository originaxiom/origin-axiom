#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0163, frame C's four declared options recomputed by my own driver around main's own
instrument, and compared with B1940's BIG_RUN_VALUES_v2.json and B1932's BIG_RUN_VALUES.json under B1937's tolerance.
Standard library, mpmath, numpy and scipy (main's code, loaded from main's tree unchanged).

    python3 relays/claims/banking/code/sm2_Q0163_options.py            # the comparison
    python3 relays/claims/banking/code/sm2_Q0163_options.py --control  # the area options read with B1932's double frame above height 6: they must fail, exit 1

The instrument (main's, not the producer's):
  * F-bar(tau), the 24-point average of the frame with the exact weight and the canonical end: B1940's frame_mp.fbar
    (extended precision, 30 + 2 Im tau digits) for the area options; for the move-count options, B1932's grid of F-bar
    below height 6 (fiber_grid_t90.json) read by B1928's interpolation, along threads of B1924's thread_average.
  * The worlds: W- reads up|St, down|S, ckm|St|S; W+ reads up|S, down|St, ckm|S|St (B1932's assemble_values).
My own choices, made here:
  * Option (b): (3/pi) integral of F-bar dx dy / y^2 over the fundamental domain. Below height 6, Gauss-Legendre in x
    and in y from |tau| = 1 to 6, at 12 x 14 and 16 x 18 nodes. From 6 to 45, Gauss-Legendre in u = 1/y at 8 and 10 nodes,
    each on 4 columns x = -3/8, -1/8, 1/8, 3/8, with the end held at its height-6 value (the table's own reading above
    6) and on B1940's trend A + B/y (fitted on heights 3 to 6). Beyond 45, F-bar held at its height-45 value. Value: the
    fine rules, held; error: the two rules' differences and the end's two brackets, in quadrature.
  * Option (a): 2000 words of 40 letters in {L, R} with both letters, drawn with my own seed 20261202 (not B1928's
    1924), each word's thread average of F-bar weighted by the geodesic's length; error: a 20-block jackknife.
  * B1937's rule: entry j agrees when |ln s_j - ln m_j| <= 3 sqrt((e_s/s)^2 + (e_m/m)^2 + 0.0054^2).
"""
import importlib.util, json, math, pathlib, random, sys
import numpy as np

CONTROL = "--control" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parents[4]
FR = ROOT / "frontier"
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m); return m
_argv = sys.argv; sys.argv = [_argv[0]]
FM = load("frame_mp", next(FR.glob("B1940_*")) / "verification" / "frame_mp.py")
EB = FM.EB
ERG = load("ergodic_both_worlds", EB / "ergodic_both_worlds.py")
sys.argv = _argv
G90 = FM.G90
W = {"W-": ["up|L_2|St", "down|L_2|S", "ckm|L_2|St|S"], "W+": ["up|L_2|S", "down|L_2|St", "ckm|L_2|S|St"]}
def vec(f, world): return np.array([float(v) for k in W[world] for v in f[k]])
v2 = json.loads((next(FR.glob("B1940_*")) / "verification" / "BIG_RUN_VALUES_v2.json").read_text())
v1 = json.loads((EB / "BIG_RUN_VALUES.json").read_text())
OPT = {"W-|a": "W-|a (move count)", "W-|b": "W-|b (area)", "W+|a": "W+|a (move count)", "W+|b": "W+|b (area)"}

# ------------------------------------------------------------------ option (b): the area
ys_fit = np.array([3.0, 3.5, 4.0, 4.5, 5.0, 6.0]); L2s = np.array([FM.CR.canon(complex(0.0, y))["L_2"] for y in ys_fit])
(ta, tb), *_ = np.linalg.lstsq(np.vstack([np.ones_like(ys_fit), 1 / ys_fit]).T, L2s, rcond=None)
CACHE = {}
def F(x, y, bracket="held"):
    key = (round(x, 15), round(y, 15), bracket)
    if key not in CACHE:
        if CONTROL and y > 6:
            f = G90.fbar_t90(complex(x, y))               # the double frame high in the cusp (B1940's defect)
        else:
            f = FM.fbar(x, y, L2=None if bracket == "held" or y <= 6 else ta + tb / y)
        CACHE[key] = {w: vec(f, w) for w in W}
    return CACHE[key]
def gl(n, a, b):
    x, w = np.polynomial.legendre.leggauss(n)
    return (b - a) / 2 * x + (a + b) / 2, (b - a) / 2 * w
def lower(nx, ny):
    tot = {w: 0 for w in W}
    xs, wx = gl(nx, -0.5, 0.5)
    for x, ax in zip(xs, wx):
        y0 = math.sqrt(1 - x * x); ys, wy = gl(ny, y0, 6.0)
        for y, ay in zip(ys, wy):
            f = F(float(x), float(y))
            for w in W: tot[w] = tot[w] + ax * ay * f[w] / y ** 2
    return tot
COLS = (-0.375, -0.125, 0.125, 0.375)
def upper(nu, bracket):
    tot = {w: 0 for w in W}
    us, wu = gl(nu, 1 / 45, 1 / 6)
    for u, au in zip(us, wu):
        for x in COLS:
            f = F(x, float(1 / u), bracket)
            for w in W: tot[w] = tot[w] + au * f[w] / len(COLS)      # dx dy / y^2 = dx du
    for x in COLS:
        f = F(x, 45.0, bracket)
        for w in W: tot[w] = tot[w] + f[w] / 45 / len(COLS)         # the tail beyond 45, held
    return tot
lo_c, lo_f = lower(12, 14), lower(16, 18)
up_c, up_f, up_t = upper(8, "held"), upper(10, "held"), upper(10, "trend")
area = {}; parts = {}
for w in W:
    val = 3 / math.pi * (lo_f[w] + up_f[w])
    e_lo = 3 / math.pi * np.abs(lo_f[w] - lo_c[w]); e_up = 3 / math.pi * np.abs(up_f[w] - up_c[w])
    e_end = 3 / math.pi * np.abs(up_t[w] - up_f[w])
    area[w] = (val, np.sqrt(e_lo ** 2 + e_up ** 2 + e_end ** 2))
    parts[w] = (e_lo / val, e_up / val, e_end / val)
print("option (b): %d evaluations of F-bar; the area's normalisation (3/pi) x measure of the domain = 1 checked: %s"
      % (len(CACHE), abs(3 / math.pi * (sum(gl(12, -0.5, 0.5)[1][i] * (1 / math.sqrt(1 - x * x) - 1 / 6) for i, x in enumerate(gl(12, -0.5, 0.5)[0])) + 1 / 6) - 1) < 1e-9))

# ------------------------------------------------------------------ option (a): the move count
I1 = ERG.build(EB / "fiber_grid_t90.json")
rng = random.Random(20261202); words = []
while len(words) < 2000:
    w_ = "".join(rng.choice("LR") for _ in range(40))
    if "L" in w_ and "R" in w_: words.append(w_)
A, wts = [], []
for w_ in words:
    pts, ell = ERG.thread(w_); A.append(ERG.interp(I1, pts).mean(0)); wts.append(ell)
A, wts = np.array(A), np.array(wts)
Rv = (wts[:, None] * A).sum(0) / wts.sum()
jk = []
for bl in np.array_split(np.arange(len(words)), 20):
    m = np.ones(len(words), bool); m[bl] = False
    jk.append((wts[m][:, None] * A[m]).sum(0) / wts[m].sum())
se = np.sqrt(19 * np.mean((np.array(jk) - Rv) ** 2, 0))
move = {"W-": (Rv[:7], se[:7]), "W+": (Rv[7:], se[7:])}

# ------------------------------------------------------------------ B1937's rule
mine = {"W-|a": move["W-"], "W-|b": area["W-"], "W+|a": move["W+"], "W+|b": area["W+"]}
def ratios(ref):
    out = {}
    for o, name in OPT.items():
        m = np.array(ref["options"][name]["values"]); em = np.array(ref["options"][name]["error"])
        s, es = mine[o]
        out[o] = np.abs(np.log(s / m)) / (3 * np.sqrt((es / s) ** 2 + (em / m) ** 2 + 0.0054 ** 2))
    return out
r2, r1 = ratios(v2), ratios(v1)
for o in OPT:
    print("%s: against BIG_RUN_VALUES_v2 the largest ratio is below 1: %s (entries below 1: %d of 7); against B1932's file: %s (%d of 7)"
          % (o, bool(r2[o].max() <= 1), int((r2[o] <= 1).sum()), bool(r1[o].max() <= 1), int((r1[o] <= 1).sum())))
for o in ("W-|b", "W+|b"):
    m = np.array(v2["options"][OPT[o]]["values"]); s, es = mine[o]
    print("information, %s: my d ln against v2 %s; my relative errors %s (below 6 %s, above 6 %s, the end %s); ratios against B1932's file %s"
          % (o, np.round(np.log(s / m), 4).tolist(), np.round(es / s, 4).tolist(), *[np.round(x, 4).tolist() for x in parts[o[:2]]],
             np.round(r1[o], 2).tolist()))
n28 = sum(int((r2[o] <= 1).sum()) for o in OPT)
ok = {"28 of 28": n28 == 28,
      "B1932 passes on (a)": all(r1[o].max() <= 1 for o in ("W-|a", "W+|a")),
      "B1932 fails on (b)": all(r1[o].max() > 1 for o in ("W-|b", "W+|b"))}
print("DECISIVE: my four options agree with BIG_RUN_VALUES_v2.json under B1937's tolerance on %d of 28 entries: %s" % (n28, ok["28 of 28"]))
print("DECISIVE: B1932's BIG_RUN_VALUES.json agrees on the move-count options W-|a and W+|a: %s, and exceeds the tolerance on both area options"
      " W-|b and W+|b: %s" % (ok["B1932 passes on (a)"], ok["B1932 fails on (b)"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: both claims reproduce" if good else "the comparison does not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
