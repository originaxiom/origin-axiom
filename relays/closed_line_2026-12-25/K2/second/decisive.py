"""K2, second computation: the decisive script (standard library only; exact; no SnapPy, Regina or GAP; no data).

It recomputes the lines the result rests on and prints each on a line starting "DECISIVE:".  It reads two kept files
of this folder: closings_table.tsv (made by closings.py with SnapPy and Regina) and certificates_out.txt (made by
certificates.py).  What it recomputes itself:

  1. the number of classes of odd runs of up to 8 adds, by listing them and by Burnside's lemma;
  2. each run's turn of the cube, three ways (signs and classes of (Z/2)^2 on the words psi(a), psi(b); the same letter
     by letter with no word written; integer quaternions), and its least axis, two ways (the order of C C; the least n
     with (-U U)^n = -1 in integer quaternions);
  3. the columns of the kept table that need no triangulation: run, adds, swaps, turn, n, cover word, and the two
     first homologies, from 2 x 2 integer matrices;
  4. from the kept lengths: that the closings marked not hyperbolic are exactly those with n times the length of T T
     at most 6;
  5. for the three smallest closings that are not hyperbolic, F (n = 3), LF (n = 2), FFF (n = 1): that a a and b b
     commute in Gamma(run, n) (a certificate checked by free reduction) and that an explicit homomorphism to whole-number
     matrices sends them to two shifts that are not proportional.  So they generate a free abelian group of rank 2, which the group
     of a closed hyperbolic orbifold does not contain (known mathematics, as cited in RESULT.md).

  6. three exact counts used for the free parameters: the dimension of the space of quadratic forms kept by the point
     group of the two flat closings; the trace of a b on the plane of shifts in the model of LF; the dimension of the
     first cohomology of Gamma(LLLLFFF, 1) with coefficients in a line turned over by a sign.

Exit status 0 if every line holds, 1 otherwise.
"""
import pathlib
import sys
from fractions import Fraction

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import runs                                                                                   # noqa: E402

A, B = runs.A, runs.B
CODE = {"a": A, "A": -A, "b": B, "B": -B}
OK = []


def say(ok, text):
    OK.append(bool(ok))
    print("DECISIVE: %s: %s" % ("holds" if ok else "FAILS", text))


# ---- 2. the least axis from integer quaternions ----------------------------------------------------------------------
def axis_from_quaternions(run, limit=12):
    """The least n with (-U U)^n = -1, U = q / sqrt(N), q the integer product of the letters' lifts; 0 if none."""
    _, q = runs.lift_trace_squared(run)
    N = sum(x * x for x in q)
    step = tuple(-x for x in runs.hmul(q, q))            # N times (-U U)
    p, scale = (1, 0, 0, 0), 1
    for n in range(1, limit + 1):
        p, scale = runs.hmul(p, step), scale * N
        if p == (-scale, 0, 0, 0):
            return n
    return 0


# ---- 5. the certificates ---------------------------------------------------------------------------------------------
def parse(s):
    return () if s == "1" else tuple(CODE[c] for c in s)


def power_of_psi(run, k):
    f = runs.psi(run)
    out = ((A,), (B,))
    for _ in range(k):
        out = runs.compose(f, out)
    return out


def certificate_holds(run, n, target, entries):
    """True if the product of  g (w^-1 psi^(2n)(w))^e g^-1  over the entries is the target after free reduction."""
    Psi = power_of_psi(run, 2 * n)
    out = ()
    for g, w, e in entries:
        rel = runs.reduce(runs.inverse(w) + runs.substitute(w, *Psi))
        if e < 0:
            rel = runs.inverse(rel)
        out = runs.reduce(out + g + rel + runs.inverse(g))
    return out == target


def read_certificates():
    out = {}
    for line in (HERE / "certificates_out.txt").read_text().splitlines():
        run, n, target, *entries = line.split()
        out[run] = (int(n), parse(target), [(parse(g), parse(w), 1 if e == "+" else -1) for g, w, e in (x.split(":") for x in entries)])
    return out


def mat_mul(P, Q):
    k = len(P)
    return [[sum(P[i][t] * Q[t][j] for t in range(k)) for j in range(k)] for i in range(k)]


