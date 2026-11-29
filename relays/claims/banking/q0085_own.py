#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0085: an own recomputation from the card's definitions, sharing nothing with the
producer's code.
  Q the two forms of discriminant -15: (1/2) e^T G e; 2 u^2 = 4 mod 15 and mod 23; reduced-form counts; u^2 = 1 mod 15;
    M_{p_2}^T G M_{p_2} = 2 G', M_{p_2}^-1 e* = e'*.
  T the 3 x 5 CRT theta matrices at tau(p_2) (mpmath, 50 digits): ranks for L_15 and L'_15; E_{p_2}, O_{p_2}.
  P the homogeneous pair: [P_flip, H_k] and |det_CP| at 50 digits.
  J the Jacobi-Heisenberg pair: det_CP, J (ascending eigenbases); the reflection; J(p_2) + J(bar p_2); ten Haar
    U(3) x U(5)^2 scramblings.
  E Cl(16): the so(13), so(3), (13, 3) Casimirs on S_16^+; the roots of E_8; the spinor-adjoint triples.
    python3 relays/claims/banking/q0085_own.py                 the decisive run
    python3 relays/claims/banking/q0085_own.py --plant-noconj  the failing control: Z_3 kept (not conjugated) at
                                                               tau(bar p_2), which must break the torsor flip
