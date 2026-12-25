"""K2, the hostile reader: how much room there is under "exactly those with n times length at most 6".

Needs SnapPy (3.3.2 was used): a second program; floating-point numbers; not a decisive script.  No data.
Both computations report that, in the list of 28, the closings that are not hyperbolic are exactly those with
n times the length of T T at most 6, and that the least value among the hyperbolic ones is 6.066659 (L L F).
The three least are L L F, L L L L L L F, L L L L F: the runs L^(m-1) F with one swap and a third turn (m odd),
closed with the axis 3.  This script follows that family past the list, by the record's route, and prints
n times length and the volume SnapPy gives the closing.
What it shows is a trend in floating numbers, not a limit: the product comes down towards 6 from above.
Writes own_family_to_six_out.txt.  Exit status 0 if the product stays above 6 and falls from m = 5 on.
"""
import warnings
warnings.filterwarnings('ignore')
import pathlib
import sys
from math import gcd

sys.dont_write_bytecode = True
import snappy

HERE = pathlib.Path(__file__).resolve().parent
SOLVED = ('all tetrahedra positively oriented', 'contains negatively oriented tetrahedra')


def r6(x):
    return '%.6f' % (round(float(x), 6) + 0.0)


def slopes(M):
    def betti_one(p, q):
        N = M.copy()
        N.dehn_fill((p, q), 0)
        return N.homology().betti_number() == 1
    cand = [(p, q) for p in range(0, 12) for q in range(-11, 12) if gcd(p, q) == 1 and (p > 0 or q > 0)]
    ls = [s for s in cand if betti_one(*s)]
    assert len(ls) == 1, ls
    l = ls[0]
    tr = M.cusp_neighborhood().translations(0)
    a, b = complex(tr[0]), complex(tr[1])
    L = l[0] * a + l[1] * b
    cs = [(p, q) for p in range(0, 41) for q in range(-40, 41) if gcd(p, q) == 1 and (p > 0 or q > 0)
          and abs(p * l[1] - q * l[0]) == 1 and abs(((p * a + q * b) / L).real) < 1e-7]
    assert len(cs) == 1, cs
    return l, cs[0]


def main():
    out, products, ok = [], [], True
    out.append('the runs L^(m-1) F, m odd (a third turn), closed with the axis 3; the cover word is L^m R^m:')
    for m in (3, 5, 7, 9, 11, 13, 17, 21, 29, 41):
        M = snappy.Manifold('b++' + 'L' * m + 'R' * m)
        l, c = slopes(M)
        H = M.high_precision()
        C = H.cusp_neighborhood()
        C.set_displacement(C.stopping_displacement(0), 0)
        t = C.translations(0)
        length = abs(c[0] * t[0] + c[1] * t[1])
        N = H.copy()
        N.dehn_fill((3 * c[0], 3 * c[1]), 0)
        solved = N.solution_type() in SOLVED
        ok = ok and solved
        products.append(float(3 * length))
        out.append('   m = %2d  %s  length of T T %s  n times length %s  SnapPy\'s closing: %s' % (
            m, 'in the list' if m <= 7 else 'past the list', r6(length), r6(3 * length), 'volume ' + r6(N.volume()) if solved else 'not solved'))
    falling = all(x > y for x, y in zip(products[1:], products[2:]))
    ok = ok and falling and min(products) > 6
    out.append('n times length is above 6 on all of them: %s; it falls from m = 5 on: %s; least printed %s' % (
        'yes' if min(products) > 6 else 'no', 'yes' if falling else 'no', r6(min(products))))
    out.append('so the room between the two groups in the list (4.310755 and 6.066659) is not a room past the list: on the members printed this family comes down to %s, still falling, on the side SnapPy solves; whether it stays above 6 for every m is not decided here' % r6(min(products)))
    text = '\n'.join(out) + '\n'
    (HERE / 'own_family_to_six_out.txt').write_text(text)
    sys.stdout.write(text)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
