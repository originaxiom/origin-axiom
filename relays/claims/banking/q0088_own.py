#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0088: an own recomputation from the claim card's definitions alone, sharing nothing
with the producer's code. Derivation only: no value is compared with a measured one.
  E1 exactly over Z: the doubled E_8 roots, F, the active q_H, the Yukawa pairs before and after +P_5, the doublet/triplet
     split, H_u and H_d's family weights, and which matter pairs land on which Higgs;
  E2 at tau = 0.25 + 1.35 i (50-digit mpmath): the lattice minimum, the level-2 Fricke relation of E_2^(2), the Szego kernel's
     oddness and the swap of (Y(-p), Y(p)) under (z, w) -> (-z, -w), at points this seat chooses.
    python3 relays/claims/banking/q0088_own.py               the decisive run
    python3 relays/claims/banking/q0088_own.py --control     the failing control: q = r_6 + r_7 - r_8
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from itertools import combinations, product
from fractions import Fraction
import mpmath as mp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


roots = []
for i, j in combinations(range(8), 2):
    for si, sj in product((2, -2), repeat=2):
        r = [0] * 8; r[i] = si; r[j] = sj; roots.append(tuple(r))
nd8 = len(roots)
for s in product((1, -1), repeat=8):
    if sum(x < 0 for x in s) % 2 == 0:
        roots.append(s)
R = set(roots)
q = (lambda r: r[5] + r[6] - r[7]) if CONTROL else (lambda r: r[5] + r[6] + r[7])
F = [r for r in roots if q(r) == -1]
neg = lambda v: tuple(-x for x in v)
add = lambda a, b: tuple(x + y for x, y in zip(a, b))
pairs = [(a, b) for a in F for b in F if neg(add(a, b)) in R]
active = sorted({q(neg(add(a, b))) for a, b in pairs})
H_all = [r for r in roots if q(r) == 2]
Hp = [r for r in H_all if r[0] == r[1] == r[2] == 0 and abs(r[3]) + abs(r[4]) == 2]
Hpset = set(Hp)
pairs_p = [(a, b) for a, b in pairs if neg(add(a, b)) in Hpset]
show("E1 roots (D_8, spinor, total); |F|; active q_H; |H_all|; Yukawa pairs before/after +P_5; doublet/triplet roots:",
     (nd8, len(roots) - nd8, len(roots), len(F), active, len(H_all), [len(pairs), len(pairs_p)],
      [len(Hp), len(H_all) - len(Hp)]),
     (nd8, len(roots), len(F), active, len(H_all), [len(pairs), len(pairs_p)], [len(Hp), len(H_all) - len(Hp)])
     == (112, 240, 48, [2], 30, [480, 192], [12, 18]))
Y6 = lambda r: Fraction(2 * (r[0] + r[1] + r[2]) - 3 * (r[3] + r[4]), 2)
Hu = [r for r in Hp if Y6(r) == 3]
Hd = [r for r in Hp if Y6(r) == -3]
fam = lambda H: sorted({r[5:] for r in H})
shared = fam(Hu) == fam(Hd) == sorted([(2, 0, 0), (0, 2, 0), (0, 0, 2)])
onto = {"H_u": set(), "H_d": set()}
for a, b in pairs_p:
    h = neg(add(a, b))
    key = "H_u" if Y6(h) == 3 else ("H_d" if Y6(h) == -3 else "other")
    onto.setdefault(key, set()).add(tuple(sorted((int(Y6(a)), int(Y6(b))))))
onto = {k: sorted(v) for k, v in onto.items()}
forced = ((-4, 1) in onto.get("H_u", []) and (-4, 1) not in onto.get("H_d", []) and "other" not in onto
          and all(x in onto.get("H_d", []) and x not in onto.get("H_u", []) for x in ((1, 2), (-3, 6))))
show("E1 |H_u|, |H_d|; shared family weights; 6Y of the matter pairs landing on each Higgs:",
     (len(Hu), len(Hd), shared, onto), len(Hu) == 6 and len(Hd) == 6 and shared and forced)

mp.mp.dps = 60
tau = mp.mpc("0.25", "1.35")
lat = min(abs(m * tau - n) ** 2 for m in range(-4, 5) for n in range(-6, 7) if (m, n) != (0, 0))


def E2(t):
    qq = mp.exp(2j * mp.pi * t)
    s, n, term = mp.mpf(0), 1, mp.mpf(1)
    while True:
        term = mp.mpf(sum(d for d in range(1, n + 1) if n % d == 0)) * qq ** n
        s += term
        if abs(term) < mp.mpf(10) ** -58:
            break
        n += 1
    return 1 - 24 * s


E22 = lambda t: 2 * E2(2 * t) - E2(t)
fricke = abs(E22(-1 / (2 * tau)) + 2 * tau ** 2 * E22(tau))
nome = mp.exp(1j * mp.pi * tau)
th1 = lambda z: mp.jtheta(1, mp.pi * z, nome)
th1p0 = mp.pi * mp.jtheta(1, 0, nome, 1)
S = lambda z, p: th1p0 * th1(z + p) / (2 * mp.pi * th1(z) * th1(p))
pts = [(mp.mpc("0.13", "0.21"), mp.mpc("0.31", "0.17")), (mp.mpc("-0.27", "0.44"), mp.mpc("0.09", "-0.38")),
       (mp.mpc("0.41", "-0.12"), mp.mpc("-0.22", "0.29"))]
odd = max(abs(S(z, -p) + S(-z, p)) for z, p in pts)
zs = [mp.mpc("0.11", "0.07"), mp.mpc("-0.19", "0.23"), mp.mpc("0.33", "-0.15")]
ws = [mp.mpc("0.05", "-0.31"), mp.mpc("0.27", "0.12"), mp.mpc("-0.36", "0.04")]
p0 = mp.mpc("0.17", "0.26")
Y = lambda Z, W, p: mp.matrix([[S(Z[i] - W[j], p) for j in range(3)] for i in range(3)])
Zn, Wn = [-x for x in zs], [-x for x in ws]
sw = max(mp.norm(Y(Zn, Wn, -p0) + Y(zs, ws, p0)), mp.norm(Y(Zn, Wn, p0) + Y(zs, ws, -p0)))
show("E2 min |m tau - n|^2 > 0.5; Fricke |E2^(2)(-1/2tau) + 2 tau^2 E2^(2)(tau)| < 1e-40; Szego oddness < 1e-44; swap < 1e-44:",
     (bool(lat > 0.5), bool(fricke < mp.mpf(10) ** -40), bool(odd < mp.mpf(10) ** -44), bool(sw < mp.mpf(10) ** -44)),
     lat > 0.5 and fricke < mp.mpf(10) ** -40 and odd < mp.mpf(10) ** -44 and sw < mp.mpf(10) ** -44)
print("lattice minimum %s; Fricke residual %s; oddness %s; swap %s (not decisive)"
      % (mp.nstr(lat, 8), mp.nstr(fricke, 3), mp.nstr(odd, 3), mp.nstr(sw, 3)))
sys.exit(0 if not CONTROL else (1 if not ok else 0))
