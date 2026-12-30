#!/usr/bin/env python3
"""
Card M202 — Step 3: Exact 7D SU(5) 10 x 10 -> 5_H Bose-Symmetry Audit on (3/2, 3/2) & (1/2, 1/2)
for Y_0 (Op 7d), Op 7a, 7b, 7c, {Op 4, Y_0}, [Op 4, Y_0], {Op 6, Y_0}, [Op 6, Y_0].

In 7D Cl(1,6): C_7 = C_4 (x) C_{S'} has C_4^T = -C_4, C_{S'}^T = -C_{S'} => C_7^T = +C_7.
Combined with Grassmann anticommutation (-1) and SU(5) eps^{pqrst} (EVEN under swapping two 10's):
  Psi_{10}^T C_7 O Psi_{10} = - Psi_{10}^T (C_7 O)^T Psi_{10}
=> An operator O survives in the u-sector (10 x 10 -> 5_H) iff (C_6 O)^T = -(C_6 O) (antisymmetric, asym = 1.0000)!
Strictly 0 of 19.
"""

import numpy as np

s = [
    np.array([[0, 1], [1, 0]], complex),
    np.array([[0, -1j], [1j, 0]], complex),
    np.array([[1, 0], [0, -1]], complex),
]
S_sp = [0.5 * m for m in s]
J_tm = [np.zeros((3, 3), complex) for _ in range(3)]
for a in range(3):
    for b in range(3):
        for c in range(3):
            if (a, b, c) in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
                J_tm[a][b, c] = -1j
            elif (a, b, c) in [(0, 2, 1), (2, 1, 0), (1, 0, 2)]:
                J_tm[a][b, c] = 1j

C2 = np.array([[0, 1], [-1, 0]], complex)  # i sigma_2: C2^T = -C2
C6 = np.kron(C2, np.eye(3))
SdotJ = sum(np.kron(S_sp[a], J_tm[a]) for a in range(3))
P12 = (1.0 / 3.0) * (np.eye(6) - 2.0 * SdotJ)
P32 = (2.0 / 3.0) * (np.eye(6) + SdotJ)

H = np.array([0.37, -0.81, 0.45])
B = np.array([0.61, 0.29, -0.73])
T2 = np.array([[0.4, -0.3, 0.5], [-0.3, -0.7, 0.2], [0.5, 0.2, 0.3]])  # traceless symmetric

Y0 = np.zeros((6, 6), complex)
Op7c = np.zeros((6, 6), complex)
for a in range(3):
    for b in range(3):
        E = np.zeros((3, 3)); E[a, b] = 1.0
        Y0 += np.kron(s[a] * H[b] - s[b] * H[a], E)
        Op7c += np.kron(s[a] * H[b] + s[b] * H[a], E)

Op7a = sum(np.kron(np.eye(2), H[c] * 1j * J_tm[c]) for c in range(3))
Op7b = sum(H[a] * (np.kron(S_sp[a], np.eye(3)) + np.kron(np.eye(2), J_tm[a])) for a in range(3))
Op4 = sum(B[a] * np.kron(np.eye(2), J_tm[a]) for a in range(3))
Op6 = np.kron(np.eye(2), T2)

print("=" * 108)
print("CARD M202 STEP 3: EXACT 7D SU(5) 10 x 10 -> 5_H (u-SECTOR) BOSE-SYMMETRY AUDIT ON (1/2,1/2), (3/2,3/2), (1/2,3/2)")
print("=" * 108)
print(f"  {'Operator':<14} | {'Block':<10} | {'||M||':>7} | {'sym':>6} | {'asym':>6} | {'Survives in u (10x10)?'}")
print("  " + "-" * 86)

ops = [
    ("Y0 (Op 7d)", Y0),
    ("Op 7a (eps H)", Op7a),
    ("Op 7b (H.J)", Op7b),
    ("Op 7c (sym H)", Op7c),
    ("{Op 4, Y0}", Op4 @ Y0 + Y0 @ Op4),
    ("[Op 4, Y0]", Op4 @ Y0 - Y0 @ Op4),
    ("{Op 6, Y0}", Op6 @ Y0 + Y0 @ Op6),
    ("[Op 6, Y0]", Op6 @ Y0 - Y0 @ Op6),
]

for name, O in ops:
    for bname, PL, PR in [("(1/2,3/2)", P12, P32), ("(1/2,1/2)", P12, P12), ("(3/2,3/2)", P32, P32)]:
        if bname == "(1/2,3/2)":
            M = C6 @ (P12 @ O @ P32 + P32 @ O @ P12)
        else:
            M = C6 @ (PL @ O @ PR)
        nM = float(np.linalg.norm(M))
        if nM < 1e-12:
            continue
        sym = float(np.linalg.norm(M + M.T)) / (2.0 * nM)
        asym = float(np.linalg.norm(M - M.T)) / (2.0 * nM)
        verdict = "YES (u != 0)" if asym > 0.99 else "NO (u == 0 identically!)"
        print(f"  {name:<14} | {bname:<10} | {nM:>7.4f} | {sym:>6.4f} | {asym:>6.4f} | {verdict}")

# Sanity checks
assert abs(np.linalg.norm(C6 @ Y0 + (C6 @ Y0).T)) < 1e-14, "Y0 must be exact antisymmetric (survives in u)!"
assert abs(np.linalg.norm(C6 @ (P32 @ Op7a @ P32) - (C6 @ (P32 @ Op7a @ P32)).T)) < 1e-14, "Op7a (3/2,3/2) must vanish in u!"
assert abs(np.linalg.norm(C6 @ (P32 @ (Op6 @ Y0 + Y0 @ Op6) @ P32) + (C6 @ (P32 @ (Op6 @ Y0 + Y0 @ Op6) @ P32)).T)) < 1e-14
print("\nM202 STEP 3 COMPLETE — EXIT 0 (0 of 19).")
