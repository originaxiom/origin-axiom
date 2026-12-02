"""card Q0134 (SM-R635): ad Q_8 cohomology on Z^2 and F_2, kappa's Hessian, the m004 monodromy on H^1 (sm3, sympy)"""
import itertools
import sympy as sp

I = sp.I
E2 = sp.eye(2)
QI = sp.Matrix([[0, -I], [-I, 0]])
QJ = sp.Matrix([[0, -1], [1, 0]])
QK = QI * QJ
BASIS = (QI, QJ, QK)


def Ad(M):
    Mi = M.inv()
    return sp.Matrix(3, 3, lambda k, l: sp.simplify(-sp.Rational(1, 2) * (BASIS[k] * M * BASIS[l] * Mi).trace()))


def word(w, a, b):
    g = {"a": a, "b": b, "A": a.inv(), "B": b.inv()}
    out = sp.eye(a.rows)
    for ch in w:
        out = out * g[ch]
    return out


def cohomology(a, b):
    Aa, Ab = Ad(a), Ad(b)
    Ac = Ad(word("abAB", a, b))
    n = Aa.rows
    d0 = sp.Matrix.vstack(Aa - sp.eye(n), Ab - sp.eye(n))
    B1 = d0.rank()
    R = sp.Matrix.hstack(sp.eye(n) - Aa * Ab * Aa.inv(), Aa - Ac)
    h1z2 = (2 * n - R.rank()) - B1
    return {"H0": n - B1, "H1(Z^2)": h1z2, "H1(F_2)": 2 * n - B1, "H1_par": h1z2, "rank R": R.rank(), "Ac": Ac, "R": R,
            "Aa": Aa, "Ab": Ab}


def kappa():
    s1, s2, s3 = sp.symbols("s1 s2 s3", real=True)
    ex = lambda t, Q: sp.cos(t) * E2 + sp.sin(t) * Q
    Am = QI * ex(s1, QI) * ex(s3, QK)
    Bm = QJ * ex(s2, QJ)
    k = sp.expand((Am * Bm * Am.adjugate() * Bm.adjugate()).trace())
    s = (s1, s2, s3)
    at0 = {s1: 0, s2: 0, s3: 0}
    return (sp.nsimplify(sp.simplify(k.subs(at0))), [sp.simplify(sp.diff(k, x).subs(at0)) for x in s],
            sp.Matrix(3, 3, lambda i, j: sp.simplify(sp.diff(k, s[i], s[j]).subs(at0))), sp.simplify(Am.det()), sp.simplify(Bm.det()))


def monodromy(a, b, phi=("ab", "bab")):
    c = cohomology(a, b)
    Aa, Ab, R = c["Aa"], c["Ab"], c["R"]
    F = sp.Matrix.vstack(sp.Matrix.hstack(sp.eye(3), Aa), sp.Matrix.hstack(Ab, sp.eye(3) + Ab * Aa))
    pa, pb = word(phi[0], a, b), word(phi[1], a, b)
    Apa, Apb = Ad(pa), Ad(pb)
    out = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            P = sp.Matrix(3, 3, lambda i, j: signs[i] if perm[i] == j else 0)
            if P.det() != 1:
                continue
            if P * Apa * P.T == Aa and P * Apb * P.T == Ab:
                Z = sp.diag(P, P) * F
                Phi = (R * Z) * R.T * (R * R.T).inv()
                desc = (Phi * R - R * Z).is_zero_matrix
                t = sp.Symbol("t")
                cp = sp.expand(Phi.charpoly(t).as_expr())
                ker = 3 - (Phi - sp.eye(3)).rank()
                lifts = []
                for g in all_lifts(P):
                    lifts.append(sp.simplify(g * pa * g.inv() - a).is_zero_matrix and sp.simplify(g * pb * g.inv() - b).is_zero_matrix)
                out.append((P, desc, cp, ker, any(lifts)))
    return out


def all_lifts(P):
    """g in SU(2) (both signs) with Ad(g) = P, from the 24 elements of the binary octahedral group's span: search
    g = (x0 + x1 QI + x2 QJ + x3 QK) with x in {0, +-1, +-1/sqrt2, +-1/2}"""
    vals = [0, 1, -1, 1 / sp.sqrt(2), -1 / sp.sqrt(2), sp.Rational(1, 2), -sp.Rational(1, 2)]
    out = []
    for x in itertools.product(vals, repeat=4):
        if sp.simplify(sum(v ** 2 for v in x) - 1) != 0:
            continue
        g = x[0] * E2 + x[1] * QI + x[2] * QJ + x[3] * QK
        if (Ad(g) - P).is_zero_matrix:
            out.append(g)
    return out
