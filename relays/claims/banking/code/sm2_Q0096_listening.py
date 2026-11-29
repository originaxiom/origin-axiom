#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0096 (the refiling of Q0083). EL1: the step ranks at k = 3..5; EL2: Phi onto S_3 x Z_3, the Clifford
fibre map of <[C, L^12], [C, L^4 R^4]>, [J_k, V^2] = 0, the mod-729 dimensions; EL3: the 2I leaves and chi_12; EL4-EL5: the X_omega
integrals with I(w) taken from i infinity, and the ceilings. numpy, sympy, the standard library.

    python3 relays/claims/banking/code/sm2_Q0096_listening.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0096_listening.py --control  # J(w) without its eta^4 factor: the Weyl lock must fail
"""
import cmath, itertools, math, sys
from collections import Counter
import numpy as np
from sympy.combinatorics import Permutation, PermutationGroup
CONTROL = "--control" in sys.argv
ok = {}
om = cmath.exp(2j * math.pi / 3)
def moves(N):
    return {"L": lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), "R": lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
            "Li": lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), "Ri": lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]),
            "C": lambda v: (v[1], v[2], v[0]), "S": lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % N)}
def orbit(N):
    f = moves(N); O = {(3, 3, 3)}; st = [(3, 3, 3)]
    while st:
        v = st.pop()
        for k in ("L", "R", "Li", "Ri"):
            u = f[k](v)
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    return O, ix, {k: np.array([ix[g(v)] for v in O]) for k, g in f.items()}
# ---- EL1
orders = {}
for k in (2, 3, 4, 5):
    O, ix, P = orbit(3 ** k)
    orders[k] = PermutationGroup([Permutation(P["L"].tolist()), Permutation(P["R"].tolist())]).order()
    if k >= 3:
        orders[(k, "CS")] = PermutationGroup([Permutation(P["C"].tolist()), Permutation(P["S"].tolist())]).order()
steps = [round(math.log(orders[k] / orders[k - 1], 3)) for k in (3, 4, 5)]
print("DECISIVE: EL1: |G_k| = %s (k = 2..5), <C, S> = <L, R>: %s; step ranks at k = 3, 4, 5: %s"
      % ([orders[k] for k in (2, 3, 4, 5)], all(orders[(k, "CS")] == orders[k] for k in (3, 4, 5)), steps))
ok["EL1"] = steps == [2, 2, 3] and all(orders[(k, "CS")] == orders[k] for k in (3, 4, 5))
# ---- EL2: Phi
O, ix, P = orbit(27); n = len(O)
img = {"C": ((1, 2, 0), 1), "S": ((1, 0, 2), 0)}
def mul(a, b): return (tuple(a[0][b[0][i]] for i in range(3)), (a[1] + b[1]) % 3)
e = tuple(range(n)); val = {e: ((0, 1, 2), 0)}; queue = [e]; cons = True
while queue:
    g = queue.pop()
    for k in ("C", "S"):
        h = tuple(int(P[k][i]) for i in g)
        x = mul(img[k], val[g])
        if h in val: cons &= val[h] == x
        else: val[h] = x; queue.append(h)
phi_ord = len(set(val.values()))
# the Clifford fibre map on O_81
O81, ix81, P81 = orbit(81)
inv = lambda p: np.argsort(p)
def pw(p, k):
    q = np.arange(len(p))
    for _ in range(k): q = p[q]
    return q
L12 = pw(P81["L"], 12); L4R4 = pw(P81["L"], 4)[pw(P81["R"], 4)]
Cm, Ci = P81["C"], inv(P81["C"])
def comm_maps(x):          # [C, x] = C^-1 x^-1 C x, read as maps (rightmost first) and as a left-to-right word
    rtl = Ci[inv(x)[Cm[x]]]
    ltr = x[Cm[inv(x)[Ci]]]
    return rtl, ltr
fibres = {}
for conv in (0, 1):
    gens = [comm_maps(L12)[conv], comm_maps(L4R4)[conv]]
    G = PermutationGroup([Permutation(g_.tolist()) for g_ in gens])
    b = ix81[(3, 3, 3)]
    orb = sorted(O81[i] for i in G.orbit(b))
    fib = sorted(v for v in O81 if tuple(t % 27 for t in v) == (3, 3, 3))
    fibres[("maps", "word")[conv]] = (len(orb), orb == fib)
# [J_k, V^2] on O^-
def jk_check(k):
    N = 3 ** k
    O_, _, _ = orbit(N)
    Om = [v for v in O_ if ((v[0] * v[1] * v[2]) // 27) % 3 == 2]
    ixm = {v: i for i, v in enumerate(Om)}
    inv9 = lambda a: pow(a % 9, -1, 9)
    J = lambda v: ((v[0] + 3 ** (k - 2) * inv9(v[0] // 3)) % N, (v[1] + 3 ** (k - 2) * inv9(v[1] // 3)) % N,
                   (v[2] + 3 ** (k - 2) * (inv9(v[2] // 3) - 3 * (v[2] // 3))) % N)
    s = [lambda v: ((v[1] * v[2] - v[0]) % N, v[1], v[2]), lambda v: (v[0], (v[0] * v[2] - v[1]) % N, v[2]),
         lambda v: (v[0], v[1], (v[0] * v[1] - v[2]) % N)]
    # each Vieta flip s_i swaps O^- and O^+; the two-step words of V^2 return to O^-
    if not all(J(v) in ixm for v in Om) or not all(a(b_(v)) in ixm for a in s for b_ in s for v in Om): return None
    pJ = [ixm[J(v)] for v in Om]
    lhs, rhs = Counter(), Counter()
    for v in Om:
        for a in s:
            for b_ in s:
                lhs[(v, J(a(b_(v))))] += 1; rhs[(v, a(b_(J(v))))] += 1
    return lhs == rhs
jk = [jk_check(k) for k in (4, 5, 6)]
O6, _, P6 = orbit(729); fix6 = int((P6["C"] == np.arange(len(O6))).sum())
dims6 = [(len(O6) + 2 * fix6) // 3, (len(O6) - fix6) // 3]
print("DECISIVE: EL2: Phi (C -> ((1,2,0), 1), S -> ((1,0,2), 0)) consistent on G_27: %s, image of order %d; <[C, L^12], [C, L^4 R^4]> orbit "
      "of (3,3,3) in O_81 against its 9-point fibre (size, equal) read as maps %s, as a left-to-right word %s; [J_k, V^2] = 0 on O^- for "
      "k = 4, 5, 6: %s; mod 729 dimensions %s" % (cons, phi_ord, fibres["maps"], fibres["word"], jk, dims6))
ok["EL2"] = cons and phi_ord == 18 and (fibres["maps"] == (9, True) or fibres["word"] == (9, True)) and jk == [True, True, True] \
            and dims6 == [17498, 17495]
# ---- EL3: 2I
phi = (1 + 5 ** 0.5) / 2
qs = set()
for sg in itertools.product((1, -1), repeat=4): qs.add(tuple(0.5 * c for c in sg))
for i in range(4):
    for sg in (1, -1):
        q = [0, 0, 0, 0]; q[i] = sg; qs.add(tuple(q))
even = [p for p in itertools.permutations(range(4)) if sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0]
for s1, s2, s3 in itertools.product((1, -1), repeat=3):
    base = (0, s1, s2 * phi, s3 / phi)
    for p in even: qs.add(tuple(round(base[p[i]] / 2, 12) for i in range(4)))
Q = np.array(sorted(qs)); nq = len(Q)
def qm(p, q):
    a1, b1, c1, d1 = p; a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2, a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)
key = {tuple(np.round(q, 9)): i for i, q in enumerate(Q)}
T = np.array([[key[tuple(np.round(qm(Q[i], Q[j]), 9))] for j in range(nq)] for i in range(nq)])
tr = 2 * Q[:, 0]
kap = lambda i, j: tr[i] ** 2 + tr[j] ** 2 + tr[T[i, j]] ** 2 - tr[i] * tr[j] * tr[T[i, j]] - 2
leaves = {}
for i in range(nq):
    for j in range(nq):
        kv = round(kap(i, j), 6)
        leaves.setdefault(kv, set()).add((round(tr[i], 6), round(tr[j], 6), round(tr[T[i, j]], 6)))
sizes = sorted(len(s) for s in leaves.values())
S2 = [(i, j) for i in range(nq) for j in range(nq) if abs(kap(i, j) + 2) < 1e-9]
# chi_12 = tr(A_1 B_2 - B_1 A_2); in SU(2) tr(XY) = 2 Re(xy) for unit quaternions
chi = Counter()
for (a1, b1) in S2:
    for (a2, b2) in S2:
        c = tr[T[a1, b2]] - tr[T[b1, a2]]
        chi["pos" if c > 1e-9 else ("neg" if c < -1e-9 else "zero")] += 1
print("DECISIVE: EL3: |2I| = %d; the %d values of tr[A, B] give leaves of sizes %s; |S_-2| = %d; chi_12 [pos, neg, zero] = %s"
      % (nq, len(leaves), sizes, len(S2), [chi["pos"], chi["neg"], chi["zero"]]))
ok["EL3"] = nq == 120 and sizes == [1, 6, 6, 6, 16, 40, 40, 72, 74] and len(S2) == 120 and [chi["pos"], chi["neg"], chi["zero"]] == [4920, 4920, 4560]
# ---- EL4-EL5: X_omega
M = 40
c = np.zeros(M + 1); c[0] = 1
for nn in range(1, M + 1):                    # prod (1 - q^n)^4, truncated
    for _ in range(4):
        new = c.copy(); new[nn:] -= c[:-nn] if nn > 0 else 0; c = new
def I(w):
    m = np.arange(M + 1); k = 2j * np.pi * (6 * m + 1) / 6
    return np.sum(c * np.exp(np.outer(np.atleast_1d(w), k)) / k, axis=1)
def eta4(w):
    m = np.arange(M + 1)
    return np.sum(c * np.exp(np.outer(np.atleast_1d(w), 2j * np.pi * (m + 1 / 6))), axis=1)
w0s = [1j, 0.3 + 1.1j]
Om_ = [I((2 * w0 + 1) / (w0 + 1)) - I(w0) for w0 in w0s]
Omega = Om_[0][0]
indep = abs(Om_[0][0] - Om_[1][0]) < 1e-12
gx, gw = np.polynomial.legendre.leggauss(28)
def panel(a, b):
    return (b - a) / 2 * gx + (a + b) / 2, (b - a) / 2 * gw
s3 = math.sqrt(3)
dphi_x = np.array([2 * np.pi, 0, -2 * np.pi]); dphi_y = np.array([-2 * np.pi / s3, 4 * np.pi / s3, -2 * np.pi / s3])
def fields(w, q):
    z = I(w) / Omega
    J = (np.ones_like(w) / Omega if CONTROL else eta4(w) / Omega)
    t = (2 / s3) * z.imag; s = z.real - t / 2
    ph = np.stack([2 * np.pi * s, 2 * np.pi * t, -2 * np.pi * (s + t)])
    cq = np.array([om ** (q * a) for a in range(3)]) / s3
    Psi = np.sum(cq[:, None] * np.exp(1j * ph), axis=0)
    dz = np.sum(cq[:, None] * 1j * np.exp(1j * ph) * 0.5 * (dphi_x[:, None] - 1j * dphi_y[:, None]), axis=0)
    dzb = np.sum(cq[:, None] * 1j * np.exp(1j * ph) * 0.5 * (dphi_x[:, None] + 1j * dphi_y[:, None]), axis=0)
    v = w.imag
    return Psi, 2j * v * J * dz, -2j * v * np.conj(J) * dzb
def integrate(q):
    tot = np.zeros(4)
    xs, xw = panel(-0.5, 0.5)
    for k in range(6):
        for x, wx in zip(xs, xw):
            lo = math.sqrt(1 - x * x)
            pts, wts = [], []
            for a, b_ in ((lo, 2.0), (2.0, 6.0)):
                vs, vw = panel(a, b_); pts.append(k + x + 1j * vs); wts.append(wx * vw / vs ** 2)
            ts, tw = panel(0.0, 1 / 6); pts.append(k + x + 1j / ts); wts.append(wx * tw)       # v = 1/t, dv/v^2 = dt
            w_ = np.concatenate(pts); ww = np.concatenate(wts)
            Psi, Dp, Dm = fields(w_, q)
            tot += np.array([np.sum(ww * abs(Psi) ** 2), np.sum(ww * abs(Dp) ** 2), np.sum(ww * abs(Dp) ** 4), np.sum(ww * abs(Dm) ** 4)])
    return tot
res = {q: integrate(q) for q in range(3)}
N2 = [res[q][1] for q in range(3)]
g4p = [res[q][2] / res[q][0] ** 2 for q in range(3)]; g4m = [res[q][3] / res[q][0] ** 2 for q in range(3)]
target = 8 * math.pi ** 2 / s3
ratio = g4p[2] / g4p[0]; collar = math.exp(math.pi * (math.sqrt(13) - 1) / s3)
print("DECISIVE: EL4: Omega_LR independent of w_0: %s; int |D_+ Psi_q|^2 for q = 0, 1, 2: %s against 8 pi^2/sqrt 3 = %.10f; g_4,+ = %s; "
      "g_4,- = %s" % (indep, ["%.10f" % x for x in N2], target, ["%.11f" % x for x in g4p], ["%.11f" % x for x in g4m]))
print("DECISIVE: EL5: g_4,+(2)/g_4,+(0) = %.11f; exp(pi (sqrt 13 - 1)/sqrt 3) = %.9f; below 10 and 150: %s" % (ratio, collar, ratio < 10 and collar < 150))
want = [8.08974769971, 50.2550169851, 55.1418523174]
ok["EL45"] = indep and all(abs(x - target) < 1e-7 for x in N2) and all(abs(a - b_) < 1e-6 * b_ for a, b_ in zip(g4p, want)) \
             and all(abs(a - b_) < 1e-9 * b_ for a, b_ in zip(sorted(g4m), sorted(g4p))) and abs(ratio - 6.81626354298) < 1e-6 and abs(collar - 112.837332582) < 1e-8
print("NOT COMPUTED: the step ranks 7, 7, 7, 12 at k = 6..9 and the two non-affine fields at k = 9 (the Hensel-jet recipe), the 2I "
      "leaves' halving test")
print("RESULT: %s; the card is not decidable by me in full" % ", ".join("%s %s" % (k_, "holds" if v_ else "fails") for k_, v_ in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
