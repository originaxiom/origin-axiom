"""K3, the hostile reader: the three gauge statements computed in the fields' own groups (exact; no data).

A route neither blind computation used. Both took (i) = dim H^1(S) and (iii) = 12 dim H^1(W0) + 12 dim H^1(chi) from
the task. Here no bundle W and no cocycle is written. A field is a homomorphism rho of Gamma(run, n) into the
quaternions of length 1, or into the 5 x 5 unitary matrices. A first-order motion is rho(g) (1 + e xi_g), e e = 0,
with xi_g in the group's own algebra, such that every relator still comes out as it did, to first order: the relators
are multiplied out in the group over the numbers a + e b. From the solutions the ones that only conjugate rho are
taken away. What is left is the number of first-order motions of the flat field, gauge apart.

Part 1, (i): the state a -> i, b -> j, T -> U in the quaternions over Q(sqrt 2), xi in the imaginary quaternions.
        Also printed: U^(2n), and (i U)^(2n) for the quarter phase, which B2064's theorem 1 asks to be -1.
Part 2, (ii) and (iii): the still field, the sign s = diag(1,1,1,-1,-1) on a kept parity with T -> 1 and with T -> s,
        xi in su(5) (24 real dimensions for each generator, 72 unknowns).
Part 3, past first order, for (iii) with T -> s: for ANY involution s' conjugate to s the map
        g -> (s' s)^z(g) s^[chi(g) = -1]      (z a whole-number cocycle with values in chi^-)
        is a flat SU(5) field, equal to the sign field at s' = s. Tested with two s' made by Cayley's transform from
        matrices with no special form, in exact fractions. The s' form a space of 12 dimensions, and the tangent at
        s' = s is every one of the 12 directions at once.
Part 4: how many of the 12 parameters are left when fields that differ by a gauge transformation are counted once:
        the rank of K -> [K, X] for K in the algebra of the group that keeps the sign field and X one of the 12.

    python3 own_first_order.py > own_first_order_out.txt        (numpy for part 2; about a minute)
"""
import pathlib
import sys
from fractions import Fraction as Fr

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import own_affine as base      # noqa: E402
import own_count as cnt        # noqa: E402

R2, ZERO, ONE = base.R2, base.ZERO, base.ONE
FAULTS = []


def need(ok, what):
    if not ok:
        FAULTS.append(what)


# ------------------------------------------------------------------ part 1: the quaternions over Q(sqrt 2)
def r2_inv(x):
    n = x.p * x.p - 2 * x.q * x.q
    return R2(x.p / n, -x.q / n)


def rank_r2(rows):
    M = [list(r) for r in rows]
    rk = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if not (M[i][c] == ZERO)), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = r2_inv(M[rk][c])
        M[rk] = [x * inv for x in M[rk]]
        for i in range(len(M)):
            if i != rk and not (M[i][c] == ZERO):
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk


QZERO = (ZERO, ZERO, ZERO, ZERO)
UNITS = (base.QI, base.QJ, base.QK)


def qadd(x, y):
    return tuple(s + t for s, t in zip(x, y))


def qneg(x):
    return tuple(-s for s in x)


def dual_gen(q, slot):
    """q (1 + e xi), xi = x1 i + x2 j + x3 k unknown: (q, the nine coefficients of e)"""
    D = [QZERO] * 9
    for c in range(3):
        D[3 * slot + c] = base.qmul(q, UNITS[c])
    return q, D


def dual_mul(x, y):
    (q1, D1), (q2, D2) = x, y
    return base.qmul(q1, q2), [qadd(base.qmul(D1[k], q2), base.qmul(q1, D2[k])) for k in range(9)]


def dual_inv(x):
    q, D = x
    qc = base.qconj(q)
    return qc, [qneg(base.qmul(base.qmul(qc, D[k]), qc)) for k in range(9)]


