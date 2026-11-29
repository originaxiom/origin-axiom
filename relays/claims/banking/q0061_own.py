#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0061: an own exact check of the card's generators over Z[w], w^2 = -1 - w, sharing
nothing with the producer's code: det A_3, det B_3, the traces of A_3, B_3, A_3 B_3 and of the commutator, under rho_1 =
(A_3, B_3) and rho_2 = (-A_3, B_3). The Dirac spectrum, its certification and the Laplace comparison are not recomputed.
    python3 relays/claims/banking/q0061_own.py                 the decisive run
    python3 relays/claims/banking/q0061_own.py --plant-w       the failing control: w^2 = +1 + w, which must spoil det = 1
Exit 0 when det A_3 = det B_3 = 1; 1 otherwise."""
import sys

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-w"]):
    print("usage: no argument, or --plant-w"); sys.exit(2)
S = 1 if ARGS == ["--plant-w"] else -1          # w^2 = S + S' w with S' = S below
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False
def zm(a, b):                                    # (a0 + a1 w)(b0 + b1 w), w^2 = S + S w
    c0, c1, c2 = a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[1] * b[1]
    return (c0 + S * c2, c1 + S * c2)
za = lambda a, b: (a[0] + b[0], a[1] + b[1])
zn = lambda a: (-a[0], -a[1])
W, W2 = (0, 1), (S, S)
def mm(A, B):
    return [[za(zm(A[i][0], B[0][j]), zm(A[i][1], B[1][j])) for j in range(2)] for i in range(2)]
det = lambda A: za(zm(A[0][0], A[1][1]), zn(zm(A[0][1], A[1][0])))
tr = lambda A: za(A[0][0], A[1][1])
inv = lambda A: [[A[1][1], zn(A[0][1])], [zn(A[1][0]), A[0][0]]]
neg = lambda A: [[zn(x) for x in r] for r in A]
A3 = [[W, (-1, 0)], [W2, za(W2, zn(W))]]
B3 = [[zn(W), (1, 0)], [W2, (1, 0)]]
fmt = lambda z: "%d%+dw" % z
rows = []
for name, A in (("rho_1", A3), ("rho_2", neg(A3))):
    comm = mm(mm(A, B3), mm(inv(A), inv(B3)))
    rows.append((name, fmt(tr(A)), fmt(tr(B3)), fmt(tr(mm(A, B3))), fmt(tr(comm))))
show("det A_3, det B_3 (1 + 0w is 1); under rho_1 and rho_2: tr A, tr B_3, tr A B_3, tr [A, B_3]",
     (fmt(det(A3)), fmt(det(B3)), rows), det(A3) == (1, 0) and det(B3) == (1, 0))
sys.exit(0 if ok else 1)
