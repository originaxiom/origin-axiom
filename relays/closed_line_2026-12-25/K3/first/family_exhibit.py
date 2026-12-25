"""K3, first computation: one exact exhibit beyond first order, for the sign of type 3 + 2 with T -> the sign.

Not part of the decisive claim.  The package asks for first-order statements only.  For a LINE the next step is elementary:
a cocycle z with values in a sign chi is the same thing as a homomorphism g -> (x -> chi(g) x + z(g)) to the affine group of
the line.  If X is a generator of su(5) that the sign matrix s = diag(1,1,1,-1,-1) turns into -X, then
        rho_theta(g) = exp(theta z(g) X) s(g),     s(g) = diag(1, 1, 1, chi(g), chi(g)),
is a homomorphism for every theta, because s(g) exp(y X) s(g)^-1 = exp(chi(g) y X).  At theta = 0 it is the sign field.

Here this is multiplied out exactly on every closed run of at most 6 adds that keeps a parity, with chi = chi(p q)-
(a -> (-1)^p, b -> (-1)^q, T -> -1), X = E_14 - E_41 (a real rotation generator in the block that the sign turns over),
z an integral cocycle that is not a coboundary, and the angle with cosine 3/5 and sine 4/5, so that every entry is a fraction.
Printed: z on a, b, T and on l = a b a^-1 b^-1; that the three relators of Gamma(run, n) give the identity in the 5 x 5
matrices; and rho(l), which is 1 for the sign field and is not 1 here.

Standard library only; exact.  Run as:  python3 family_exhibit.py > family_exhibit_out.txt
"""
import sys
from fractions import Fraction

import decisive as d

COS, SIN = Fraction(3, 5), Fraction(4, 5)


def eye5():
    return [[Fraction(int(r == s)) for s in range(5)] for r in range(5)]


def rot(k):
    """the rotation by k times the angle, in the plane of the first and the fourth direction"""
    c, s = Fraction(1), Fraction(0)
    for _ in range(abs(k)):
        c, s = c * COS - s * SIN, s * COS + c * SIN
    if k < 0:
        s = -s
    m = eye5()
    m[0][0], m[0][3], m[3][0], m[3][3] = c, -s, s, c
    return m


def sign(x):
    m = eye5()
    m[3][3] = m[4][4] = Fraction(x)
    return m


def main():
    bad = shown = 0
    for run in d.all_runs():
        st = d.study(run)
        if not st["n"]:
            continue
        for p, q in st["kept"]:
            name = "chi%d%d-" % (p, q)
            rep = d.bundles(run, st["C"])[name]
            rel = st["rel"]
            ker = d.kernel(d.jacobian(rep, rel), 3)
            cob = d.coboundaries(rep)[0]
            z = next(v for v in ker if d.rank([v, cob]) == 2)          # a cocycle that is not a coboundary
            aff = d.affine(rep, z)
            zl = d.affine_word(aff, (d.A, d.B, -d.A, -d.B))[0][1]
            field = {}
            for k, g in enumerate((d.A, d.B, d.T)):
                m = d.mm(rot(z[k]), sign(rep[g][0][0]))
                field[g] = m
                field[-g] = d.mm(sign(rep[g][0][0]), rot(-z[k]))        # the inverse, written out
                bad += d.mm(m, field[-g]) != eye5()
                bad += d.mm(m, d.transpose(m)) != eye5()                 # orthogonal, so unitary; its determinant is chi^2 = 1

            def word(w):
                x = eye5()
                for g in w:
                    x = d.mm(x, field[g])
                return x
            holds = all(word(r) == eye5() for r in rel)
            rl = word((d.A, d.B, -d.A, -d.B))
            moved = rl != eye5()
            bad += (not holds) or (not moved) or rl != rot(zl)
            shown += 1
            print("run %-7s %s  n = %d  z(a), z(b), z(T) = %s  z(l) = %d  relators of Gamma(run, n) in the 5 x 5 matrices: %s  rho(l) = the rotation by %d times the angle, entry (1,1) = %s: %s"
                  % (run, name, st["n"], z, zl, "the identity" if holds else "NOT the identity", zl, rl[0][0], "not 1" if moved else "1"))
    print()
    print("exhibits: %d; faults: %d" % (shown, bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
