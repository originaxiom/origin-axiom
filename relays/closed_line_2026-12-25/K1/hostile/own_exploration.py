"""K1, the hostile reading: explorations, with numpy and python-flint.  Not the decisive file of this reading.  Exact
(whole numbers throughout; numpy is used on 64-bit whole numbers with a test that none grows beyond 2^40).  No data.

Both computations took three statements from GAP on which their account of k = 9 and k = 11 leans:
  the derived subgroup of F(2, 9) has abelianisation Z/2;  the second derived subgroup has abelianisation (Z/5)^18;
  the derived subgroup of F(2, 11) is perfect.
They are made again here by another route: the Fibonacci presentation of F(2, k), its Fox derivatives written in the
regular representation of a finite quotient Q written down by hand, and the Smith form of that matrix.  If N is the
kernel of F(2, k) -> Q, the matrix D has k |Q| rows and columns, and
      Z^(k |Q|) / D  =  H_1(N)  +  Z^(|Q| - 1).
So the invariant factors of D other than 1 and 0 are the torsion of the abelianisation of N, and the number of zeros
less |Q| - 1 is its rank.  The Smith form: entries +-1 are used as pivots until none is left (each takes one factor 1
away), and python-flint finishes the small matrix that remains.
Two cases with a known answer are run first: F(2, 3) = Q8 over Z/2 x Z/2 (kernel of order 2) and F(2, 7) = Z/29 over
itself (kernel trivial).

A sample of the second computation's table of simple groups is made again as well (the alternating group on five
letters and the group of order 168).
"""
import itertools
import sys
from collections import Counter

import numpy as np
import flint


