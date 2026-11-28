#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0012's cone-point spectra of the metallic trace maps T_1..T_8. sympy and the standard library,
exact. B1788's exponents and the golden chain (part A) are not computed.

    python3 relays/claims/banking/code/sm2_Q0012_cone.py            # the spectra
    python3 relays/claims/banking/code/sm2_Q0012_cone.py --control  # U_m in place of U_m and U_(m-1) swapped: the spectrum must move
"""
import sys
import sympy as sp
CONTROL = "--control" in sys.argv
x, y, z = sp.symbols("x y z")
U = lambda n, t: sp.chebyshevu(n, t) if n >= 0 else (0 if n == -1 else -sp.chebyshevu(-n - 2, t))
I = x**2 + y**2 + z**2 - 2*x*y*z - 1
out, ok = [], True
for m in range(1, 9):
    a, b = (m - 1, m) if not CONTROL else (m, m - 1)
    T = sp.Matrix([y, U(a, y) * z - U(m - 2, y) * x, U(b, y) * z - U(m - 1, y) * x])
    pres = sp.simplify(I.subs({x: T[0], y: T[1], z: T[2]}, simultaneous=True) - I) == 0
    J = T.jacobian([x, y, z]).subs({x: 1, y: 1, z: 1})
    lam = (m + sp.sqrt(m * m + 4)) / 2
    ys = sorted(float(sp.re(sp.N(sp.log(abs(mu)) / sp.log(lam), 30))) for mu in J.eigenvals(multiple=True))
    yr = [round(float(v), 12) for v in ys]
    out.append((m, pres, yr)); ok &= pres and yr == [-2.0, 0.0, 2.0]
for m, pres, yr in out: print("   T_%d: preserves I: %s; y at (1,1,1) = %s" % (m, pres, yr))
print("DECISIVE: the cone point's spectrum is y = 0, -2, +2 for every m = 1..8: %s" % ok)
print("NOT COMPUTED: B1788's exponents on B1785's 41 lines and their comparison; part A, the golden chain's h")
print("RESULT: the spectra %s; the card is not decidable as filed" % ("hold" if ok and not CONTROL else "do not come out"))
sys.exit(0 if ok and not CONTROL else 1)
