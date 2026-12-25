"""K3, the hostile reader's own computation (standard library only; exact; no data).

Written before the two blind computations were opened. For every odd run of at most 6 adds:
  psi by substitution, the lift U in the quaternions over Q(sqrt 2), the turn C of the cube, the class of the turn,
  the least axis n, the parities kept, and for every W of the task
      dim H^1(Gamma(run, n); W) and dim H^0,
  for the closed run and for the open run.

The route: a cocycle with values in W is a homomorphism of the group into the affine maps of W that lifts rho.
Each generator g is sent to x -> rho(g) x + t_g with t_g unknown. Each relator is multiplied out in the affine
group, with the unknowns carried as a matrix of coefficients, and must come out as the identity map. No Fox
derivative is written anywhere. Ranks are taken over the rationals with fractions.

It then compares every number with the closed formula of section 0.1 of HOSTILE_READING.md (the turn alone decides)
and with the cell count of section 0.1, E9. Exit 0 only if every comparison holds.
"""
import pathlib
import sys
from fractions import Fraction as Fr

HERE = pathlib.Path(__file__).resolve().parent
MAX_ADDS = 6
REACH = 10                      # the same computation on every run up to here, against the closed formula
FAIL = []


def check(ok, what):
    if not ok:
        FAIL.append(what)


# ---------------------------------------------------------------- Q(sqrt 2) and quaternions over it
class R2:
    __slots__ = ("p", "q")

    def __init__(self, p=0, q=0):
        self.p, self.q = Fr(p), Fr(q)

    def __add__(self, o):
        return R2(self.p + o.p, self.q + o.q)

    def __sub__(self, o):
        return R2(self.p - o.p, self.q - o.q)

    def __neg__(self):
        return R2(-self.p, -self.q)

    def __mul__(self, o):
        return R2(self.p * o.p + 2 * self.q * o.q, self.p * o.q + self.q * o.p)

    def __eq__(self, o):
        return self.p == o.p and self.q == o.q


ZERO, ONE, HALF_ROOT2 = R2(0), R2(1), R2(0, Fr(1, 2))        # HALF_ROOT2 = 1 / sqrt 2


def qmul(x, y):
    a1, b1, c1, d1 = x
    a2, b2, c2, d2 = y
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2,
            a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2,
            a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


def qconj(x):
    return (x[0], -x[1], -x[2], -x[3])


def qeq(x, y):
    return all(s == t for s, t in zip(x, y))


Q1 = (ONE, ZERO, ZERO, ZERO)
QI = (ZERO, ONE, ZERO, ZERO)
QJ = (ZERO, ZERO, ONE, ZERO)
QK = (ZERO, ZERO, ZERO, ONE)
U_L = (HALF_ROOT2, -HALF_ROOT2, ZERO, ZERO)                   # (1 - i) / sqrt 2
U_P = (ZERO, HALF_ROOT2, HALF_ROOT2, ZERO)                    # (i + j) / sqrt 2
# the task's two defining properties of the lifts, computed and not assumed
check(qeq(qmul(qmul(U_L, QI), qconj(U_L)), QI), "u_L i u_L^-1 = i")
check(qeq(qmul(qmul(U_L, QJ), qconj(U_L)), qmul(QJ, QI)), "u_L j u_L^-1 = j i")
check(qeq(qmul(qmul(U_P, QI), qconj(U_P)), QJ) and qeq(qmul(qmul(U_P, QJ), qconj(U_P)), QI), "u_P exchanges i, j")


# ---------------------------------------------------------------- the free group and the moves
def reduce_word(w):
    out = []
    for g in w:
        if out and out[-1] == -g:
            out.pop()
        else:
            out.append(g)
    return tuple(out)


def inverse(w):
    return tuple(-g for g in reversed(w))


SUBST = {"L": {1: (1,), 2: (2, 1)}, "P": {1: (2,), 2: (1,)}}


def apply_move(c, w):
    out = []
    for g in w:
        img = SUBST[c][abs(g)]
        out.extend(img if g > 0 else inverse(img))
    return reduce_word(out)


def letters(run):
    return run.replace("F", "LP")


def psi_of(run):
    x, y = (1,), (2,)
    for c in letters(run):
        x, y = apply_move(c, x), apply_move(c, y)
    return x, y


