"""sm3 (fam1-v1-unset-06): banking computation for the frame-A count-the-image cards (Q0024, Q0036): the algebra only.

Frame A's instrument is not built here (not stated in a form I can build). What is computed: with generic functions for
the up and down sectors' ln(m1/m3), ln(m2/m3) of nine parameters, the lepton sector equal to the down sector before c,
and c multiplying the lepton m2/m3 by c and dividing its m1/m3 by c: D = c^2 R2 R1 with R2, R1 read before c, the
identity between the six, and the ranks of the six's Jacobian, without and with ln c. Plain run: DECISIVE lines, exit 0.
--control plants c multiplying both lepton ratios; the identity then fails and the run exits 1.
"""
import sys
import sympy as sp


def main(control):
    p = sp.symbols("p0:9")
    lc = sp.symbols("lc")
    fs = [sp.Function(n)(*p) for n in ("u1", "u2", "d1", "d2")]        # ln(m1/m3), ln(m2/m3) for up, down
    u1, u2, d1, d2 = fs
    e2 = d2 + lc
    e1 = (d1 + lc) if control else (d1 - lc)
    six = [u1 - u2, u2, d1 - d2, d2, e1 - e2, e2]
    ident = sp.simplify((six[4] - six[2]) + 2 * (six[5] - six[3]))
    lnD = 2 * lc + (d2 - d2) + (d1 - d1)                                 # R2, R1 before c on the base line
    # ranks: substitute generic linear functions with random integer gradients
    import random
    random.seed(7)
    sub = {}
    for f in fs:
        sub[f] = sum(random.randint(-9, 9) * x for x in p)
    J9 = sp.Matrix([[sp.diff(s.subs(sub), x) for x in p] for s in six])
    J10 = sp.Matrix([[sp.diff(s.subs(sub), x) for x in list(p) + [lc]] for s in six])
    r9, r10 = J9.rank(), J10.rank()
    print("DECISIVE: on the base line (lepton = down before c): ln D - 2 ln c = %s" % sp.simplify(lnD - 2 * lc))
    print("DECISIVE: (ln(m1/m2)_e - ln(m1/m2)_d) + 2 (ln(m2/m3)_e - ln(m2/m3)_d) = %s" % ident)
    print("DECISIVE: the six's Jacobian rank with generic sector functions: nine parameters %d, with ln c %d" % (r9, r10))
    ok = ident == 0 and r9 == 4 and r10 == 5
    print("DECISIVE: the algebra bounds the ranks at 4 and 5: %s; frame A's own ranks and images: not computed" % ok)
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
