"""B2087, section 3: what is asked at the two special points of a closed odd history with no axis.  There T acts on the five by signs (-1 on the places K), whatever commuting field sits on the two records, since the points
differ by the loop round both records, on which such a field is 1.  Each point carries half of  sum over the sixteen states of (sign of T) e^(charge)  times gravity's factor, and what is felt there is all that commutes with T:
the invariants are those of U(|K|) x U(5 - |K|), and not of the smaller group that the field on the records leaves.   python3 at_the_points.py"""
import itertools, sys
import sympy as sp
X = sp.symbols('x1:6'); t = sp.symbols('t')
def part(K, degree):
    """the part of that degree of the sum over the even half of (sign) e^(charge), charges with sum of x = 0 left open: weights (sum of x over the subset) - (sum of all)/2 shifted away by the trace condition"""
    tot = 0
    for k in (0, 2, 4):
        for s in itertools.combinations(range(5), k):
            q = sum(X[i] for i in s) - sum(X)/2; tot += (-1)**len(set(s) & set(K))*q**degree
    return sp.expand(tot/sp.factorial(degree))
def in_classes(p, K):
    """p as a polynomial in the elementary symmetric functions of the places in K and of the others"""
    A, B = [X[i] for i in K], [X[i] for i in range(5) if i not in K]; ca, cb = sp.symbols('a1:%d' % (len(A) + 1)) if A else (), sp.symbols('b1:%d' % (len(B) + 1)) if B else ()
    q = sp.Integer(0); rest = sp.Poly(p, *A, *B) if A or B else p
    def e(v, k): return sum(sp.prod(c) for c in itertools.combinations(v, k))
    while not rest.is_zero:
        m = max(rest.monoms()); c = rest.coeff_monomial(m); ma, mb = m[:len(A)], m[len(A):]; term, expr = c, c
        for v, cs, mm in ((A, ca, ma), (B, cb, mb)):
            mm = list(mm) + [0]
            for k in range(len(v)): d = mm[k] - mm[k + 1]; term = term*cs[k]**d; expr = expr*e(v, k + 1)**d
        q += term; rest = sp.Poly(sp.expand(rest.as_expr() - expr), *A, *B)
    return sp.factor(sp.expand(q))
if __name__ == '__main__':
    ok = []
    for K, name in (((), 'T is nothing on the five (a sign on the records, or no field at all)'), ((3, 4), 'T turns two of the five'), ((1, 2, 3, 4), 'T turns four of the five')):
        p3 = in_classes(part(K, 3), K); p4 = in_classes(part(K, 4), K); p3 = sp.expand(p3); trace = {}
        sub = {sp.Symbol('b1'): (0 if not K else -sp.Symbol('a1'))}                                    # special: the five have trace nothing
        print(name); print('   four dimensions, degree three:', sp.factor(sp.expand(p3.subs(sub)))); f4 = sp.factor(sp.expand(sp.expand(p4).subs(sub))); print('   six dimensions, degree four:  ', f4)
        if not K: ok += [sp.expand(p3.subs(sub)) == 0, f4.has(sp.Symbol('b4'))]
        if len(K) == 4: ok += [f4.has(sp.Symbol('a4')) and sp.Poly(sp.expand(f4), sp.Symbol('a4')).degree() == 1]
        if len(K) == 2: ok += [sp.simplify(sp.expand(f4).coeff(sp.Symbol('a2'), 0)) == 0]
    # the web seat's example (M158): T turns four, and a phase on the records parts them two and two: what is left of the group sees a product, the points do not
    q = part((1, 2, 3, 4), 4); q = sp.expand(q.subs(X[0], -sum(X[1:]))); a, b = sp.symbols('a b'); pairs = sp.expand(q.subs({X[2]: -X[1], X[4]: -X[3]})); print('the example, for the two SU(2) that are left: ', sp.factor(pairs), '; at the points it is', sp.factor(q)); ok += [sp.expand(pairs - 16*X[1]**2*X[3]**2/16*sp.Rational(pairs.coeff(X[1]**2*X[3]**2)*16, 16)/1) == 0]
    print('as stated' if all(ok) else 'NOT as stated %s' % ok); sys.exit(0 if all(ok) else 1)
