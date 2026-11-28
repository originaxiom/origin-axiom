#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): an independent recomputation of card Q0035's failure conditions (SM-C11). numpy and the standard
library. From the card's definitions.

    python3 relays/claims/banking/code/sm2_Q0035_c11.py            # the conditions
    python3 relays/claims/banking/code/sm2_Q0035_c11.py --control  # u^c's SU(3) weight 2 in place of 1: the QCD check must fail
"""
import cmath, itertools, sys
from fractions import Fraction as Fr
import numpy as np

CONTROL = "--control" in sys.argv
e = lambda x: cmath.exp(2j * cmath.pi * x)
rut = np.array([[1j, 0, 0], [0, 0, 1], [0, 1, 0]]); rus = np.array([[0, 0, -1j], [0, -1j, 0], [-1j, 0, 0]])
Tt, Ts = e(1 / 24) ** 21 * rut, cmath.exp(-1j * cmath.pi / 4) ** 21 * rus
key = lambda A: tuple(np.round(A, 9).ravel().tolist())
G = {key(np.eye(3)): np.eye(3)}; fr = [np.eye(3)]
while fr:
    nx = []
    for A in fr:
        for g in (Tt, Ts):
            B = A @ g
            if key(B) not in G: G[key(B)] = B; nx.append(B)
    fr = nx
scal = [A[0, 0] for A in G.values() if np.allclose(A, A[0, 0] * np.eye(3))]
mu4 = len(scal) == 4 and all(abs(z ** 4 - 1) < 1e-9 for z in scal)
F = ["Q", "u", "d", "L", "e", "n"]
W = {"SU3": (2, 2 if CONTROL else 1, 1, 0, 0, 0), "SU2": (3, 0, 0, 1, 0, 0), "grav": (6, 3, 3, 2, 1, 1)}
s = (1,) * 6
dot = lambda w: sum(a * b for a, b in zip(w, s))
nQCD = 9 * dot(W["SU3"]) % 24
m = -9 * (2 * s[0] + s[1] + s[2]) % 24
KW = [k for k in range(4) if (6 * k - m) % 24 == 0]
phases = {g: (3 * dot(W[g])) % 4 for g in W}
A = dot(W["grav"])
print("DECISIVE: |G_T| = %d, scalars in mu_4 (all four): %s" % (len(G), mu4))
print("DECISIVE: I-31: QCD exponent %d, K_W mod 4 in %s, phases on Z exponents mod 4 %s (trivial: %s), F_S cubic A = %d"
      % (nQCD, KW, phases, all(p == 0 for p in phases.values()), A))
# uniform scalars realised by the SM group: (omega^a, (-1)^b, e^(2 pi i x 6Y)) acting by zeta^(s_f) on every f
six_Y = {"Q": 1, "u": -4, "d": 2, "L": -3, "e": 6, "n": 0}
tri = {"Q": 1, "u": -1, "d": -1, "L": 0, "e": 0, "n": 0}; dbl = {"Q": 1, "u": 0, "d": 0, "L": 1, "e": 0, "n": 0}
def realised(fields, sdict):
    out = set()
    for a, b, k in itertools.product(range(3), range(2), range(72)):
        x = Fr(k, 72)
        ph = {f: (Fr(a * tri[f], 3) + Fr(b * dbl[f], 2) + x * six_Y[f]) % 1 for f in fields}
        for z in (Fr(0), Fr(1, 4), Fr(1, 2), Fr(3, 4)):
            if all(ph[f] == (z * sdict[f]) % 1 for f in fields): out.add(z)
    return sorted(out)
with_nu = realised(F, dict(zip(F, s)))
without = realised(F[:5], dict(zip(F, s)))
all_dicts_nu = set()
for ss in itertools.product((1, -1), repeat=6):
    all_dicts_nu |= set(realised(F, dict(zip(F, ss))))
print("DECISIVE: uniform scalars realised by the SM group: I-31 with nu^c %s, without nu^c %s; any dictionary with nu^c %s"
      % ([str(z) for z in with_nu], [str(z) for z in without], sorted(str(z) for z in all_dicts_nu)))
ok = mu4 and len(G) == 96 and nQCD == 12 and KW == [2] and all(p == 0 for p in phases.values()) and A == 16 and with_nu == [0] \
     and all_dicts_nu == {0}
print("RESULT: none of the card's failure conditions %s" % ("occurs" if ok else "is absent: one occurs"))
sys.exit(0 if ok else 1)
