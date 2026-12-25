"""K4, second computation: the statement the record quotes from the SM seat (B2064, "Seen first"; its script
balanced_only_if_equal.py), made again in another way.  Exact; no data.

Hands h_w, one number for each of the fifteen charged states (the five-bar's weights -e_i, the ten's e_i + e_j).
Whatever field g of SU(5) lies along the run, the group it leaves contains the four commuting charges q (q_1 + ... +
q_5 = 0), and the hands are constant on that group's orbits.  The charged states are free of anomalies exactly if
    the cubic anomaly   A3(q) = sum_w h_w w(q)^3   and   the mixed one   A1(q) = sum_w h_w w(q)
vanish as polynomials in q (an invariant polynomial of a group is fixed by its values on the commuting charges).

Three ways: (1) the coefficients of A3 on the 20 cubic monomials in q_1..q_4, rank by elimination over the fractions;
(2) the values of A3 on the 256 integer points {0,1,2,3}^4 (a cubic that vanishes there is zero), rank likewise;
(3) the first matrix again in two other programs, sympy and python-flint (a second and third program for the same
matrix, not a different derivation).
"""
import itertools
import pathlib
import sys
from fractions import Fraction as Q

HERE = pathlib.Path(__file__).resolve().parent
PAIRS = [(i, j) for i in range(5) for j in range(i + 1, 5)]
WEIGHTS = [tuple(-int(k == i) for k in range(5)) for i in range(5)] + [tuple(int(k in pr) for k in range(5)) for pr in PAIRS]
MONO3 = list(itertools.combinations_with_replacement(range(4), 3))


def linear_form(w):
    return [w[i] - w[4] for i in range(4)]


def cube_coefficients(c):
    return [{1: 1, 2: 3, 3: 6}[len(set(m))] * c[m[0]] * c[m[1]] * c[m[2]] for m in MONO3]


def rank_and_kernel(rows):
    """reduced row echelon form over the fractions: the rank and a basis of the kernel (as columns' relations)"""
    M = [[Q(x) for x in r] for r in rows]
    ncol = len(M[0])
    piv = []
    r = 0
    for c in range(ncol):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        M[r] = [x / M[r][c] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    kernel = []
    for f in [c for c in range(ncol) if c not in piv]:
        v = [Q(0)] * ncol
        v[f] = Q(1)
        for i, c in enumerate(piv):
            v[c] = -M[i][f]
        kernel.append(v)
    return r, kernel


def main():
    out = []
    say = out.append
    say('K4 second computation: when are the fifteen charged hands free of anomalies. Exact.')
    cubes = [cube_coefficients(linear_form(w)) for w in WEIGHTS]          # 15 lists of 20
    lins = [linear_form(w) for w in WEIGHTS]                               # 15 lists of 4
    A3 = [[cubes[w][m] for w in range(15)] for m in range(len(MONO3))]     # 20 x 15
    A1 = [[lins[w][m] for w in range(15)] for m in range(4)]               # 4 x 15
    r3, k3 = rank_and_kernel(A3)
    say('(1) cubic anomaly, by coefficients (20 monomials, 15 states): rank %d; the hands with A3 = 0: %s'
        % (r3, [[str(x) for x in v] for v in k3]))
    assert r3 == 14 and k3 == [[Q(1)] * 15]
    say('    on those hands the mixed anomaly A1 is %s' % ('zero' if all(sum(row) == 0 for row in A1) else 'not zero'))
    assert all(sum(row) == 0 for row in A1)
    r1, k1 = rank_and_kernel(A1)
    say('    the mixed anomaly alone: rank %d, so it leaves %d free hands; it is the weaker condition' % (r1, 15 - r1))
    r5, _ = rank_and_kernel([row[:5] for row in A3])
    r10, _ = rank_and_kernel([row[5:] for row in A3])
    say('    the five-bar alone: rank %d of 5; the ten alone: rank %d of 10: neither piece is free of anomalies by itself'
        ' with any hand that is not 0' % (r5, r10))
    assert r5 == 5 and r10 == 10

    pts = list(itertools.product(range(4), repeat=4))
    B3 = [[sum(c * x for c, x in zip(lins[w], q)) ** 3 for w in range(15)] for q in pts]
    rb, kb = rank_and_kernel(B3)
    say('(2) cubic anomaly, by its values on %d integer points: rank %d; the hands with A3 = 0: %s'
        % (len(pts), rb, [[str(x) for x in v] for v in kb]))
    assert rb == 14 and kb == [[Q(1)] * 15]

    try:
        import sympy
        ns = sympy.Matrix(A3).nullspace()
        say('(3) sympy: rank %d, kernel %s' % (sympy.Matrix(A3).rank(), [[int(x) for x in v] for v in ns]))
        assert sympy.Matrix(A3).rank() == 14 and [list(v) for v in ns] == [[1] * 15]
    except ImportError:
        say('(3) sympy is not installed here; skipped')
    try:
        import flint
        fm = flint.fmpz_mat(A3)
        say('    python-flint: rank %d' % fm.rank())
        assert fm.rank() == 14
    except ImportError:
        say('    python-flint is not installed here; skipped')

    say('So: the fifteen charged hands are free of the cubic anomaly exactly if they are all equal (+1, -1 or 0 each), and')
    say('then the mixed anomaly vanishes too.  The neutral state has the weight 0 and enters neither; its hand is free.')
    say('With the ten\'s sign turned against the five-bar\'s (hands h on the five-bar, -h on the ten) the cubic anomaly is')
    turned = [1] * 5 + [-1] * 10
    val = [sum(h * c for h, c in zip(turned, row)) for row in A3]
    say('    %s (its coefficients: %s ...)' % ('zero' if not any(val) else 'not zero', val[:6]))
    assert any(val)
    say('Not done: anomalies that no polynomial sees (a group of two components, or a mod 2 anomaly of an SU(2) left over).')
    text = '\n'.join(out) + '\n'
    (HERE / 'anomaly_rank_out.txt').write_text(text)
    sys.stdout.write(text)


if __name__ == '__main__':
    main()
