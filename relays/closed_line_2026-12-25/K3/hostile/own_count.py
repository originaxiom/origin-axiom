"""K3, the hostile reader: the dimensions by COUNTING (exact; no data). The bound from above takes no rank of any
matrix; the bound from below takes the rank of the few values on l that are printed.

A route neither blind computation used. For a bundle W of whole-number matrices and an odd prime p, a cocycle with
values in W modulo p is a triple of shifts (v_a, v_b, v_T) in (F_p)^(3 dim W) such that each relator, multiplied out in
the affine group of W modulo p, is the identity map. Here EVERY triple is tried and the relators are multiplied out
for each. The number found is p^z(p), and

        z(p) >= dim Z^1(Gamma; W)        for every p        (a whole-number cocycle that is not divisible by p is
                                                             a cocycle modulo p; so are sums; a basis of the lattice
                                                             of whole-number cocycles stays independent modulo p).

So   dim H^1 = dim Z^1 - dim W + dim H^0  <=  z(p) - dim W + h0   for every p, h0 the dimension of W^Gamma.
h0 is counted the same way: the vectors of W modulo p fixed by a, b, T number p^h0(p) >= p^h0, and the whole-number
fixed vectors shown give h0 from below.

From below: whole-number cocycles are shown, each tested by multiplying the relators out over the whole numbers, and
their values on l = a b a^-1 b^-1 are printed. rho(l) = 1 in every bundle here (tested), so a coboundary has value 0
on l, and cocycles whose values on l are independent give independent classes. (They are found by elimination and
then tested by multiplication; a test by multiplication does not depend on how the cocycle was found.)

Where the two bounds meet the dimension is fixed. A prime at which z(p) is larger than the bound from below shows
torsion and decides nothing; it is printed all the same.

    python3 own_count.py > own_count_out.txt        (numpy; under a minute; reads own_h1_table.tsv to compare)
"""
import pathlib
import sys
from fractions import Fraction as Fr

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import own_affine as base      # noqa: E402

PRIMES_LINE = (3, 5, 7, 11, 13)          # for the lines: p^3 triples
PRIMES_SPACE = (3, 5)                    # for the bundles of dimension 3: p^9 triples
EXTRA_SPACE = 7                          # tried only where 3 and 5 do not meet the bound from below


def count_fixed(rho, p):
    d = len(rho[1])
    vecs = np.array(np.meshgrid(*[np.arange(p)] * d, indexing="ij")).reshape(d, -1).T
    ok = np.ones(len(vecs), dtype=bool)
    for g in (1, 2, 3):
        A = np.array(rho[g], dtype=np.int64)
        ok &= ((vecs @ A.T - vecs) % p == 0).all(axis=1)
    return int(ok.sum())


def count_cocycles(rho, relators, p):
    """the number of triples (v_a, v_b, v_T) modulo p for which every relator is the identity of the affine group"""
    d = len(rho[1])
    mats = {g: np.array(rho[g], dtype=np.int64) for g in (1, 2, 3)}
    grid = np.array(np.meshgrid(*[np.arange(p)] * d, indexing="ij")).reshape(d, -1).T          # all of F_p^d
    m = len(grid)
    va = np.repeat(grid, m, axis=0)                                                              # (m*m, d)
    vb = np.tile(grid, (m, 1))
    total = 0
    for vt in grid:                                                                              # one shift of T at a time
        shifts = {1: va, 2: vb, 3: np.broadcast_to(vt, va.shape)}
        ok = np.ones(len(va), dtype=bool)
        for r in relators:
            lin = np.eye(d, dtype=np.int64)
            tra = np.zeros(va.shape, dtype=np.int64)
            for g in r:
                A, v = mats[abs(g)], shifts[abs(g)]
                if g > 0:                                   # (lin, tra)(A, v) = (lin A, tra + lin v)
                    tra = (tra + v @ lin.T) % p
                    lin = lin @ A
                else:                                       # (A, v)^-1 = (A^T, -A^T v)
                    tra = (tra - (v @ A) @ lin.T) % p
                    lin = lin @ A.T
            if not (lin == np.eye(d, dtype=np.int64)).all():
                return None
            ok &= (tra == 0).all(axis=1)
        total += int(ok.sum())
    return total


def log_p(count, p):
    z, c = 0, count
    while c > 1 and c % p == 0:
        c //= p
        z += 1
    return z if c == 1 else None


