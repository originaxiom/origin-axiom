#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): what card Q0021 defines and a banking seat can recompute from it: SM-C11's group G_T and its
scalars, det rho_T, the 64-dictionary sweep, and the E_8 admissibility rule over the allowed twists. numpy and the
standard library. SM-R610's representation, the B1641 pieces, the W134 index and the E_8 root branching are not defined on
the card, and are not computed here.

    python3 relays/claims/banking/code/sm2_Q0021_sweep.py            # the statements
    python3 relays/claims/banking/code/sm2_Q0021_sweep.py --control  # chi_eta^20 in place of chi_eta^21: |G_T| and Z must change
"""
import cmath, itertools, sys
import numpy as np

CONTROL = "--control" in sys.argv
e = lambda x: cmath.exp(2j * cmath.pi * x)
rut = np.array([[1j, 0, 0], [0, 0, 1], [0, 1, 0]]); rus = np.array([[0, 0, -1j], [0, -1j, 0], [-1j, 0, 0]])
k = 20 if CONTROL else 21
ct, cs = e(1 / 24), cmath.exp(-1j * cmath.pi / 4)
Tt, Ts = ct ** k * rut, cs ** k * rus
key = lambda A: tuple(np.round(A, 9).ravel().tolist())
G = {key(np.eye(3)): np.eye(3)}; fr = [np.eye(3)]
while fr:
    nx = []
    for A in fr:
        for g in (Tt, Ts):
            B = A @ g; kk = key(B)
            if kk not in G: G[kk] = B; nx.append(B)
    fr = nx
    assert len(G) < 100000
scal = sorted({complex(round(A[0, 0].real, 9), round(A[0, 0].imag, 9)) for A in G.values()
               if np.allclose(A, A[0, 0] * np.eye(3))}, key=lambda z: cmath.phase(z) % (2 * cmath.pi))
mu4 = all(abs(z ** 4 - 1) < 1e-9 for z in scal) and len(scal) == 4
detok = abs(np.linalg.det(Tt) - ct ** 9) < 1e-9 and abs(np.linalg.det(Ts) - cs ** 9) < 1e-9
print("DECISIVE: |G_T| = %d; scalars %s (mu_4: %s); det rho_T = chi_eta^9 on t and s: %s"
      % (len(G), ["%.0f%+.0fi" % (z.real, z.imag) for z in scal], mu4, detok))
if CONTROL:
    ok = (len(G), mu4) == (96, True)
    print("RESULT: the control %s" % ("did not fail" if ok else "fails, as it must"))
    sys.exit(1)
W = {"SU3": (2, 1, 1, 0, 0, 0), "SU2": (3, 0, 0, 1, 0, 0), "grav": (6, 3, 3, 2, 1, 1)}
dot = lambda w, s: sum(a * b for a, b in zip(w, s))
D = list(itertools.product((1, -1), repeat=6))
n = lambda G_, s: 9 * dot(W[G_], s) % 24
su3 = [s for s in D if n("SU3", s) == 0]
su2 = [s for s in D if n("SU2", s) == 0]; su2v = sorted({n("SU2", s) for s in D})
grav_given = [s for s in su3 if n("grav", s) == 0]
grav_no_nu = [s for s in su3 if 9 * dot(W["grav"][:5], s[:5]) % 24 == 0]
fc = [s for s in D if all(3 * dot(W[g], s) % 4 == 0 for g in W)]          # zeta^(3 sum w s) = 1 for every zeta in mu_4
cubic = [s for s in D if dot(W["grav"], s) == 0]
I31 = (1,) * 6
mI = -9 * (2 + 1 + 1) % 24
KW = [kw for kw in range(4) if (6 * kw - mI) % 24 == 0]
print("   SU(3)^2-free %d/64; SU(2)^2-free %d/64 (values %s); gravity-free given SU(3)-free %d/%d (without nu^c %d); "
      "F_c-free %d/64; cubic-free %d/64" % (len(su3), len(su2), su2v, len(grav_given), len(su3), len(grav_no_nu), len(fc), len(cubic)))
print("   I-31: n_SU3 = %d; K_W mod 4 in %s; F_c-free %s; cubic A = %d" % (n("SU3", I31), KW, I31 in fc, dot(W["grav"], I31)))
adm = lambda r, m: (9 + 3 * (r + m)) % 24 == 0
whole = [(r, 24 * t) for r in range(0, 24, 4) for t in range(-5, 6) if adm(r, 24 * t)]
print("DECISIVE: sweep 16/64, 0/64 [6, 12, 18], 4/16 (0), F_c 8/64, cubic 4/64, I-31 (12, K_W = 2, F_c-free, A = 16): %s; "
      "whole units m = 24n admissible for an allowed twist: %d"
      % ((len(su3), len(su2), su2v, len(grav_given), len(grav_no_nu), len(fc), len(cubic), n("SU3", I31), KW, I31 in fc,
          dot(W["grav"], I31)) == (16, 0, [6, 12, 18], 4, 0, 8, 4, 12, [2], True, 16), len(whole)))
print("NOT COMPUTED: rho_H (Halphen-Serre, by reference); SM-R610's rho(S), rho(T) (P and L not defined); the B1641 pieces "
      "(Q_I, Q_J not defined); the W134 index, C8's 3n and the 17/24 floor; the E_8 root branching (alpha_G not given)")
ok = (len(G), mu4, detok) == (96, True, True) and len(su3) == 16 and not su2 and len(grav_given) == 4 and len(fc) == 8 \
     and len(cubic) == 4 and not whole
print("RESULT: the computable part %s; the card is not decidable as filed" % ("holds" if ok else "does not hold"))
sys.exit(0 if ok else 1)
