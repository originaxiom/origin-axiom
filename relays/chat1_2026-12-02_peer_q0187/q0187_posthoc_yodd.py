#!/usr/bin/env python3
"""Post hoc to this seat's Q0187 check (written after its run 1, before this script's own run): what lies at the card's
y_odd* = 1.2945608104 on Re tau = 0.

Run 1's U5 failed on one item only: under this seat's reading of y_odd* (the point of Re tau = 0 where the
E_{phi^2}-projection of Phi^Siegel is odd under tau_mir, its e_+ component zero), e_+^T Phi(iy) has no sign change
within 1e-9 of 1.2945608104. Every other U5 item held. This script asks which reading, if any, fits the card's sentence
("vs I_6^gold = 1/10 at y_odd* = 1.2945608104 on Re(tau) = 0").

    python3 relays/chat1_2026-12-02_peer_q0187/q0187_posthoc_yodd.py

WHAT IT COMPUTES (45 digits; the check's own Phi^Siegel and golden basis, imported): on Re tau = 0, a(y) = e_+^T
Phi(iy), b(y) = e_-^T Phi(iy), the azimuth atan2(b, a) and I_6^gold(iy); at y = 1.2945608104 exactly; the sign changes
of a, of b and of I_6^gold - 1/10 on y = 0.90, 0.91, ..., 4.00, each refined by a bracketing solver; the range of I_6
over the circle of E_{phi^2} (its minimum and maximum, by the azimuth).

HOW IT IS READ (set before its run):
  R1. If |I_6^gold(1.2945608104 i) - 1/10| < 1e-9, the card's value holds at the card's point, and this seat's "odd"
      reading of y_odd* was wrong (a reading fault, not the card's).
  R2. Else, if a zero of a(y) lies within 1e-6 of 1.2945608104, the card's point is imprecise for the odd reading.
  R3. Else, if I_6^gold - 1/10 changes sign within 1e-6 of it, 1/10 is attained near the card's point by another
      azimuth than e_-'s.
  R4. Else the card's sentence is not reproduced at its point under any of these readings.
The first that applies is the reading reported.
"""
import pathlib
import sys

_argv = sys.argv
sys.argv = sys.argv[:1]
import importlib.util  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("q0187_check", HERE / "q0187_check.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
sys.argv = _argv

mp = C.mp
Q = C.Q


def main():
    mp.mp.dps = 45
    ep, em, _, _ = C.golden_basis()

    def ab(y):
        v = Q.phi_siegel(mp.mpc(0, y))
        a = sum(ep[i] * v[i] for i in range(6))
        b = sum(em[i] * v[i] for i in range(6))
        return mp.re(a), mp.re(b)

    def i6(y):
        a, b = ab(y)
        return C.I6_of(mp.matrix([a * ep[i] + b * em[i] for i in range(6)]))

    y0 = mp.mpf("1.2945608104")
    a0, b0 = ab(y0)
    v0 = i6(y0)
    print("at y_odd* = 1.2945608104: a = %s, b = %s, azimuth %s deg, I_6^gold - 1/10 = %s"
          % (mp.nstr(a0, 12), mp.nstr(b0, 12), mp.nstr(mp.degrees(mp.atan2(b0, a0)), 12),
             mp.nstr(v0 - mp.mpf(1) / 10, 6)))
    grid = [mp.mpf(90 + k) / 100 for k in range(311)]
    vals = [(y,) + ab(y) for y in grid]
    zeros = {"a": [], "b": [], "I_6^gold - 1/10": []}
    mp.mp.dps = 30
    fns = {"a": lambda y: ab(y)[0], "b": lambda y: ab(y)[1], "I_6^gold - 1/10": lambda y: i6(y) - mp.mpf(1) / 10}
    prev = None
    for y, a, b in vals:
        cur = {"a": a, "b": b, "I_6^gold - 1/10": None}
        if prev is not None:
            for name in ("a", "b"):
                if prev[1][name] * cur[name] < 0:
                    zeros[name].append(mp.findroot(fns[name], (prev[0], y), solver="anderson"))
        prev = (y, cur)
    prev_y, prev_v = None, None
    for y in grid:
        v = i6(y) - mp.mpf(1) / 10
        if prev_v is not None and prev_v * v < 0:
            zeros["I_6^gold - 1/10"].append(mp.findroot(fns["I_6^gold - 1/10"], (prev_y, y), solver="anderson"))
        prev_y, prev_v = y, v
    mp.mp.dps = 45
    for name, zs in zeros.items():
        print("sign changes of %s on [0.90, 4.00]: %s" % (name, [mp.nstr(z, 13) for z in zs]))
    # I_6 over the circle of E_{phi^2}
    th = [mp.pi * k / 3600 for k in range(3600)]
    circ = [C.I6_of(mp.matrix([mp.cos(t) * ep[i] + mp.sin(t) * em[i] for i in range(6)])) for t in th]
    print("I_6 over the circle of E_{phi^2}: min %s, max %s" % (mp.nstr(min(circ), 12), mp.nstr(max(circ), 12)))
    near = lambda zs: any(abs(z - y0) < mp.mpf(10) ** -6 for z in zs)  # noqa: E731
    if abs(v0 - mp.mpf(1) / 10) < mp.mpf(10) ** -9:
        verdict = "R1: the card's 1/10 holds at its point; the odd reading was wrong"
    elif near(zeros["a"]):
        verdict = "R2: a zero of a(y) within 1e-6; the card's point imprecise for the odd reading"
    elif near(zeros["I_6^gold - 1/10"]):
        verdict = "R3: 1/10 attained within 1e-6 of the card's point, by another azimuth"
    else:
        verdict = "R4: not reproduced at the card's point under these readings"
    print("POST HOC: " + verdict)


if __name__ == "__main__":
    main()