def quat_of_word(w):
    out = Q1
    for g in w:
        q = QI if abs(g) == 1 else QJ
        out = qmul(out, q if g > 0 else qconj(q))
    return out


def lift_of(run):
    """The product of the letters' lifts, in the order that carries psi; the order is found by testing."""
    psi_a, psi_b = psi_of(run)
    later_left, later_right = Q1, Q1
    for c in letters(run):
        u = U_L if c == "L" else U_P
        later_left, later_right = qmul(u, later_left), qmul(later_right, u)
    good = []
    for name, U in (("later letters on the left", later_left), ("later letters on the right", later_right)):
        ok = (qeq(qmul(qmul(U, QI), qconj(U)), quat_of_word(psi_a))
              and qeq(qmul(qmul(U, QJ), qconj(U)), quat_of_word(psi_b)))
        if ok:
            good.append((name, U))
    return good


def rotation_of(U):
    cols = [qmul(qmul(U, e), qconj(U)) for e in (QI, QJ, QK)]
    C = [[0] * 3 for _ in range(3)]
    for c in range(3):
        check(cols[c][0] == ZERO, "rotation has a real part")
        for r in range(3):
            v = cols[c][r + 1]
            check(v.q == 0 and v.p.denominator == 1, "rotation entry not an integer")
            C[r][c] = int(v.p)
    return C


# ---------------------------------------------------------------- small exact linear algebra
def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def mat_add(A, B):
    return [[x + y for x, y in zip(r, s)] for r, s in zip(A, B)]


def mat_neg(A):
    return [[-x for x in r] for r in A]


def transpose(A):
    return [list(r) for r in zip(*A)]