def qmul(p, q):
    a, b, c, d = p
    e, f, g, h = q
    r = (a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g, a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e)
    return tuple(x // 2 for x in r)


Q1, QI, QJ = (2, 0, 0, 0), (0, 2, 0, 0), (0, 0, 2, 0)


def closure(seed, times, e):
    seen, order = {e}, [e]
    for x in order:
        for s in seed:
            y = times(x, s)
            if y not in seen:
                seen.add(y)
                order.append(y)
    return order


def fox_matrix(k, elements, times, images):
    """the Fox derivatives of x_i x_(i+1) x_(i+2)^-1 in the left regular representation of the quotient"""
    n = len(elements)
    idx = {g: i for i, g in enumerate(elements)}
    m = np.zeros((k * n, k * n), dtype=np.int64)
    eye = np.arange(n)
    for i in range(k):
        j1, j2 = (i + 1) % k, (i + 2) % k
        m[i * n + eye, i * n + eye] += 1                                   # d r_i / d x_i = 1
        rows = np.array([idx[times(images[i], h)] for h in elements])
        m[i * n + rows, j1 * n + eye] += 1                                 # d r_i / d x_(i+1) = x_i
        m[i * n + eye, j2 * n + eye] -= 1                                  # d r_i / d x_(i+2) = -1 in the quotient
    return m


def invariant_factors(m):
    """Counter of the invariant factors of a square whole-number matrix (0 counted as well)"""
    a = m.copy()
    n = a.shape[0]
    ones = 0
    while True:
        cand = np.argwhere(np.abs(a) == 1)
        if cand.shape[0] == 0:
            break
        nz = a != 0
        rn, cn = nz.sum(axis=1), nz.sum(axis=0)
        cost = (rn[cand[:, 0]] - 1) * (cn[cand[:, 1]] - 1)
        used_r, used_c = np.zeros(n, bool), np.zeros(n, bool)
        for t in np.argsort(cost, kind="stable"):
            r, c = int(cand[t, 0]), int(cand[t, 1])
            s = int(a[r, c])
            if abs(s) != 1:
                continue
            colv, rowv = a[:, c].copy(), a[r, :].copy()
            rr, cc = np.nonzero(colv)[0], np.nonzero(rowv)[0]
            a[np.ix_(rr, cc)] -= s * np.outer(colv[rr], rowv[cc])
            ones += 1
        if int(np.abs(a).max()) >= 2 ** 40:
            raise ArithmeticError("an entry grew beyond 2^40")
    keep_r, keep_c = np.nonzero(np.abs(a).sum(axis=1))[0], np.nonzero(np.abs(a).sum(axis=0))[0]
    out = Counter({1: ones})
    rest = n - ones
    if keep_r.size and keep_c.size:
        s = flint.fmpz_mat(a[np.ix_(keep_r, keep_c)].tolist()).snf()
        d = [abs(int(s[i, i])) for i in range(min(s.nrows(), s.ncols()))]
        for x in d:
            if x:
                out[x] += 1
                rest -= 1
    out[0] = rest
    return out


def kernel_homology(k, elements, times, images, e):
    n = len(elements)
    ok = all(times(times(images[i], images[(i + 1) % k]), inverse_in(elements, times, e, images[(i + 2) % k])) == e for i in range(k))
    f = invariant_factors(fox_matrix(k, elements, times, images))
    rank = f[0] - (n - 1)
    torsion = sorted((d, c) for d, c in f.items() if d > 1)
    return ok, n, rank, torsion


def inverse_in(elements, times, e, g):
    return next(h for h in elements if times(g, h) == e)


def main():
    good = True
    print("Abelianisations of kernels of F(2, k) -> Q, by Fox derivatives in the regular representation of Q")
    # controls with a known answer
    seq = [QI, QJ]
    for _ in range(11):
        seq.append(qmul(seq[-2], seq[-1]))
    v4 = lambda q: (0 if abs(q[0]) + abs(q[1]) else 1, 0 if abs(q[0]) + abs(q[2]) else 1)      # Q8 -> Z/2 x Z/2
    t22 = lambda x, y: ((x[0] + y[0]) % 2, (x[1] + y[1]) % 2)
    im = [v4(seq[i]) for i in range(3)]
    res = kernel_homology(3, closure(im, t22, (0, 0)), t22, im, (0, 0))
    print("   control, k = 3, Q = Z/2 x Z/2 (order %d): relations hold: %s; rank %d; torsion %s   (the kernel is the centre"
          " of the quaternion group, of order 2)" % (res[1], res[0], res[2], res[3]))
    good = good and res == (True, 4, 0, [(2, 1)])
    t29 = lambda x, y: (x + y) % 29
    im = [pow(24, i, 29) for i in range(7)]
    res = kernel_homology(7, list(range(29)), t29, im, 0)
    print("   control, k = 7, Q = Z/29: relations hold: %s; rank %d; torsion %s   (the kernel is trivial)" % (res[0], res[2], res[3]))
    good = good and res == (True, 29, 0, [])
    # k = 9: the derived subgroup (Q = Z/2 x Z/2 x Z/19) and the second derived subgroup (Q = Q8 x Z/19)
    t76 = lambda x, y: ((x[0] + y[0]) % 2, (x[1] + y[1]) % 2, (x[2] + y[2]) % 19)
    im = [v4(seq[i]) + (pow(5, i, 19),) for i in range(9)]
    q76 = closure(im, t76, (0, 0, 0))
    res = kernel_homology(9, q76, t76, im, (0, 0, 0))
    print("   k = 9, Q = Z/2 x Z/2 x Z/19 (order %d, the abelianisation): relations hold: %s; rank %d; torsion %s"
          % (res[1], res[0], res[2], res[3]))
    good = good and res == (True, 76, 0, [(2, 1)])
    t152 = lambda x, y: (qmul(x[0], y[0]), (x[1] + y[1]) % 19)
    im = [(seq[i], pow(5, i, 19)) for i in range(9)]
    q152 = closure(im, t152, (Q1, 0))
    res = kernel_homology(9, q152, t152, im, (Q1, 0))
    print("   k = 9, Q = Q8 x Z/19 (order %d): relations hold: %s; rank %d; torsion (factor, how many) %s"
          % (res[1], res[0], res[2], res[3]))
    good = good and res == (True, 152, 0, [(5, 18)])
    # k = 11: the derived subgroup (Q = Z/199)
    lam = [x for x in range(1, 199) if (x * x - x - 1) % 199 == 0 and pow(x, 11, 199) == 1]
    t199 = lambda x, y: (x + y) % 199
    im = [pow(lam[0], i, 199) for i in range(11)]
    res = kernel_homology(11, list(range(199)), t199, im, 0)
    print("   k = 11, Q = Z/199 (x_i -> %d^i): relations hold: %s; rank %d; torsion %s" % (lam[0], res[0], res[2], res[3]))
    good = good and res == (True, 199, 0, [])
    if good:
        print("OWN (exploration): the derived subgroup of F(2, 9) has abelianisation Z/2; the kernel of F(2, 9) -> Q8 x Z/19,"
              " of index 152, has abelianisation (Z/5)^18; the derived subgroup of F(2, 11), of index 199, has trivial"
              " abelianisation. These are the three statements both computations took from GAP. A subgroup of finite"
              " index of G_9 or G_11 that contains one of these kernels has a finite abelianisation.")
    # the second computation's table of simple groups, two rows of it
    print("")
    print("Pairs (x, y), x one of each class, with the sequence x, y, x y, y x y, .. of period dividing k")
    e5 = tuple(range(5))
    pm = lambda p, q: tuple(q[i] for i in p)
    a5 = closure([(1, 2, 0, 3, 4), (0, 1, 3, 4, 2)], pm, e5)
    psl = closure([(1, 2, 3, 4, 5, 6, 0, 7), (7, 6, 3, 2, 5, 4, 1, 0)], pm, tuple(range(8)))      # x -> x + 1, x -> -1/x on the line over Z/7
    table = {}
    for name, grp in (("the alternating group on five letters", a5), ("the simple group of order 168", psl)):
        e = grp[0]
        inv = {g: next(h for h in grp if pm(g, h) == e) for g in grp}
        classes, seen = [], set()
        for g in grp:
            if g not in seen:
                cl = {pm(pm(inv[h], g), h) for h in grp}
                seen |= cl
                classes.append(g)
        row = []
        for k in (9, 11):
            cnt = gen = 0
            for x in classes:
                for y in grp:
                    u, v = x, y
                    for _ in range(k):
                        u, v = v, pm(u, v)
                    if (u, v) == (x, y):
                        cnt += 1
                        gen += len(closure([x, y], pm, e)) == len(grp)
            row.append((k, cnt, gen))
        table[name] = (len(grp), len(classes), row)
        print("   %s: order %d, %d classes; [k, pairs, of which generating]: %s" % (name, len(grp), len(classes), row))
    ok2 = table["the alternating group on five letters"] == (60, 5, [(9, 20, 0), (11, 1, 0)]) and \
        table["the simple group of order 168"] == (168, 6, [(9, 28, 0), (11, 1, 0)])
    if ok2:
        print("OWN (exploration): the first two rows of the second computation's table (search_9_11_out.txt) come out the"
              " same: 20 and 1 pairs in the group of order 60, 28 and 1 in the group of order 168, none generating.")
    good = good and ok2
    print("")
    print("every test passed: %s" % good)
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
