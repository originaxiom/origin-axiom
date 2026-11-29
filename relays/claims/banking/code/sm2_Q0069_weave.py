#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0069's checkable parts: the identities W_- = W_+^*, [W_+, W_-] = 0 and W_+ W_- = 3I + S_6 as formal
sums in Z[SL(2, Z)]; and the chiral excess dim H_1 - dim H_2 on l^2(O) (x) Weil_{N,1} for the mod-27 sisters (3,3,3), (3,3,12), (3,3,15)
against its Lefschetz form |Fix(C)| (d_1 - d_2). numpy and the standard library.

    python3 relays/claims/banking/code/sm2_Q0069_weave.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0069_weave.py --control  # g_C replaced by the identity (no triality): the identities must fail
"""
import cmath, math, sys
from collections import Counter
import numpy as np
CONTROL = "--control" in sys.argv
def mm(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def inv(A): return ((A[1][1], -A[0][1]), (-A[1][0], A[0][0]))
def neg(A): return tuple(tuple(-x for x in r) for r in A)
I2 = ((1, 0), (0, 1)); L = ((1, 1), (0, 1)); R = ((1, 0), (1, 1))
gC = I2 if CONTROL else ((1, 1), (-1, 0))       # the matrix the card writes; it equals +R^-1 L, not -R^-1 L
sign_note = "g_C = R^-1 L" if gC == mm(inv(R), L) else ("g_C = -R^-1 L" if gC == neg(mm(inv(R), L)) else "g_C neither")
def conj_sum(X):
    out = Counter(); g = I2
    for _ in range(3):
        out[mm(mm(g, X), inv(g))] += 1; g = mm(g, gC)
    return out
def prod(A, B):
    out = Counter()
    for a, x in A.items():
        for b, y in B.items(): out[mm(a, b)] += x * y
    return out
Wp, Wm = conj_sum(L), conj_sum(R)
star = Counter({inv(g): c for g, c in Wp.items()})
S6 = conj_sum(mm(L, R)) + conj_sum(mm(R, L))
lhs = prod(Wp, Wm); rhs = Counter({I2: 3}) + S6
comm = prod(Wp, Wm) == prod(Wm, Wp)
traces = sorted({g[0][0] + g[1][1] for g in S6.elements()})
print("DECISIVE: Z[SL(2,Z)]: %s; g_C^3 = %s; W_- = W_+^*: %s; [W_+, W_-] = 0: %s; W_+ W_- = 3I + S_6: %s; traces of S_6's six summands %s"
      % (sign_note, "I" if mm(mm(gC, gC), gC) == I2 else ("-I" if mm(mm(gC, gC), gC) == neg(I2) else "other"), star == Wm, comm, lhs == rhs, traces))
ok = star == Wm and comm and lhs == rhs and traces == [3]

w = cmath.exp(2j * math.pi / 3)
def weil(N, sgn):
    z = cmath.exp(2j * math.pi / N); h = pow(2, -1, N)
    G = sum(z ** (h * b * b % N) for b in range(N))
    G = G if sgn > 0 else G.conjugate()
    rL = np.diag([z ** (h * j * j % N) for j in range(N)])
    rSi = np.array([[z ** (a * c % N) for c in range(N)] for a in range(N)]) / G
    rR = rSi @ rL.conj().T @ rSi.conj().T
    return rSi @ rSi @ rR.conj().T @ rL
def orbit(s, N=27):
    f = [lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
         lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0])]
    O = {s}; st = [s]
    while st:
        v = st.pop()
        for g in f:
            u = g(v)
            if u not in O: O.add(u); st.append(u)
    return O
sis = [(3, 3, 3), (3, 3, 12), (3, 3, 15)]
orbs = [orbit(s) for s in sis]
cinv = [all((v[1], v[2], v[0]) in O for v in O) for O in orbs]
fix = [sum(1 for v in O if v[0] == v[1] == v[2]) for O in orbs]
def dims_from_traces(tr):          # tr[a] = tr(C^a), a = 0, 1, 2
    return [round(((tr[0] + w ** (-q) * tr[1] + w ** (-2 * q) * tr[2]) / 3).real) for q in range(3)]
res = {}
choice = None
for sgn in (1, -1):
    if all(np.allclose(np.linalg.matrix_power(weil(N, sgn), 3), np.eye(N), atol=1e-9) for N in (3, 5, 9, 15)): choice = sgn; break
for N in (3, 5, 9, 15):
    g = weil(N, choice or 1)
    tw = [np.trace(np.linalg.matrix_power(g, a)) for a in range(3)]
    dW = dims_from_traces(tw)
    row = []
    for O, fx in zip(orbs, fix):
        tp = [len(O), fx, fx]                       # tr P_C^a: fixed points of C and of C^2
        d = dims_from_traces([tp[a] * tw[a] for a in range(3)])
        row.append((d[1] - d[2], fx * (dW[1] - dW[2])))
    res[N] = (dW, row)
print("DECISIVE: sister orbits mod 27 of sizes %s, C-invariant %s, fixed points of C %s; Weil normalisation giving rho(g_C)^3 = I: %s"
      % ([len(O) for O in orbs], cinv, fix, {1: "G", -1: "conj(G)", None: "neither"}[choice]))
for N in (3, 5, 9, 15):
    print("DECISIVE: N = %d: Weil sector dims %s; (excess, |Fix(C)| (d_1 - d_2)) for the three sisters %s" % (N, res[N][0], res[N][1]))
ex = {N: [e for e, l in res[N][1]] for N in res}
ok &= choice is not None and all(cinv) and all(e == l for N in res for e, l in res[N][1]) and ex[3] == [6, 6, 0] and ex[15][2] == 0 \
      and ex[15][0] != 0 and ex[15][1] != 0
print("NOT COMPUTED: the +-6 zero-mode confinement (max^2 = 28, abs6_27_81), the operator whose norms give the UV freeze "
      "5.67209 < 5.91904 on O_243 (x) Weil_3, the G_27 coset null controls, the mismatched-pairing break above 50: the card does not define "
      "them closely enough to rebuild")
print("RESULT: the group-ring identities and the excesses %s; the card is not decidable as filed" % ("hold" if ok and not CONTROL else "do not come out"))
sys.exit(0 if ok and not CONTROL else 1)
