"""Seen on the way: the three double covers of N have the same first homology, and it is infinite (package
K7, first computation).

Each non-zero class c of H_1(N; Z/2) has its own sign character, the one that is 0 on c, and so its own double
cover of N.  If the three covers had different first homology, the classes could be named by that alone, in any
presentation.  They do not: for every unturned run of up to 12 adds the first homology of each of the three is
Z + Z/k + Z/k with 2k the order of the two factors of H_1(N).  So this cheap way of naming does not work, and the
naming is made by an explicit map (name_classes.py).

Computed from G1 = < a, b | psi(psi(a)) = a, psi(psi(b)) = b > by rewriting the relators for the subgroup of
index 2 (a transversal of two cosets) and reducing the matrix of exponent sums over the whole numbers.
Standard library only; exact.  Writes double_covers_out.txt.  No data.
"""
import pathlib
import sys

import words as W
from list_runs import unturned_runs

H = pathlib.Path(__file__).resolve().parent


def invariant_factors(rows, ncols):
    """The non-zero invariant factors of an integer matrix, by row and column operations."""
    A = [list(r) for r in rows]
    out = []
    r = 0
    while True:
        piv = min(((abs(A[i][j]), i, j) for i in range(r, len(A)) for j in range(r, ncols) if A[i][j]), default=None)
        if piv is None:
            break
        _, pi, pj = piv
        A[r], A[pi] = A[pi], A[r]
        for row in A:
            row[r], row[pj] = row[pj], row[r]
        clean = True
        for i in range(r + 1, len(A)):
            q = A[i][r] // A[r][r]
            if q:
                A[i] = [x - q * y for x, y in zip(A[i], A[r])]
            clean = clean and A[i][r] == 0
        for j in range(r + 1, ncols):
            q = A[r][j] // A[r][r]
            if q:
                for row in A:
                    row[j] -= q * row[r]
            clean = clean and A[r][j] == 0
        if not clean:
            continue
        bad = next(((i, j) for i in range(r + 1, len(A)) for j in range(r + 1, ncols) if A[i][j] % A[r][r]), None)
        if bad is not None:
            A[r] = [x + y for x, y in zip(A[r], A[bad[0]])]
            continue
        out.append(abs(A[r][r]))
        r += 1
    return out


def cover_homology(rels, chi):
    """First homology of the kernel of chi: {a, b} -> Z/2 in < a, b | rels >: (torsion factors, free rank)."""
    t = 1 if chi[0] else 2                      # a generator outside the kernel; the transversal is {1, t}
    col = lambda coset, g: 2 * (g - 1) + coset   # the generator "g read at this coset"
    dead = col(0, t)
    rows = []
    for rel in rels:
        for start in (0, 1):
            v = [0] * 4
            c = start
            for x in rel:
                g = abs(x)
                if x > 0:
                    v[col(c, g)] += 1
                    c = (c + chi[g - 1]) % 2
                else:
                    c = (c + chi[g - 1]) % 2
                    v[col(c, g)] -= 1
            rows.append([v[j] for j in range(4) if j != dead])
    d = invariant_factors(rows, 3)
    return sorted(x for x in d if x > 1), 3 - len(d)


def main():
    out = []
    ok = True
    for run in unturned_runs(12):
        rels = W.relators(run)
        res = {}
        for name, chi in (('a', (0, 1)), ('b', (1, 0)), ('a b', (1, 1))):      # the character that is 0 on the class
            res[name] = cover_homology(rels, chi)
        k = W.homology(run)[0] // 2
        same = all(res[c] == (([k, k] if k > 1 else []), 1) for c in res)
        ok = ok and same
        show = lambda r: ' + '.join(['Z'] * r[1] + ['Z/%d' % x for x in r[0]])
        out.append('%-11s H_1(N) = %s; the double cover in which the class of a, of b, of a b lifts: %s; %s; %s; all three Z + Z/%d + Z/%d: %s' % (
            run, W.homology_string(run), show(res['a']), show(res['b']), show(res['a b']), k, k, 'yes' if same else 'NO'))
    out.append('')
    out.append('on every unturned run of up to 12 adds the three double covers have the same first homology, of rank 1: %s' % ('yes' if ok else 'NO'))
    (H / 'double_covers_out.txt').write_text('\n'.join(out) + '\n')
    print('\n'.join(out))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
