#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0148, recomputed from the card's own definitions. Standard library, numpy and sympy.

    python3 relays/claims/banking/code/sm2_Q0148_switches.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0148_switches.py --control  # U_merge taken as the identity: the 64-to-32 merge of (0,0) with (1,1) fails, exit 1

  * Exactly (sympy, over exact roots of unity), on the C^5 factor that alone carries b_5 and b_6:
    - (U_T5, U_S5) at (b_5, b_6) = (0, 1) equals that at (1, 0);
    - P_x2 (U_T5, U_S5)(0, 0) P_x2^dag = (U_T5, U_S5)(1, 1), so the same holds for U_M and every operator built from
      them;
    - with U_merge = I_3 (x) P_x2 (x) I_10, the tuple identities follow, and they are also checked numerically on the
      full 150x150 tuple.
  * All 64 states (numpy):
    - T_1..T_5, against the card's values;
    - the invariant vector depending only on (b_1, b_2, b_3, b_4, b_5 xor b_6);
    - 32 distinct binary vectors I;
    - the unit-flip matrix R and its F_2 rank.
  * 24 Cayley unitaries (I - iK)(I + iK)^-1, with K Hermitian from a seeded generator: the drift of T_1..T_5 under
    joint conjugation.
  * The antiunitary A = U_merge o K: for every b, U_merge conj(O(b)) U_merge^dag = O(b'), with b'_1 = 1 - b_1,
    b'_2..b'_4 = b_2..b_4, and b'_5 xor b'_6 = b_5 xor b_6 (b' found among the 64). The real invariants T_2..T_5
    separate 16 classes, and T_1 changes sign under A.
"""
import sys, itertools, random
import numpy as np
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
P5 = np.zeros((5, 5)); [P5.__setitem__((j, (2 * j) % 5), 1) for j in range(5)]
if CONTROL: P5 = np.eye(5)
def parts(b, mod=np):
    b1, b2, b3, b4, b5, b6 = b
    E = (lambda x: mod.exp(2 * mod.pi * 1j * x)) if mod is np else (lambda x: sp.exp(2 * sp.pi * sp.I * x))
    r3 = 1 if b1 == 0 else 2; w3 = lambda e: E(sp.Rational(e, 3) if mod is sp else e / 3)
    r5 = 1 if b6 == 0 else 2; zk = 1 if b5 == 0 else 2
    z = lambda e: E(sp.Rational(zk * e, 5) if mod is sp else zk * e / 5)
    if mod is sp:
        T3 = sp.diag(*[w3(r3 * j * j) for j in range(3)]); G3 = sum(w3(r3 * m * m) for m in range(3))
        S3 = sp.Matrix(3, 3, lambda j, k: w3(-2 * r3 * j * k) / G3)
        T5 = sp.diag(*[z(r5 * j * j) for j in range(5)]); G5 = sum(z(r5 * m * m) for m in range(5))
        S5 = sp.Matrix(5, 5, lambda j, k: z(-2 * r5 * j * k) / G5)
        return T3, S3, T5, S5
    T3 = np.diag([w3(r3 * j * j) for j in range(3)]); G3 = sum(w3(r3 * m * m) for m in range(3))
    S3 = np.array([[w3(-2 * r3 * j * k) / G3 for k in range(3)] for j in range(3)])
    T5 = np.diag([z(r5 * j * j) for j in range(5)]); G5 = sum(z(r5 * m * m) for m in range(5))
    S5 = np.array([[z(-2 * r5 * j * k) / G5 for k in range(5)] for j in range(5)])
    return T3, S3, T5, S5
def O(b):
    T3, S3, T5, S5 = parts(b)
    I10 = np.eye(10)
    UT = np.kron(np.kron(T3, T5), I10); US = np.kron(np.kron(S3, S5), I10)
    UM = UT @ US.conj().T @ UT
    D = UM if b[1] == 0 else UM.conj().T
    Pi = np.kron(np.eye(15), (np.eye(10) + (-1) ** b[2] * np.kron(np.diag([-1, -1, -1, 1, 1]), np.eye(2))) / 2)
    W = np.eye(150) + (-1) ** (1 - b[3]) * (UM + UM.conj().T) / 2
    return [UT, US, D, Pi, W]
Um = np.kron(np.kron(np.eye(3), P5), np.eye(10))
def conj_by(U, ops): return [U @ X @ U.conj().T for X in ops]
def dist(A, B): return max(np.abs(x - y).max() for x, y in zip(A, B))
# exact merge on the C^5 factor
def ex5(b5, b6):
    _, _, T5, S5 = parts((0, 0, 0, 0, b5, b6), sp); return T5, S5
Pex = sp.Matrix(5, 5, lambda j, k: 1 if k == (2 * j) % 5 else 0)
if CONTROL: Pex = sp.eye(5)
z01, z10, z00, z11 = ex5(0, 1), ex5(1, 0), ex5(0, 0), ex5(1, 1)
zero = lambda M: all(sp.simplify(sp.expand_complex(e)) == 0 for e in M)
ok["exact merge"] = (zero(z01[0] - z10[0]) and zero(z01[1] - z10[1]) and zero(Pex * z00[0] * Pex.T - z11[0])
                     and zero(Pex * z00[1] * Pex.T - z11[1]))
states = list(itertools.product((0, 1), repeat=6))
OPS = {b: O(b) for b in states}
num_merge = max(max(dist(OPS[b[:4] + (0, 1)], OPS[b[:4] + (1, 0)]), dist(conj_by(Um, OPS[b[:4] + (0, 0)]), OPS[b[:4] + (1, 1)])) for b in states)
ok["numeric merge"] = num_merge < 1e-10
def T(ops):
    UT, US, D, Pi, W = ops
    return [np.trace(np.linalg.matrix_power(UT, 5)).imag, np.trace(D.conj().T @ UT @ US.conj().T @ UT).real,
            np.trace(Pi).real, np.trace(W).real, np.trace(np.linalg.matrix_power(UT, 3)).real]
s3, s5 = np.sqrt(3), np.sqrt(5)
want = lambda b: [-50 * s3 if b[0] == 0 else 50 * s3, 150 if b[1] == 0 else 0, 60 if b[2] == 0 else 90, 160 if b[3] == 0 else 140,
                  -30 * s5 if (b[4] ^ b[5]) == 0 else 30 * s5]
TV = {b: T(OPS[b]) for b in states}
ok["trace values"] = max(abs(x - y) for b in states for x, y in zip(TV[b], want(b))) < 1e-9
Ivec = lambda t: (int(t[0] >= 0), int(t[1] <= 75), int(t[2] >= 75), int(t[3] <= 150), int(t[4] >= 0))
cls = {}
for b in states: cls.setdefault(Ivec(TV[b]), set()).add(b[:4] + (b[4] ^ b[5],))
ok["32 classes"] = len(cls) == 32 and all(len(v) == 1 for v in cls.values())
z = (0,) * 6
R = [[int(Ivec(TV[tuple(1 if i == a else 0 for i in range(6))])[c] != Ivec(TV[z])[c]) for c in range(5)] for a in range(5)]
Rm = sp.Matrix(R)
ok["R"] = R == [[int(i == j) for j in range(5)] for i in range(5)] and Rm.det() == 1
rng = random.Random(20261222)
drift = 0.0
for t in range(24):
    A = np.array([[complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(150)] for _ in range(150)])
    K = (A + A.conj().T) / 2
    U = (np.eye(150) - 1j * K) @ np.linalg.inv(np.eye(150) + 1j * K)
    for b in states[::7] + [states[-1]]:
        drift = max(drift, max(abs(x - y) for x, y in zip(T(conj_by(U, OPS[b])), TV[b])))
ok["Cayley"] = drift < 1e-9
anti = True; images = {}
for b in states:
    img = conj_by(Um, [X.conj() for X in OPS[b]])
    hits = [c for c in states if dist(img, OPS[c]) < 1e-10]
    good = bool(hits) and all(c[0] == 1 - b[0] and c[1:4] == b[1:4] and (c[4] ^ c[5]) == (b[4] ^ b[5]) for c in hits)
    anti &= good; images[b] = hits
ok["antiunitary"] = anti
cls16 = {tuple(Ivec(TV[b])[1:]) for b in states}
ok["16 classes"] = len(cls16) == 16 and all(np.sign(T([X.conj() for X in OPS[b]])[0]) == -np.sign(TV[b][0]) for b in states)
print("exact merges on the C^5 factor: %s; full-tuple merge residual < 1e-10: %s" % (ok["exact merge"], ok["numeric merge"]))
print("T_1..T_5 match the card's values on all 64 states: %s; distinct I-vectors %d, each one class of (b1, b2, b3, b4, b5 xor b6): %s; R = I_5, det 1: %s; Cayley drift below 1e-9: %s"
      % (ok["trace values"], len(cls), ok["32 classes"], ok["R"], ok["Cayley"]))
print("U_merge conj(O(b)) U_merge^dag = O(b') with b_1 flipped and (b2, b3, b4, b5 xor b6) kept, on all 64: %s; classes of the real invariants %d" % (ok["antiunitary"], len(cls16)))
print("DECISIVE: O(...,0,1) = O(...,1,0) and U_merge O(...,0,0) U_merge^dag = O(...,1,1) hold exactly on the C^5 factor and on the 150-dimensional tuple: %s"
      % (ok["exact merge"] and ok["numeric merge"]))
print("DECISIVE: the five traces take the card's values on all 64 states, their binary readings separate exactly 32 classes, R = I_5 (F_2 rank 5),"
      " and 24 Cayley conjugations leave them fixed: %s" % (ok["trace values"] and ok["32 classes"] and ok["R"] and ok["Cayley"]))
print("DECISIVE: U_merge o K flips b_1 and keeps (b_2, b_3, b_4, b_5 xor b_6), and the real invariants separate 16 classes: %s" % (ok["antiunitary"] and ok["16 classes"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
