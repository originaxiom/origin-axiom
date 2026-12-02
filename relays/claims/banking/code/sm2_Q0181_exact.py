#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0181, its exact sub-claims. Standard library and sympy; main's B1667 and B1838
(written in beside this script, sm2_k_end.py and its sources) for the cusp areas.

    python3 relays/claims/banking/code/sm2_Q0181_exact.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0181_exact.py --control  # M read as S = [[0, -1], [1, 0]] on X(30): the cusp claims must fail, exit 1

  (M1a) the cusps of X(30): the vectors (a, c) of exact order 30 in (Z/30)^2 up to sign; their number (288); the order of
        M = LR = [[2, 1], [1, 1]] in PSL(2, Z/30); M's orbits on the cusps (the card: four of 12, four of 60); the cusps
        fixed by M (0) and by M^12, M^24, M^36, M^48 (48 each); tr(M^k) mod 5 over k = 1..60 (only 2 and 3).
  (M2b) the 2046 positive words of length 1 to 10 in L = [[1, 1], [0, 1]], R = [[1, 0], [1, 1]] by trace: elliptic
        (|tr| < 2), parabolic (|tr| = 2), hyperbolic (the card: 0, 20, 2026).
  (M5e) the discriminants -200 <= D <= -3 of imaginary quadratic orders with class number one, by counting reduced
        primitive forms (the card: 13).
  (M4a) B1667's values at rho, L_2 = 2.786475 and L_max = 0.692080 (main's B1667 holds them as its eta^4 closed form),
        and A_cusp(rho) = 6, A_cusp(i) = 4 sqrt(2) by main's uniformisation; L_2(inf) = pi - ln(8/pi) = 2.206881.
