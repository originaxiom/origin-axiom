#!/usr/bin/env python3
"""
Open mathematical check on M126 (P-908):
  1. Exact Lucas/Fibonacci determinant |det(F^k - I)| for k = 1..8, explaining 1, 1, 4(->Q_8), 5, 11, 16(->crystal).
  2. Exact mod-4 mutual exclusion between B2064 Theorem 1 closing of the tick (k = 2n = 6, 18, 30, ... == 2 mod 4)
     and the k=4 quotient Z_5 x| Z_4 (4 | k == 0 mod 4).
  3. Contrast with L L P (b = 1/8, n = 2 -> k = 4 == 0 mod 4!) and what det((LLP)^k - I) gives!
Strictly 0 of 19.
"""

import numpy as np

L = np.array([[1, 1], [0, 1]], int)
P = np.array([[0, 1], [1, 0]], int)
F = L @ P
LLP = L @ L @ P
I2 = np.eye(2, dtype=int)

print("=== 1. Abelianized quotient order |det(F^k - I)| for the tick F = LP ===")
Fk = I2.copy()
for k in range(1, 9):
    Fk = Fk @ F
    d = abs(int(round(np.linalg.det(Fk - I2))))
    tr = int(np.trace(Fk))
    det_Fk = int(round(np.linalg.det(Fk)))
    # Lucas number L_k = tr(F^k); det(F^k - I) = det(F^k) - tr(F^k) + 1 = (-1)^k - L_k + 1
    assert d == abs(det_Fk - tr + 1)
    print(f"  k={k}: tr(F^k)={tr:3d}, det(F^k)={det_Fk:+d}, |det(F^k - I)| = {d:3d}")

print("\n=== 2. Exact mod-4 mutual exclusion on the tick (b=1/6) and unturned runs (b=0) ===")
for name, b in [("tick LP (b=1/6)", 1/6), ("unturned F^3 (b=0)", 0.0), ("quarter LLP (b=1/8)", 1/8)]:
    ks = []
    for n in range(1, 16):
        v1 = (n * (0.5 + 2*b)) % 1.0
        v2 = (n * (0.5 - 2*b)) % 1.0
        if abs(v1 - 0.5) < 1e-12 and abs(v2 - 0.5) < 1e-12:
            ks.append(2 * n)
    mods4 = sorted(set(k % 4 for k in ks))
    print(f"  {name:22s}: closing k=2n <= 30 -> {ks}, k mod 4 in {mods4} (divisible by 4? {0 in mods4})")

print("\n=== 3. Check |det((LLP)^k - I)| for L L P (b=1/8, closes at n=2 -> k=4!) ===")
Mk = I2.copy()
for k in range(1, 7):
    Mk = Mk @ LLP
    d = abs(int(round(np.linalg.det(Mk - I2))))
    tr = int(np.trace(Mk))
    det_Mk = int(round(np.linalg.det(Mk)))
    print(f"  k={k}: tr((LLP)^k)={tr:4d}, det={det_Mk:+d}, |det((LLP)^k - I)| = {d:4d}")
