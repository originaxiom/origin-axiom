"""card Q0157: Alexander polynomials by Fox calculus, branched covers, Mahler measure, Brown's fibredness test (sm3)"""
import sympy as sp

t = sp.Symbol("t")


def expsum(r, g):
    return sum(1 for c in r if c == g) - sum(1 for c in r if c == g.upper())


def fox(r, g, chi, control=False):
    """d r / d g evaluated under abelianisation x -> t^chi(x), as a Laurent polynomial times t^shift"""
    out, cur = 0, 0
    for c in r:
        x = c.lower()
        if c == g:
            out += t ** cur
        elif c == g.upper():
            out -= t ** (cur if control else cur - chi[x])
        cur += chi[x] if c.islower() else -chi[x]
    return sp.expand(out)


def normal(p):
    p = sp.Poly(sp.expand(p * t ** 200), t)
    c = p.all_coeffs()
    while c and c[-1] == 0:
        c.pop()
    p = sp.Poly(c, t)
    if p.LC() < 0:
        p = -p
    return p


def alexander(gens, r, control=False):
    a, b = gens
    chi = {a: -expsum(r, b), b: expsum(r, a)}
    fa, fb = fox(r, a, chi, control), fox(r, b, chi, control)
    A, B = normal(fa) if fa != 0 else None, normal(fb) if fb != 0 else None
    if A is not None and B is not None:
        D = sp.gcd(A, B)
    else:
        P = A if A is not None else B
        k = chi[b] if A is not None else chi[a]
        D = sp.Poly(sp.quo(P.as_expr() * (t - 1), t ** abs(k) - 1), t)
    D = normal(D.as_expr())
    if D.LC() < 0:
        D = -D
    return D, chi


def covers(D, ks):
    return [abs(sp.resultant(D.as_expr(), t ** k - 1, t)) for k in ks]


def mahler(D, dps=30):
    rts = sp.Poly(D, t).nroots(n=dps)
    m = abs(D.LC())
    for z in rts:
        if abs(z) > 1:
            m *= abs(z)
    return sp.N(m, 14)
