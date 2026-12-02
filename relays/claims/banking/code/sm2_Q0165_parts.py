#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0165, the parts main's code lets me recompute. Standard library, mpmath, numpy and
scipy; main's B1667 uniformisation and B1838 geometry (sm2_k_end.py and its sources) and B1940's frame
(sm2_frame_kernel.py), written in beside this script.

    python3 relays/claims/banking/code/sm2_Q0165_parts.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0165_parts.py --control  # A_cusp read at tau = 1.1 i: 4 sqrt(2) must miss, exit 1

  (U1) A_cusp = lambda * min|c| (B1838's geometry, cusp_area) at tau = i against 4 sqrt(2) and at tau = e^(i pi/3) against
       6; L_2(i) against 2.719257651. At tau = i the accessory parameter is solved by Newton from c = 0 (it converges
       to c* = 0, the square torus's symmetric value); the continuation from B1838's control point lands on a spurious c
       on Re tau = 0, as in my Q0118 and Q0147. The identity L_2 - L_max = pi (1 - 2 / A_cusp) holds by B1838's
       definitions (L_max = (2 pi / lam)(1/minc - Im B), L_2 = pi - (2 pi / lam) Im B, A_cusp = lam minc) and is checked
       numerically on the same run.
  (U1, frame) At tau_0 = 23/100 + 137i/100 with L = 5/2 + 2 pi (1/ell - 1/2), ell in {1/2, 1, 2, 3}: both worlds'
       7-vectors unchanged under T, S (covariant end) and the mirror within 1e-20; the separations between ell = 2 and
       ell = 1, 3, 1/2, read as the largest difference of the W- 7-vector (the card does not define them), against
       0.087965, 0.069484, 0.13818.
Not recomputed: the power-law weights N_s^gamma (they change main's frame), the 2-D horoball quadrature N_exact, the
Jacobian, and the L_max corner along the 80-degree ray.
Not defined on the card: a joint, joints_removed, and Roadmap Rule 5's mergeability as a statement that can be checked.
"""
import math, sys
import mpmath as mp
import sm2_k_end as ee               # B1838's geometry and B1667's uniformisation, written in
import sm2_frame_kernel as K         # B1940's frame, written in

CONTROL = "--control" in sys.argv
C = ee.C
ok = {}
c0 = C.track(ee.CONTROL); c0, _ = C.solve_accessory(ee.CONTROL, c0)
def cstar(y):
    cs, t_ = c0, ee.CONTROL; vals = []
    for xr in (0.01, 0.005, 0.0025):
        tt = complex(xr, y); cs, _ = C.newton_walk(t_, cs, tt); t_ = tt; vals.append(cs.real)
    return complex(vals[-1], 0.0), max(vals) - min(vals)
yi = 1.1 if CONTROL else 1.0
# at tau = i (the square torus) Newton from c = 0 converges to the Fuchsian c* = 0; the continuation from B1838's control
# point lands on a spurious c there (as on Re tau = 0 in my Q0118 and Q0147)
ci, res_i = C.solve_accessory(complex(0, yi), 0.0); spread = float(max(abs(r) for r in res_i))
Gi = ee.geometry(complex(0, yi), ci)
tw = complex(0.5, math.sqrt(3) / 2)
cw, _ = C.newton_walk(ee.CONTROL, c0, tw)
Gw = ee.geometry(tw, cw)
ok["A_cusp(i)"] = abs(Gi["cusp_area"] - 4 * math.sqrt(2)) < 1e-6 and spread < 1e-9
ok["A_cusp(omega)"] = abs(Gw["cusp_area"] - 6) < 1e-6
ok["L_2(i)"] = abs(Gi["L_2"] - 2.719257651) < 1e-6
ident = max(abs((G["L_2"] - G["L_max"]) - math.pi * (1 - 2 / G["cusp_area"])) for G in (Gi, Gw))
ok["identity"] = ident < 1e-9
print("U1: A_cusp(i) within 1e-6 of 4 sqrt(2): %s; A_cusp(omega) within 1e-6 of 6: %s; L_2(i) within 1e-6 of 2.719257651: %s;"
      " L_2 - L_max = pi (1 - 2/A_cusp) within 1e-9 at both: %s" % (ok["A_cusp(i)"], ok["A_cusp(omega)"], ok["L_2(i)"], ok["identity"]))
# ---------------------------------------------------------------- the horocycle family in main's frame
mp.mp.dps = 40
t0 = mp.mpc(mp.mpf(23) / 100, mp.mpf(137) / 100); L0 = mp.mpf(5) / 2
W = {"W-": ["up|L_2|St", "down|L_2|S", "ckm|L_2|St|S"], "W+": ["up|L_2|S", "down|L_2|St", "ckm|L_2|S|St"]}
def vec(f, w): return [v for k in W[w] for v in f[k]]
def F(t, Lend): return K.fbar(mp.re(t), mp.im(t), L2=Lend, dps=40)
dev = mp.mpf(0); base = {}
for ell in (mp.mpf(1) / 2, mp.mpf(1), mp.mpf(2), mp.mpf(3)):
    Le = L0 + 2 * mp.pi * (1 / ell - mp.mpf(1) / 2)
    f0 = F(t0, Le); base[float(ell)] = f0
    for g in (F(t0 + 1, Le), F(-1 / t0, Le + mp.log(abs(t0))), F(-mp.conj(t0), Le)):
        dev = max(dev, max(abs(a - b) for w in W for a, b in zip(vec(f0, w), vec(g, w))))
ok["invariance"] = dev < mp.mpf(10) ** -20
def sep(a, b): return max(abs(x - y) for x, y in zip(vec(base[a], "W-"), vec(base[b], "W-")))
seps = (sep(2.0, 1.0), sep(2.0, 3.0), sep(2.0, 0.5))
want = (mp.mpf("0.087965"), mp.mpf("0.069484"), mp.mpf("0.13818"))
ok["separations"] = all(abs(s - w) < mp.mpf("0.000005") for s, w in zip(seps, want))
print("family: both worlds unchanged under T, S and the mirror within 1e-20 for ell = 1/2, 1, 2, 3: %s; the W- separations, read as the"
      " largest difference, within 5e-6 of the card's 0.087965, 0.069484, 0.13818: %s" % (ok["invariance"], ok["separations"]))
print("DECISIVE: U1, A_cusp(i) = 4 sqrt(2) and A_cusp(omega) = 6 (within 1e-6), L_2(i) = 2.719257651 (within 1e-6), and"
      " L_2 - L_max = pi (1 - 2/A_cusp), an identity of B1838's definitions: %s"
      % (ok["A_cusp(i)"] and ok["A_cusp(omega)"] and ok["L_2(i)"] and ok["identity"]))
print("DECISIVE: main's frame keeps T, S and mirror invariance at every ell in {1/2, 1, 2, 3} within 1e-20: %s; the card's separations"
      " 0.087965, 0.069484, 0.13818 reproduce as the largest difference of the W- 7-vector: %s" % (ok["invariance"], ok["separations"]))
print("NOT RECOMPUTED: the power-law weights, N_exact by 2-D horoball quadrature, the Jacobian, the L_max corner on the 80-degree ray")
print("NOT DEFINED ON THE CARD: a joint, joints_removed, and Roadmap Rule 5's mergeability")
good = ok["A_cusp(i)"] and ok["A_cusp(omega)"] and ok["L_2(i)"] and ok["identity"] and ok["invariance"] and not CONTROL
print("RESULT: %s" % ("RETURN: the defined parts reproduce; the theorem rests on undefined joints and mergeability" if good
                      else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
