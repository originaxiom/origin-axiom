"""Q0192 on sm3's frame C: the frame checked against main's pinned parts(); the invariants at (tau, v, L) and at
(g tau, v g^-1, L + ln|c tau + d|), L main's canonical end at each modulus."""
import json
import os
from fractions import Fraction as Fr

import mpmath as mp

import fc_mine as fc

HERE = os.path.dirname(os.path.abspath(__file__))
G = {"T": (1, 1, 0, 1), "S": (0, -1, 1, 0), "M": (2, 1, 1, 1)}


def main_cases():
    return json.load(open(os.path.join(HERE, "main_parts.json")))["cases"]


def frame_check():
    mp.mp.dps = 50
    worst = mp.mpf(0)
    cases = main_cases()
    for r in cases:
        t = mp.mpc(r["tau"][0], r["tau"][1])
        a, b = (Fr(x) for x in r["v"])
        v = (mp.mpf(a.numerator) / a.denominator, mp.mpf(b.numerator) / b.denominator)
        mine = fc.coupling(t, v, mp.mpf(r["L"]), r["sector"]) / mp.sqrt(mp.im(t))
        theirs = mp.matrix([[mp.mpc(*e) for e in row] for row in r["Y"]])
        worst = max(worst, mp.mnorm(mine - theirs, 1) / mp.mnorm(theirs, 1))
    return len(cases), worst


def canonical_ends():
    ends = {}
    for r in main_cases():
        ends[(r["tau"][0], str(r["tau"][1]))] = r["L"]
    return ends


def orbit(v, g):
    a, b, c, d = g
    out, w = [], v
    while True:
        out.append(w)
        w = ((w[0] * a + w[1] * c) % 1, (w[0] * b + w[1] * d) % 1)
        if w == v:
            return out


def points():
    act = orbit((Fr(4, 15), Fr(1, 30)), G["M"])
    line = [(Fr(k, 5) % 1, Fr(2 * k, 5) % 1) for k in range(1, 5)]
    six = [(Fr(1, 6), Fr(0)), (Fr(0), Fr(1, 6)), (Fr(1, 6), Fr(1, 3)), (Fr(1, 3), Fr(1, 2))]
    return act, line, six


def run(plant=None):
    mp.mp.dps = 50
    act, line, six = points()
    pts = act + line + six
    worst = {g: mp.mpf(0) for g in G}
    cases = 0
    for (x, y), L in sorted(canonical_ends().items()):
        t = mp.mpc(x, y)
        L = mp.mpf(L)
        for v in pts:
            vm = (mp.mpf(v[0].numerator) / v[0].denominator, mp.mpf(v[1].numerator) / v[1].denominator)
            base = fc.flat(fc.invariants(t, vm, L))
            for name, g in G.items():
                t2, w, L2 = fc.act(g, t, vm, L)
                if plant == "point":
                    w = vm
                if plant == "end":
                    L2 = L
                img = fc.flat(fc.invariants(t2, w, L2))
                worst[name] = max(worst[name], max(abs(p - q) for p, q in zip(base, img)))
                cases += 1
    return len(act), len(pts), cases, worst
