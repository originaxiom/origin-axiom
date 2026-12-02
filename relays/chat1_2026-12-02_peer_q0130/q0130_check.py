#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0130 (fam3-v1-high-03; refiles Q0020: a second computation of two frame C
cards, SM-C23, frame C's joint covariance under T, S, M at 180 named cases, and SM-C24, the order-30 pairs' cusp rates
and classes). A second computation in this seat's own code: frame C written here from the card's definitions
(q0130_frame.py, beside this script, read with its docstring). Nothing of main's, of the producer's or of the
sm/cards cards is imported or run; no frame output value (mass ratio, mixing, rate) is printed, only residuals,
separations, counts and class sizes. Data-free: nothing is compared with any measured value.

    python3 relays/chat1_2026-12-02_peer_q0130/q0130_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0130/q0130_check.py --control    # each plant alone in turn; exits 1 if all
                                                                           # are caught
    python3 relays/chat1_2026-12-02_peer_q0130/q0130_check.py --plant B2   # one plant alone; exits 1 if caught

THE CARD, as read through the mask. Definitions (1) to (7) are unmasked except digits in (2) to (5); those digits are
read from main's code the card pins (B1945's determinant_law.py, cusp_mixing.py; B1940's frame_mp.py; B1653's SIXY and
SECTORS), read as text. The 15 invariants at (tau, v, L): (s_1/s_3, s_2/s_3) for up, down, lep and the nine |V_ij|,
V = U_up^H U_down, columns ascending. SM-C23: g in {T, S, M} acts by (tau, v, L) -> (g tau, v g^-1 mod 1, L + ln|r tau
+ s|) at 3 moduli (13/100 + 6i/5, L_0 = 266/100), (31/100 + 3i/2, 252/100), (-1/5 + 2i, 242/100) and 20 points (the
12-point M-orbit of (4/15, 1/30), k(1, 2)/5 for k = 1..4, (1/6, 0), (0, 1/6), (1/6, 1/6), (1/6, 1/2)), 55 digits; the
broken actions (unmoved point, unshifted end, wrong action v g) break. SM-C24: the 576 order-30 points, 288 pairs +-v
(240 with 5 | den(a), 48 without; 48 act-line pairs, 6v mod 1 in {k(1, 2)/5}), at x = 13/100, y in {30, 40, 50}, L =
22493/10000, 30 + 2y digits; rates -(ln X(y_2) - ln X(y_1)) / (pi (y_2 - y_1)) snapped to (1/60)Z on (u23, u13, d23,
d13, e23, e13, |V_12|, |V_23|, |V_13|); the 240 converge on (30, 40) and (40, 50) to one tuple and fall into the act
line's classes, each scaled by exactly 5. Masked, so not judged: SM-C23's residual bounds, SM-C24's alignment and
hierarchy thresholds, its class sizes, and how many of the 48 others converge.

READING. A pair is read at v = the smaller of (i, j), (-i, -j) mod 30. u23 = s_2/s_3 and u13 = s_1/s_3 of the up
sector (and so d, e); |V_12| = |V[0, 1]|, |V_23| = |V[1, 2]|, |V_13| = |V[0, 2]|. A residual is the largest absolute
difference over the 15 invariants. The M-orbit is v -> v M mod 1.

WHAT THIS SEAT KNEW BEFORE: frame C's construction (its own frame_c_peer.py for PEER_Q0163, Q0149; Q0165, Q0179,
Q0172 with frame C); PEER_Q0165's E3 (covariance and mirror at one point to 1e-34); PEER_Q0054 and PEER_Q0141 (the
288 pairs, 240 and 48, the fibres; not the rates). Not blind to the mass ratios (W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it iff C0 to C3, B1, B2
all hold:
  C0. This seat's closed form of S_mat agrees with q dR/dq + E_2 R / 24 (R = (-th2^2, -th4^2, i th3^2) / (2 eta^3), the
      tau-derivative taken numerically) to relative 1e-30 at 13/100 + 6i/5 and -1/5 + 2i (55 digits).
  C1. At all 180 cases the 15 invariants at (g tau, v g^-1, L + ln|r tau + s|) equal those at (tau, v, L) to 1e-30.
  C2. Each broken action (v unmoved; L unshifted; v g in place of v g^-1) has largest residual over the 180 above 1e-3.
  C3. The M-orbit of (4/15, 1/30) has 12 points; there are 576 primitive order-30 points, 288 pairs, 240 with
      5 | den(a), and 48 act-line pairs, all among the 240.
  B1. For each of the 240 pairs the nine quantities are non-zero at y = 30, 40, 50, and the snapped 9-tuples on
      (30, 40) and (40, 50) are identical.
  B2. The 240's classes by that tuple are the 48 act-line pairs' classes, each exactly 5 times as large.
  A failure is a fault in the card as this seat reads it, or in this seat's reading or code; the note says which.
