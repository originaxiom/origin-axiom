"""Q0148, banking seat V1 (fam1-v1-unset-04): own recomputation of the common 150-dimensional switch system.
Builds O(b) = (U_T, U_S, D_tick, Pi_par, W_ch) on C^3 (x) C^5 (x) C^10 for all 64 b from the card's definitions.
--control plants a wrong parity projector (diag(-1, -1, 1, 1, 1)), which must fail the checks (exit 1)."""
import itertools
import sys

import numpy as np

CONTROL = "--control" in sys.argv[1:]
TOL = 1e-11
fails = []


def check(ok, what):
    if not ok:
        fails.append(what)


def block3(b1):
    r = 1 if b1 == 0 else 2
    w = np.exp(2j * np.pi / 3)
    UT = np.diag([w ** (r * j * j) for j in range(3)])
    G = sum(w ** (r * m * m) for m in range(3))
    US = np.array([[w ** (-2 * r * j * k) for k in range(3)] for j in range(3)]) / G
    return UT, US


def block5(b5, b6):
    r = 1 if b6 == 0 else 2
    z = np.exp(2j * np.pi / 5) if b5 == 0 else np.exp(4j * np.pi / 5)
    UT = np.diag([z ** (r * j * j) for j in range(5)])
    G = sum(z ** (r * m * m) for m in range(5))
    US = np.array([[z ** (-2 * r * j * k) for k in range(5)] for j in range(5)]) / G
    return UT, US


PAR = np.kron(np.diag([-1.0, -1.0, 1.0, 1.0, 1.0] if CONTROL else [-1.0, -1.0, -1.0, 1.0, 1.0]), np.eye(2))
I10 = np.eye(10)


def ops(b):
    b1, b2, b3, b4, b5, b6 = b
    T3, S3 = block3(b1)
    T5, S5 = block5(b5, b6)
    UT = np.kron(np.kron(T3, T5), I10)
    US = np.kron(np.kron(S3, S5), I10)
    UM = UT @ US.conj().T @ UT
    D = UM if b2 == 0 else UM.conj().T
    Pi = np.kron(np.eye(15), (I10 + (-1) ** b3 * PAR) / 2)
    W = np.eye(150) + (-1) ** (1 - b4) * (UM + UM.conj().T) / 2
    return [UT, US, D, Pi, W]


def traces(O):
    UT, US, D, Pi, W = O
    return (np.trace(np.linalg.matrix_power(UT, 5)).imag,
            np.trace(D.conj().T @ UT @ US.conj().T @ UT).real,
            np.trace(Pi).real, np.trace(W).real,
            np.trace(np.linalg.matrix_power(UT, 3)).real)


def bits(T):
    return (int(T[0] >= 0), int(T[1] <= 75), int(T[2] >= 75), int(T[3] <= 150), int(T[4] >= 0))


B = list(itertools.product((0, 1), repeat=6))
O = {b: ops(b) for b in B}
P = np.zeros((5, 5))
for j in range(5):
    P[j, (2 * j) % 5] = 1
UMG = np.kron(np.kron(np.eye(3), P), I10)


def dist(A, C):
    return max(float(np.max(np.abs(x - y))) for x, y in zip(A, C))


# 1. the merges
r1 = r2 = 0.0
for h in itertools.product((0, 1), repeat=4):
    r1 = max(r1, dist(O[h + (0, 1)], O[h + (1, 0)]))
    r2 = max(r2, dist([UMG @ x @ UMG.T for x in O[h + (0, 0)]], O[h + (1, 1)]))
check(r1 < TOL and r2 < TOL, "merge residuals %.1e %.1e" % (r1, r2))
# exact: the 5-block depends on (b5, b6) only through c = r5 * e mod 5 (zeta = base^e), and P conjugation sends c to 4c
cval = {(b5, b6): ((1 if b6 == 0 else 2) * (1 if b5 == 0 else 2)) % 5 for b5 in (0, 1) for b6 in (0, 1)}
gauss_same = sorted(cval[(0, 0)] * m * m % 5 for m in range(5)) == sorted(cval[(1, 1)] * m * m % 5 for m in range(5))
exact_ok = (cval[(0, 1)] == cval[(1, 0)] and (4 * cval[(0, 0)]) % 5 == cval[(1, 1)] and gauss_same
            and all((4 * cval[(0, 0)] * j * j) % 5 == (cval[(0, 0)] * (2 * j) ** 2) % 5 for j in range(5)))
check(exact_ok, "exact exponent identities")

# identical tuples among the 64
reps = []
for b in B:
    if not any(dist(O[b], O[c]) < TOL for c in reps):
        reps.append(b)
n_identical = len(reps)

