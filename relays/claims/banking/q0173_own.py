#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0173: an own recomputation from the claim card's definitions, sharing nothing
with the producer's code. Exact rationals (python-flint) and sympy over Q(sqrt5).
  E1 O_{3^k} (k = 3..6), Fix(C), K_27 and Q_216, the 6-move diameters from Fix(C), the Green's bound at p_0;
  E2 the 3 x 3 Schur complements onto Fix(C) of 6I - W_6, 7I - W_6, 6I - Y_1, 10I - Y_1;
  E3 Sym^2((L R)^n) and the bidirectional Cesaro average.
    python3 relays/claims/banking/q0173_own.py             the decisive run
    python3 relays/claims/banking/q0173_own.py --control   the failing control: Y_1 without its K_cusp terms
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from collections import deque
from fractions import Fraction as Fr
import sympy as sp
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
show("E1: (|O|, Fix(C) as the card's triples, its indices) at k = 3..6", fix_rows, all(r[1] for r in fix_rows))
show("E1: |K_27|, element orders, free, normal under L, R, C, sigma, induced maps well defined; |Q|, Fix_Q(C) indices and reps",
     (len(K), dict(sorted(orders.items())), free, normal, wd, len(reps), FQ, [pts[reps[i]] for i in FQ]),
     len(K) == 27 and dict(orders) == {1: 1, 3: 8, 9: 18} and free and normal and wd and len(reps) == 216 and FQ == [0, 13, 24])
show("E1: 6-move diameters from Fix(C) on O_27, O_81, O_243, O_729, Q_216", diams, diams == [4, 12, 24, 24, 8])
SP = {"O_27": spaces[3][2], "O_81": spaces[4][2], "Q_216": qperm}
viol, pairs = 0, 0
for name, P in SP.items():
    nn = len(P["L"]); A = mat_of([P[g] for g in ("L", "R", "Li", "Ri", "X", "Xi")], nn)
    M = fmpq_mat([[(7 if i == j else 0) - A[i][j] for j in range(nn)] for i in range(nn)])
    rhs = fmpq_mat([[1 if i == 0 else 0] for i in range(nn)])
    gcol = M.solve(rhs)
    d = dist_from(P, [0], nn)
    for x in range(1, nn):
        pairs += 1
        gx = Fr(int(gcol[x, 0].p), int(gcol[x, 0].q))
        if not (0 < gx <= Fr(6, 7) ** d[x]):
            viol += 1
show("E1: Green's bound 0 < (7I - W_6)^-1_{x, p_0} <= (6/7)^dist: violations, pairs", (viol, pairs), viol == 0 and pairs == 933)

# ---------------- E2 ----------------
cond_dn, cond_eff, y_rows, vort, asym = [], [], {}, {}, None
for name, P in SP.items():
    nn = len(P["L"]); F = fix_c(P)
    W6 = mat_of([P[g] for g in ("L", "R", "Li", "Ri", "X", "Xi")], nn)
    circ, c = circulant(schur(W6, 6, F)); cond_dn.append((circ, sum(c), -c[1], c[1] == c[2]))
    circ2, c2 = circulant(schur(W6, 7, F)); cond_eff.append((circ2, -c2[1]))
    Kc = compose(P["Ri"], P["Li"], P["R"], P["L"])
    terms = [P["L"], P["X"], P["Ri"]]
    if not CONTROL:
        terms += [Kc, compose(P["C"], Kc, P["C"], P["C"]), compose(P["C"], P["C"], Kc, P["C"])]
    Y1 = mat_of(terms, nn)
    circ3, c3 = circulant(schur(Y1, 6, F)); y_rows[name] = (circ3, c3); vort[name] = abs(c3[1] - c3[2])
    if name == "Q_216":
        circ4, c4 = circulant(schur(Y1, 10, F)); asym = (circ4, c4[1] / c4[2] if c4[2] else None, c4[2] / c4[1] if c4[1] else None)
want_dn = [Fr(32, 33), Fr(6988510688, 10378932597), Fr(177497, 223284)]
want_eff = [Fr(130560, 3339181), Fr(13798895964248556634429131452477079552, 8893967191890339665071686597713960070758363),
            Fr(1053323095740416, 1152200181167724465)]
show("E2: Sigma_DN(6I - W_6): (circulant, row sum, conductance -c_1, symmetric) on O_27, O_81, Q_216",
     [(a, str(b), str(cc), d) for a, b, cc, d in cond_dn],
     all(r[0] and r[1] == 0 and r[3] for r in cond_dn) and [r[2] for r in cond_dn] == want_dn)