def mat_inv(M):
    k = len(M)
    rows = [[Fraction(x) for x in M[i]] + [Fraction(int(i == j)) for j in range(k)] for i in range(k)]
    for c in range(k):
        p = next(r for r in range(c, k) if rows[r][c] != 0)
        rows[c], rows[p] = rows[p], rows[c]
        rows[c] = [x / rows[c][c] for x in rows[c]]
        for r in range(k):
            if r != c and rows[r][c] != 0:
                rows[r] = [x - rows[r][c] * y for x, y in zip(rows[r], rows[c])]
    return [[int(x) if x.denominator == 1 else x for x in row[k:]] for row in rows]


def identity(k):
    return [[int(i == j) for j in range(k)] for i in range(k)]


def affine(R, v):
    return [list(R[i]) + [v[i]] for i in range(len(R))] + [[0] * len(R) + [1]]


def evaluate(word, Ma, Mb):
    table = {A: Ma, -A: mat_inv(Ma), B: Mb, -B: mat_inv(Mb)}
    out = identity(len(Ma))
    for g in word:
        out = mat_mul(out, table[g])
    return out


RA = [[1, 0, 0], [0, -1, 0], [0, 0, -1]]
RB = [[-1, 0, 0], [0, 1, 0], [0, 0, -1]]
MINUS_C = [[0, 0, -1], [-1, 0, 0], [0, -1, 0]]              # minus the tick's turn of the cube (e1 -> e2 -> e3 -> e1)
MINUS_ONE = [[-1, 0, 0], [0, -1, 0], [0, 0, -1]]
MODELS = {       # run: (matrix of a, matrix of b, matrix of T): motions of flat space, or of the plane for LF
    "F": (affine(RA, [1, 0, 1]), affine(RB, [-1, -1, 0]), affine(MINUS_C, [0, 0, 0])),
    "FFF": (affine(RA, [1, 0, 1]), affine(RB, [-1, -1, 0]), affine(MINUS_ONE, [0, 0, 0])),
    "LF": ([[1, -2, 2], [0, -1, 1], [0, 0, 1]], [[-1, 0, -1], [2, 1, 2], [0, 0, 1]], [[0, -1, 0], [1, 0, 0], [0, 0, 1]]),
}


def model_holds(run, n):
    """(the model obeys the three relators, the shifts of a a and b b or None)."""
    Ma, Mb, MT = MODELS[run]
    k = len(Ma)
    pa, pb = runs.psi(run)
    Ti = mat_inv(MT)
    obeys = (mat_mul(mat_mul(MT, Ma), Ti) == evaluate(pa, Ma, Mb) and mat_mul(mat_mul(MT, Mb), Ti) == evaluate(pb, Ma, Mb))
    P = identity(k)
    for _ in range(2 * n):
        P = mat_mul(P, MT)
    obeys = obeys and P == identity(k)
    shifts = []
    for M in (mat_mul(Ma, Ma), mat_mul(Mb, Mb)):
        if [row[:k - 1] for row in M[:k - 1]] != identity(k - 1):
            return obeys, None
        shifts.append([row[k - 1] for row in M[:k - 1]])
    return obeys, shifts


def not_proportional(u, v):
    if len(u) == 2:
        return u[0] * v[1] - u[1] * v[0] != 0
    return any(u[i] * v[j] - u[j] * v[i] != 0 for i in range(3) for j in range(i + 1, 3))


def rank_two(run, certificates, axis=None):
    """The whole certificate for one run; `axis` replaces the run's least axis (the control plants a wrong one)."""
    n, target, entries = certificates[run]
    n = axis if axis is not None else n
    commute = certificate_holds(run, n, target, entries)
    a2b2 = (A, A, B, B, -A, -A, -B, -B)
    is_commutator = target in (a2b2, runs.inverse(a2b2))
    obeys, shifts = model_holds(run, n)
    return commute and is_commutator and obeys and shifts is not None and not_proportional(*shifts), shifts


