#!/usr/bin/env python3
"""
Standalone Zero-Trust Mathematical Verification for Blind Card M149 (P-923)
Plain-Theory Strict Count (Plain SU(N), Plain Spin(2N), Raw Standard Model vs Frame E)
Seat: agy-002 (fam3-v1-high-03)
Data discipline: 0 of 19 (zero empirical data; strictly blind; zero imports from main/sm3).

Verifies directly from weights / Cartan evaluations / symbolic algebra (< 1e-12):
  [M149-1] B2075 without any history on SU(N) with Lambda^{even}(C^N) for ALL N = 1..11:
           exact number of anomaly-free even dimensions D (with no extra fields/GS forms).
           Proves N = 5, D = 4 is the UNIQUE solution with exactly 1 passing dimension!
  [M149-2] Same theorem on Spin(2N) with chiral spinor S_+(2N) for ALL N = 1..8:
           proves Spin(10) (N = 5), D = 4 is ALSO uniquely selected!
           Also verifies all non-trivial Z_2 involutions in SU(5) (only 3+2 and 1+4)
           and exact SM charge decomposition of Lambda^{even}(C^5) under 3+2.
  [M149-3] Raw Standard Model (15-fermion and 16-fermion):
           (a) Proves D = 4 is the UNIQUE anomaly-free even dimension for ALL even D >= 2
               (analytically for all D = 4k >= 8 via sum Y^{2k+1} > 0.54 > 0);
           (b) Symbolic Geng-Marshak solution of all 4D anomaly equations for 5 multiplets
               (unique SM solution up to normalization, u^c<->d^c swap, and Y_Q=Y_L=Y_e=0)
               and 6 multiplets (shows extra 1-parameter Y_nu freedom unless nu^c neutral).
"""

import itertools
import numpy as np
import sympy as sp

rng = np.random.default_rng(20261225)

print("=" * 78)
print("[M149-1] B2075 WITH NO HISTORY: SU(N) WITH Lambda^{even}(C^N), N = 1..11")
print("=" * 78)

def su_n_even_weights(N):
    """All 2^{N-1} weight vectors in R^N for Lambda^{even}(C^N)."""
    weights = []
    for k in range(0, N + 1, 2):
        for comb in itertools.combinations(range(N), k):
            w = np.zeros(N, dtype=float)
            for idx in comb:
                w[idx] = 1.0
            weights.append(w)
    return np.array(weights)

def test_su_n_dimensions(N, D_list=(2, 4, 6, 8, 10, 12, 14, 16), n_trials=15):
    W = su_n_even_weights(N)
    assert W.shape == (2 ** (N - 1), N)
    passing = []
    for D in D_list:
        if D % 4 == 2:
            # Pure gravitational anomaly: dim(Lambda^{even}) = 2^{N-1} != 0
            assert W.shape[0] > 0
            continue
        m = D // 2 + 1  # odd integer 3, 5, 7, 9
        max_anom = 0.0
        for _ in range(n_trials):
            x = rng.normal(size=N)
            x -= np.mean(x)  # traceless Cartan element of SU(N)
            # ch_m = sum_w (w . x)^m / m!
            vals = W @ x
            anom = abs(float(np.sum(vals ** m))) / float(np.math.factorial(m) if hasattr(np, 'math') else sp.factorial(m))
            max_anom = max(max_anom, anom)
        if max_anom < 1e-11:
            passing.append(D)
    return passing