def state_motions(st):
    """first-order motions of the state on Gamma(run, n): (solutions, conjugations, U^(2n) as +1 or -1)"""
    U = st["U"]
    gens = {1: dual_gen(base.QI, 0), 2: dual_gen(base.QJ, 1), 3: dual_gen(U, 2)}
    rows = []
    power = None
    for r in st["relators"]:
        val = (base.Q1, [QZERO] * 9)
        for g in r:
            val = dual_mul(val, gens[g] if g > 0 else dual_inv(gens[-g]))
        q, D = val
        if base.qeq(q, base.Q1):
            sign = 1
        elif base.qeq(q, qneg(base.Q1)):
            sign = -1
        else:
            need(False, "a relator is not +1 or -1 in the quaternions on " + st["run"])
            sign = 0
        if len(set(r)) == 1:
            power = sign
        else:
            need(sign == 1, "T x T^-1 = psi(x) fails in the quaternions on " + st["run"])
        for comp in range(4):
            rows.append([D[k][comp] for k in range(9)])
    solutions = 9 - rank_r2(rows)
    orbit = []
    for eta in UNITS:
        vec = []
        for q in (base.QI, base.QJ, U):
            xi = qadd(base.qmul(base.qmul(base.qconj(q), eta), q), qneg(eta))
            need(xi[0] == ZERO, "a conjugation leaves the algebra")
            vec.extend(xi[1:])
        orbit.append(vec)
    return solutions, rank_r2(orbit), power


def state_motions_cover(st):
    """the same on the two-sided cover, <a, b, s | s a s^-1 = psi(psi(a)), s b s^-1 = psi(psi(b)), s^n = 1>, s -> U U"""
    psi_a, psi_b = st["psi"]

    def twice(w):
        out = []
        for g in w:
            img = psi_a if abs(g) == 1 else psi_b
            out.extend(img if g > 0 else base.inverse(img))
        return base.reduce_word(out)
    UU = base.qmul(st["U"], st["U"])
    relators = [base.reduce_word((3, 1, -3) + base.inverse(twice(psi_a))),
                base.reduce_word((3, 2, -3) + base.inverse(twice(psi_b))), (3,) * st["n"]]
    gens = {1: dual_gen(base.QI, 0), 2: dual_gen(base.QJ, 1), 3: dual_gen(UU, 2)}
    rows = []
    for r in relators:
        val = (base.Q1, [QZERO] * 9)
        for g in r:
            val = dual_mul(val, gens[g] if g > 0 else dual_inv(gens[-g]))
        q, D = val
        need(base.qeq(q, base.Q1) or base.qeq(q, qneg(base.Q1)), "a relator of the cover is not +1 or -1 on " + st["run"])
        for comp in range(4):
            rows.append([D[k][comp] for k in range(9)])
    orbit = []
    for eta in UNITS:
        vec = []
        for q in (base.QI, base.QJ, UU):
            vec.extend(qadd(base.qmul(base.qmul(base.qconj(q), eta), q), qneg(eta))[1:])
        orbit.append(vec)
    return 9 - rank_r2(rows), rank_r2(orbit)


# ------------------------------------------------------------------ part 2: su(5), complex 5 x 5 as real 10 x 10
def real_form(re, im):
    top = np.hstack([re, -im])
    return np.vstack([top, np.hstack([im, re])]).astype(np.int64)


def su5_basis():
    out, kind = [], []
    Z = np.zeros((5, 5), dtype=np.int64)
    for j in range(5):
        for k in range(j + 1, 5):
            A = Z.copy()
            A[j, k], A[k, j] = 1, -1
            out.append(real_form(A, Z))
            kind.append(("real", j, k))
            S = Z.copy()
            S[j, k], S[k, j] = 1, 1
            out.append(real_form(Z, S))
            kind.append(("imag", j, k))
    for j in range(4):
        D = Z.copy()
        D[j, j], D[4, 4] = 1, -1
        out.append(real_form(Z, D))
        kind.append(("diag", j, 4))
    return out, kind


BASIS, BASIS_KIND = su5_basis()
SIGN5 = np.diag([1, 1, 1, -1, -1]).astype(np.int64)
ID5 = np.eye(5, dtype=np.int64)
Z5 = np.zeros((5, 5), dtype=np.int64)
ID10 = np.eye(10, dtype=np.int64)