def kernel_basis(rows, ncol):
    """whole-number vectors spanning the solutions of rows . x = 0 (elimination over the rationals)"""
    M = [[Fr(x) for x in r] for r in rows]
    piv, rk = [], 0
    for c in range(ncol):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]
        M[rk] = [x / M[rk][c] for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        piv.append(c)
        rk += 1
    out = []
    for free in (c for c in range(ncol) if c not in piv):
        v = [Fr(0)] * ncol
        v[free] = Fr(1)
        for r, c in enumerate(piv):
            v[c] = -M[r][free]
        den = 1
        for x in v:
            den = den * x.denominator // base.gcd(den, x.denominator)
        out.append([int(x * den) for x in v])
    return out


def affine_value(rho, vec, w):
    """w multiplied out over the whole numbers with the shifts vec: (linear part, shift)"""
    d = len(rho[1])
    lin, tra = base.eye(d), [0] * d
    for g in w:
        A = rho[abs(g)]
        v = vec[(abs(g) - 1) * d:abs(g) * d]
        if g > 0:
            step_lin, step = A, v
        else:
            step_lin = base.transpose(A)
            step = [-sum(step_lin[i][j] * v[j] for j in range(d)) for i in range(d)]
        tra = [tra[i] + sum(lin[i][j] * step[j] for j in range(d)) for i in range(d)]
        lin = base.mat_mul(lin, step_lin)
    return lin, tra


def from_below(rho, relators):
    """(number of independent classes shown by their values on l, the values, fixed whole-number vectors shown)"""
    d = len(rho[1])
    rows = []
    for r in relators:
        rows.extend(base.affine_word(rho, r)[1])
    cocycles = kernel_basis(rows, 3 * d)
    values = []
    for z in cocycles:
        for r in relators:
            lin, tra = affine_value(rho, z, r)
            if lin != base.eye(d) or any(tra):
                raise ValueError("a cocycle found by elimination fails a relator when multiplied out")
        lin, val = affine_value(rho, z, (1, 2, -1, -2))
        if lin != base.eye(d):
            raise ValueError("rho(l) is not 1")
        if any(val):
            values.append(val)
    shown = base.rank(values) if values else 0
    fixed_rows = [row for g in (1, 2, 3) for row in base.mat_add(rho[g], base.mat_neg(base.eye(d)))]
    fixed = kernel_basis(fixed_rows, d)
    for v in fixed:
        for g in (1, 2, 3):
            if [sum(rho[g][i][j] * v[j] for j in range(d)) for i in range(d)] != v:
                raise ValueError("a fixed vector is not fixed")
    return shown, values, fixed


def main():
    lines = []
    out = lines.append
    undecided, disagree, cells = [], [], 0
    table = {}
    tsv = HERE / "own_h1_table.tsv"
    head, *body = [ln.split("\t") for ln in tsv.read_text().splitlines()]
    for row in body:
        table[row[0]] = dict(zip(head, row))
    out("dim H^1 by counting triples of shifts modulo p (from above) and by cocycles shown on l (from below)")
    for run in base.necklaces(base.MAX_ADDS):
        st = base.setup(run)
        if st["n"] is None:
            continue
        out("%s  (%s, n = %d)" % (run, st["cls"], st["n"]))
        for kind, name, rho in st["reps"]:
            d = len(rho[1])
            cells += 1
            shown, values, fixed = from_below(rho, st["relators"])
            primes = PRIMES_LINE if d == 1 else PRIMES_SPACE
            h0_above = min(log_p(count_fixed(rho, p), p) for p in primes)
            h0 = len(fixed)
            if h0 != h0_above:
                undecided.append("%s %s: H^0 between %d and %d" % (run, name, h0, h0_above))
            found = {}
            for p in primes:
                c = count_cocycles(rho, st["relators"], p)
                found[p] = (c, log_p(c, p))
            best = min(z for _, z in found.values()) - d + h0
            if best != shown and d == 3:
                c = count_cocycles(rho, st["relators"], EXTRA_SPACE)
                found[EXTRA_SPACE] = (c, log_p(c, EXTRA_SPACE))
                best = min(z for _, z in found.values()) - d + h0
            decided = best == shown
            if not decided:
                undecided.append("%s %s: H^1 between %d and %d" % (run, name, shown, best))
            want = table[run].get(name)
            if decided and want != str(shown):
                disagree.append("%s %s: counted %d, own_h1_table.tsv has %s" % (run, name, shown, want))
            out("    %-11s H^0 = %d (fixed vectors shown %d; modulo p at most %d)   triples: %s   from above %d, from below %d%s%s"
                % (name, h0, len(fixed), h0_above,
                   ", ".join("%d^%d at %d" % (p, z, p) for p, (c, z) in sorted(found.items())),
                   best, shown, (" on l: %s" % values) if values else "",
                   "   -> dim H^1 = %d" % shown if decided else "   -> NOT DECIDED by this route"))
    out("")
    out("cells counted: %d; decided by counting: %d; not decided: %d; decided and different from own_h1_table.tsv: %d"
        % (cells, cells - len(undecided), len(undecided), len(disagree)))
    for x in undecided:
        out("    not decided: " + x)
    for x in disagree:
        out("    DIFFERENT: " + x)
    print("\n".join(lines))
    return 1 if (disagree or undecided) else 0


if __name__ == "__main__":
    sys.exit(main())
