"""The decisive script of main's card on the hand as one relation in every naming, replacing Q0072 (P-882, the listening
line; data-free; 2026-11-29). Q0072 misnamed RL as the square of B1607's mirror rule and read its result as a bit fixed by
the tick's direction; this card decides the namings themselves.

The two-counts register Weil(N, r) at odd N: on C^N, with z = exp(2 pi i / N), h = (N + 1) / 2 and G = sum_b z^(-r h b^2),
rho(L) = diag(z^(r h j^2)), rho(S) = [z^(r a c)]_{a,c} / G, rho(R) = rho(S) rho(L)^dag rho(S)^dag, C3 = rho(S)^dag rho(L)^dag
(of order 3). With w = exp(2 pi i / 3), Pi_q = (1 + w^-q C3 + w^-2q C3^2) / 3 projects on charge q, d_q = tr Pi_q, and the
index is X = d_1 - d_2. The principle's double tick is sigma^2 = LR (B1607); its phase on the charged states is
Y(T) = Im tr(T (Pi_1 + Pi_2)), for T = rho(L) rho(R) (forward), rho(L R)^-1 (the tick reversed) and rho(R) rho(L) (the
mirror rule's double tick, B1607). r -> -r is the complex-conjugate register: i named -i.

The charge rotation K is C3 or its inverse; X is read with K (the charges are K's eigenvalues w^q).

Decided:
  - In SL(2, Z), level-free: L = [[1, 1], [0, 1]], R = [[1, 0], [1, 1]], C = S^-1 L^-1 = [[0, -1], [1, -1]] (C3's matrix).
    For each double tick T in {LR, (LR)^-1, RL} exactly one of T C and T C^-1 is a rotation of order 3 (trace -1); it turns
    in the sense of the charge rotation it contains (its lower-left entry has that rotation's sign), and the other product is
    parabolic (trace -2). The tick picks the charge rotation: LR picks C; (LR)^-1 and RL pick C^-1.
  - On the register, at every level divisible by 3 run: |X| = 2, X flips with r; X * Y(T), read with charge rotation K, is
    (within 1e-9, and printed as an integer in units of 2/sqrt(3)) -2/sqrt(3) when K is the one T picks and +2/sqrt(3) when it is not, at r = 1 and r = -1 alike. The product does not depend
    on how i is named; it depends only on whether the charge rotation is the one the tick picks. With the record's C and the
    forward tick LR it is -2/sqrt(3).
  - At every level prime to 3 run: X = 0 and Y(T) = 0.
  - The mechanism, at r = 1: tr rho(LR) = 1, tr rho(LR C3) = i sqrt(3) when 3 | N (LR C3 is the order-3 rotation), and
    tr rho(LR C3^2) is real (LR C3^2 is parabolic); so Y(forward) = -Im tr(rho(LR) Pi_0) = -1/sqrt(3).

Decided besides, the namings (in GL(2, Z) and on the register):
  - B1607's mirror rule a -> ba is P o R, with the matrix of the rule a -> ab (L o P): its square is LR itself.
  - The swap P (the letters a and b renamed) carries LR to RL and C to C^-1.
  - g = [[-1, -1], [2, 1]] in SL(2, Z), of order 4, carries LR to (LR)^-1 and C to a rotation of order 3 of C's own sense
    outside {C, C^-1}; on the register, the reversed tick read with that rotation gives -2/sqrt(3) again: reversing the double
    tick is a renaming, and the relation goes with it.
  - The single tick sigma = L o P has trace 1 and its inverse trace -1, so they are not conjugate in GL(2, Z): the one
    direction intrinsic here, which the double tick (conjugate to its inverse) does not see.

    python3 relays/claims/main_frontier/hand_one_relation.py            (the claim; exit 0)
    python3 relays/claims/main_frontier/hand_one_relation.py --control  (the arrowless tick rho(LR) + rho(LR)^-1 in place of the
                                                                       forward one: Y = 0 at every level, the product is 0
                                                                       and the claim fails; exit 1)"""