Exit 0 when every recomputed value comes out as the card states; 1 otherwise."""
import sys
import re as _re
_print = print
def _stable(s):
    """decisive lines free of machine noise: a number at or below 1e-9 in scientific notation prints as ~0, and a decimal
    with nine or more places as nine significant digits (M71 point 4)"""
    s = _re.sub(r"(?<![<>=] )-?\d+(?:\.\d+)?e([-+])(\d+)",
                lambda m: "~0" if float(m.group(0)) == 0 or (m.group(1) == "-" and int(m.group(2)) >= 9) else m.group(0), s)
    return _re.sub(r"-?\d+\.\d{9,}", lambda m: "%.9g" % float(m.group(0)), s)
def print(*a, **k):
    if a and isinstance(a[0], str) and a[0].startswith("DECISIVE:"):
        a = (_stable(a[0]),) + a[1:]
    _print(*a, **k)
from fractions import Fraction
from itertools import product
import numpy as np
import mpmath as mp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-noconj"]):
    print("usage: no argument, or --plant-noconj"); sys.exit(2)
PLANT = ARGS == ["--plant-noconj"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False
mp.mp.dps = 50

# Q
G = [[2, 1], [1, 8]]; Gp = [[4, 1], [1, 4]]
e = [Fraction(8, 15), Fraction(-1, 15)]; ep = [Fraction(4, 15), Fraction(-1, 15)]
qf = lambda M, v: Fraction(1, 2) * sum(v[i] * M[i][j] * v[j] for i in range(2) for j in range(2))
iso15 = [u for u in range(15) if u % 3 and u % 5 and (2 * u * u - 4) % 15 == 0]
iso23 = [u for u in range(1, 23) if (2 * u * u - 4) % 23 == 0]
def hcount(D):
    c = 0
    for a in range(1, D + 1):
        for b in range(-a + 1, a + 1):
            if (b * b + D) % (4 * a):
                continue
            cc = (b * b + D) // (4 * a)
            if cc < a or (cc == a and b < 0):
                continue
            c += 1
    return c
hs = [hcount(D) for D in (3, 7, 11, 19, 15, 23)]
klein = [u for u in range(15) if (u * u) % 15 == 1]
Mp2 = [[2, 0], [0, 1]]
MtGM = [[sum(Mp2[k][i] * G[k][l] * Mp2[l][j] for k in range(2) for l in range(2)) for j in range(2)] for i in range(2)]
Minv_e = [e[0] / 2, e[1]]
show("Q (1/2) e*^T G e*, (1/2) e'*^T G' e'*; 2 u^2 = 4 mod 15 (units), mod 23; reduced forms for D = 3, 7, 11, 19, 15, 23; "
     "u^2 = 1 mod 15; M_{p_2}^T G M_{p_2} = 2 G'; M_{p_2}^-1 e* = e'*",
     (str(qf(G, e)), str(qf(Gp, ep)), iso15, iso23, hs, klein, MtGM == [[2 * x for x in r] for r in Gp], Minv_e == ep),
     qf(G, e) == Fraction(4, 15) and qf(Gp, ep) == Fraction(2, 15) and iso15 == [] and iso23 == [5, 18] and
     hs == [1, 1, 1, 1, 2, 3] and klein == [1, 4, 11, 14] and MtGM == [[2 * x for x in r] for r in Gp] and Minv_e == ep)

# T
TAU = (1 + 1j * mp.sqrt(15)) / 4
TAUB = (-1 + 1j * mp.sqrt(15)) / 4
def Mser(tau, G0, s, estar, R=14):
    out = mp.matrix(3, 5)
    for a in range(3):
        for b in range(5):
            sh = ((10 * a + 6 * b) % 15)
            fr = lambda q: mp.mpf(Fraction(q).numerator) / Fraction(q).denominator
            v0 = [fr(s[0]) + sh * fr(estar[0]), fr(s[1]) + sh * fr(estar[1])]
            tot = 0
            for m in range(-R, R + 1):
                for n in range(-R, R + 1):
                    v = (m + v0[0], n + v0[1])
                    Q = (G0[0][0] * v[0] ** 2 + 2 * G0[0][1] * v[0] * v[1] + G0[1][1] * v[1] ** 2) / 2
                    tot += mp.exp(2j * mp.pi * tau * Q)
            out[a, b] = tot
    return out
def rank(M, tol=mp.mpf(10) ** -30):
    sv = mp.svd_c(M, compute_uv=False)
    return sum(1 for x in sv if abs(x) > tol * max(abs(y) for y in sv))
r_read = [rank(Mser(TAU, G, (0, 0), e)), rank(Mser(TAU, Gp, (0, 0), ep))]
r_lit = [rank(Mser(TAU, G, (0, 0), ep)), rank(Mser(TAU, Gp, (0, 0), ep))]
G2p = [[2 * x for x in r] for r in Gp]
E_ = Mser(TAU, G2p, (0, 0), ep); O_ = Mser(TAU, G2p, (Fraction(1, 2), 0), ep)
show("T ranks of the 3 x 5 theta matrices at tau(p_2) for (L_15, L'_15), each with its own dual generator; with e'* for both "
     "(the card's literal series); ranks of E_{p_2}, O_{p_2}", (r_read, r_lit, rank(E_), rank(O_)), r_read == [3, 2])

# P
def weil(N):
    z = mp.exp(2j * mp.pi / N); h = (N + 1) // 2
    GN = sum(z ** (a * a) for a in range(N))
    L = mp.diag([z ** (-h * a * a) for a in range(N)])
    Si = mp.matrix(N, N)
    for a in range(N):
        for c in range(N):
            Si[a, c] = z ** (a * c) / GN
    R = Si * L.H * Si.H
    return L, Si, R
L3, Si3, R3 = weil(3); L5, Si5, R5 = weil(5)
C3 = Si3 * Si3 * R3.H * L3
X3 = mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
z3 = mp.exp(2j * mp.pi / 3)
Z3 = mp.diag([1, z3, z3 ** 2])
X5 = mp.matrix(5, 5)
for a in range(5):
    X5[a, (a - 1) % 5] = 1
Pf = mp.matrix([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
def detcp(Y1, Y2):
    H1, H2 = Y1 * Y1.H, Y2 * Y2.H
    return mp.det(-1j * (H1 * H2 - H2 * H1)), H1, H2
Y1h = E_ + C3 * O_
Y2h = E_ - C3.H * O_ * (L5 * R5)
dh, H1h, H2h = detcp(Y1h, Y2h)
pcomm = max(mp.mnorm(Pf * H - H * Pf, 1) for H in (H1h, H2h))
show("P the homogeneous pair: max ||[P_flip, H_k]||; |det_CP| (50 digits)", (mp.nstr(pcomm, 3), mp.nstr(abs(dh), 3)),
     pcomm < mp.mpf(10) ** -40 and abs(dh) < mp.mpf(10) ** -28)

# J
def npm(M):
    return np.array([[complex(M[i, j]) for j in range(M.cols)] for i in range(M.rows)])
def Jinv(Y1, Y2):
    H1, H2 = Y1 @ Y1.conj().T, Y2 @ Y2.conj().T
    d = np.linalg.det(-1j * (H1 @ H2 - H2 @ H1))
    _, U1 = np.linalg.eigh(H1); _, U2 = np.linalg.eigh(H2)
    V = U1.conj().T @ U2
    return d, float(np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0])))
E, O = npm(E_), npm(O_)
x3, zz3, x5 = npm(X3), npm(Z3), npm(X5)
def pairJ(E, O, x3, zz3, x5):
    return E + x3 @ O, E + (zz3 @ x3.T) @ O @ x5
d1, J1 = Jinv(*pairJ(E, O, x3, zz3, x5))
dr, Jr = Jinv(*pairJ(E, O, x3.T, np.conj(zz3), x5.T))
Eb, Ob = npm(Mser(TAUB, G2p, (0, 0), ep)), npm(Mser(TAUB, G2p, (Fraction(1, 2), 0), ep))
db, Jb = Jinv(*pairJ(Eb, Ob, x3, (zz3 if PLANT else np.conj(zz3)), x5))
rng = np.random.default_rng(85)
def haar(n):
    q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    return q * (np.diag(r) / np.abs(np.diag(r)))
drift = 0.0
for _ in range(10):
    U, V1, V2 = haar(3), haar(5), haar(5)
    Y1, Y2 = pairJ(E, O, x3, zz3, x5)
    dd, JJ = Jinv(U @ Y1 @ V1, U @ Y2 @ V2)
    drift = max(drift, abs(dd - d1), abs(JJ - J1))
show("J the Jacobi-Heisenberg pair at tau(p_2): det_CP, J; under the reflection; at tau(bar p_2) with conj Z_3: det_CP, J, and "
     "J(p_2) + J(bar p_2); the Haar drift over 10 scramblings",
     ("%.9f%+.1ei" % (d1.real, d1.imag), "%.9f" % J1, "%.9f" % dr.real, "%.9f" % Jr, "%.9f" % db.real, "%.9f" % Jb,
      "%.1e" % (J1 + Jb), "%.1e" % drift),
     abs(d1.real + 0.006211197) < 5e-10 and abs(J1 - 0.002428374) < 5e-10 and abs(J1 + Jb) < 1e-12 and drift < 1e-13)

# E
s1 = np.array([[0, 1], [1, 0]], dtype=complex); s2 = np.array([[0, -1j], [1j, 0]]); s3 = np.diag([1, -1]).astype(complex)
I2 = np.eye(2)
def kron(*ms):
    out = np.array([[1]], dtype=complex)
    for m_ in ms:
        out = np.kron(out, m_)
    return out
gam = []
for k in range(8):
    pre = [s3] * k; post = [I2] * (7 - k)
    gam.append(kron(*pre, s1, *post)); gam.append(kron(*pre, s2, *post))
chir = kron(*([s3] * 8))
Pp = (np.eye(256) + chir) / 2
B = np.linalg.svd(Pp)[0][:, :128]
def casimir(idx_pairs):
    Cm = np.zeros((256, 256), dtype=complex)
    for I, Jx in idx_pairs:
        Sg = 0.5 * gam[I] @ gam[Jx]
        Cm -= Sg @ Sg
    return B.conj().T @ Cm @ B
A13 = [(I, Jx) for I in range(13) for Jx in range(I + 1, 13)]
A3 = [(I, Jx) for I in range(13, 16) for Jx in range(I + 1, 16)]
Amix = [(I, Jx) for I in range(13) for Jx in range(13, 16)]
cas = []
for pairs in (A13, A3, Amix):
    Cm = casimir(pairs)
    cas.append((len(pairs), "%.12f" % Cm[0, 0].real, float(np.abs(Cm - Cm[0, 0] * np.eye(128)).max())))
roots_d8 = 4 * 28
spin = [s for s in product((0.5, -0.5), repeat=8) if sum(1 for c in s if c < 0) % 2 == 0]
d8 = set()
for i in range(8):
    for j in range(i + 1, 8):
        for a_, b_ in product((1, -1), repeat=2):
            v = [0] * 8; v[i] = a_; v[j] = b_; d8.add(tuple(v))
triples = sum(1 for s in spin for t in spin if tuple(int(round(x + y)) for x, y in zip(s, t)) in d8 and
              all(abs((x + y) - round(x + y)) < 1e-12 for x, y in zip(s, t)))
show("E so(13), so(3), (13, 3) on S_16^+: (generators, Casimir, its deviation from scalar); |D_8 roots|, |S_16^+|, total; "
     "triples (s_1, s_2) with s_1 + s_2 a D_8 root", (cas, len(d8), len(spin), len(d8) + len(spin), triples),
     [c[0] for c in cas] == [78, 3, 39] and all(c[2] < 1e-12 for c in cas) and
     [float(c[1]) for c in cas] == [78 / 4, 3 / 4, 39 / 4] and len(d8) == 112 and len(spin) == 128 and triples == 3584)
sys.exit(0 if ok else 1)
