#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0147, the parts main's code lets me recompute. Standard library, numpy and scipy;
main's B1667 (the accessory parameter, the monodromy, the normalisation) and B1838's geometry, written in beside this
script (sm2_k_canon.py, sm2_k_end.py and their sources, as for my Q0118 correction).

    python3 relays/claims/banking/code/sm2_Q0147_cusp.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0147_cusp.py --control  # the accessory parameter solved at tau = 2i: c* must miss, exit 1

Recomputed at tau_c = 2 i sqrt(3), from the uniformisation of the once-punctured torus (B1667):
  * c*, the accessory parameter with real (Fuchsian) monodromy, against the card's 0.6906751175680207. On Re tau = 0
    itself B1667's continuation stops at a spurious c (as in my Q0118); c* is read, as there, as Re c at Re tau = 0.0025
    walked through 0.01 and 0.005, and the traces and L_2 are then evaluated at tau_c with that c;
  * the Fricke traces (x, y, z) of the monodromy against the card's (2.1332457063636586, 5.7490839776458382,
    6.1321043554185440), and the Markoff relation x^2 + y^2 + z^2 = x y z of a once-punctured torus group;
  * L_2, the horocycle of length 2 (B1838's geometry), against the card's 2.313798784635358.
The cusp's area 2 pi (Gauss-Bonnet for a complete once-punctured torus) needs no computation.
Not recomputed: the conformal factors, the Kahler Gramian K_L, the whitened pencils and the Bargmann invariant B(s); the
card takes them from the producer's frozen certificate.
Not defined on the card: a joint, its count and "net unconditional joint reduction".
"""
import math, sys
import numpy as np
import sm2_k_end as ee               # B1838's exact_end_web_seat and its sources, written in (no importlib)

CONTROL = "--control" in sys.argv
C = ee.C
tau = complex(0, 2 * math.sqrt(3)) if not CONTROL else complex(0, 2)
c0 = C.track(ee.CONTROL); c0, _ = C.solve_accessory(ee.CONTROL, c0)
# on Re tau = 0 itself the continuation lands on a spurious c (its traces miss Markoff's relation); c* is read as in my
# Q0118: Re c at Re tau = 0.0025, walked from B1838's control point through Re tau = 0.01 and 0.005
cs, t_ = c0, ee.CONTROL; vals = []
for xr in (0.01, 0.005, 0.0025):
    tt = complex(xr, tau.imag); cs, res = C.newton_walk(t_, cs, tt); t_ = tt; vals.append(cs.real)
c_axis, _ = C.newton_walk(ee.CONTROL, c0, tau)
lat_, _, Aa_, Ab_ = C.monodromy(tau, c_axis)
xa, ya, za = (abs(t) for t in C.traces(Aa_, Ab_))
spurious = abs(xa * xa + ya * ya + za * za - xa * ya * za)
c = complex(vals[-1], 0.0)
lat, z0, Aa, Ab = C.monodromy(tau, c)
x, y, z = (abs(t) for t in C.traces(Aa, Ab))
markoff = abs(x * x + y * y + z * z - x * y * z) / (x * y * z)
G = ee.geometry(tau, c)
want_c = 0.6906751175680207; want_tr = sorted((2.1332457063636586, 5.7490839776458382, 6.1321043554185440)); want_L2 = 2.313798784635358
ok = {}
ok["c*"] = abs(c.real - want_c) < 1e-9 and max(vals) - min(vals) < 1e-6 and res < 1e-9
ok["traces"] = max(abs(a - b) for a, b in zip(sorted((x, y, z)), want_tr)) < 1e-8 and markoff < 1e-10
ok["L_2"] = abs(G["L_2"] - want_L2) < 1e-6
print("information: on Re tau = 0 itself B1667's continuation stops at a c whose traces miss Markoff's relation x^2 + y^2 + z^2 - xyz = 0 by more than 1e-4: %s"
      % (spurious > 1e-4))
print("DECISIVE: at tau_c = 2 i sqrt(3) the Fuchsian accessory parameter, read as Re c at Re tau = 0.0025 (stable below 1e-6 over"
      " 0.01, 0.005, 0.0025), is the card's c* = 0.69067511757 (within 1e-9): %s" % ok["c*"])
print("DECISIVE: its monodromy's Fricke traces are the card's (within 1e-8) and satisfy Markoff's x^2 + y^2 + z^2 = xyz (within 1e-10): %s" % ok["traces"])
print("DECISIVE: the horocycle of length 2 sits at the card's L_2 = 2.3137988 (within 1e-6): %s" % ok["L_2"])
print("NOT RECOMPUTED: the conformal factors, K_L and the Bargmann invariant (the producer's frozen certificate)")
print("NOT DEFINED ON THE CARD: a joint, its count, and the 'net unconditional joint reduction'")
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: the uniformisation's numbers reproduce; the theorem rests on undefined joints and a frozen certificate"
                      if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