import cmath
import math
import sys

import numpy as np

CONTROL = "--control" in sys.argv
W3 = cmath.exp(2j * math.pi / 3)
TOL = 1e-9
TARGET = 2 / math.sqrt(3)
DIVISIBLE = (9, 15, 21, 27, 33, 45, 63, 81, 99, 135, 189, 243)
PRIME_TO_3 = (7, 11, 13, 17, 19, 23, 25, 29, 31, 43)


def _int(x):
    """the nearest integer, as an int (so that no signed zero of a round-off reaches a decisive line)"""
    return int(round(x)) + 0


def dag(M):
    return M.conj().T


def register(N, r):
    h = (N + 1) // 2
    z = cmath.exp(2j * math.pi / N)
    rL = np.diag([z ** ((r * h * j * j) % N) for j in range(N)])
    G = sum(z ** ((-r * h * b * b) % N) for b in range(N))
    rS = np.array([[z ** ((r * a * c) % N) for c in range(N)] for a in range(N)]) / G
    rR = rS @ dag(rL) @ dag(rS)
    rC3 = dag(rS) @ dag(rL)
    I = np.eye(N)
    P = [(I + W3 ** (-q) * rC3 + W3 ** (-2 * q) * rC3 @ rC3) / 3 for q in range(3)]
    ok = np.allclose(rS @ dag(rS), I) and np.allclose(np.linalg.matrix_power(rC3, 3), I)
    return rL, rR, rC3, P, ok


def reading(N, r, inverse=False):
    rL, rR, rC3, P, ok = register(N, r)
    if inverse:                                  # the charge rotation K = C3^-1: its sectors, read with its eigenvalues
        K = dag(rC3)
        I = np.eye(N)
        P = [(I + W3 ** (-q) * K + W3 ** (-2 * q) * K @ K) / 3 for q in range(3)]
    d = [int(round(np.trace(p).real)) for p in P]
    X = d[1] - d[2]
    fwd = rL @ rR
    ticks = {"forward": fwd, "reversed": np.linalg.inv(fwd), "mirror": rR @ rL}
    if CONTROL:
        ticks["forward"] = fwd + np.linalg.inv(fwd)
    chg = P[1] + P[2]
    Y = {k: float(np.trace(T @ chg).imag) for k, T in ticks.items()}
    traces = [complex(np.trace(fwd @ np.linalg.matrix_power(rC3, m))) for m in range(3)]
    return ok, d, X, Y, traces


TICKS = ("LR", "(LR)^-1", "RL")
KEY = {"LR": "forward", "(LR)^-1": "reversed", "RL": "mirror"}


def sl2():
    L = np.array([[1, 1], [0, 1]])
    R = np.array([[1, 0], [1, 1]])
    C = np.array([[0, -1], [1, -1]])
    Ci = np.array([[-1, 1], [-1, 0]])
    LR = L @ R
    LRi = np.array([[LR[1, 1], -LR[0, 1]], [-LR[1, 0], LR[0, 0]]])
    return {"LR": LR, "(LR)^-1": LRi, "RL": R @ L}, {"C": C, "C^-1": Ci}


bad = []
ticks, charges = sl2()
picks = {}
for t, T in ticks.items():
    rot = []
    for k, K in charges.items():
        g = T @ K
        tr, c = int(np.trace(g)), int(g[1, 0])
        same = tr == -1 and (c > 0) == (K[1, 0] > 0)
        print("DECISIVE: SL(2, Z): %s %s = %s, trace %+d, lower-left %+d: %s" % (
            t, k, g.tolist(), tr, c, "a rotation of order 3 turning with %s" % k if same else
            ("a rotation turning against %s" % k if tr == -1 else "parabolic" if tr == -2 else "other")))
        if same:
            rot.append(k)
        elif tr not in (-1, -2):
            bad.append("%s %s has trace %d" % (t, k, tr))
    if len(rot) != 1:
        bad.append("the tick %s picks %d charge rotations" % (t, len(rot)))
    picks[t] = rot[0] if rot else None
