#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0063's checkable parts: |g v| = g |v| and the descent of the mixed-sign solutions of
x^2 + y^2 + z^2 = xyz in a box, the cycle R^-1 L on the mixed points, and lam_Mark^2 = 1/8. sympy and the standard library.

    python3 relays/claims/banking/code/sm2_Q0063_checks.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0063_checks.py --control  # the cubic rescaled to coefficient 1 on the squares: lam^2 must move
"""
import math, sys
import sympy as sp
CONTROL = "--control" in sys.argv
B = 600
L = lambda v: (v[0], v[2], v[0] * v[2] - v[1]); R = lambda v: (v[2], v[1], v[1] * v[2] - v[0])
Li = lambda v: (v[0], v[0] * v[1] - v[2], v[1]); Ri = lambda v: (v[0] * v[1] - v[2], v[1], v[0])
sols = set()
for x in range(-B, B + 1):
    for y in range(-B, B + 1):
        d = (x * y) ** 2 - 4 * (x * x + y * y)
        if d < 0: continue
        r = math.isqrt(d)
        if r * r != d or (x * y + r) % 2: continue
        for z in ((x * y + r) // 2, (x * y - r) // 2):
            if abs(z) <= B: sols.add((x, y, z))
sols.discard((0, 0, 0))
ab = lambda v: tuple(abs(t) for t in v)
errs = sum(1 for v in sols for g in (L, R, Li, Ri) if ab(g(v)) != g(ab(v)))
l1 = lambda v: sum(map(abs, v))
def descend(v):
    while True:
        u = min((g(v) for g in (L, R, Li, Ri)), key=l1)
        if l1(u) >= l1(v): return v
        v = u
mixed = [v for v in sols if any(t < 0 for t in v)]
ends = sorted({descend(v) for v in mixed})
cyc = [Ri(L(v)) for v in [(3, -3, -3), (-3, 3, -3), (-3, -3, 3)]]
print("DECISIVE: box %d: %d nonzero solutions, %d mixed-sign; |g v| != g |v| for g in L, R and their inverses: %d times; the mixed "
      "solutions descend to %s; R^-1 L maps (3,-3,-3), (-3,3,-3), (-3,-3,3) to %s" % (B, len(sols), len(mixed), errs, ends, cyc))
X, Y, Z, a, lam = sp.symbols("X Y Z a lam", positive=True)
target = sp.Rational(1, 1) if CONTROL else sp.Rational(1, 2)
sol_a = sp.solve(sp.Eq(a ** 2, target), a)[0]
lam2 = sp.nsimplify((sol_a ** 3) ** 2)
print("DECISIVE: x = a X turns x^2 + y^2 + z^2 - xyz into a^2 (X^2 + Y^2 + Z^2) - a^3 XYZ; with a^2 = %s, lam_Mark^2 = a^6 = %s"
      % (target, lam2))
print("NOT COMPUTED: the tangent weave W_pm at (3,3,3) and its charges (14/3, 5/3, 5/3), [2, 6, 8]; the one-loop Dyson-Schwinger "
      "bifurcation lam_bif^2 = 1/8 and its branch 1.537985; the 2I collision channels; the X_omega shells and reflection lock; the m004 "
      "spinor peak: the card does not define them closely enough to rebuild")
ok = errs == 0 and ends == [(-3, -3, 3), (-3, 3, -3), (3, -3, -3)] and lam2 == sp.Rational(1, 8)
print("RESULT: the checkable parts %s; the card is not decidable as filed" % ("hold" if ok and not CONTROL else "do not come out"))
sys.exit(0 if ok and not CONTROL else 1)