Reported, not judged: the residuals; the number of classes and their sizes; the largest snap residual on each window
and their ratio; how many of the 48 others converge; how many pairs agree with -v to 1e-20; counts of the 240 with
min |V_kk| >= 1/2 and >= 9/10 at y = 50, and with u13 > u23 > 0 and d13 > d23 > 0 in rate (the card's thresholds are
masked).

PRIOR, by hand: C3 holds (PEER_Q0054, Q0141, and the orbit by hand); C1 expected (PEER_Q0165's E3); the rest unknown.

PLANTS (--plant X runs that part alone, exits 1 if caught; --control runs each alone in turn): C0 c_2's sign flipped;
C1 L left unshifted; C2 the wrong action replaced by the right one; C3 primitivity tested as gcd(i, j) = 1; B1 the
(40, 50) rates divided by 20 pi in place of 10 pi; B2 one act-line pair dropped.

NOT CHECKED: the card's Haar U(3)^4 trial; the masked thresholds and lists; the 6x6 Jordan-Wielandt form (svd_c here);
B1974's H1 as main states it; P-845, P-860; the sm/cards cards; the card's controls and seals.
"""
import sys
import time
from collections import Counter
from fractions import Fraction as Fr
from math import gcd

import mpmath as mp

import q0130_frame as F

PARTS = ["C0", "C1", "C2", "C3", "B1", "B2"]
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
CONTROL = "--control" in sys.argv
G = {"T": (1, 1, 0, 1), "S": (0, -1, 1, 0), "M": (2, 1, 1, 1)}
MODULI = [((Fr(13, 100), Fr(6, 5)), Fr(266, 100)), ((Fr(31, 100), Fr(3, 2)), Fr(252, 100)),
          ((Fr(-1, 5), Fr(2)), Fr(242, 100))]


def say(text):
    print("DECISIVE: " + text, flush=True)


def tau(z):
    return mp.mpc(F.f2m(z[0]), F.f2m(z[1]))


def m_orbit():
    v0 = (Fr(4, 15), Fr(1, 30))
    orb, v = [v0], v0
    while True:
        v = ((2 * v[0] + v[1]) % 1, (v[0] + v[1]) % 1)
        if v == v0:
            return orb
        orb.append(v)


def points20():
    return m_orbit() + [(Fr(k, 5), Fr(2 * k, 5) % 1) for k in range(1, 5)] + \
        [(Fr(1, 6), Fr(0)), (Fr(0), Fr(1, 6)), (Fr(1, 6), Fr(1, 6)), (Fr(1, 6), Fr(1, 2))]


def act(g, t, v, L, mode):
    p, q, r, s = g
    a, b = v
    t2 = (p * t + q) / (r * t + s)
    vi = ((a * s - b * r) % 1, (-a * q + b * p) % 1)
    if mode == "unmoved":
        vi = v
    elif mode == "wrong":
        vi = ((a * p + b * r) % 1, (a * q + b * s) % 1)
    L2 = L if mode == "unshifted" else L + mp.log(abs(r * t + s))
    return t2, vi, L2


def resid(A, B):
    return max(abs(x - y) for x, y in zip(A, B))


def part_c0(plant=None):
    mp.mp.dps = 55
    worst = mp.mpf(0)
    for z in ((Fr(13, 100), Fr(6, 5)), (Fr(-1, 5), Fr(2))):
        t = tau(z)

        def R(tt, k):
            th2, th3, th4, eta3 = F.consts(tt)
            return [-th2 ** 2, -th4 ** 2, 1j * th3 ** 2][k] / (2 * eta3)
        q2 = mp.exp(2j * mp.pi * t)
        E2 = 1 - 24 * mp.fsum(n * q2 ** n / (1 - q2 ** n) for n in range(1, 200))
        _, c = F.smat(t, plant)
        for k in range(3):
            num = mp.diff(lambda tt: R(tt, k), t) / (2j * mp.pi) + E2 * R(t, k) / 24
            worst = max(worst, abs(num - c[k]) / abs(c[k]))
    ok = worst < mp.mpf(10) ** -30
    say("C0 the closed form of S_mat against q dR/dq + E_2 R / 24: largest relative difference %s: %s"
        % (mp.nstr(worst, 2), ok))
    return ok


def part_c12(which, plant=None):
    mp.mp.dps = 55
    pts = points20()
    modes = ["right"] if which == "C1" else ["unmoved", "unshifted", "wrong"]
    worst = {m: mp.mpf(0) for m in modes}
    nbreak = {m: 0 for m in modes}
    n = 0
    for z, L0 in MODULI:
        t = tau(z)
        L = F.f2m(L0)
        for v in pts:
            base = F.invariants(t, v, L)
            for gname, g in G.items():
                for m in modes:
                    mode = m
                    if plant == "C1" and m == "right":
                        mode = "unshifted"
                    if plant == "C2" and m == "wrong":
                        mode = "right"
                    t2, v2, L2 = act(g, t, v, L, mode)
                    r = resid(base, F.invariants(t2, v2, L2))
                    worst[m] = max(worst[m], r)
                    nbreak[m] += r > mp.mpf(10) ** -10
                n += 1
    if which == "C1":
        ok = n == 180 and worst["right"] < mp.mpf(10) ** -30
        say("C1 covariance under T, S, M at %d cases: largest residual %s: %s" % (n, mp.nstr(worst["right"], 2), ok))
    else:
        ok = n == 180 and all(worst[m] > mp.mpf(10) ** -3 for m in modes)
        say("C2 the broken actions at %d cases: largest residuals %s, cases above 1e-10 %s: %s"
            % (n, {m: mp.nstr(worst[m], 2) for m in modes}, nbreak, ok))
    return ok


def order30(plant=None):
    pts = []
    for i in range(30):
        for j in range(30):
            prim = gcd(i, j) == 1 if plant == "C3" else gcd(gcd(i, j), 30) == 1
            if prim:
                pts.append((i, j))
    pairs = sorted({min((i, j), ((-i) % 30, (-j) % 30)) for i, j in pts})
    five = [p for p in pairs if p[0] % 5 != 0]
    act_line = [p for p in pairs if (p[0] % 5, p[1] % 5) in {(k, 2 * k % 5) for k in range(1, 5)}]
    return pts, pairs, five, act_line


def part_c3(plant=None):
    orb = m_orbit()
    pts, pairs, five, act_line = order30(plant)
    ok = len(orb) == 12 and (len(pts), len(pairs), len(five), len(act_line)) == (576, 288, 240, 48) and \
        set(act_line) <= set(five)
    say("C3 the M-orbit of (4/15, 1/30) has %d points; order-30 points, pairs, with 5 | den(a), act-line pairs: %s; "
        "act line within the 240: %s: %s" % (len(orb), (len(pts), len(pairs), len(five), len(act_line)),
                                            set(act_line) <= set(five), ok))
    return ok


IDX = [1, 0, 3, 2, 5, 4, 7, 11, 8]     # u23, u13, d23, d13, e23, e13, |V_12|, |V_23|, |V_13| in the 15


def cusp_table():
    pts, pairs, five, act_line = order30()
    tab, minus = {}, 0
    for y in (30, 40, 50):
        mp.mp.dps = 30 + 2 * y
        t = mp.mpc(mp.mpf(13) / 100, y)
        L = mp.mpf(22493) / 10000
        for (i, j) in pairs:
            v = (Fr(i, 30), Fr(j, 30))
            inv = F.invariants(t, v, L)
            tab[(i, j, y)] = inv
            if y == 50:
                w = (Fr((-i) % 30, 30), Fr((-j) % 30, 30))
                minus += resid(inv, F.invariants(t, w, L)) < mp.mpf(10) ** -20
    return tab, minus, pairs, five, act_line


def rates(tab, p, y1, y2, scale=None):
    out = []
    for k in IDX:
        x1, x2 = tab[(p[0], p[1], y1)][k], tab[(p[0], p[1], y2)][k]
        if x1 == 0 or x2 == 0:
            return None
        out.append(-(mp.log(x2) - mp.log(x1)) / (mp.pi * (scale or (y2 - y1))))
    return out


def snap(rs):
    if rs is None:
        return None, None
    sn = tuple(Fr(int(mp.nint(60 * r)), 60) for r in rs)
    return sn, max(abs(r - F.f2m(s)) for r, s in zip(rs, sn))


def part_b(which, plant=None, cache={}):
    if "tab" not in cache:
        cache["tab"] = cusp_table()
    tab, minus, pairs, five, act_line = cache["tab"]
    mp.mp.dps = 60
    key, conv, res1, res2 = {}, {}, mp.mpf(0), mp.mpf(0)
    for p in pairs:
        s1, r1 = snap(rates(tab, p, 30, 40))
        s2, r2 = snap(rates(tab, p, 40, 50, 20 if plant == "B1" else None))
        key[p] = s2
        conv[p] = s1 is not None and s1 == s2
        if p in five and conv[p]:
            res1, res2 = max(res1, r1), max(res2, r2)
    if which == "B1":
        ok = all(conv[p] for p in five)
        others = [p for p in pairs if p not in five]
        say("B1 the 240 converged: %d of %d; largest snap residual (30, 40) %s, (40, 50) %s; the 48 others converged: "
            "%d of %d; pairs equal to -v at y = 50 to 1e-20: %d of %d: %s"
            % (sum(conv[p] for p in five), len(five), mp.nstr(res1, 2), mp.nstr(res2, 2),
               sum(conv[p] for p in others), len(others), minus, len(pairs), ok))
        return ok
    al = act_line[1:] if plant == "B2" else act_line
    c240 = Counter(key[p] for p in five)
    c48 = Counter(key[p] for p in al)
    ok = set(c240) == set(c48) and all(c240[k] == 5 * c48[k] for k in c48)
    y50 = {p: tab[(p[0], p[1], 50)] for p in five}
    aligned = {th: sum(1 for p in five if min(y50[p][6], y50[p][10], y50[p][14]) >= th) for th in (0.5, 0.9)}
    hier = 0
    for p in five:
        rs = rates(tab, p, 40, 50)
        if rs is not None and rs[1] > rs[0] > 0 and rs[3] > rs[2] > 0:
            hier += 1
    say("B2 classes: %d among the 240 (sizes %s), %d among the 48 act-line pairs (sizes %s); each 5 times: %s; "
        "reported: the 240 with min |V_kk| >= 1/2, >= 9/10 at y = 50: %s; with u13 > u23 > 0 and d13 > d23 > 0: %d"
        % (len(c240), sorted(c240.values(), reverse=True), len(c48), sorted(c48.values(), reverse=True), ok,
           [aligned[0.5], aligned[0.9]], hier))
    return ok


def run(only, plant=None):
    res = {}
    for p in only:
        if p == "C0":
            res[p] = part_c0(plant)
        elif p in ("C1", "C2"):
            res[p] = part_c12(p, plant)
        elif p == "C3":
            res[p] = part_c3(plant)
        else:
            res[p] = part_b(p, plant)
    return res


def main():
    t0 = time.time()
    if PLANT:
        held = run([PLANT], PLANT)[PLANT]
        print("plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {}
        for p in PARTS:
            caught[p] = not run([p], p)[p]
        print("CONTROL: each planted check fails: %s (%s)" % (all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    res = run(PARTS)
    say("VERDICT: the card holds where this seat checks it (C0-C3, B1, B2): %s; %s" % (all(res.values()), res))
    print("time %.0f s" % (time.time() - t0), file=sys.stderr)


if __name__ == "__main__":
    main()