# ---- 6. exact counts for the free parameters --------------------------------------------------------------------------
def rank(M):
    M = [[Fraction(x) for x in row] for row in M]
    rk = 0
    for c in range(len(M[0])):
        p = next((r for r in range(rk, len(M)) if M[r][c] != 0), None)
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]
        for r in range(len(M)):
            if r != rk and M[r][c] != 0:
                f = M[r][c] / M[rk][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk


def kept_forms(generators):
    """The dimension of the space of symmetric 3 x 3 matrices S with g^T S g = S for every generator g."""
    pairs = [(i, j) for i in range(3) for j in range(i, 3)]
    rows = []
    for g in generators:
        for (p, q) in pairs:                             # the (p, q) entry of g^T S g - S, linear in the six entries of S
            row = []
            for (i, j) in pairs:
                c = g[i][p] * g[j][q] + (g[j][p] * g[i][q] if i != j else 0)
                row.append(c - (1 if (i, j) == (p, q) else 0))
            rows.append(row)
    return 6 - rank(rows)


T_LETTER = 3


def twisted_cohomology(run, n, sign):
    """The dimension of H^1(Gamma(run, n); R with g acting by sign[g]), by Fox calculus; None if the signs are not a
    character of the group."""
    pa, pb = runs.psi(run)
    relators = [(T_LETTER, A, -T_LETTER) + runs.inverse(pa), (T_LETTER, B, -T_LETTER) + runs.inverse(pb), (T_LETTER,) * (2 * n)]
    rows = []
    for r in relators:
        coeff, s = {A: 0, B: 0, T_LETTER: 0}, 1
        for g in r:                                      # z(x y) = z(x) + sign(x) z(y),  z(x^-1) = - sign(x) z(x)
            if g > 0:
                coeff[g] += s
                s *= sign[g]
            else:
                s *= sign[-g]
                coeff[-g] -= s
        if s != 1:
            return None
        rows.append([coeff[A], coeff[B], coeff[T_LETTER]])
    return 3 - rank(rows) - (0 if all(v == 1 for v in sign.values()) else 1)


# ---- the lines -------------------------------------------------------------------------------------------------------
def main():
    classes = runs.classes()
    say(len(classes) == 42 and runs.necklace_count() == 42 and len(set(classes)) == 42,
        "classes of odd runs of up to 8 adds: %d listed, %d by Burnside's lemma" % (len(classes), runs.necklace_count()))

    tally, axes, three_ways = {}, {}, True
    for run in classes:
        name, n, C = runs.turn(run)                      # asserts the two sign-and-class computations agree
        frac, _ = runs.lift_trace_squared(run)
        three_ways = three_ways and frac == {"nothing": 4, "a quarter": 2, "a third": 1, "a half": 0}[name]
        three_ways = three_ways and axis_from_quaternions(run) == n
        tally[name] = tally.get(name, 0) + 1
        axes.setdefault(name, set()).add(n)
    say(three_ways, "the turn of each of the 42 runs is the same from signs and classes (two ways) and from integer quaternions, "
        "and the least axis is the same from the order of C C and from (-U U)^n = -1")
    say(tally == {"nothing": 2, "a quarter": 14, "a third": 12, "a half": 14},
        "turns: nothing %d, a quarter %d, a third %d, a half %d" % tuple(tally.get(k, 0) for k in ("nothing", "a quarter", "a third", "a half")))
    say(axes == {"nothing": {1}, "a quarter": {2}, "a third": {3}, "a half": {0}},
        "least axis 1, 2, 3 for nothing, a quarter, a third; none for a half turn; runs with a hand: %d" % (42 - tally.get("a half", 0)))

    table = [line.split("\t") for line in (HERE / "closings_table.tsv").read_text().splitlines()]
    head, rows = table[0], table[1:]
    col = {name: i for i, name in enumerate(head)}
    same = len(rows) == 42 and [r[0] for r in rows] == classes
    for r in rows:
        run = r[0]
        name, n, _ = runs.turn(run)
        same = same and r[col["adds"]] == str(runs.adds(run)) and r[col["swaps"]] == str(runs.swaps(run)) and r[col["turn"]] == name
        same = same and r[col["n"]] == (str(n) if n else "none") and r[col["cover word"]] == runs.cover_word(run)
        if n:
            h_gamma, h_cover = runs.first_homology(run, n)
            same = same and r[col["first homology"]] == h_cover and r[col["first homology of the closed space"]] == h_gamma
    say(same, "the kept table has one row for each of the 42 classes, and its columns run, adds, swaps, turn, n, cover word "
        "and both first homologies are those recomputed here")

    hand = [r for r in rows if r[col["n"]] != "none"]
    not_hyp = sorted(r[0] for r in hand if r[col["geometry"]] != "hyperbolic")
    short = sorted(r[0] for r in hand if int(r[col["n"]]) * Fraction(r[col["length of T T"]]) <= 6)
    products = {r[0]: Fraction(r[col["n times length"]]) for r in hand}
    same_product = all(abs(products[r[0]] - int(r[col["n"]]) * Fraction(r[col["length of T T"]])) <= Fraction(2 * int(r[col["n"]]), 10 ** 6)
                       for r in hand)
    say(same_product and not_hyp == short == ["F", "FFF", "LF", "LLLLFFF", "LLLLLF"],
        "of the %d closings, %d are hyperbolic in the kept table and %d are not: %s; these are exactly the closings with n times "
        "the length of T T at most 6 (largest of them %s, smallest of the others %s)" % (
            len(hand), len(hand) - len(not_hyp), len(not_hyp), ", ".join(not_hyp),
            "%.6f" % max(products[r] for r in not_hyp), "%.6f" % min(products[r] for r in products if r not in not_hyp)))
    say(all(r[col["closed volume"]] == "0.000000" for r in hand if r[0] in not_hyp)
        and all(Fraction(r[col["closed volume"]]) > 1 and r[col["free shape parameters"]] == "0" for r in hand if r[0] not in not_hyp),
        "the kept closed volume is 0 on those %d and above 1 on the other %d, each with no free shape parameter" % (
            len(not_hyp), len(hand) - len(not_hyp)))

    certificates = read_certificates()
    for run in ("F", "LF", "FFF"):
        n = runs.turn(run)[1]
        ok, shifts = rank_two(run, certificates)
        say(ok and certificates[run][0] == n,
            "Gamma(%s, %d) holds a free abelian group of rank 2: a a and b b commute (certificate of %d conjugates of relators, "
            "checked by free reduction) and a homomorphism to whole-number matrices sends them to the shifts %s and %s" % (
                run, n, len(certificates[run][2]), shifts[0] if shifts else None, shifts[1] if shifts else None))
    n, target, entries = certificates["LLLLLF"]
    say(certificate_holds("LLLLLF", n, target, entries) and n == runs.turn("LLLLLF")[1]
        and target == (A,) * 6 + (B,) * 6 + (-A,) * 6 + (-B,) * 6,
        "in Gamma(LLLLLF, 2) the elements a^6 and b^6 commute (certificate of %d conjugates of relators; their rank is not decided here)" % len(entries))
    f3 = kept_forms([RA, RB, MINUS_C])
    fff = kept_forms([RA, RB, MINUS_ONE])
    say((f3, fff) == (1, 3), "quadratic forms kept by the point group: %d for the closing of F (the unit alone), %d for the closing of "
        "FFF (the unit and 2 more)" % (f3, fff))
    Ma, Mb, _ = MODELS["LF"]
    lin = [row[:2] for row in mat_mul(Ma, Mb)[:2]]
    say(lin[0][0] + lin[1][1] == -6 and lin[0][0] * lin[1][1] - lin[0][1] * lin[1][0] == 1,
        "in the model of Gamma(LF, 2) the element a b acts on the plane of the shifts of a a and b b by a matrix of trace %d and "
        "determinant %d: two real eigenvalues, not of size 1" % (lin[0][0] + lin[1][1], lin[0][0] * lin[1][1] - lin[0][1] * lin[1][0]))
    dims = {(eb, eT): twisted_cohomology("LLLLFFF", 1, {A: 1, B: eb, T_LETTER: eT}) for eb in (1, -1) for eT in (1, -1)}
    say(dims == {(1, 1): 0, (1, -1): 0, (-1, 1): 0, (-1, -1): 1},
        "Gamma(LLLLFFF, 1): among the signs with a -> +, the first cohomology with coefficients in the line turned over by the "
        "sign is not zero for b -> -, T -> - alone, where its dimension is %d (the length of the fibre)" % dims[(-1, -1)])
    return all(OK)


if __name__ == "__main__":
    good = main()
    print("DECISIVE: %d of %d lines hold" % (sum(OK), len(OK)))
    sys.exit(0 if good else 1)