Not recomputed: the Farey and Mayer operators, the Groebner bases and Sturm chains, the potentials, the Petersson
ladder, the 3-D holonomy heights. Not defined on the card: the test of a principle ("without importing a free discrete or
continuous convention"), a joint, and a class of principles beyond the card's own thirteen.
"""
import math, sys
import sm2_k_end as ee               # main's B1667 uniformisation and B1838 geometry, written in

CONTROL = "--control" in sys.argv
ok = {}
N = 30
M = ((2, 1), (1, 1)) if not CONTROL else ((0, -1), (1, 0))
def mmul(A, B, n=None):
    P = tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    return tuple(tuple(x % n for x in r) for r in P) if n else P
def mpow(A, k, n):
    P = ((1, 0), (0, 1))
    for _ in range(k): P = mmul(P, A, n)
    return P
cusps = set()
for a in range(N):
    for c in range(N):
        if math.gcd(math.gcd(a, c), N) == 1:
            cusps.add(min((a, c), ((-a) % N, (-c) % N)))
def act(P, v):
    a, c = v; w = ((P[0][0] * a + P[0][1] * c) % N, (P[1][0] * a + P[1][1] * c) % N)
    return min(w, ((-w[0]) % N, (-w[1]) % N))
order = next(k for k in range(1, 10000) if mpow(M, k, N) in (((1, 0), (0, 1)), ((N - 1, 0), (0, N - 1))))
orbits = []; seen = set()
for v in sorted(cusps):
    if v in seen: continue
    o = [v]; w = act(M, v)
    while w != v: o.append(w); w = act(M, w)
    seen |= set(o); orbits.append(len(o))
fix = {k: sum(1 for v in cusps if act(mpow(M, k, N), v) == v) for k in (1, 12, 24, 36, 48)}
tr5 = sorted({(lambda P: (P[0][0] + P[1][1]) % 5)(mpow(M, k, 5)) for k in range(1, 61)})
ok["M1a"] = (len(cusps) == 288 and order == 60 and sorted(orbits) == [12] * 4 + [60] * 4 and fix == {1: 0, 12: 48, 24: 48, 36: 48, 48: 48}
             and tr5 == [2, 3])
print("M1a: %d cusps of X(30); M of order %d in PSL(2, Z/30); orbit sizes %s; fixed cusps %s; tr(M^k) mod 5 takes %s"
      % (len(cusps), order, sorted(orbits), fix, tr5))
# (M2b)
Lm = ((1, 1), (0, 1)); Rm = ((1, 0), (1, 1))
cnt = {"elliptic": 0, "parabolic": 0, "hyperbolic": 0}; total = 0
def walk(P, n):
    global total
    if n:
        total += 1; t = abs(P[0][0] + P[1][1])
        cnt["elliptic" if t < 2 else ("parabolic" if t == 2 else "hyperbolic")] += 1
    if n < 10:
        walk(mmul(P, Lm), n + 1); walk(mmul(P, Rm), n + 1)
walk(((1, 0), (0, 1)), 0)
ok["M2b"] = total == 2046 and cnt == {"elliptic": 0, "parabolic": 20, "hyperbolic": 2026}
print("M2b: %d positive words of length 1..10: %s" % (total, cnt))
# (M5e) class number one by reduced primitive forms
def h(D):
    n = 0; a = 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a): continue
            c = (b * b - D) // (4 * a)
            if c < a or (c == a and b < 0): continue
            if math.gcd(math.gcd(a, abs(b)), c) != 1: continue
            n += 1
        a += 1
    return n
ones = [D for D in range(-3, -201, -1) if D % 4 in (0, 1) and h(D) == 1]
ok["M5e"] = ones == [-3, -4, -7, -8, -11, -12, -16, -19, -27, -28, -43, -67, -163]
print("M5e: class number one for -200 <= D <= -3: %s (%d)" % (ones, len(ones)))
# (M4a) B1667's values and the cusp areas
C = ee.C
rho = complex(0.5, math.sqrt(3) / 2)
c0 = C.track(ee.CONTROL); c0, _ = C.solve_accessory(ee.CONTROL, c0)
crho, _ = C.newton_walk(ee.CONTROL, c0, rho); Grho = ee.geometry(rho, crho)
ci, _ = C.solve_accessory(1j, 0.0); Gi = ee.geometry(1j, ci)
ok["M4a"] = (abs(C.L_2_ETA - 2.786475) < 1e-6 and abs(C.L_MAX_ETA - 0.692080) < 1e-6 and abs(Grho["L_2"] - C.L_2_ETA) < 1e-6
             and abs(Grho["L_max"] - C.L_MAX_ETA) < 1e-6 and abs(Grho["cusp_area"] - 6) < 1e-6 and abs(Gi["cusp_area"] - 4 * math.sqrt(2)) < 1e-6
             and abs(math.pi - math.log(8 / math.pi) - 2.206881) < 1e-6)
print("M4a: L_2(rho), L_max(rho) by main's uniformisation within 1e-6 of B1667's eta^4 closed form (2.786475, 0.692080), A_cusp(rho) = 6,"
      " A_cusp(i) = 4 sqrt(2), pi - ln(8/pi) = 2.206881: %s" % ok["M4a"])
print("DECISIVE: M1a, X(30) has 288 cusps; M = LR has order 60 in PSL(2, Z/30), four orbits of 12 and four of 60 on the cusps, fixes"
      " none and its 12th, 24th, 36th and 48th powers fix 48 each; tr(M^k) mod 5 is only 2 or 3: %s" % ok["M1a"])
print("DECISIVE: M2b, the 2046 positive words of length 1 to 10 are 0 elliptic, 20 parabolic, 2026 hyperbolic: %s; M5e, 13 discriminants"
      " -200 <= D <= -3 have class number one: %s" % (ok["M2b"], ok["M5e"]))
print("DECISIVE: M4a, B1667's L_2(rho) = 2.786475 and L_max(rho) = 0.692080, A_cusp(rho) = 6 and A_cusp(i) = 4 sqrt(2) by main's"
      " uniformisation, and L_2(inf) = pi - ln(8/pi) = 2.206881: %s" % ok["M4a"])
print("NOT RECOMPUTED: Farey and Mayer operators, Groebner bases and Sturm chains, the potentials, the Petersson ladder, the 3-D heights")
print("NOT DEFINED ON THE CARD: the test 'without importing a free convention', a joint, and a class of principles beyond the thirteen")
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: the exact sub-claims reproduce; the conclusion rests on an undefined test over a finite list" if good
                      else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