for N in range(1, 12):
    p = test_su_n_dimensions(N)
    if N == 1 or N % 2 == 0:
        expected = [4, 8, 12, 16]
        note = "infinitely many (all D = 4k; self-conjugate/trivial)"
    elif N == 3:
        expected = []
        note = "ZERO passing dimensions (4D SU(3)^3 != 0)"
    else:
        expected = [4 * k for k in range(1, (N - 3) // 2 + 1) if 4 * k <= 16]
        note = f"EXACTLY {(N - 3)//2} passing D" + ("  <=== UNIQUE N=5, D=4!" if N == 5 else "")
    assert p == expected, f"Mismatch at N={N}: got {p}, expected {expected}"
    print(f"  SU({N:2d}): dim={2**(N-1):4d}, passing D<=16 = {str(p):18s} | {note}")


print("\n" + "=" * 78)
print("[M149-2] B2075 WITH NO HISTORY: Spin(2N) WITH S_+(2N), N = 1..8 & SU(5) SPLIT")
print("=" * 78)

def spin_2n_pos_weights(N):
    weights = []
    for signs in itertools.product((0.5, -0.5), repeat=N):
        if sum(1 for s in signs if s < 0) % 2 == 0:
            weights.append(signs)
    return np.array(weights, dtype=float)

for N in range(1, 9):
    W = spin_2n_pos_weights(N)
    assert W.shape == (2 ** (N - 1), N)
    passing = []
    for D in (2, 4, 6, 8, 10, 12, 14, 16):
        if D % 4 == 2:
            continue
        m = D // 2 + 1
        max_anom = 0.0
        for _ in range(15):
            y = rng.normal(size=N)
            anom = abs(float(np.sum((W @ y) ** m))) / float(sp.factorial(m))
            max_anom = max(max_anom, anom)
        if max_anom < 1e-11:
            passing.append(D)
    if N % 2 == 0:
        expected = [4, 8, 12, 16]
        note = "infinitely many (self-conjugate)"
    elif N in (1, 3):
        expected = []
        note = "ZERO (Spin(2)=U(1) or Spin(6)=SU(4) has 4D cubic anomaly)"
    else:
        expected = [4 * k for k in range(1, (N - 3) // 2 + 1) if 4 * k <= 16]
        note = f"EXACTLY {(N - 3)//2} passing D" + ("  <=== UNIQUE Spin(10), D=4!" if N == 5 else "")
    assert passing == expected
    print(f"  Spin({2*N:2d}): dim={2**(N-1):4d}, passing D<=16 = {str(passing):18s} | {note}")

# Check ALL Z_2 involutions in SU(5) up to conjugacy (eigenvalues +-1, det = +1):
involutions = [(5 - k, k) for k in range(0, 6) if k % 2 == 0]
nontriv_invs = [p for p in involutions if p[1] > 0]
assert nontriv_invs == [(3, 2), (1, 4)]
print(f"\n  Non-trivial Z_2 involutions in SU(5) (det=+1): {nontriv_invs} -> ONLY 3+2 and 1+4!")

# Verify SM hypercharges of Lambda^{even}(C^5) under Y = diag(-1/3, -1/3, -1/3, +1/2, +1/2) (or +2,-3):
# In SU(5) convention: fundamental 5 = (3, 1, -1/3) + (1, 2, +1/2)
# Check Lambda^0 (1), Lambda^2 (10), Lambda^4 (5bar):
y_fund = np.array([-1/3, -1/3, -1/3, 1/2, 1/2])
W5 = su_n_even_weights(5)
# Classify each of the 16 weights by (#color indices in {0,1,2}, #weak indices in {3,4}, Y):
sectors = {}
for w in W5:
    nc = int(round(np.sum(w[:3])))
    nw = int(round(np.sum(w[3:])))
    y = sp.Rational(int(round(6 * float(w @ y_fund))), 6)
    sectors[(nc, nw, y)] = sectors.get((nc, nw, y), 0) + 1
print("  Lambda^{even}(C^5) decomposition under SU(3) x SU(2) x U(1)_Y (nc, nw, Y): mult")
for k, v in sorted(sectors.items()):
    print(f"    (n_color={k[0]}, n_weak={k[1]}, Y={str(k[2]):>4s}) : mult = {v}")
# Verify exact match to 1 SM generation + nu^c:
#   (0,0, 0):1 = nu^c; (1,1, 1/6):6 = Q; (2,0, -2/3):3 = u^c; (0,2, 1):1 = e^c; (3,1, -1/2):2 = L; (2,2, 1/3):3 = d^c!
expected_sectors = {
    (0, 0, sp.Rational(0)): 1,
    (1, 1, sp.Rational(1, 6)): 6,
    (2, 0, sp.Rational(-2, 3)): 3,
    (0, 2, sp.Rational(1)): 1,
    (3, 1, sp.Rational(-1, 2)): 2,
    (2, 2, sp.Rational(1, 3)): 3,
}
assert sectors == expected_sectors


print("\n" + "=" * 78)
print("[M149-3] RAW STANDARD MODEL: D=4 UNIQUENESS & GENG-MARSHAK HYPERCHARGES")
print("=" * 78)

# (a) Check Y^{2k+1} anomaly of 1 SM generation for ALL D = 4k (k = 1..12) + analytical bound for all k >= 2!
sm_Y = [(6, sp.Rational(1, 6)), (3, sp.Rational(-2, 3)), (3, sp.Rational(1, 3)),
        (2, sp.Rational(-1, 2)), (1, sp.Rational(1))]
assert sum(m for m, _ in sm_Y) == 15
for k in range(1, 11):
    D = 4 * k
    p = 2 * k + 1
    sY = sum(m * (y ** p) for m, y in sm_Y)
    if k == 1:
        assert sY == 0
    else:
        assert sY > sp.Rational(1, 2)  # strictly > 0.54 for ALL k >= 2!
    if k <= 5:
        print(f"  Raw SM (15 or 16 Weyl), D={D:2d} (p={p:2d}): sum(Y^{p}) = {float(sY):+.10f} ({'PASS' if sY==0 else 'FAIL'})")
# Analytical proof for all k >= 2:
# sum Y^{2k+1} = 1 - 3*(2/3)^{2k+1} - 2*(1/2)^{2k+1} + 3*(1/3)^{2k+1} + 6*(1/6)^{2k+1}
# > 1 - 3*(2/3)^5 - 2*(1/2)^5 = 1 - 32/81 - 1/16 = 703/1296 = 0.542438... > 0 for EVERY k >= 2!
lb = 1 - 3 * sp.Rational(2, 3)**5 - 2 * sp.Rational(1, 2)**5
assert lb == sp.Rational(703, 1296) and lb > 0
print(f"  Analytical lower bound for ALL D = 4k >= 8: sum(Y^{{2k+1}}) > {lb} = {float(lb):.6f} > 0!")
print("  => With E17 (no extra fields), even RAW SM selects D = 4 UNIQUELY without inputting 'four'!")

# (b) Exact symbolic Geng-Marshak solution for 5 multiplets (Q, u^c, d^c, L, e^c):
YQ, Yu, Yd, YL, Ye, Yn = sp.symbols('YQ Yu Yd YL Ye Yn')
eq_su3_sq_Y = 2 * YQ + Yu + Yd                          # SU(3)^2 U(1)_Y = 0
eq_su2_sq_Y = 3 * YQ + YL                               # SU(2)^2 U(1)_Y = 0
eq_grav_Y_5 = 6 * YQ + 3 * Yu + 3 * Yd + 2 * YL + Ye    # grav^2 U(1)_Y = 0 (5 multiplets)
eq_Y3_5     = 6 * YQ**3 + 3 * Yu**3 + 3 * Yd**3 + 2 * YL**3 + Ye**3

sol_5 = sp.solve([eq_su3_sq_Y, eq_su2_sq_Y, eq_grav_Y_5, eq_Y3_5], [Yu, Yd, YL, Ye], dict=True)
print("\n  Symbolic 4D anomaly solutions for 5 SM multiplets (Q, u^c, d^c, L, e^c):")
for s in sol_5:
    print("   ", {k: sp.factor(v) for k, v in s.items()})
# Check what happens when YQ = 0 vs YQ != 0:
sol_5_y0 = sp.solve([eq_su3_sq_Y.subs(YQ, 0), eq_su2_sq_Y.subs(YQ, 0),
                     eq_grav_Y_5.subs(YQ, 0), eq_Y3_5.subs(YQ, 0)], [Yu, Yd, YL, Ye], dict=True)
print("  Degenerate YQ = 0 branch (5 multiplets):", sol_5_y0)

# (c) Exact symbolic solution for 6 multiplets (adding nu^c with hypercharge Yn):
eq_grav_Y_6 = eq_grav_Y_5 + Yn
eq_Y3_6     = eq_Y3_5 + Yn**3
sol_6 = sp.solve([eq_su3_sq_Y, eq_su2_sq_Y, eq_grav_Y_6, eq_Y3_6], [Yu, Yd, YL, Ye], dict=True)
print("\n  Symbolic 4D anomaly solutions for 6 SM multiplets (including nu^c with free Yn):")
for s in sol_6:
    print("   ", {k: sp.factor(v) for k, v in s.items()})
# Notice: for 6 multiplets with YQ != 0, Yn is a FREE continuous ratio (Y_SM + alpha*(B-L) = Y + alpha*T_3R)!
assert any(Yn in s[Ye].free_symbols for s in sol_6)
print("  => For 5 multiplets (no nu^c): anomalies fix ALL 5 hypercharges up to scale & u^c<->d^c swap (once YQ != 0).")
print("  => For 6 multiplets (with nu^c): 4D anomalies leave 1 continuous family (Y + alpha*T_3R) unless Y(nu^c)=0 is added!")

print("\nALL M149 MATHEMATICAL CHECKS PASSED SUCCESSFULLY.")