def eye(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def zeros(r, c):
    return [[0] * c for _ in range(r)]


def kron(A, B):
    return [[A[i][j] * B[k][m] for j in range(len(A[0])) for m in range(len(B[0]))]
            for i in range(len(A)) for k in range(len(B))]


def rank(M):
    M = [[Fr(x) for x in r] for r in M]
    rk, rows, cols = 0, len(M), len(M[0]) if M else 0
    for c in range(cols):
        piv = next((r for r in range(rk, rows) if M[r][c] != 0), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for r in range(rows):
            if r != rk and M[r][c] != 0:
                f = M[r][c] / M[rk][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk


def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def invariants_3x3(M):
    """Abelian invariants of Z^3 / rows(M), from the gcds of the minors."""
    g1 = 0
    for r in M:
        for x in r:
            g1 = gcd(g1, x)
    g2 = 0
    for i in range(3):
        for j in range(i + 1, 3):
            for k in range(3):
                for m in range(k + 1, 3):
                    g2 = gcd(g2, M[i][k] * M[j][m] - M[i][m] * M[j][k])
    det = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
           + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
    d1 = g1
    d2 = g2 // g1 if g1 else 0
    d3 = abs(det) // g2 if g2 else 0
    return [d for d in (d1, d2, d3) if d != 1]        # 0 would stand for an infinite cyclic factor


# ---------------------------------------------------------------- representations and cocycles
DIAG_A = [[1, 0, 0], [0, -1, 0], [0, 0, -1]]
DIAG_B = [[-1, 0, 0], [0, 1, 0], [0, 0, -1]]
AXIS_OF_PARITY = {(0, 1): 0, (1, 0): 1, (1, 1): 2}            # the axis on which a, b act by (-1)^p, (-1)^q


def rep_word(rho, w):
    d = len(rho[1])
    out = eye(d)
    for g in w:
        out = mat_mul(out, rho[abs(g)] if g > 0 else transpose(rho[abs(g)]))
    return out


def is_rep(rho, relators):
    d = len(rho[1])
    for g in (1, 2, 3):
        if mat_mul(rho[g], transpose(rho[g])) != eye(d):       # every matrix here is orthogonal and integral
            return False
    return all(rep_word(rho, r) == eye(d) for r in relators)


def affine_word(rho, w):
    """Multiply out w in the affine group: returns (linear part, d x 3d matrix of the translation's coefficients)."""
    d = len(rho[1])
    lin, tra = eye(d), zeros(d, 3 * d)
    for g in w:
        A = rho[abs(g)]
        E = zeros(d, 3 * d)
        for i in range(d):
            E[i][(abs(g) - 1) * d + i] = 1
        if g > 0:
            step_lin, step_tra = A, E
        else:                                                  # (A, t)^-1 = (A^-1, -A^-1 t), A^-1 = A^T
            step_lin, step_tra = transpose(A), mat_neg(mat_mul(transpose(A), E))
        tra = mat_add(tra, mat_mul(lin, step_tra))             # (lin, tra)(A, t) = (lin A, tra + lin t)
        lin = mat_mul(lin, step_lin)
    return lin, tra


def h0_h1(rho, relators):
    d = len(rho[1])
    rows = []
    for r in relators:
        lin, tra = affine_word(rho, r)
        check(lin == eye(d), "a relator's linear part is not the identity")
        rows.extend(tra)
    cocycles = 3 * d - rank(rows)
    fixed = d - rank([row for g in (1, 2, 3) for row in mat_add(rho[g], mat_neg(eye(d)))])
    return fixed, cocycles - d + fixed


def value_on_l(rho, relators):
    """Rank of the map cocycle -> f(l) on the space of cocycles (coboundaries go to 0 because rho(l) = 1)."""
    d = len(rho[1])
    rows = []
    for r in relators:
        rows.extend(affine_word(rho, r)[1])
    lin, tra = affine_word(rho, (1, 2, -1, -2))
    check(lin == eye(d), "rho(l) is not the identity")
    return rank(rows + tra) - rank(rows)


def necklaces(max_len):
    seen, out = set(), []
    for n in range(1, max_len + 1):
        for bits in range(2 ** n):
            w = "".join("F" if (bits >> i) & 1 else "L" for i in range(n))
            if w.count("F") % 2 == 0:
                continue
            canon = max(w[i:] + w[:i] for i in range(n))       # the rotation that starts with the most L
            if canon not in seen:
                seen.add(canon)
                out.append(canon)
    return sorted(out, key=lambda s: (len(s), s.count("F"), s))


CLASS_OF_TRACE = {3: ("nothing", 1), 1: ("a quarter", 2), 0: ("a third", 3), -1: ("a half", None)}
# the closed formula of section 0.1: (closed, open) for each kind of W, by the class of the turn
PREDICT = {
    "nothing":   {"W0": (0, 1), "We": (0, 0), "chi+": (0, 0), "chi-": (1, 1), "V": (3, 3), "S": (0, 0),
                  "Vxchi": (2, 2), "Sxchi": (0, 1)},
    "a quarter": {"W0": (0, 1), "We": (0, 0), "chi+": (0, 0), "chi-": (1, 1), "V": (1, 1), "S": (0, 0),
                  "Vxchi": (0, 0), "Sxchi": (0, 1)},
    "a third":   {"W0": (0, 1), "We": (0, 0), "V": (1, 1), "S": (0, 0)},
}
PREDICT_H0 = {"W0": 1, "We": 0, "chi+": 0, "chi-": 0, "V": 0, "S": 0, "Vxchi": 0, "Sxchi": 1}
TWIST = {"W0": "We", "We": "W0", "chi+": "chi-", "chi-": "chi+", "V": "S", "S": "V", "Vxchi": "Sxchi", "Sxchi": "Vxchi"}


def setup(run):
    """Everything about one run that the scripts of this folder share: psi, the turn, the axis, the relators, the bundles."""
    psi_a, psi_b = psi_of(run)
    good = lift_of(run)
    check(len(good) >= 1, "no order of the lifts carries psi on " + run)
    check(good[0][0] == "later letters on the left", "the product with later letters on the left fails on " + run)
    U = good[0][1]
    C = rotation_of(U)
    if len(good) == 2:
        check(rotation_of(good[1][1]) == C, "the two orders give two turns on " + run)
    tr2 = U[0] * R2(2) * U[0] * R2(2)                           # (tr U)^2, an element of Q(sqrt 2)
    check(tr2.q == 0, "(tr U)^2 not rational on " + run)
    trC = C[0][0] + C[1][1] + C[2][2]
    check(int(tr2.p) - 1 == trC, "tr C is not (tr U)^2 - 1 on " + run)
    cls, n = CLASS_OF_TRACE[trC]
    ab = [[psi_a.count(1) - psi_a.count(-1), psi_a.count(2) - psi_a.count(-2)],
          [psi_b.count(1) - psi_b.count(-1), psi_b.count(2) - psi_b.count(-2)]]
    kept = []
    for pq in ((0, 1), (1, 0), (1, 1)):
        sgn = lambda w: (-1) ** sum(pq[abs(g) - 1] for g in w)
        if sgn(psi_a) == (-1) ** pq[0] and sgn(psi_b) == (-1) ** pq[1]:
            kept.append(pq)
    kept_by_C = [pq for pq in ((0, 1), (1, 0), (1, 1))
                 if all(C[r][AXIS_OF_PARITY[pq]] == 0 for r in range(3) if r != AXIS_OF_PARITY[pq])]
    check(kept == kept_by_C, "the parities psi keeps are not the axes C keeps on " + run)
    relators_open = [reduce_word((3, 1, -3) + inverse(psi_a)), reduce_word((3, 2, -3) + inverse(psi_b))]
    relators = relators_open + [(3,) * (2 * n)] if n else None
    minusC = mat_neg(C)
    reps = [("W0", "W0", {1: [[1]], 2: [[1]], 3: [[1]]}), ("We", "We", {1: [[1]], 2: [[1]], 3: [[-1]]})]
    for pq in kept:
        sa, sb = (-1) ** pq[0], (-1) ** pq[1]
        tag = "(%d,%d)" % pq
        reps.append(("chi+", "chi+" + tag, {1: [[sa]], 2: [[sb]], 3: [[1]]}))
        reps.append(("chi-", "chi-" + tag, {1: [[sa]], 2: [[sb]], 3: [[-1]]}))
    reps.append(("V", "V", {1: DIAG_A, 2: DIAG_B, 3: minusC}))
    reps.append(("S", "S", {1: DIAG_A, 2: DIAG_B, 3: C}))
    for pq in kept:
        sa, sb = (-1) ** pq[0], (-1) ** pq[1]
        tag = "(%d,%d)" % pq
        reps.append(("Vxchi", "Vxchi" + tag, {1: kron(DIAG_A, [[sa]]), 2: kron(DIAG_B, [[sb]]), 3: minusC}))
        reps.append(("Sxchi", "Sxchi" + tag, {1: kron(DIAG_A, [[sa]]), 2: kron(DIAG_B, [[sb]]), 3: C}))
    return {"run": run, "U": U, "tr2": int(tr2.p), "C": C, "cls": cls, "n": n, "psi": (psi_a, psi_b), "ab": ab,
            "kept": kept, "relators_open": relators_open, "relators": relators, "reps": reps}


def exchanged_plane(st):
    """Not on the task's list. On a quarter turn psi exchanges the two parities it does not keep. The plane with one
    direction for each of the two, a and b acting by the two signs and T exchanging the directions, is a
    representation of Gamma(run, 2) (it is the sign of one of the two on the two-sided cover, induced)."""
    others = [pq for pq in ((0, 1), (1, 0), (1, 1)) if pq not in st["kept"]]
    (p1, q1), (p2, q2) = others
    return {1: [[(-1) ** p1, 0], [0, (-1) ** p2]], 2: [[(-1) ** q1, 0], [0, (-1) ** q2]], 3: [[0, 1], [1, 0]]}


def main():
    lines = []
    out = lines.append
    runs = necklaces(MAX_ADDS)
    out("odd runs of at most %d adds, one for each cyclic word: %d" % (MAX_ADDS, len(runs)))
    table = []
    counts = {}
    order_seen = {"later letters on the left": 0, "later letters on the right": 0}
    sign_total = [0, 0]
    for run in runs:
        for name, _ in lift_of(run):
            order_seen[name] += 1
        st = setup(run)
        psi_a, psi_b = st["psi"]
        cls, n, C, ab, kept = st["cls"], st["n"], st["C"], st["ab"], st["kept"]
        counts[cls] = counts.get(cls, 0) + 1
        if n is None:
            out("%-7s |tr U|^2 = %d  a half turn: no hand, left out; psi_ab = %s, trace %d"
                % (run, st["tr2"], ab, ab[0][0] + ab[1][1]))
            continue
        relators_open, relators, reps = st["relators_open"], st["relators"], st["reps"]
        inv = invariants_3x3([[sum(1 for g in r if g == k) - sum(1 for g in r if g == -k) for k in (1, 2, 3)]
                              for r in relators])
        check(0 not in inv, "infinite first homology on " + run)
        order = 1
        for d in inv:
            order *= d
        check(order == 2 * n * (ab[0][0] + ab[1][1]), "the order of the first homology is not 2n tr psi on " + run)
        check(ab[0][0] * ab[1][1] - ab[0][1] * ab[1][0] == -1, "det psi_ab is not -1 on " + run)
        out("%-7s |tr U|^2 = %d  %-9s n = %d  psi(a) = %s  psi(b) = %s  kept %s  H_1 = %s"
            % (run, st["tr2"], cls, n, show(psi_a), show(psi_b), kept or "none", inv))
        # the lines of the list are ALL the real lines of the group: its sign characters number 2^(even factors) - 1
        signs = 2 ** sum(1 for d in inv if d % 2 == 0) - 1
        check(signs == 1 + 2 * len(kept), "the group has sign characters that are not We or a kept parity, on " + run)
        sign_total[0] += signs
        sign_total[1] += 1 + 2 * len(kept)
        res = {}
        dropped = []
        for kind, name, rho in reps:
            if not is_rep(rho, relators):
                dropped.append(name)
                continue
            h0, h1 = h0_h1(rho, relators)
            h0o, h1o = h0_h1(rho, relators_open)
            onl = value_on_l(rho, relators)
            res[name] = (kind, h0, h1, h1o, rho)
            check(h0 == h0o, "H^0 differs between open and closed, %s on %s" % (name, run))
            check((h1, h1o) == PREDICT[cls][kind], "closed formula fails, %s on %s: got %s" % (name, run, (h1, h1o)))
            check(h0 == PREDICT_H0[kind], "H^0 formula fails, %s on %s" % (name, run))
            # every class of a W on which F2 fixes nothing is told by its value on l
            if kind in ("chi+", "chi-", "V", "S"):
                check(onl == h1, "the value on l does not tell the classes, %s on %s" % (name, run))
            out("    %-12s dim %d  H^0 %d  H^1 closed %d  open %d  rank of f(l) on cocycles %d" % (name, len(rho[1]), h0, h1, h1o, onl))
        check(not dropped, "dropped on %s: %s" % (run, dropped))
        out("    dropped as not a representation: %s" % (dropped or "none"))
        # the cell count (E9): h0(W) - h1(W) + h1(W x We) - h0(W x We) = 2 dim W^T - dim W^(TT)
        for name, (kind, h0, h1, h1o, rho) in res.items():
            twin = name.replace(kind, TWIST[kind], 1)
            d = len(rho[1])
            fixT = d - rank(mat_add(rho[3], mat_neg(eye(d))))
            fixTT = d - rank(mat_add(mat_mul(rho[3], rho[3]), mat_neg(eye(d))))
            lhs = h0 - h1 + res[twin][2] - res[twin][1]
            check(lhs == 2 * fixT - fixTT, "the cell count fails, %s on %s: %d against %d" % (name, run, lhs, 2 * fixT - fixTT))
        gauge_i = res["S"][2]
        gauge_ii = 24 * res["W0"][2]
        gauge_iii = [(pq, 12 * res["W0"][2] + 12 * res["chi+(%d,%d)" % pq][2], 12 * res["W0"][2] + 12 * res["chi-(%d,%d)" % pq][2]) for pq in kept]
        out("    (i) %d  (ii) %d  (iii) %s" % (gauge_i, gauge_ii, "; ".join("parity %s: T -> 1 gives %d, T -> the sign gives %d" % t for t in gauge_iii) or "no parity kept, no instance"))
        if cls == "a quarter":
            plane = exchanged_plane(st)
            check(is_rep(plane, relators), "the exchanged plane is not a representation on " + run)
            ph0, ph1 = h0_h1(plane, relators)
            _, ph1o = h0_h1(plane, relators_open)
            out("    not on the list: the plane of the two parities the run exchanges (T T = 1 on it): H^0 %d  H^1 closed %d  open %d" % (ph0, ph1, ph1o))
        table.append((run, n, cls, inv, kept, res))
    out("")
    out("the product of the lifts carries psi: with later letters on the left on %d of %d runs, on the right on %d"
        % (order_seen["later letters on the left"], len(runs), order_seen["later letters on the right"]))
    out("by class of the turn: " + ", ".join("%s %d" % (k, counts.get(k, 0)) for k in ("nothing", "a quarter", "a third", "a half")))
    out("runs with a hand: %d" % len(table))
    out("non-zero dim H^1 on the closed runs:")
    for run, n, cls, inv, kept, res in table:
        nz = ["%s %d" % (name, v[2]) for name, v in res.items() if v[2]]
        out("    %-7s n = %d: %s" % (run, n, ", ".join(nz) or "none"))
    out("non-trivial sign characters of the 11 groups, counted from the first homology: %d; We and the chi of the list: %d"
        % (sign_total[0], sign_total[1]))
    out("runs on which H^1 of V is zero: %d" % sum(1 for t in table if t[5]["V"][2] == 0))
    out("runs on which H^1 of S, W0, We and every chi^+ is zero: %d of %d" % (
        sum(1 for t in table if all(v[2] == 0 for name, v in t[5].items() if v[0] in ("S", "W0", "We", "chi+"))), len(table)))
    out("the closed and the open run differ only at W0 and at S x chi: %s" % all(
        (v[2] == v[3]) == (v[0] not in ("W0", "Sxchi")) for t in table for v in t[5].values()))
    # other axes: the odd multiples 3 n and 5 n of the least axis, on the runs of the list
    for mult in (3, 5):
        not_rep = off = 0
        for run, n, cls, inv, kept, res in table:
            st = setup(run)
            rel = st["relators_open"] + [(3,) * (2 * n * mult)]
            for kind, name, rho in st["reps"]:
                if not is_rep(rho, rel):
                    not_rep += 1
                    continue
                h0, h1 = h0_h1(rho, rel)
                off += (h1 != PREDICT[cls][kind][0]) or (h0 != PREDICT_H0[kind])
        out("with the axis %d n in place of n on the %d runs: bundles that are not representations: %d; cells off the closed formula: %d"
            % (mult, len(table), not_rep, off))
        check(not_rep == 0 and off == 0, "the axis %d n gives another row" % mult)
    # further than the list: every odd run of at most REACH adds, closed and open, against the closed formula
    far = {}
    far_bad = 0
    for run in necklaces(REACH):
        if len(run) <= MAX_ADDS:
            continue
        st = setup(run)
        key = (len(run), st["cls"])
        far[key] = far.get(key, 0) + 1
        if st["n"] is None:
            continue
        for kind, name, rho in st["reps"]:
            ok = is_rep(rho, st["relators"])
            if ok:
                h0, h1 = h0_h1(rho, st["relators"])
                _, h1o = h0_h1(rho, st["relators_open"])
                ok = (h1, h1o) == PREDICT[st["cls"]][kind] and h0 == PREDICT_H0[kind]
            far_bad += not ok
    out("beyond the list, runs of %d to %d adds: %s" % (MAX_ADDS + 1, REACH, "; ".join(
        "%d adds %s %d" % (k[0], k[1], v) for k, v in sorted(far.items()))))
    out("of them with a hand: %d; bundles whose closed or open H^1 or whose H^0 is not that of the closed formula: %d"
        % (sum(v for k, v in far.items() if k[1] != "a half"), far_bad))
    check(far_bad == 0, "the closed formula fails beyond the list")
    out("comparisons that failed: %d" % len(FAIL))
    for f in FAIL:
        out("    FAILED: " + f)
    # the table, one column per W; a parity not kept has '-'
    cols = (["W0", "We"] + ["chi%s(%d,%d)" % (s, p, q) for (p, q) in ((0, 1), (1, 0), (1, 1)) for s in "+-"] + ["V", "S"]
            + ["%sxchi(%d,%d)" % (w, p, q) for (p, q) in ((0, 1), (1, 0), (1, 1)) for w in "VS"])
    for which, idx in (("h1", 2), ("h0", 1)):
        with open(HERE / ("own_%s_table.tsv" % which), "w") as f:
            f.write("\t".join(["run", "class", "n", "H1_invariants"] + cols) + "\n")
            for run, n, cls, inv, kept, res in table:
                f.write("\t".join([run, cls, str(n), "x".join(map(str, inv))] + [str(res[c][idx]) if c in res else "-" for c in cols]) + "\n")
    print("\n".join(lines))
    return 1 if FAIL else 0


def show(w):
    return "".join({1: "a", 2: "b", -1: "A", -2: "B"}[g] for g in w)


if __name__ == "__main__":
    sys.exit(main())
