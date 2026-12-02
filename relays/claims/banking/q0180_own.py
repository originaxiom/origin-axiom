#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0180: an own recomputation from the claim card's definitions, sharing nothing
with the producer's code, reusing this seat's own Q0173 construction of O_27, O_81, K_27, Q_216 and the Fix(C) Schur
complements (exact rationals).
  E1 the finite-field weights (120 even, 128 odd) and the spinor end's zero modes, domain dimensions and least gaps;
  E2 the bosonic impedances, zero channels, Hessian nullities and ranks, Gauss conservation and the sheet-lifted test;
  E3 M_hat(0) on 1_3^perp: O_27's eigenvalue, the flat skew part, Q_216's chiral part and the card's ratio.
    python3 relays/claims/banking/q0180_own.py             the decisive run
    python3 relays/claims/banking/q0180_own.py --control   the failing control: the sheet lift dropped (r = 1 read as r = 0)
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys, itertools
from collections import deque, Counter
from fractions import Fraction as Fr
from flint import fmpq_mat, fmpq

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


def moves(n):
    return {"L": lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), "R": lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
            "Li": lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), "Ri": lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]),
            "X": lambda v: (v[1], (v[1] * v[2] - v[0]) % n, v[2]), "Xi": lambda v: ((v[0] * v[2] - v[1]) % n, v[0], v[2]),
            "C": lambda v: (v[1], v[2], v[0]), "Ci": lambda v: (v[2], v[0], v[1]),
            "s": lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % n)}


def orbit(k):
    n = 3 ** k; mv = moves(n)
    seen = {(3, 3, 3)}; dq = deque([(3, 3, 3)])
    while dq:
        v = dq.popleft()
        for g in ("L", "R", "Li", "Ri"):
            u = mv[g](v)
            if u not in seen:
                seen.add(u); dq.append(u)
    pts = sorted(seen); ix = {v: i for i, v in enumerate(pts)}
    perm = {g: [ix[mv[g](v)] for v in pts] for g in mv}
    return n, pts, perm


def compose(*ps):
    """compose(f, g, h)[i] = f(g(h(i)))"""
    out = list(range(len(ps[0])))
    for p in reversed(ps):
        out = [p[i] for i in out]
    return out


def power(p, e):
    out = list(range(len(p)))
    for _ in range(e):
        out = [p[i] for i in out]
    return out


