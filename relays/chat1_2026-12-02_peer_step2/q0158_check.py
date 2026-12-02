#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0158 (fam3-v1-high-03; roadmap step 5, the scale joint), in part: a second
computation in this seat's own code (frame_c_peer.py beside this script, written for its step 2 notes, and the
geometry below). It imports nothing of main's or of the producer's code and reads no file of the producer's. No value of
the frame's outputs is printed: only exponents (slopes), deviations, counts and geometric quantities. Nothing is
compared with any measured value.

    python3 relays/chat1_2026-12-02_peer_step2/q0158_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_step2/q0158_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-12-02_peer_step2/q0158_check.py --plant K4   # one plant alone; exits 1 if caught

THE CARD, as this seat's masked copy shows it: a theorem card auditing whether the measure C01 plays the cusp depth's
part. This check covers the parts that need no masked number: the combinatorics of the length-10 words, the geometry of
the closed geodesics and of the area family, the cusp exponents of B1945, and the 12-pair symmetry. The linear and
geometric read-outs' values (r1/r2 at the card's end L, the differential log-slopes, the horocycle cut-off slopes, the
Gramian) depend on the card's end, L_2 = #/# in the masked copy, and are not checked.

DEFINITIONS, the card's: L = [[1, 1], [0, 1]], R = [[1, 0], [1, 1]]; a word w gives W, the product in order, and its
closed geodesic is that of gamma = W^T, of length 2 arccosh(tr W / 2), reduced to F = {|Re tau| <= 1/2, |tau| >= 1}
(read here: the axis of gamma, sampled uniformly in arc length over one period, each point carried into F). A word's
mean height <y>_w is the arc-length mean of Im tau there. C01's weights on the 1022 words of length 10 that are not one
letter repeated: p^(#L) (1 - p)^(#R) ell(w); <y> = the weighted mean of <y>_w. w_n = L R^n; Delta_s(y <= 2) = the arc
length of its closed geodesic, in F, at Im tau <= 2. The area family on F: d mu_alpha = y^(-alpha) dx dy / Z(alpha).
Exponents: k_i = -d ln r_i / (2 pi dy) of F-bar's ratios r_2 = m2/m3 and r_1 = m1/m3 for the up and down sectors read
with S (this seat's frame C, the end held fixed), estimated between Im tau = 20 and 25 at x = 0.

WHAT THIS SEAT KNEW BEFORE: frame C, written anew for PEER_Q0163 and PEER_Q0149 (relays/chat1_2026-12-02_peer_step2);
its W-F25 (2026-11-15) computed frame C's cusp exponents per point (at the mark (3/5, 1) up, (2/5, 11/10) down, with the
end held at 1.5, 2.25 and 3.0, the same), not the 24-point average's; its W-P1c (2026-11-18) the move count's and the
area's shares of time above heights 1.118, 2, 4 and 6 (the area's below 2: 1 - 3/(2 pi)). Nothing of this card's other
numbers was computed before. Not blind to the mass ratios (W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it if and only if K0 to K5
all hold:
  K0. There are 1022 words of length 10 not one letter repeated, falling into 106 classes under rotation (the card's
      "106 ... classes (1,022 words)").
  K1. For p = 1/8, <y> = 2.4228 within 5e-4 (relative).
  K2. For w_256, Delta_s(y <= 2) = 1.3665 and <y> = 36.31, each within 5e-4 (relative), and Delta_s(y <= 2) tends to
      2 ln 2: at n = 4096 within 2e-3 of it.
  K3. Z(2) = pi/3 within 1e-12, and the alpha = 2 weight below Im tau = 2 is 52.254 % within 1e-3 % (both computed by
      quadrature here and set against the closed forms pi/3 and 1 - 3/(2 pi)).
  K4. The exponents, at each held end L = 1.5, 2.25 and 3.0: up S (k_2, k_1) = (1/10, 1/2), down S (k_2, k_1) =
      (1/5, 11/20), each within 5e-4 (the card's own failure clause).
  K5. At tau = 0.1 + 1.3 i (end 2.25), every output of the point (a, b) equals that of (-a, -b) within 1e-20, for all 12
      pairs (extended precision).
  A failure is a fault in the card as this seat reads it, or in this seat's reading or computation; the note says which.
Information lines: the number of rotation classes that are primitive (aperiodic); <y> and the share of arc length
below 2 at p = 1/2 (the card masks them); Delta_s and <y> along n.

PRIOR, by hand, before the run: K0 holds (necklaces of length 10: 108, less the two constant ones; of these 99 are
aperiodic, so "primitive" would overcount by 7); K3 holds (closed forms); K2 likely (a long cusp excursion's two ends
each contribute ln 2 below height 2 in the limit); K1 and K4 likely; K5 holds if the frame's (a, b) -> (-a, -b) is a
symmetry, which the card states.

PLANTS (--control: all at once; --plant K#: one alone; exit 1 if caught): K0 classes counted up to rotation and
reflection; K1 the geodesics left unreduced (not carried into F); K2 the same, for w_n; K3 the weight below 3 in place
of 2; K4 the up sector given the down sector's charges; K5 the pair (a, b) set against (a, -b).

NOT CHECKED: the linear read-out's r1/r2 values (0.12431, 0.1279, 0.1333, 0.13071), the differential log-slopes (4.9613,
2.7438, 4.9961, 2.7492), the alpha -> 1+ scaling, the horocycle cut-off slopes, the Gramian's values, the C09 rescaling
(an identity: ratios are scale-free), compact-interior positivity; all at the card's masked end.
"""
import itertools
import math
import sys

import mpmath as mp
import numpy as np

import frame_c_peer as F

PARTS = ["K0", "K1", "K2", "K3", "K4", "K5"]
if "--control" in sys.argv:
    PLANT = set(PARTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
else:
    PLANT = set()
LM = np.array([[1, 1], [0, 1]], dtype=object)
RM = np.array([[1, 0], [1, 1]], dtype=object)


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- K0
def classes(words, reflect=False):
    seen = set()
    for w in words:
        rots = {w[i:] + w[:i] for i in range(len(w))}
        if reflect:
            rots |= {r[::-1] for r in rots}
        seen.add(min(rots))
    return seen


def primitive(w):
    return all(w != w[i:] + w[:i] for i in range(1, len(w)))


# ---------------------------------------------------------------- geometry
def reduce_many(z, do=True):
    if not do:
        return z
    z = z.copy()
    for _ in range(500):
        z = z - np.floor(z.real + 0.5)
        inside = np.abs(z) < 1 - 1e-15
        if not inside.any():
            break
        z[inside] = -1 / z[inside]
    return z


def axis(word):
    W = np.array([[1, 0], [0, 1]], dtype=object)
    for c in word:
        W = W.dot(LM if c == "L" else RM)
    g = W.T
    a, b, c, d = (int(g[0, 0]), int(g[0, 1]), int(g[1, 0]), int(g[1, 1]))
    tr = a + d
    disc = math.sqrt((a - d) ** 2 + 4 * b * c)
    beta, betap = ((a - d) + disc) / (2 * c), ((a - d) - disc) / (2 * c)
    ell = 2 * math.acosh(abs(tr) / 2)
    return beta, betap, ell


def sample(word, per_unit=400, reduce=True):
    beta, betap, ell = axis(word)
    n = max(2000, int(per_unit * ell))
    s = -ell / 2 + ell * np.arange(n) / n
    e = np.exp(s)
    z = (beta * 1j * e + betap) / (1j * e + 1)
    return reduce_many(z, reduce), ell


def mean_height(p, plant=False):
    num = den = 0.0
    words = ["".join(t) for t in itertools.product("LR", repeat=10)]
    words = [w for w in words if "L" in w and "R" in w]
    for w in words:
        z, ell = sample(w, reduce=not plant)
        wt = p ** w.count("L") * (1 - p) ** w.count("R") * ell
        num += wt * float(np.mean(z.imag))
        den += wt
    return num / den


def share_below2(p):
    num = den = 0.0
    for w in ("".join(t) for t in itertools.product("LR", repeat=10)):
        if "L" not in w or "R" not in w:
            continue
        z, ell = sample(w)
        wt = p ** w.count("L") * (1 - p) ** w.count("R") * ell
        num += wt * float(np.mean(z.imag <= 2))
        den += wt
    return num / den


def excursion(n, plant=False):
    z, ell = sample("L" + "R" * n, per_unit=20000, reduce=not plant)
    below = float(np.mean(z.imag <= 2)) * ell
    return below, float(np.mean(z.imag)), ell


# ---------------------------------------------------------------- K3
def area_parts(cut=2.0):
    mp.mp.dps = 30
    Z = mp.quad(lambda x: 1 / mp.sqrt(1 - x * x), [-0.5, 0.5])                     # int y^-2 dy from the arc to inf
    below = mp.quad(lambda x: 1 / mp.sqrt(1 - x * x) - 1 / mp.mpf(cut), [-0.5, 0.5])
    return Z, below / Z


# ---------------------------------------------------------------- K4, K5
def exponents(L2, plant=False):
    if plant:
        F.SECT["up"] = (1, 2)                                                       # wrong on purpose (K4)
        F.CH = F._channels()
    f20 = F.fbar_mp(0.0, 20.0, L2=L2)
    f25 = F.fbar_mp(0.0, 25.0, L2=L2)
    if plant:
        F.SECT["up"] = (1, -4)
        F.CH = F._channels()
    k = lambda i: float(-(mp.log(f25[i]) - mp.log(f20[i])) / (2 * mp.pi * 5))
    return {"up S": (k(2), k(3)), "down S": (k(4), k(5))}   # KEYS: up|St (0,1), up|S (2,3), down|S (4,5)


def pair_symmetry(plant=False):
    pts0 = list(F.POINTS)
    worst = 0
    done = set()
    for a, b in pts0:
        if (a, b) in done:
            continue
        o = ((-a) % 1, (-b) % 1) if not plant else (a, (-b) % 1)
        done |= {(a, b), ((-a) % 1, (-b) % 1)}
        vals = []
        for pt in ((a, b), o):
            F.POINTS = [pt]
            F.CH = F._channels()
            vals.append(F.fbar_mp(mp.mpf("0.1"), mp.mpf("1.3"), L2=2.25, dps=40))
        worst = max(worst, max(abs(u - v) for u, v in zip(*vals)))
    F.POINTS = pts0
    F.CH = F._channels()
    return worst, len(done) // 2


def main():
    res = {}
    words = ["".join(t) for t in itertools.product("LR", repeat=10)]
    words = [w for w in words if "L" in w and "R" in w]
    cl = classes(words, reflect="K0" in PLANT)
    nprim = sum(1 for c in cl if primitive(c))
    res["K0"] = bool(len(words) == 1022 and len(cl) == 106)
    say("K0 words of length 10, not one letter: %d; rotation classes: %d: %s" % (len(words), len(cl), res["K0"]))
    print("  (information) of these classes, primitive (aperiodic): %d" % nprim, flush=True)
    y8 = mean_height(1 / 8, plant="K1" in PLANT)
    res["K1"] = bool(abs(y8 / 2.4228 - 1) < 5e-4)
    say("K1 p = 1/8: <y> = %.5f (the card's 2.4228): %s" % (y8, res["K1"]))
    print("  (information) p = 1/2: <y> = %.5f; share of arc length at Im tau <= 2: %.5f"
          % (mean_height(0.5), share_below2(0.5)), flush=True)
    d256, y256, _ = excursion(256, plant="K2" in PLANT)
    d4096, _, _ = excursion(4096, plant="K2" in PLANT)
    res["K2"] = bool(abs(d256 / 1.3665 - 1) < 5e-4 and abs(y256 / 36.31 - 1) < 5e-4
                     and abs(d4096 - 2 * math.log(2)) < 2e-3)
    say("K2 w_256: Delta_s(y <= 2) = %.5f (1.3665), <y> = %.3f (36.31); w_4096: Delta_s = %.5f (2 ln 2 = %.5f): %s"
        % (d256, y256, d4096, 2 * math.log(2), res["K2"]))
    for n in (1, 4, 16, 64):
        d, y, ell = excursion(n)
        print("  (information) w_%d: length %.4f, Delta_s(y <= 2) %.5f, <y> %.4f" % (n, ell, d, y), flush=True)
    Z, w2 = area_parts(3.0 if "K3" in PLANT else 2.0)
    res["K3"] = bool(abs(Z - mp.pi / 3) < 1e-12 and abs(100 * w2 - 52.254) < 1e-3
                     and abs(w2 - (1 - 3 / (2 * mp.pi))) < 1e-12)
    say("K3 Z(2) - pi/3 = %.1e; the weight below 2: %.4f %% (1 - 3/(2 pi) = %.4f %%): %s"
        % (float(Z - mp.pi / 3), float(100 * w2), float(100 * (1 - 3 / (2 * mp.pi))), res["K3"]))
    ok4 = True
    rows = []
    for L2 in (1.5, 2.25, 3.0):
        e = exponents(L2, plant="K4" in PLANT)
        good = (abs(e["up S"][0] - 0.1) < 5e-4 and abs(e["up S"][1] - 0.5) < 5e-4 and abs(e["down S"][0] - 0.2) < 5e-4
                and abs(e["down S"][1] - 0.55) < 5e-4)
        ok4 = ok4 and good
        rows.append("L %.2f: up S (%.5f, %.5f), down S (%.5f, %.5f)" % (L2, *e["up S"], *e["down S"]))
    res["K4"] = bool(ok4)
    say("K4 the exponents between Im tau = 20 and 25: %s: %s" % ("; ".join(rows), res["K4"]))
    worst, npairs = pair_symmetry(plant="K5" in PLANT)
    res["K5"] = bool(npairs == 12 and worst < mp.mpf("1e-20"))
    say("K5 the %d pairs (a, b), (-a, -b): largest output difference %.1e: %s" % (npairs, float(worst), res["K5"]))
    if PLANT:
        caught = {p: not res[p] for p in sorted(PLANT)}
        print("CONTROL: plants caught %s" % caught)
        return 1 if all(caught.values()) else 0
    say("VERDICT: the card holds where this seat checks it (K0-K5): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