def field_motions(images, relators):
    """images: generator -> real 5 x 5 orthogonal whole-number matrix. Returns (is a field, solutions, conjugations)."""
    mats = {g: real_form(images[g], Z5) for g in (1, 2, 3)}
    n = len(BASIS)
    gens = {}
    for g in (1, 2, 3):
        D = np.zeros((3 * n, 10, 10), dtype=np.int64)
        for k in range(n):
            D[(g - 1) * n + k] = mats[g] @ BASIS[k]
        gens[g] = (mats[g], D)
        Mi = mats[g].T
        gens[-g] = (Mi, -(Mi @ D @ Mi))
    rows, holds = [], True
    for r in relators:
        M, D = ID10.copy(), np.zeros((3 * n, 10, 10), dtype=np.int64)
        for g in r:
            M2, D2 = gens[g]
            D = D @ M2 + M @ D2
            M = M @ M2
        holds = holds and bool((M == ID10).all())
        flat = D.reshape(3 * n, 100).T                         # 100 equations, 3n unknowns
        rows.extend(tuple(int(x) for x in row) for row in flat if row.any())
    rows = [list(r) for r in sorted(set(rows))]                # the same equation is not kept twice
    solutions = 3 * n - (base.rank(rows) if rows else 0)
    orbit = []
    for eta in BASIS:
        vec = []
        for g in (1, 2, 3):
            vec.extend(int(x) for x in (mats[g].T @ eta @ mats[g] - eta).reshape(-1))
        orbit.append(vec)
    return holds, solutions, base.rank(orbit)


# ------------------------------------------------------------------ part 3: exact complex 5 x 5 as real 10 x 10 fractions
def fmat(rows):
    return [[Fr(x) for x in r] for r in rows]


def fmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def finv(A):
    n = len(A)
    M = [list(r) + [Fr(int(i == j)) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        piv = next(i for i in range(c, n) if M[i][c] != 0)
        M[c], M[piv] = M[piv], M[c]
        lead = M[c][c]
        M[c] = [x / lead for x in M[c]]
        for i in range(n):
            if i != c and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return [r[n:] for r in M]


def fpow(A, k):
    out = fmat(ID10.tolist())
    step = A if k >= 0 else finv(A)
    for _ in range(abs(k)):
        out = fmul(out, step)
    return out


def ftrace_complex(A):
    """the real part of the trace of the complex 5 x 5 matrix that the real 10 x 10 matrix A stands for"""
    return sum(A[i][i] for i in range(5))


def skew_hermitian(seed):
    """a skew-Hermitian 5 x 5 matrix with small whole entries and no special form, in real form"""
    re, im = [[0] * 5 for _ in range(5)], [[0] * 5 for _ in range(5)]
    for j in range(5):
        im[j][j] = (seed + 2 * j) % 5 - 2
        for k in range(j + 1, 5):
            x, y = (seed + 3 * j + k) % 5 - 2, (2 * seed + j + 2 * k) % 5 - 2
            re[j][k], re[k][j] = x, -x
            im[j][k], im[k][j] = y, y
    return fmat(real_form(np.array(re), np.array(im)).tolist())


def cayley(A):
    one = fmat(ID10.tolist())
    minus = [[one[i][j] - A[i][j] for j in range(10)] for i in range(10)]
    plus = [[one[i][j] + A[i][j] for j in range(10)] for i in range(10)]
    return fmul(minus, finv(plus))


def family_holds(st, pq, sprime):
    """the relators in g -> (s' s)^z(g) s^[chi(g) = -1]; returns (relators hold, z, z(l), rho(l) is not 1)"""
    sa, sb = (-1) ** pq[0], (-1) ** pq[1]
    rho = {1: [[sa]], 2: [[sb]], 3: [[-1]]}
    rows = []
    for r in st["relators"]:
        rows.extend(base.affine_word(rho, r)[1])
    cocycles = cnt.kernel_basis(rows, 3)
    z = next(v for v in cocycles if cnt.affine_value(rho, v, (1, 2, -1, -2))[1][0] != 0)
    zl = cnt.affine_value(rho, z, (1, 2, -1, -2))[1][0]
    s = fmat(real_form(SIGN5, Z5).tolist())
    one = fmat(ID10.tolist())
    R = fmul(sprime, s)
    img = {}
    for g, chi in ((1, sa), (2, sb), (3, -1)):
        m = fmul(fpow(R, z[g - 1]), s if chi == -1 else one)
        img[g], img[-g] = m, finv(m)
    ok = True
    for r in st["relators"]:
        val = one
        for g in r:
            val = fmul(val, img[g])
        ok = ok and val == one
    val = one
    for g in (1, 2, -1, -2):
        val = fmul(val, img[g])
    ok = ok and val == fpow(R, zl)
    unitary = all(fmul(img[g], [list(c) for c in zip(*img[g])]) == one for g in (1, 2, 3))
    return ok and unitary, z, zl, val != one, ftrace_complex(val)


def main():
    out = print
    runs = [base.setup(r) for r in base.necklaces(base.MAX_ADDS)]
    hand = [st for st in runs if st["n"]]

    out("Part 1. (i) the state in the quaternions, a -> i, b -> j, T -> U: first-order motions on Gamma(run, n)")
    zero_i = 0
    minus_one = 0
    for st in hand:
        sol, orb, power = state_motions(st)
        quarter = power * (-1) ** st["n"]                      # (i U)^(2n) = (-1)^n U^(2n)
        minus_one += quarter == -1
        zero_i += sol - orb == 0
        out("   %-7s n = %d  U^(2n) = %+d  (iU)^(2n) = %+d   solutions %d, of which conjugations %d: left %d"
            % (st["run"], st["n"], power, quarter, sol, orb, sol - orb))
    out("   left 0 on %d of %d runs; with the quarter phase the doublet goes round T^(2n) as -1 on %d of %d"
        % (zero_i, len(hand), minus_one, len(hand)))
    need(zero_i == len(hand), "(i) is not zero somewhere")
    out("   the same on the two-sided cover (a, b and s = T T only; the turn of orientation is not asked to be kept):")
    cover = []
    for st in hand:
        sol, orb = state_motions_cover(st)
        cover.append(sol - orb)
        out("   %-7s n = %d  solutions %d, of which conjugations %d: left %d" % (st["run"], st["n"], sol, orb, sol - orb))
    out("   left on the cover: %s; the number of directions the turn keeps (3 unturned, 1 otherwise) on %d of %d"
        % (cover, sum(1 for st, c in zip(hand, cover) if c == (3 if st["n"] == 1 else 1)), len(hand)))
    need(all(c == (3 if st["n"] == 1 else 1) for st, c in zip(hand, cover)), "the cover does not have 3, 1, 1")

    out("")
    out("Part 2. (ii), (iii) in the 5 x 5 unitary matrices, xi in su(5): solutions, conjugations, what is left")
    tally = {"still": [], "T -> 1": [], "T -> s": []}
    for st in hand:
        ok, sol, orb = field_motions({1: ID5, 2: ID5, 3: ID5}, st["relators"])
        need(ok, "the still field fails a relator")
        tally["still"].append(sol - orb)
        line = "   %-7s still: %d - %d = %d" % (st["run"], sol, orb, sol - orb)
        for pq in st["kept"]:
            a = SIGN5 if pq[0] else ID5
            b = SIGN5 if pq[1] else ID5
            for name, t in (("T -> 1", ID5), ("T -> s", SIGN5)):
                ok, sol, orb = field_motions({1: a, 2: b, 3: t}, st["relators"])
                need(ok, "a sign field fails a relator on " + st["run"])
                tally[name].append(sol - orb)
                line += ";  sign on (%d,%d), %s: %d - %d = %d" % (pq[0], pq[1], name, sol, orb, sol - orb)
        out(line)
    out("   the still field: left 0 on %d of %d runs" % (tally["still"].count(0), len(tally["still"])))
    out("   the sign on a kept parity, T -> 1: left 0 on %d of %d pairs" % (tally["T -> 1"].count(0), len(tally["T -> 1"])))
    out("   the sign on a kept parity, T -> the sign: left 12 on %d of %d pairs" % (tally["T -> s"].count(12), len(tally["T -> s"])))
    need(set(tally["still"]) == {0} and set(tally["T -> 1"]) == {0} and set(tally["T -> s"]) == {12}, "part 2 is not 0, 0, 12")

    out("")
    out("Part 3. past first order: g -> (s' s)^z(g) s^[chi(g) = -1] for two s' = g s g^-1, g by Cayley's transform")
    s = fmat(real_form(SIGN5, Z5).tolist())
    primes = []
    for seed in (1, 2):
        g = cayley(skew_hermitian(seed))
        sp = fmul(fmul(g, s), finv(g))
        need(fmul(sp, sp) == fmat(ID10.tolist()), "s' is not an involution")
        need(fmul(g, [list(c) for c in zip(*g)]) == fmat(ID10.tolist()), "Cayley's transform is not unitary")
        primes.append(sp)
    good = pairs = 0
    for st in hand:
        for pq in st["kept"]:
            pairs += 1
            res = [family_holds(st, pq, sp) for sp in primes]
            ok = all(r[0] and r[3] for r in res) and res[0][4] != res[1][4]
            good += ok
            out("   %-7s chi-(%d,%d): z(a), z(b), z(T) = %s, z(l) = %d; relators hold for both s': %s; rho(l) = (s' s)^z(l) is not 1: %s; Re tr rho(l) = %s and %s"
                % (st["run"], pq[0], pq[1], res[0][1], res[0][2], all(r[0] for r in res), all(r[3] for r in res), res[0][4], res[1][4]))
    out("   pairs of a run and a kept parity: %d; a flat field for both s', not conjugate to each other: %d" % (pairs, good))
    need(good == pairs == 8, "part 3 fails")

    out("")
    out("Part 4. the 12 directions and the group that keeps the sign field")
    keep = [B for B in BASIS if (real_form(SIGN5, Z5) @ B == B @ real_form(SIGN5, Z5)).all()]
    turn = [B for B in BASIS if (real_form(SIGN5, Z5) @ B == -(B @ real_form(SIGN5, Z5))).all()]
    out("   generators of su(5) that commute with the sign: %d; that it turns over: %d" % (len(keep), len(turn)))
    ranks = []
    for coeffs in ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], [3, -1, 4, 1, -5, 9, 2, -6, 5, 3, -5, 8]):
        X = sum(c * B for c, B in zip(coeffs, turn))
        ranks.append(base.rank([[int(v) for v in (K @ X - X @ K).reshape(-1)] for K in keep]))
    out("   rank of K -> [K, X] on the %d commuting generators, at two X with no special form: %s" % (len(keep), ranks))
    # two invariants on the subfamily of rotations by t1 in the plane (1,4) and t2 in the plane (2,5):
    # tr R = 1 + 2 cos 2t1 + 2 cos 2t2, tr R R = 1 + 2 cos 4t1 + 2 cos 4t2, R = s' s the rotation by 2 t1, 2 t2
    c1, s1, c2, s2 = Fr(3, 5), Fr(4, 5), Fr(5, 13), Fr(12, 13)                 # cos and sin of 2 t1 and of 2 t2
    jac = 64 * s1 * s2 * (c2 - c1)                                             # the Jacobian of (tr R, tr R R) in (t1, t2)
    out("   on the rotations by t1, t2 in the planes (1,4), (2,5): the Jacobian of (tr R, tr R R) at cos 2t1 = 3/5, cos 2t2 = 5/13 is %s: not 0" % jac)
    left = len(turn) - max(ranks)
    out("   so of the %d parameters, %d are left when fields that differ by a gauge transformation are counted once" % (len(turn), left))
    need(len(keep) == 12 and len(turn) == 12 and max(ranks) == 10 and jac != 0, "part 4 fails")

    out("")
    out("faults: %d" % len(FAULTS))
    for f in FAULTS:
        out("   FAULT: " + f)
    return 1 if FAULTS else 0


if __name__ == "__main__":
    sys.exit(main())