# 2. traces, closed values, bits, R
s3, s5 = 3 ** 0.5, 5 ** 0.5
T = {b: traces(O[b]) for b in B}
closed_err = 0.0
for b in B:
    want = (-50 * s3 if b[0] == 0 else 50 * s3, 150 if b[1] == 0 else 0, 60 if b[2] == 0 else 90,
            160 if b[3] == 0 else 140, -30 * s5 if (b[4] ^ b[5]) == 0 else 30 * s5)
    closed_err = max(closed_err, max(abs(x - y) for x, y in zip(T[b], want)))
check(closed_err < 1e-9, "closed trace values (err %.1e)" % closed_err)
I = {b: bits(T[b]) for b in B}
classes = {}
for b in B:
    classes.setdefault(I[b], []).append(b)
n_bits = len(classes)
fibres = sorted(set(len(v) for v in classes.values()))
zero = (0,) * 6
R = []
for a in range(5):
    e = list(zero)
    e[a] = 1
    R.append([int(I[tuple(e)][c] != I[zero][c]) for c in range(5)])
R = np.array(R)
detR = int(round(np.linalg.det(R)))


def rank2(M):
    M = [list(r) for r in M]
    rk, cols = 0, len(M[0])
    for c in range(cols):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % 2), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] % 2:
                M[i] = [(x + y) % 2 for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk


rkR = rank2(R)
check(n_bits == 32 and fibres == [2] and (R == np.eye(5, dtype=int)).all() and rkR == 5 and detR == 1,
      "classes %d fibres %s R rank %d det %d" % (n_bits, fibres, rkR, detR))
# each bit-class is exactly one merge pair
pairs_ok = all(len(v) == 2 and v[0][:4] == v[1][:4] for v in classes.values())
check(pairs_ok, "bit classes are the merge pairs")

# 3. invariance under deterministic non-factorised unitaries (Cayley transforms of fixed Hermitian matrices)
drift = 0.0
for s in range(1, 5):
    idx = np.arange(150)
    H = np.cos(np.outer(idx + s, idx + 2 * s) * 0.37 / s) + 1j * np.sin(np.outer(idx + 3, idx * s + 1) * 0.11)
    H = (H + H.conj().T) / 2
    U = np.linalg.solve(np.eye(150) + 1j * H, np.eye(150) - 1j * H)
    for b in B[:: 7]:
        Tu = traces([U @ x @ U.conj().T for x in O[b]])
        drift = max(drift, max(abs(x - y) for x, y in zip(Tu, T[b])))
check(drift < TOL * 100, "U(150) drift %.1e" % drift)

# 4. the antiunitary A = U_merge o K
anti_ok, anti_cnt = True, 0
partner = {}
for b in B:
    img = [UMG @ x.conj() @ UMG.T for x in O[b]]
    m = [c for c in B if dist(img, O[c]) < TOL]
    if not m:
        anti_ok = False
        continue
    partner[b] = m
    for c in m:
        anti_cnt += 1
        if not (c[0] == 1 - b[0] and c[1:4] == b[1:4] and (c[4] ^ c[5]) == (b[4] ^ b[5])):
            anti_ok = False
# classes of the 32 unitary classes under the pairing
uc = {b: I[b] for b in B}
parent = {k: k for k in classes}


def find(k):
    while parent[k] != k:
        k = parent[k]
    return k


for b, ms in partner.items():
    for c in ms:
        parent[find(uc[b])] = find(uc[c])
n_anti = len({find(k) for k in classes})
sep = len({k[1:] for k in classes}) == n_anti
sq5 = any((x * x - (5 - 1)) % 5 == 0 for x in range(5))
sq3 = any((x * x - (3 - 1)) % 3 == 0 for x in range(3))
check(anti_ok and n_anti == 16 and sep and sq5 and not sq3, "antiunitary: ok %s classes %d separated %s" % (anti_ok, n_anti, sep))

print("DECISIVE: merges O(..,0,1) = O(..,1,0) and U_merge O(..,0,0) U_merge^dag = O(..,1,1): residual < 1e-11 on all 16 (b1..b4); exact exponent identities %s; identical tuples among 64: %d" % (exact_ok, n_identical))
print("DECISIVE: traces T1..T5 equal the card's closed values for all 64 b (error < 1e-9): %s; bit classes %d, fibres %s, R = I_5 %s, F_2 rank %d, det %d; classes are the merge pairs %s" % (closed_err < 1e-9, n_bits, fibres, bool((R == np.eye(5, dtype=int)).all()), rkR, detR, pairs_ok))
print("DECISIVE: traces invariant under 4 non-factorised Cayley unitaries: drift < 1e-9 %s" % (drift < 1e-9))
print("DECISIVE: antiunitary U_merge o K maps every O(b) to O(b') with b1' = 1 - b1 and (b2, b3, b4, b5 xor b6) fixed: %s; antiunitary classes %d, separated by (I2..I5) %s; -1 square mod 5 %s, mod 3 %s" % (anti_ok, n_anti, sep, sq5, sq3))
if fails:
    print("FAILED: " + "; ".join(fails))
    sys.exit(1)
print("all checks hold")