if picks != {"LR": "C", "(LR)^-1": "C^-1", "RL": "C^-1"}:
    bad.append("the picks are %s" % picks)

for N in DIVISIBLE + PRIME_TO_3:
    rows = {(r, inv): reading(N, r, inv) for r in (1, -1) for inv in (False, True)}
    if not all(v[0] for v in rows.values()):
        bad.append("N = %d: the register is not unitary or C3 is not of order 3" % N)
    (_, d1, X1, Y1, tr1), (_, d2, X2, Y2, _) = rows[(1, False)], rows[(-1, False)]
    if N % 3 == 0:
        units = {}
        for (r, inv), (_, d, X, Y, _) in rows.items():
            for t in TICKS:
                units[(t, "C^-1" if inv else "C", r)] = _int(X * Y[KEY[t]] / TARGET)
        print("DECISIVE: N = %d: dims (H_0, H_1, H_2) with C at r = 1 %s, at r = -1 %s; index X = %+d, %+d" % (
            N, tuple(d1), tuple(d2), X1, X2))
        print("DECISIVE: N = %d: X * Y in units of 2/sqrt(3), (tick, charge rotation): %s" % (N, "; ".join(
            "%s with %s %+d, %+d" % (t, k, units[(t, k, 1)], units[(t, k, -1)]) for t in TICKS for k in ("C", "C^-1"))))
        print("INFO: N = %d: X * Y forward with C %.9f, %.9f" % (N, X1 * Y1["forward"], X2 * Y2["forward"]))
        if abs(X1) != 2 or X2 != -X1:
            bad.append("N = %d: the index is not +-2 flipping with r" % N)
        # ADDED 2026-11-29 (Review 90, reader C): the product itself, not only its nearest integer, within 1e-9 of -+2/sqrt(3)
        for (r, inv), (_, d, X, Y, _) in rows.items():
            for t in TICKS:
                want = -TARGET if picks.get(t) == ("C^-1" if inv else "C") else TARGET
                if abs(X * Y[KEY[t]] - want) > TOL:
                    bad.append("N = %d: %s with %s at r = %d: X * Y = %.12f is not within 1e-9 of %.12f" % (
                        N, t, "C^-1" if inv else "C", r, X * Y[KEY[t]], want))
        for (t, k, r), u in units.items():
            want = -1 if picks.get(t) == k else +1
            if u != want:
                bad.append("N = %d: %s with %s at r = %d gives %+d, not %+d" % (N, t, k, r, u, want))
        t0, t1, t2 = tr1
        print("DECISIVE: N = %d, r = 1: tr rho(LR) = %+d; tr rho(LR C3) = %+d i sqrt(3); tr rho(LR C3^2) = %+d" % (
            N, _int(t0.real), _int(t1.imag / math.sqrt(3)), _int(t2.real)))
        print("INFO: N = %d, r = 1: the three traces %s" % (N, ", ".join("%.9f%+.9fi" % (t.real, t.imag) for t in tr1)))
        if abs(t0 - 1) > TOL or abs(t1 - 1j * math.sqrt(3)) > TOL or abs(t2.imag) > TOL:
            bad.append("N = %d: the traces are not 1, i sqrt(3) and a real number" % N)
    else:
        zero = all(v[2] == 0 and all(abs(y) < TOL for y in v[3].values()) for v in rows.values())
        print("DECISIVE: N = %d: dims with C at r = 1 %s; index and every tick's phase zero: %s" % (N, tuple(d1), zero))
        if not zero:
            bad.append("N = %d: prime to 3, yet an index or a phase is not zero" % N)
