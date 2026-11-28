#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): the Weil-register laws of card Q0025, recomputed from its definitions. numpy and the standard
library. The Leg(5), Q_6 x Weil_N, lattice Weil-theta and genus-duality parts are not computed here.

    python3 relays/claims/banking/code/sm2_Q0025_weil.py            # the laws
    python3 relays/claims/banking/code/sm2_Q0025_weil.py --control  # Jacobi(3/N) in place of Jacobi(-3/N): the law must fail

G_{N,a} = sum_b zeta^(a b^2); L = diag(zeta^(r inv2 j^2)); S_inv[a, c] = G_{N, -r inv2}^-1 zeta^(r a c); C_3 = S_inv^H L^H;
P_flip e_j = e_{-j}; W+ = sum_j C_3^j L C_3^-j, W6 = W+ + W+^H; Pi_q = (I + w^-q C_3 + w^q C_3^H)/3.
"""
import cmath, math, sys
import numpy as np

CONTROL = "--control" in sys.argv
def jacobi(a, n):
    a %= n; s = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): s = -s
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: s = -s
        a %= n
    return s if n == 1 else 0
def ops(N, r):
    z = lambda k: cmath.exp(2j * cmath.pi * (k % N) / N)
    inv2 = (N + 1) // 2
    G = lambda a: sum(z(a * b * b) for b in range(N))
    L = np.diag([z(r * inv2 * j * j) for j in range(N)])
    S = np.array([[z(r * a * c) for c in range(N)] for a in range(N)]) / G(-r * inv2)
    C3 = S.conj().T @ L.conj().T
    return L, S, C3, G
w = cmath.exp(2j * cmath.pi / 3)
bad_law, bad_flip, bad_par, bad_split, pairs = [], [], [], [], 0
for N in range(3, 50, 2):
    for r in range(1, N):
        if math.gcd(r, N) != 1: continue
        pairs += 1
        L, S, C3, G = ops(N, r)
        tr = np.trace(C3)
        quot = G(3 * r) / np.conj(G(r))
        if N % 3:
            want = jacobi(3 if CONTROL else -3, N); dd_want = 0
        else:
            want = 1j * 3 ** 0.5 * (1 if r % 3 == 1 else -1); dd_want = 2 * (1 if r % 3 == 1 else -1)
        ev = np.linalg.eigvals(C3)
        d = [int(np.sum(np.abs(ev - w ** q) < 1e-6)) for q in range(3)]
        if abs(tr - want) > 1e-8 or abs(quot - want) > 1e-8 or d[1] - d[2] != dd_want: bad_law.append((N, r))
        P = np.zeros((N, N)); P[[(-j) % N for j in range(N)], list(range(N))] = 1
        if abs(np.trace(P @ C3) - 1) > 1e-8: bad_flip.append((N, r))
        E = (np.eye(N) + P) / 2; O = (np.eye(N) - P) / 2
        def dif(Pr):
            U, sv, _ = np.linalg.svd(Pr); B = U[:, sv > 0.5]
            e2 = np.linalg.eigvals(B.conj().T @ C3 @ B)
            return int(np.sum(np.abs(e2 - w) < 1e-6)) - int(np.sum(np.abs(e2 - w * w) < 1e-6))
        if not (dif(E) == dif(O) == (d[1] - d[2]) // 2): bad_split.append((N, r))
        U, sv, _ = np.linalg.svd(E); B = U[:, sv > 0.5]
        if not np.allclose(B.conj().T @ (S @ S) @ B, jacobi(-1, N) * np.eye(B.shape[1]), atol=1e-8): bad_par.append((N, r))
print("DECISIVE: chiral-index law on %d pairs (N odd 3..49, every unit r): failures %d %s" % (pairs, len(bad_law), bad_law[:4]))
print("DECISIVE: flip trace +1: failures %d; d_1 - d_2 split half and half between even and odd: failures %d; "
      "rho(-I) = (-1/N) on the even part: failures %d" % (len(bad_flip), len(bad_split), len(bad_par)))
iso, split = [], []
for N in range(3, 36, 2):
    L, S, C3, G = ops(N, 1)
    Ci = np.linalg.inv(C3)
    Wp = sum(np.linalg.matrix_power(C3, j) @ L @ np.linalg.matrix_power(Ci, j) for j in range(3))
    W6 = Wp + Wp.conj().T
    sec = {}
    for q in (1, 2):
        Pq = (np.eye(N) + w ** (-q) * C3 + w ** q * C3.conj().T) / 3
        U, sv, _ = np.linalg.svd(Pq); B = U[:, sv > 0.5]
        sec[q] = np.sort(np.linalg.eigvalsh(B.conj().T @ W6 @ B))
    (iso if len(sec[1]) == len(sec[2]) and np.allclose(sec[1], sec[2], atol=1e-8) else split).append(N)
primes = lambda n: [p for p in range(2, n + 1) if n % p == 0 and all(p % k for k in range(2, p))]
pred = [N for N in range(3, 36, 2) if all(p % 4 == 1 for p in primes(N))]
print("DECISIVE: mod-4 dichotomy at r = 1, odd N 3..35: iso-spectral %s; split %s; iso exactly when every prime of N is 1 mod 4: %s"
      % (iso, split, iso == pred))
print("NOT COMPUTED: Leg(5) and its Weil-triplet ratios; Q_6 x Weil_N freezing and moments; the lattice Weil-theta forms and "
      "their maxima; the discriminant-15 genus rank-2 duality; the CRT equivalences")
ok = not bad_law and not bad_flip and not bad_split and not bad_par and iso == [5, 13, 17, 25, 29] and iso == pred
print("RESULT: the Weil-register laws %s" % ("hold" if ok else "do not come out"))
sys.exit(0 if ok else 1)