def inverse(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return out


def fix_c(perm):
    return [i for i, j in enumerate(perm["C"]) if i == j]


def dist_from(perm, srcs, n):
    d = [-1] * n; dq = deque(srcs)
    for s in srcs:
        d[s] = 0
    six = [perm[g] for g in ("L", "R", "Li", "Ri", "X", "Xi")]
    while dq:
        v = dq.popleft()
        for p in six:
            u = p[v]
            if d[u] < 0:
                d[u] = d[v] + 1; dq.append(u)
    return d


def mat_of(perms, n):
    A = [[0] * n for _ in range(n)]
    for p in perms:
        for u in range(n):
            A[p[u]][u] += 1
    return A


def schur(A, mu, F):
    n = len(A); B = [i for i in range(n) if i not in F]
    Lm = lambda i, j: (mu if i == j else 0) - A[i][j]
    LFF = fmpq_mat([[Lm(i, j) for j in F] for i in F]); LFB = fmpq_mat([[Lm(i, j) for j in B] for i in F])
    LBF = fmpq_mat([[Lm(i, j) for j in F] for i in B]); LBB = fmpq_mat([[Lm(i, j) for j in B] for i in B])
    S = LFF - LFB * LBB.solve(LBF)
    return [[Fr(int(S[i, j].p), int(S[i, j].q)) for j in range(3)] for i in range(3)]


def circulant(S):
    c = S[0]
    return all(S[i][j] == c[(j - i) % 3] for i in range(3) for j in range(3)), c


# ---------------- E1 ----------------
spaces = {}
fix_rows, diams = [], []
for k in (3, 4, 5, 6):
    n, pts, perm = orbit(k)
    F = fix_c(perm)
    want = [(3 + m * 3 ** (k - 1),) * 3 for m in range(3)]
    fix_rows.append((len(pts), [pts[i] for i in F] == sorted(want), F))
    d = dist_from(perm, F, len(pts)); diams.append(max(d))
    if k in (3, 4, 5):
        spaces[k] = (n, pts, perm)
# K_27 and Q_216
n, pts, perm = spaces[5]
L12, R12 = power(perm["L"], 12), power(perm["R"], 12)
g1 = compose(perm["C"], L12, perm["Ci"], inverse(L12)); g2 = compose(perm["C"], R12, perm["Ci"], inverse(R12))
N5 = len(pts); e = tuple(range(N5))
K = {e}; dq = deque([e])
while dq:
    a = dq.popleft()
    for g in (g1, g2):
        b = tuple(g[i] for i in a)
        if b not in K:
            K.add(b); dq.append(b)
Kl = list(K)
from collections import Counter
orders = Counter()
for a in Kl:
    o, p = 1, list(a)
    while p != list(range(N5)):
        p = [a[i] for i in p]; o += 1
    orders[o] += 1
free = all(a[i] != i for a in Kl if a != e for i in range(N5))
normal = all(tuple(compose(perm[g], list(a), inverse(perm[g]))) in K for a in Kl for g in ("L", "R", "C", "s"))
orb = {}
for i in range(N5):
    if i not in orb:
        cls = sorted({a[i] for a in Kl})
        for j in cls:
            orb[j] = cls[0]
reps = sorted(set(orb.values())); qix = {r: t for t, r in enumerate(reps)}
qperm = {g: [qix[orb[perm[g][r]]] for r in reps] for g in perm}
wd = all(qix[orb[perm[g][i]]] == qperm[g][qix[orb[i]]] for g in ("L", "R", "Li", "Ri", "X", "Xi", "C") for i in range(N5))
FQ = fix_c(qperm)
dq_ = dist_from(qperm, FQ, len(reps)); diams.append(max(dq_))

# ---------------- E1: the weights and the spinor end ----------------
def kmul(a, b):
    return ((a[0] * b[0] + 2 * a[1] * b[1]) % 5, (a[0] * b[1] + a[1] * b[0]) % 5)
def pair(x):
    return min(x, ((-x[0]) % 5, (-x[1]) % 5))
def w(x):
    s_ = kmul(x, x)
    return ((2 * s_[0]) % 5, (2 * s_[1]) % 5)
def periph(y):
    return ((8 * y[0]) % 20, (-32 * y[1]) % 20)
kall = [(a, b) for a in range(5) for b in range(5)]
reps = sorted({pair(x) for x in kall})
planes = sorted({pair(w(x)) for x in reps if w(x) != (0, 0)})
spin = [((3 * sum(sj * yj[0] for sj, yj in zip(s_, planes))) % 5, (3 * sum(sj * yj[1] for sj, yj in zip(s_, planes))) % 5)
        for s_ in itertools.product((-1, 1), repeat=6)]
def vec16(r):
    rr = 0 if CONTROL else r
    return [periph(w(x)) for x in reps] + [(0, 0), ((10 * rr) % 20, 0), ((10 * rr) % 20, 0)]
def even(r):
    v = vec16(r)
    return [((v[i][0] + v[j][0]) % 20, (v[i][1] + v[j][1]) % 20) for i in range(16) for j in range(i + 1, 16)]
def odd(r):
    rr = 0 if CONTROL else r
    out = []
    for z_ in spin:
        m_, l_ = periph(z_)
        for sg in (-1, 1):
            out.append(((m_ + sg * 5 * rr) % 20, (l_ + 10) % 20))
    return out
def dist2(c):                                                     # squared distance of c/20 to the integers, times 400
    c %= 20
    return min(c, 20 - c) ** 2
zeros, doms, gaps, mults = [], [], [], []
for r, eps in ((0, 1), (0, -1), (1, 1), (1, -1)):
    s1 = 0 if eps == 1 else 10
    W = odd(r)
    g2 = [dist2(m_ + s1) + dist2(l_ + 10) for m_, l_ in W]
    d = sum(1 for g in g2 if g == 0)
    zeros.append(d); doms.append(d * d)
    gmin = min(g2); gaps.append(str(Fr(gmin, 400) ** Fr(1, 2)) if False else "sqrt(%s)" % Fr(gmin, 400))
    mults.append(sum(1 for g in g2 if g == gmin))
gap_vals = [Fr(int(s.split("(")[1].rstrip(")").split("/")[0]), int(s.split("/")[1].rstrip(")")) if "/" in s else 1) for s in gaps]
show("E1: |reps_13|, |planes|, |spin_64|, |W_even|, |W_odd|; for (r, eps) = (0, +), (0, -), (1, +), (1, -): zero-weight multiplicities "
     "d, domain dimensions d^2, least |xi|^2, and the weights attaining it",
     (len(reps), len(planes), len(spin), len(even(0)), len(odd(0)), zeros, doms, [str(g) for g in gap_vals], mults),
     len(reps) == 13 and len(planes) == 6 and len(spin) == 64 and len(even(0)) == 120 and len(odd(0)) == 128
     and zeros == [8, 0, 0, 0] and doms == [64, 0, 0, 0]
     and gap_vals == [0, Fr(1, 100), Fr(1, 400), Fr(1, 400)] and mults == [8, 12, 6, 6])

# ---------------- E2: the bosonic end ----------------
def mu2(c):
    c %= 20
    return Fr(min(c, (20 - c) % 20), 20) ** 2
om2 = {r: [mu2(m_) + mu2(l_) for m_, l_ in even(r)] for r in (0, 1)}       # (omega / 2 pi)^2
zch = [sum(1 for o in om2[r] if o == 0) for r in (0, 1)]
minpos = [min(o for o in om2[r] if o > 0) for r in (0, 1)]
npos = [sum(1 for o in om2[r] if o > 0) for r in (0, 1)]
SP = {"O_27": spaces[3][2], "O_81": spaces[4][2], "Q_216": qperm}
SD, SY = {}, {}
gauss = True
for name, P in SP.items():
    nn = len(P["L"]); F = fix_c(P)
    W6 = mat_of([P[g] for g in ("L", "R", "Li", "Ri", "X", "Xi")], nn)
    Kc = compose(P["Ri"], P["Li"], P["R"], P["L"])
    Y1 = mat_of([P["L"], P["X"], P["Ri"], Kc, compose(P["C"], Kc, P["C"], P["C"]), compose(P["C"], P["C"], Kc, P["C"])], nn)
    SD[name] = schur(W6, 6, F); SY[name] = schur(Y1, 6, F)
    B = [i for i in range(nn) if i not in F]
    for A in (W6, Y1):
        Lm = lambda i, j: (6 if i == j else 0) - A[i][j]
        J = [Fr((7 * i * i + 3) % 11 - 5, 1 + i % 4) for i in range(nn)]
        LFB = fmpq_mat([[Lm(i, j) for j in B] for i in F]); LBB = fmpq_mat([[Lm(i, j) for j in B] for i in B])
        JB = fmpq_mat([[fmpq(J[i].numerator, J[i].denominator)] for i in B])
        corr = LFB * LBB.solve(JB)
        Jeff = [J[F[t]] - Fr(int(corr[t, 0].p), int(corr[t, 0].q)) for t in range(3)]
        gauss &= sum(Jeff) == sum(J)
def hk(S, w2):
    """H_kin = Sigma_DN + omega I with omega = 2 pi sqrt(w2): nullity and definiteness on the circulant's two eigenvalues"""
    c = S[0]
    lam0 = c[0] + c[1] + c[2]                                     # on 1_3
    lam1 = c[0] - c[1]                                            # on 1_3^perp (symmetric circulant)
    return lam0, lam1
null_ok, nulls, ranks = True, [], []
for r in (0, 1):
    nl = 0
    for name in SP:
        lam0, lam1 = hk(SD[name], 0)
        null_ok &= lam0 == 0 and lam1 > 0
    for o in om2[r]:
        nl += 1 if o == 0 else 0
    nulls.append(nl); ranks.append(360 - nl)
sheet = [i for i, (a, b) in enumerate(zip(even(0), even(1))) if a == (0, 0) and b == (10, 0)]
geom_fail = all(om2[0][i] == 0 for i in sheet)                    # omega = 0: a uniform (non-neutral) source is not in the range
joint_ok = all(om2[1][i] == Fr(1, 4) for i in sheet)              # omega = pi: H_kin positive definite, a unique solution
show("E2: zero channels (r = 0, 1); Sigma_DN(6I - W_6) on O_27, O_81, Q_216 has kernel 1_3 only; Hessian nullities and ranks; "
     "least positive (omega / 2 pi)^2 and the positive channels; 1^T J_F^eff = 1^T J_core for W_6 and Y_1; the sheet-lifted "
     "channels (count; omega = 0 in R_geom; omega = pi in R_joint)",
     (zch, null_ok, nulls, ranks, [str(m_) for m_ in minpos], npos, gauss, (len(sheet), geom_fail, joint_ok)),
     zch == [12, 8] and null_ok and nulls == [12, 8] and ranks == [348, 352] and minpos == [Fr(1, 25), Fr(1, 100)]
     and npos == [108, 112] and gauss and len(sheet) == 4 and geom_fail and joint_ok)

# ---------------- E3: M_hat(0) on 1_3^perp ----------------
res = {}
for name in SP:
    cd = SD[name][0]; cy = SY[name][0]
    coff = -cd[1]
    herm = (cy[0] - (cy[1] + cy[2]) / 2) / (3 * coff)            # Hermitian part of the q = 1, 2 eigenvalues, normalised
    skew = abs(cy[1] - cy[2]) / (3 * coff)                        # the skew part is +- i (sqrt3 / 2) times this
    res[name] = (herm, skew)
ratio = Fr(81352950437731118226128, 1977993448647072314681363)
cands = {"|c1 - c2| / (3 c_off)": res["Q_216"][1], "|c1 - c2| / (c0 - (c1 + c2) / 2)": res["Q_216"][1] / res["Q_216"][0]}
hit = [k_ for k_, v in cands.items() if v == ratio]
show("E3: M_hat(0) on 1_3^perp: O_27's eigenvalue (twice), skew part on O_27 and O_81 (|c_1 - c_2| / 3 c_off), Q_216's; "
     "which reading gives the card's ratio",
     (str(res["O_27"][0]), str(res["O_27"][1]), str(res["O_81"][1]), str(res["Q_216"][1]), hit),
     res["O_27"][0] == Fr(948519, 620512) and res["O_27"][1] == 0 and res["O_81"][1] == 0 and res["Q_216"][1] != 0 and hit)
sys.exit((1 if not ok else 0) if CONTROL else 0)
