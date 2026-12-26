"""M69, question 3 to 5: the size of a curved history with a law of lengths. By letters (sympy); L = size, four dimensions' measure held.
python3 at_rest.py [--control]   (the control turns the sign of the curvature: a round history; exit 1)"""
import sys
import sympy as sp

k = -1 if "--control" in sys.argv else 1
s, lam, c, t = sp.symbols("s lam c t", real=True)
ok = True


def say(name, good):
    global ok
    ok = ok and bool(good)
    print("%s: %s" % (name, bool(good)))


# law: half of (R - (15/2)(ds)^2) - U; the history has R = -6 k / L^2, L = e^s; a constant lam; seven dimensions
U = 3 * k * sp.exp(-5 * s) + lam * sp.exp(-3 * s)
at = sp.solve(sp.diff(U, s).subs(s, 0), lam)[0]
w = (sp.diff(U, s, 2).subs(lam, at).subs(s, 0)) / sp.Rational(15, 2)
print("constant for size one: %s; weight of the size squared: %s / L^2; cost there %s" % (at, w, U.subs({lam: at, s: 0})))
say("the constant is below nothing, the size sits in a valley, weight squared 4 / L^2", at < 0 and w == 4)
ell2 = -3 / U.subs({lam: at, s: 0})                      # four dimensions curved below nothing: U = -3 / l^2
print("the four dimensions' own radius squared: %s of the history's" % ell2)
say("the four dimensions are as strongly curved as the history, 3 to 2, a fixed ratio", ell2 == sp.Rational(3, 2))
# changes that are not the same everywhere: without trace, on size one: weight squared = nu^2 + 1; with a wave of the functions mu: mu + 4 (by hand)
say("each is above what four such dimensions let fall, -9/4 of 1/l^2", min(1, 4) > -sp.Rational(9, 4) / ell2)
# four nearly flat dimensions: U = 0 and U' = 0 at one size, in x = 1/L: lam x^3 + a x^5 + p x^6 + q x^8 - c x^10
x = sp.symbols("x", positive=True)
a, p, q = sp.symbols("a p q", real=True)
f = lam * x ** 3 + a * x ** 5 + p * x ** 6 + q * x ** 8 - c * x ** 10


def valleys_at_zero(terms):
    """signs in the order of the powers; a valley at height nothing or more, with falling to nothing far out, needs + - + among them"""
    seq = [q for q in terms if q]
    red = [q for i, q in enumerate(seq) if i == 0 or q != seq[i - 1]]
    st = "".join("+" if q > 0 else "-" for q in red)
    return "+-+" in st


A = 1
print("signs of lam, curvature, points, points with curvature, loop: is a valley at nothing or above possible?")
for nm, z in (("loop pulls, nothing else", (0, A, 0, 0, -1)), ("loop pulls, any constant", (1, A, 0, 0, -1)), ("loop pulls, one term at the points", (0, A, -1, 0, -1)),
              ("loop pulls, two terms at the points", (0, A, -1, 1, -1)), ("loop pushes, one term at the points", (0, A, -1, 0, 1)), ("loop pushes, any constant", (-1, A, 0, 0, 1))):
    print("   %-38s %s" % (nm, valleys_at_zero(z)))
say("with a pull it takes two terms at the points, with a push one", valleys_at_zero((0, A, -1, 1, -1)) and not valleys_at_zero((0, A, -1, 0, -1)) and valleys_at_zero((0, A, -1, 0, 1)))
print("ALL:", ok)
sys.exit(0 if ok else 1)