show("E2: Sigma_eff(7I - W_6): (circulant, conductance -c_1) on O_27, O_81, Q_216", [(a, str(b)) for a, b in cond_eff],
     all(r[0] for r in cond_eff) and [r[1] for r in cond_eff] == want_eff)
q_row = [Fr(28472200650718928466, 11143813408942530379), Fr(-13689579187899562595, 11143813408942530379),
         Fr(-14782621462819365871, 11143813408942530379)]
show("E2: Sigma_DN(6I - Y_1) rows (O_27, O_81, Q_216) and chiral vorticities |c_1 - c_2|",
     ({k_: [str(x) for x in v[1]] for k_, v in y_rows.items()}, {k_: str(v) for k_, v in vort.items()}),
     y_rows["O_27"][1] == [Fr(57486, 19391), Fr(-28743, 19391), Fr(-28743, 19391)] and vort["O_81"] == 0
     and y_rows["Q_216"][1] == q_row and vort["Q_216"] == Fr(1093042274919803276, 11143813408942530379)
     and all(v[0] for v in y_rows.values()))
want_asym = Fr(15945645957636443157477050046095568726491, 782434023953311476366082730840268452111)
show("E2: Sigma_eff(10I - Y_1) on Q_216: circulant, c_1/c_2, c_2/c_1", (asym[0], str(asym[1]), str(asym[2])),
     asym[0] and want_asym in (asym[1], asym[2]))

# ---------------- E3 ----------------
phi = (1 + sp.sqrt(5)) / 2
U1 = sp.Matrix([[1, 1], [1, 2]])
def sym2(g):
    a, b, c, d = g[0, 0], g[0, 1], g[1, 0], g[1, 1]
    r2 = sp.sqrt(2)
    return sp.Matrix([[a * a, r2 * a * b, b * b], [r2 * a * c, a * d + b * c, r2 * b * d], [c * c, r2 * c * d, d * d]])
spec_ok, conds = True, []
for nn in range(1, 5):
    S2 = sym2(U1 ** nn)
    ev = sorted([sp.nsimplify(sp.simplify(x)) for x in S2.eigenvals(multiple=True)], key=lambda t: float(t))
    spec_ok &= all(sp.simplify(a - b) == 0 for a, b in zip(ev, [phi ** (-4 * nn), sp.Integer(1), phi ** (4 * nn)]))
    sv = sorted([sp.sqrt(sp.simplify(x)) for x in (S2.T * S2).eigenvals(multiple=True)], key=lambda t: float(t))
    conds.append(sp.radsimp(sp.simplify(sv[-1] / sv[0])))
want_c = [(47 + 21 * sp.sqrt(5)) / 2, (2207 + 987 * sp.sqrt(5)) / 2, 51841 + 23184 * sp.sqrt(5), (4870847 + 2178309 * sp.sqrt(5)) / 2]
cond_ok = all(sp.simplify(a - b) == 0 for a, b in zip(conds, want_c))
ces_ok = True
for Nn in range(1, 7):
    Avg = sum((sym2(U1 ** kk) if kk >= 0 else sym2((U1.inv()) ** (-kk)) for kk in range(-Nn, Nn + 1)), sp.zeros(3, 3)) / (2 * Nn + 1)
    ev = sorted([sp.simplify(x) for x in Avg.eigenvals(multiple=True)], key=lambda t: float(t))
    Lam = sum(phi ** (4 * kk) for kk in range(-Nn, Nn + 1))
    gap = sp.simplify(Lam - (2 * Nn + 1) - sum((phi ** (2 * kk) - phi ** (-2 * kk)) ** 2 for kk in range(1, Nn + 1)))
    ces_ok &= gap == 0 and sp.simplify(ev[0] - 1) == 0 and sp.simplify(ev[1] - Lam / (2 * Nn + 1)) == 0 \
        and sp.simplify(ev[2] - Lam / (2 * Nn + 1)) == 0
show("E3: Sym^2((L R)^n) spectrum (phi^4n, 1, phi^-4n), n = 1..4; condition numbers as written; Cesaro N = 1..6",
     (spec_ok, cond_ok, ces_ok), spec_ok and cond_ok and ces_ok)
sys.exit((1 if not ok else 0) if CONTROL else 0)