# ADDED 2026-11-29 (the card replacing Q0072): the namings themselves
L2 = np.array([[1, 1], [0, 1]]); R2 = np.array([[1, 0], [1, 1]]); P2 = np.array([[0, 1], [1, 0]])
C2 = np.array([[0, -1], [1, -1]]); Ci2 = np.array([[-1, 1], [-1, 0]])
G2 = np.array([[-1, -1], [2, 1]]); Gi2 = np.array([[1, 1], [-2, -1]])
G_WORD = ("Li", "R", "R")                                   # g = L^-1 R R, as matrices (checked below)
sig, mu = L2 @ P2, P2 @ R2
LR2, RL2 = L2 @ R2, R2 @ L2
LRi2 = np.array([[1, -1], [-1, 2]])
gCg = G2 @ C2 @ Gi2
facts = [
    ("the mirror rule P o R has the rule's matrix L o P", (mu == sig).all()),
    ("the mirror rule's square is LR", (mu @ mu == LR2).all()),
    ("the swap P carries LR to RL", (P2 @ LR2 @ P2 == RL2).all()),
    ("the swap P carries C to C^-1", (P2 @ C2 @ P2 == Ci2).all()),
    ("g is in SL(2, Z) and of order 4", round(np.linalg.det(G2)) == 1 and (G2 @ G2 == -np.eye(2, dtype=int)).all()),
    ("g carries LR to (LR)^-1", (G2 @ LR2 @ Gi2 == LRi2).all()),
    ("g C g^-1 is a rotation of order 3 of C's sense outside {C, C^-1}",
     int(np.trace(gCg)) == -1 and gCg[1, 0] > 0 and not (gCg == C2).all() and not (gCg == Ci2).all()),
    ("the rule has trace 1 and its inverse trace -1", int(np.trace(sig)) == 1 and int(np.trace(np.round(np.linalg.inv(sig)).astype(int))) == -1),
]
for name, ok in facts:
    print("DECISIVE: GL(2, Z): %s: %s" % (name, bool(ok)))
    if not ok:
        bad.append("GL(2, Z): not so: " + name)


for N in (9, 27, 81):
    for r in (1, -1):
        rL, rR, rC3, P, ok = register(N, r)
        rLi, rRi = dag(rL), dag(rR)
        # g = L^-1 R R as matrices, built from the register's letters the same way
        word = {"L": L2, "R": R2, "Li": np.array([[1, -1], [0, 1]]), "Ri": np.array([[1, 0], [-1, 1]])}
        ops = {"L": rL, "R": rR, "Li": rLi, "Ri": rRi}
        seq = G_WORD
        Mg = np.eye(2, dtype=int)
        Ug = np.eye(N, dtype=complex)
        for k in seq:
            Mg = Mg @ word[k]
            Ug = Ug @ ops[k]
        sign = 1 if (Mg == G2).all() else (-1 if (Mg == -G2).all() else 0)
        if sign == 0:
            bad.append("the word for g is not +-g")
            continue
        K = Ug @ rC3 @ dag(Ug)                                   # the charge rotation renamed by g
        I = np.eye(N)
        PK = [(I + W3 ** (-q) * K + W3 ** (-2 * q) * K @ K) / 3 for q in range(3)]
        dK = [int(round(np.trace(p).real)) for p in PK]
        XK = dK[1] - dK[2]
        Trev = np.linalg.inv(rL @ rR)
        YK = float(np.trace(Trev @ (PK[1] + PK[2])).imag)
        prod = XK * YK
        print("DECISIVE: N = %d, r = %+d: the reversed tick read with g C g^-1: index %+d, X * Y in units of 2/sqrt(3) %+d" % (
            N, r, XK, _int(prod / TARGET)))
        if abs(prod + TARGET) > TOL:
            bad.append("N = %d, r = %d: the reversed tick read with g C g^-1 gives %.12f, not -2/sqrt(3)" % (N, r, prod))
if bad:
    print("the claim fails: " + "; ".join(bad))
    sys.exit(1)
print("DECISIVE: each of the three double ticks picks one charge rotation, the one with which it composes to a rotation of "
      "the same sense; with it the index times the tick's phase is -2/sqrt(3) at every level divisible by 3 run, whichever "
      "way i is named, and zero prime to 3; the renamings that swap the letters or reverse the double tick carry the "
      "relation with them: one relation in every naming, no bit left to a direction the double tick can see")
